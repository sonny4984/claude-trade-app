// 매일 점검. 보기만 하고 아무것도 바꾸지 않는다.
//   NODE_USE_ENV_PROXY=1 node tacho/health/check.js <앱 주소>
// 저장소는 Cloudflare API로 읽는다. 사진 읽기 키는 메모리에서만 쓰고 출력하지 않는다.
import { readFileSync } from "node:fs";
import { audit, compare, gather } from "./audit.js";
import { fromAI, merge } from "../lib/receipt.js";
import { readTwice } from "../lib/gemini.js";

const site = String(process.argv[2] || "").replace(/\/+$/, "");
const dbName = process.env.TACHO_DB || "tacho-db";
if (!/^https:\/\//.test(site)) { console.log("앱 주소를 적어 주세요."); process.exit(2); }

const CF = "https://api.cloudflare.com/client/v4";
const bad = [], warn = [], ok = [];
let secret = "";
const hide = (s) => (secret ? String(s).replaceAll(secret, "***") : String(s));
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

// 잠깐 끊긴 것을 고장으로 알리지 않게 세 번까지 다시 해 본다
async function get(url, options = {}, good = (r) => r.status < 500) {
  let error;
  for (let i = 0; i < 3; i++) {
    if (i) await wait(4000 * i);
    try {
      const res = await fetch(url, { redirect: "manual", ...options, signal: AbortSignal.timeout(15000) });
      const text = await res.text();
      if (good(res)) return { status: res.status, headers: res.headers, text };
      error = new Error(`응답 ${res.status}`);
    } catch (e) { error = e; }
  }
  throw error;
}

async function screens() {
  const page = await get(`${site}/tacho/`);
  if (page.status !== 200 || !page.text.includes("냉동탑차 온도기록")) return bad.push(`앱 화면이 열리지 않습니다. (응답 ${page.status})`);
  let files = [...page.text.matchAll(/(?:src|href)="(\/[^"]+)"/g)].map((m) => m[1]);
  if (!files.some((f) => f.endsWith(".js"))) bad.push("앱 화면에 프로그램 파일이 없습니다.");
  const got = await Promise.all(files.map((f) => get(site + f)));
  // 엑셀처럼 누를 때 불러오는 파일은 프로그램 안에 이름이 적혀 있다
  const later = [...new Set(got.flatMap((r) => [...r.text.matchAll(/["'`](?:\.\/|\/?assets\/)([\w-]+\.(?:js|css))["'`]/g)].map((m) => `/assets/${m[1]}`)))].filter((f) => !files.includes(f));
  got.push(...await Promise.all(later.map((f) => get(site + f))));
  files = [...files, ...later];
  const lost = files.filter((f, i) => got[i].status !== 200 || !got[i].text.length || (/\.(js|css)$/.test(f) && /html/.test(got[i].headers.get("content-type") || "")));
  if (lost.length) bad.push(`앱 파일 ${lost.length}개가 열리지 않습니다.`);
  const locked = await Promise.all(["me", "records", "people"].map((p) => get(`${site}/tacho/api/${p}`)));
  if (locked.some((r) => r.status !== 401)) bad.push(`입장 코드 없이 물었을 때 막히지 않거나 서버가 답을 못 합니다. (응답 ${locked.map((r) => r.status).join(", ")})`);
  const plain = await get(site.replace("https:", "http:") + "/tacho/");
  if (plain.status !== 301) warn.push("http 주소가 안전한 주소로 넘어가지 않습니다.");
  if (!bad.length) ok.push(`앱 화면과 파일 ${files.length}개가 열리고, 입장 코드 없이는 막힙니다.`);
}

async function api(path, body) {
  const r = await get(CF + path, body ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {});
  const data = JSON.parse(r.text);
  if (!data.success) throw new Error(`응답 ${r.status}`);
  return data.result;
}

async function storage() {
  let base;
  for (const a of await api("/accounts")) {
    const db = (await api(`/accounts/${a.id}/d1/database?name=${encodeURIComponent(dbName)}`)).find((d) => d.name === dbName);
    if (db) base = `/accounts/${a.id}/d1/database/${db.uuid}/query`;
  }
  if (!base) throw new Error("기록 저장소를 찾지 못했습니다.");
  let size = 0;
  const ask = async (sql) => {
    if (!/^(SELECT|PRAGMA quick_check$)/.test(sql)) throw new Error("보기만 할 수 있습니다.");
    const [r] = await api(base, { sql });
    size = r.meta?.size_after || size;
    return r.results;
  };
  const [quick] = await ask("PRAGMA quick_check");
  const data = await gather(ask, new Date(Date.now() + 14 * 3600e3).toISOString().slice(0, 10));
  secret = data.settings.gemini || "";
  const { records } = data, found = audit(data);
  if (Object.values(quick || {})[0] !== "ok") found.bad.unshift("기록 저장소가 손상되었습니다.");
  const full = Math.round(size / 5e6);
  if (full >= 95) found.bad.push(`저장 공간이 ${full}% 찼습니다.`);
  else if (full >= 80) found.note.push(`저장 공간이 ${full}% 찼습니다.`);
  bad.push(...found.bad);
  warn.push(...found.note);
  if (!found.bad.length) ok.push(`기록 ${records.length}건이 멀쩡합니다. 이상 온도 기준 ${data.settings.limit ?? -10}℃, 저장 공간 ${full}% 사용.`);
}

async function reading() {
  if (!secret) return bad.push("사진 읽기 키가 앱에 없습니다.");
  const want = JSON.parse(readFileSync(new URL("./sample.json", import.meta.url)));
  const base64 = readFileSync(new URL("./sample.jpg", import.meta.url)).toString("base64");
  let error;
  for (let i = 0; i < 2; i++) {
    if (i) await wait(20000);
    try {
      const got = await readTwice({ base64, mimeType: "image/jpeg" }, secret, { accept: fromAI });
      const form = got.length < 2 ? got[0] : merge(got[0], got[1]);
      const wrong = compare(form, want);
      const asked = form.rows.filter((r) => r.choices).length + (form.dateChoices ? 1 : 0);
      if (wrong) return bad.push(`시험 사진을 잘못 읽었습니다. (${wrong})`);
      return ok.push(`시험 사진 ${want.rows.length}줄을 읽었습니다.${asked ? ` 두 번 읽은 값이 달라 사람이 고를 칸 ${asked}개.` : " 모두 맞습니다."}${got.length < 2 ? " 구글이 바빠 한 번만 읽었습니다." : ""}`);
    } catch (e) {
      error = e;
      if (e.fatal) return bad.push("구글이 앱에 저장된 사진 읽기 키를 받지 않습니다.");
    }
  }
  warn.push(`두 번 해 봐도 시험 사진을 읽지 못했습니다. 구글이 붐비는 것일 수 있습니다. (${hide(error.message)})`);
}

await Promise.all([
  screens().catch((e) => bad.push(`앱에 연결되지 않습니다. (${hide(e.message)})`)),
  storage().then(reading, (e) => warn.push(`기록 저장소를 볼 수 없어 기록과 사진 읽기를 점검하지 못했습니다. 점검용 열쇠가 지워졌거나 끝났을 수 있습니다. (${hide(e.message)})`)),
]);
console.log(`결과: ${bad.length ? "문제 있음" : warn.length ? "확인 필요" : "정상"}`);
for (const [mark, list] of [["문제", bad], ["확인", warn], ["정상", ok]]) for (const line of list) console.log(`- [${mark}] ${line}`);
process.exitCode = bad.length ? 1 : 0;

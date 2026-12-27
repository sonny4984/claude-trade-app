// 공유 기록 서버. Cloudflare Workers + D1에서 돈다.
import { check, cleanDate, cleanTemp, DEFAULT_LIMIT } from "../lib/receipt.js";

export const BASE = "/tacho/api/";
const ROLES = ["admin", "driver", "viewer"];
const LETTERS = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"; // 헷갈리는 0 O 1 I L 제외

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS people (id TEXT PRIMARY KEY, name TEXT NOT NULL, role TEXT NOT NULL, code_hash TEXT NOT NULL UNIQUE, active INTEGER NOT NULL DEFAULT 1, created_at TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS records (id TEXT PRIMARY KEY, date TEXT NOT NULL, body TEXT NOT NULL, version INTEGER NOT NULL, by_id TEXT NOT NULL, by_name TEXT NOT NULL, created_at TEXT NOT NULL, edited_by TEXT, edited_at TEXT, deleted_at TEXT)`,
  `CREATE INDEX IF NOT EXISTS records_date ON records (date)`,
  `CREATE TABLE IF NOT EXISTS photos (id TEXT PRIMARY KEY, photo TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS history (record_id TEXT NOT NULL, version INTEGER NOT NULL, action TEXT NOT NULL, by_name TEXT NOT NULL, at TEXT NOT NULL, date TEXT NOT NULL, body TEXT NOT NULL, PRIMARY KEY (record_id, version))`,
  `CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL)`,
];
const TRUCKS = ["1호차", "2호차"]; // 맨 앞이 평소에 쓰는 차
const prepared = new WeakSet();

class Stop extends Error {
  constructor(status, message, more) { super(message); this.status = status; this.more = more; }
}
const send = (body, status = 200) => new Response(typeof body === "string" ? body : JSON.stringify(body), {
  status, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
});

async function hash(text) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
const plain = (code) => String(code ?? "").toUpperCase().replace(/[^A-Z0-9]/g, "");
function newCode() {
  let s = "";
  while (s.length < 12) for (const b of crypto.getRandomValues(new Uint8Array(24))) if (b < 248 && s.length < 12) s += LETTERS[b % 31];
  return s.replace(/(.{4})(?=.)/g, "$1-");
}
const cleanName = (v) => {
  const s = String(v ?? "").trim().replace(/\s+/g, " ");
  if (!s || s.length > 20) throw new Stop(400, "이름을 20자 안으로 넣어 주세요.");
  return s;
};

async function limitOf(db) {
  const r = await db.prepare("SELECT value FROM settings WHERE key = 'limit'").first();
  return r ? Number(r.value) : DEFAULT_LIMIT;
}

async function trucksOf(db) {
  const r = await db.prepare("SELECT value FROM settings WHERE key = 'trucks'").first();
  return r ? JSON.parse(r.value) : TRUCKS;
}

// 화면과 같은 규칙으로 다시 검사한다. 앱이 잘못되어도 틀린 숫자가 들어오지 않게 한다
function cleanRecord(r, limit, trucks) {
  if (!r || !Array.isArray(r.rows) || r.rows.length > 300) throw new Stop(400, "기록 모양이 잘못되었습니다.");
  const rows = r.rows.map((x) => ({ time: x?.time, temp: x?.temp === null ? "" : typeof x?.temp === "number" ? cleanTemp(x.temp) || "?" : "?" }));
  if (!trucks.includes(r.truck ?? "")) throw new Stop(400, "어느 차인지 골라 주세요. 차 이름이 바뀌었으면 새로 불러온 뒤 고르세요.");
  const date = cleanDate(r.date);
  const interval = Number.isInteger(r.interval) && r.interval > 0 && r.interval <= 999 ? r.interval : 10;
  // 서버는 세계 표준시라서 한국 날짜가 먼저 바뀐다. 14시간 여유를 둔다
  const { errors } = check({ date, interval, rows }, new Date(Date.now() + 14 * 3600e3).toISOString().slice(0, 10));
  if (errors.length) throw new Stop(400, errors[0]);
  return { date, body: JSON.stringify({ interval, limit, truck: r.truck ?? "", rows: rows.map((x) => ({ time: x.time, temp: x.temp === "" ? null : Number(x.temp) })) }) };
}
const ids = (v) => JSON.stringify(Array.isArray(v) ? v.filter((x) => typeof x === "string").slice(0, 5000) : []);
// body는 이미 JSON이라 풀지 않고 이어 붙인다
const out = (r) => JSON.stringify({ id: r.id, date: r.date, version: r.version, by: r.by_name, savedAt: r.created_at, editedBy: r.edited_by, editedAt: r.edited_at }).slice(0, -1) + "," + r.body.slice(1);
const COLS = "id, date, body, version, by_id, by_name, created_at, edited_by, edited_at";

export async function handle(req, env) {
  try {
    return await route(req, env);
  } catch (e) {
    if (e instanceof Stop) return send({ error: e.message, ...e.more }, e.status);
    console.error(e);
    return send({ error: "서버에 문제가 생겼습니다. 잠시 뒤 다시 해 주세요." }, 500);
  }
}

async function route(req, env) {
  const db = env.DB;
  if (!prepared.has(db)) {
    await db.batch(SCHEMA.map((s) => db.prepare(s)));
    prepared.add(db);
  }
  const url = new URL(req.url);
  const [what, id, sub] = url.pathname.slice(BASE.length).split("/");
  const act = `${req.method} ${what}${id ? "/:id" : ""}${sub ? `/${sub}` : ""}`;
  let input = {};
  if (req.method === "POST" || req.method === "PUT") {
    if (Number(req.headers.get("content-length")) > 2_500_000) throw new Stop(413, "사진이 너무 큽니다. 다시 찍어 주세요.");
    input = await req.json().catch(() => null);
    if (!input || typeof input !== "object") throw new Stop(400, "보낸 내용을 읽지 못했습니다.");
  }
  const now = new Date().toISOString();

  const addPerson = async (name, role) => {
    const p = { id: crypto.randomUUID(), name: cleanName(name), role };
    const code = newCode();
    await db.prepare("INSERT INTO people (id, name, role, code_hash, created_at) VALUES (?, ?, ?, ?, ?)").bind(p.id, p.name, role, await hash(plain(code)), now).run();
    return { ...p, code };
  };

  if (act === "POST setup") {
    const want = String(env.SETUP_CODE ?? "");
    if (want.length < 12) throw new Stop(503, "서버에 설정 암호(SETUP_CODE)가 없습니다. 12자 이상으로 넣어 주세요.");
    if ((await hash(want)) !== (await hash(String(input.setup ?? "").trim()))) throw new Stop(403, "설정 암호가 맞지 않습니다.");
    return send(await addPerson(input.name, "admin"));
  }

  const code = plain((req.headers.get("authorization") || "").replace(/^Bearer /, ""));
  const me = code && (await db.prepare("SELECT id, name, role FROM people WHERE code_hash = ? AND active = 1").bind(await hash(code)).first());
  if (!me) throw new Stop(401, "입장 코드가 맞지 않습니다. 관리자에게 확인해 주세요.");
  const admin = me.role === "admin";
  const need = (ok) => { if (!ok) throw new Stop(403, "이 일은 할 수 있는 권한이 없습니다."); };

  switch (act) {
    case "GET me": {
      const size = admin && (await db.prepare("SELECT 1").all()).meta?.size_after;
      const key = me.role !== "viewer" && (await db.prepare("SELECT value FROM settings WHERE key = 'gemini'").first());
      return send({ ...me, limit: await limitOf(db), trucks: await trucksOf(db), ...(me.role !== "viewer" && { key: key?.value ?? "" }), ...(size && { full: size / 500e6 }) }); // 무료 저장소는 500MB
    }

    case "GET records": {
      const { results } = await db.prepare(`SELECT ${COLS} FROM records WHERE deleted_at IS NULL ORDER BY date`).all();
      return send(`[${results.map(out).join(",")}]`);
    }

    case "GET records/:id/photo":
      return send({ photo: (await db.prepare("SELECT photo FROM photos WHERE id = ?").bind(id).first())?.photo ?? null });

    case "GET records/:id/history": {
      const { results } = await db.prepare("SELECT version, action, by_name AS by, at, date, body FROM history WHERE record_id = ? ORDER BY version").bind(id).all();
      return send(results.map(({ body, ...h }) => ({ ...h, ...JSON.parse(body) })));
    }

    case "POST records": {
      need(me.role !== "viewer");
      const { record, photo } = input;
      if (!/^[\w-]{8,64}$/.test(record?.id ?? "")) throw new Stop(400, "기록 번호가 잘못되었습니다.");
      if (photo && (typeof photo !== "string" || photo.length > 1_900_000 || !/^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(photo))) throw new Stop(400, "사진을 저장할 수 없습니다. 다시 찍어 주세요.");
      const replace = ids(input.replaceIds);
      if (replace !== "[]") need(admin);
      const moved = admin && input.imported === true;
      const limit = moved && Number.isFinite(record.limit) && Math.abs(record.limit) <= 60 ? record.limit : await limitOf(db);
      const c = cleanRecord(record, limit, [...(await trucksOf(db)), ...(moved ? [""] : [])]); // 옮긴 옛 기록에는 차 이름이 없다
      const known = JSON.stringify([...JSON.parse(ids(input.knownIds)), ...JSON.parse(replace), record.id]);
      const steps = [
        // 내가 모르는 같은 날 기록이 있으면 넣지 않는다. 한 문장이라 두 사람이 동시에 보내도 안전하다
        db.prepare(`INSERT OR IGNORE INTO records (id, date, body, version, by_id, by_name, created_at)
          SELECT ?1, ?2, ?3, 1, ?4, ?5, ?6 WHERE NOT EXISTS (SELECT 1 FROM records WHERE date = ?2 AND deleted_at IS NULL AND id NOT IN (SELECT value FROM json_each(?7)))`)
          .bind(record.id, c.date, c.body, me.id, me.name, now, known),
        db.prepare("INSERT OR IGNORE INTO history (record_id, version, action, by_name, at, date, body) SELECT id, 1, ?2, by_name, created_at, date, body FROM records WHERE id = ?1 AND version = 1").bind(record.id, moved ? "import" : "create"),
      ];
      if (photo) steps.push(db.prepare("INSERT OR IGNORE INTO photos (id, photo) SELECT ?1, ?2 WHERE EXISTS (SELECT 1 FROM records WHERE id = ?1 AND by_id = ?3)").bind(record.id, photo, me.id));
      if (replace !== "[]") {
        const which = "id IN (SELECT value FROM json_each(?1)) AND id <> ?2 AND date = ?3 AND deleted_at IS NULL AND EXISTS (SELECT 1 FROM records WHERE id = ?2)";
        steps.push(
          db.prepare(`INSERT OR IGNORE INTO history (record_id, version, action, by_name, at, date, body) SELECT id, version + 1, 'replace', ?4, ?5, date, body FROM records WHERE ${which}`).bind(replace, record.id, c.date, me.name, now),
          db.prepare(`UPDATE records SET deleted_at = ?4, version = version + 1 WHERE ${which}`).bind(replace, record.id, c.date, now),
        );
      }
      await db.batch(steps);
      const saved = await db.prepare(`SELECT ${COLS}, deleted_at FROM records WHERE id = ?`).bind(record.id).first();
      if (!saved) throw new Stop(409, "방금 다른 사람이 같은 날 기록을 저장했습니다. 확인하고 다시 저장해 주세요.", { same: true });
      if (saved.by_id !== me.id) throw new Stop(409, "기록 번호가 겹칩니다. 다시 찍어 주세요.");
      if (saved.deleted_at) throw new Stop(409, "이미 저장했다가 관리자가 지운 기록입니다. 다시 찍어 주세요.", { same: true });
      // 신호가 끊겨 다시 보낸 것이면 처음 들어간 내용과 같아야 한다. 다르면 저장됐다고 하지 않는다
      const first = await db.prepare("SELECT date, body FROM history WHERE record_id = ? AND version = 1").bind(record.id).first();
      const gist = (x) => { const b = JSON.parse(x.body); return JSON.stringify([x.date, b.interval, b.truck, b.rows]); };
      if (first && gist(first) !== gist(c)) throw new Stop(409, "앞서 누른 저장이 이미 저장되어 있는데, 지금 적은 내용과 다릅니다. 목록에서 저장된 기록을 확인하고, 틀렸으면 관리자가 고쳐 주세요.", { same: true });
      return send(out(saved));
    }

    case "PUT records/:id":
    case "DELETE records/:id": {
      need(admin);
      const old = await db.prepare(`SELECT ${COLS} FROM records WHERE id = ? AND deleted_at IS NULL`).bind(id).first();
      const v = Number(req.method === "PUT" ? input.version : url.searchParams.get("version"));
      const late = new Stop(409, "다른 사람이 먼저 고치거나 지웠습니다. 새로 불러온 기록을 확인해 주세요.");
      if (!old || old.version !== v) throw late;
      const del = req.method === "DELETE";
      const was = JSON.parse(old.body);
      const c = del ? old : cleanRecord(input.record, was.limit, [...(await trucksOf(db)), was.truck]);
      const [done] = await db.batch([
        del
          ? db.prepare("UPDATE records SET deleted_at = ?3, version = version + 1 WHERE id = ?1 AND version = ?2 AND deleted_at IS NULL").bind(id, v, now)
          : db.prepare("UPDATE records SET date = ?3, body = ?4, edited_by = ?5, edited_at = ?6, version = version + 1 WHERE id = ?1 AND version = ?2 AND deleted_at IS NULL").bind(id, v, c.date, c.body, me.name, now),
        db.prepare("INSERT OR IGNORE INTO history (record_id, version, action, by_name, at, date, body) SELECT id, version, ?3, ?4, ?5, date, body FROM records WHERE id = ?1 AND version = ?2").bind(id, v + 1, del ? "delete" : "edit", me.name, now),
      ]);
      if (!done.meta.changes) throw late;
      return send(del ? {} : out(await db.prepare(`SELECT ${COLS} FROM records WHERE id = ?`).bind(id).first()));
    }

    case "PUT settings": {
      need(admin);
      const set = [];
      if ("limit" in input) {
        if (!Number.isFinite(input.limit) || Math.abs(input.limit) > 60) throw new Stop(400, "기준 온도를 숫자로 넣어 주세요.");
        set.push(["limit", String(input.limit)]);
      }
      if ("trucks" in input) {
        const t = Array.isArray(input.trucks) ? input.trucks.map((x) => String(x ?? "").trim().replace(/\s+/g, " ")) : [];
        if (t.length !== 2 || t.some((x) => !x || x.length > 12) || t[0] === t[1]) throw new Stop(400, "차 이름 두 개를 서로 다르게, 12자 안으로 넣어 주세요.");
        set.push(["trucks", JSON.stringify(t)]);
      }
      if ("key" in input) set.push(["gemini", String(input.key ?? "").trim().slice(0, 300)]);
      if (set.length) await db.batch(set.map(([k, val]) => db.prepare("INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT (key) DO UPDATE SET value = excluded.value").bind(k, val)));
      return send({});
    }

    case "GET people": {
      need(admin);
      return send((await db.prepare("SELECT id, name, role, active FROM people ORDER BY active DESC, created_at").all()).results);
    }
    case "POST people":
      need(admin && ROLES.includes(input.role));
      return send(await addPerson(input.name, input.role));
    case "PUT people/:id": {
      need(admin);
      // 자기 권한을 스스로 없애면 관리자가 아무도 남지 않을 수 있다
      if (id === me.id && ("role" in input || "active" in input)) throw new Stop(400, "자기 권한은 바꿀 수 없습니다. 다른 관리자가 바꿔야 합니다.");
      if ("role" in input && !ROLES.includes(input.role)) throw new Stop(400, "없는 역할입니다.");
      const p = await db.prepare("SELECT id, name, role, active FROM people WHERE id = ?").bind(id).first();
      if (!p) throw new Stop(404, "그 사람이 없습니다.");
      const next = input.newCode ? newCode() : null;
      await db.prepare("UPDATE people SET role = ?, active = ?, code_hash = COALESCE(?, code_hash) WHERE id = ?")
        .bind(input.role ?? p.role, "active" in input ? Number(!!input.active) : p.active, next && (await hash(plain(next))), id).run();
      return send(next ? { code: next } : {});
    }
  }
  throw new Stop(404, "없는 주소입니다.");
}

// 기록지 사진을 서로 다른 Gemini 모델 두 개로 읽는다.
// 모델 목록을 하루 한 번 받아 두고, 늦거나 붐비면 다음 모델로 넘어간다(src/App.jsx와 같은 방식).

const API = "https://generativelanguage.googleapis.com/v1beta/models";
const MODELS = [
  "gemini-3.5-flash",
  "gemini-3-flash-preview",
  "gemini-3.6-flash",
  "gemini-3.5-flash-lite",
  "gemini-3.1-flash-lite",
  "gemini-flash-latest",
];
const CALL_MS = 45000;
const TOTAL_MS = 90000;
const HEDGE_MS = 8000; // 이 시간 안에 답이 모자라면 다음 모델도 함께 부른다
const SECOND_MS = 35000; // 첫 답이 온 뒤 두 번째 답을 기다리는 시간
const MAX_PARALLEL = 4;

export const PROMPT = `냉동탑차 온도기록계(타코그래프)의 감열지 출력물 사진이다. 찍힌 글자를 보이는 그대로 옮겨 적어라.

형식: 위쪽에 "기록간격:010분"과 "2022년 11월 02일" 같은 날짜가 있고, 그 아래 "시:분"과 온도가 한 줄씩 있다. 왼쪽의 S, P 글자는 무시한다.

규칙
- 사진의 위에서 아래 순서로 모든 줄을 빠짐없이 적는다. 순서를 바꾸지 않는다.
- 온도 앞에 빼기(-)가 찍혀 있을 때만 "-"를 붙인다. 냉동차라는 이유로 "-"를 붙이지 마라. 찍힌 "-"를 빠뜨리지도 마라.
- 흐리거나 가려져 확실하지 않은 값은 짐작하지 말고 null로 둔다.
- 날짜 아래의 "시:분 / 온도" 표에 속하지 않는 숫자는 적지 않는다.
- 온도기록 출력물이 아니면 rows를 빈 배열로 둔다.

JSON만 답한다.
{"date":"YYYY-MM-DD 또는 null","interval":기록간격(분, 숫자) 또는 null,"rows":[{"time":"HH:MM","temp":"찍힌 온도 문자열 또는 null"}]}`;

const fatal = (m) => Object.assign(new Error(m), { fatal: true });

async function withTimeout(url, options, ms, ac = new AbortController()) {
  const t = setTimeout(() => ac.abort(), ms);
  try {
    const res = await fetch(url, { ...options, signal: ac.signal });
    return { res, data: await res.json().catch(() => null) };
  } finally {
    clearTimeout(t);
  }
}

async function modelList(key) {
  const store = globalThis.localStorage;
  try {
    const c = JSON.parse(store?.getItem("tacho_models") || "null");
    if (c?.list?.length && Date.now() - c.at < 86400000) return c.list;
  } catch { /* 저장된 값이 깨졌으면 새로 받는다 */ }
  try {
    const { res, data } = await withTimeout(`${API}?pageSize=200`, { headers: { "X-goog-api-key": key } }, 5000);
    if (!res.ok) return MODELS;
    const avail = (data?.models || [])
      .filter((m) => (m.supportedGenerationMethods || []).includes("generateContent"))
      .map((m) => String(m.name).replace("models/", ""))
      .filter((n) => /^gemini-[\d.]+-flash(-lite)?(-preview)?$/.test(n) || n === "gemini-flash-latest");
    if (!avail.length) return MODELS;
    const list = [...MODELS.filter((m) => avail.includes(m)), ...avail.filter((m) => !MODELS.includes(m))];
    try { store?.setItem("tacho_models", JSON.stringify({ at: Date.now(), list })); } catch { /* 저장 못 해도 계속 */ }
    return list;
  } catch {
    return MODELS;
  }
}

/** 구글이 이 키를 확실히 거절하면 false. 붐비거나 인터넷이 끊겨 알 수 없으면 true */
export async function checkKey(key) {
  try {
    const { res } = await withTimeout(`${API}?pageSize=1`, { headers: { "X-goog-api-key": key } }, 8000);
    return ![400, 401, 403].includes(res.status);
  } catch {
    return true;
  }
}

async function callOne(model, body, key, ac) {
  try {
    const { res, data } = await withTimeout(
      `${API}/${model}:generateContent`,
      { method: "POST", headers: { "Content-Type": "application/json", "X-goog-api-key": key }, body },
      CALL_MS, ac,
    );
    if (!res.ok) {
      const msg = data?.error?.message || "";
      if (res.status === 401 || res.status === 403 || (res.status === 400 && /api.?key/i.test(msg)))
        return { fatal: fatal("Gemini 키가 맞지 않습니다. 설정에서 키를 다시 넣어 주세요.") };
      return { dead: res.status === 404 || res.status === 400 };
    }
    const text = (data?.candidates?.[0]?.content?.parts || []).filter((p) => !p.thought).map((p) => p.text || "").join("");
    const s = text.indexOf("{"), e = text.lastIndexOf("}");
    return { json: JSON.parse(text.slice(s, e + 1)) };
  } catch {
    return {}; // 시간 초과, 끊김, 깨진 답
  }
}

/**
 * image: {base64, mimeType}. accept(json)이 쓸 만한 값으로 바꿔 주면 채택하고, null이면 버린다.
 * 서로 다른 모델의 결과를 1개 또는 2개 돌려준다. 1개면 두 번째 확인을 못 한 것이다.
 */
export async function readTwice(image, key, { accept, onStatus } = {}) {
  if (!key) throw fatal("먼저 설정에서 Gemini 키를 넣어 주세요.");
  if (globalThis.navigator?.onLine === false) throw new Error("인터넷이 끊겨 있습니다. 연결한 뒤 다시 읽어 주세요.");
  const body = JSON.stringify({
    contents: [{ parts: [{ text: PROMPT }, { inline_data: { mime_type: image.mimeType, data: image.base64 } }] }],
    generationConfig: { temperature: 0, responseMimeType: "application/json", maxOutputTokens: 8192 },
  });
  let queue = [...(await modelList(key))];
  const good = [];
  const answered = new Set();
  const dead = new Set();
  const running = new Map();
  let rejected = 0;

  return new Promise((resolve, reject) => {
    let done = false, retried = false, hedge, second;
    const finish = (err) => {
      if (done) return;
      done = true;
      [hedge, second, total].forEach(clearTimeout);
      for (const ac of running.values()) ac.abort();
      if (good.length) resolve(good);
      else reject(err || new Error(rejected
        ? "사진에서 온도 기록을 찾지 못했습니다. 밝은 곳에서 기록지가 화면에 가득 차게 다시 찍어 주세요."
        : "지금 사진을 읽지 못했습니다. 인터넷을 확인하고 1~2분 뒤 다시 읽어 주세요."));
    };
    const total = setTimeout(finish, TOTAL_MS);

    const start = (model) => {
      const ac = new AbortController();
      running.set(model, ac);
      callOne(model, body, key, ac).then((r) => {
        running.delete(model);
        if (done) return;
        if (r.fatal) return finish(r.fatal);
        if (r.dead) dead.add(model);
        if (r.json) {
          const value = accept ? accept(r.json) : r.json;
          answered.add(model);
          if (value) good.push(value);
          else rejected++;
          if (good.length === 2) return finish();
          if (value) {
            onStatus?.("한 번 읽었습니다. 한 번 더 읽어 비교하는 중입니다.");
            second = setTimeout(finish, SECOND_MS);
          } else if (rejected >= 2 && !good.length) return finish(); // 둘 다 기록지가 아니라고 봄
        }
        fill();
      });
    };
    // 늘 두 모델 이상이 달리고 있게 채운다
    const fill = (extra = 0) => {
      if (done) return;
      clearTimeout(hedge);
      const want = Math.min(MAX_PARALLEL, Math.max(2 - good.length, running.size + extra));
      while (running.size < want && queue.length) start(queue.shift());
      if (!running.size) {
        if (retried || good.length) return finish();
        retried = true;
        queue = (queue.length ? queue : [...MODELS]).filter((m) => !dead.has(m) && !answered.has(m));
        if (!queue.length) return finish();
        onStatus?.("AI가 붐벼서 잠시 뒤 다시 시도합니다.");
        hedge = setTimeout(fill, 3000);
        return;
      }
      if (queue.length) hedge = setTimeout(() => { onStatus?.("조금 늦어져서 다른 AI에도 물어보는 중입니다."); fill(1); }, HEDGE_MS);
    };
    fill();
  });
}

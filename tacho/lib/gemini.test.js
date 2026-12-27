import test from "node:test";
import assert from "node:assert/strict";
import { checkKey, readTwice, PROMPT } from "./gemini.js";

const img = { base64: "AAAA", mimeType: "image/jpeg" };
const reply = (status, data) => ({ ok: status < 300, status, json: async () => data });
const answer = (o) => reply(200, { candidates: [{ content: { parts: [{ text: "```json\n" + JSON.stringify(o) + "\n```" }] } }] });
const accept = (j) => (j.rows?.length ? j : null);

// handler(model, n)이 응답을 정한다. 부른 모델 이름을 돌려준다
function fake(handler) {
  const calls = [];
  globalThis.fetch = async (url, o) => {
    if (String(url).includes("pageSize")) return reply(500, null);
    const model = /models\/([^:]+):/.exec(url)[1];
    calls.push({ model, o });
    return handler(model, calls.length);
  };
  return calls;
}

test("서로 다른 모델 두 개의 답을 받고, 키는 주소가 아니라 머리글로 보낸다", async () => {
  const calls = fake((m) => answer({ rows: [m] }));
  const r = await readTwice(img, "K", { accept });
  assert.equal(r.length, 2);
  assert.notEqual(r[0].rows[0], r[1].rows[0]);
  assert.equal(calls[0].o.headers["X-goog-api-key"], "K");
  assert.match(PROMPT, /"-"를 붙이지 마라/);
});

test("없어진 모델과 붐비는 모델은 건너뛴다", async () => {
  fake((m, n) => (n === 1 ? reply(404, {}) : n === 2 ? reply(503, {}) : answer({ rows: [m] })));
  assert.equal((await readTwice(img, "K", { accept })).length, 2);
});

test("하나만 답하면 하나만 돌려준다", async () => {
  fake((m, n) => (n === 1 ? answer({ rows: [m] }) : reply(503, {})));
  assert.equal((await readTwice(img, "K", { accept })).length, 1);
});

test("키가 틀리면 바로 알린다", async () => {
  fake(() => reply(400, { error: { message: "API key not valid" } }));
  await assert.rejects(readTwice(img, "K", { accept }), /키가 맞지 않습니다/);
  await assert.rejects(readTwice(img, "", { accept }), /키를 넣어/);
});

test("기록지가 아니면 다시 찍으라고 한다", async () => {
  fake(() => answer({ rows: [] }));
  await assert.rejects(readTwice(img, "K", { accept }), /다시 찍어/);
});

test("모두 붐비면 잠시 뒤 한 번 더 시도하고, 그래도 안 되면 알린다", async () => {
  const calls = fake(() => reply(503, {}));
  await assert.rejects(readTwice(img, "K", { accept }), /다시 읽어/);
  assert.equal(calls.length, 12);
});

test("구글이 확실히 거절한 키만 틀렸다고 한다", async () => {
  const f = globalThis.fetch;
  try {
    for (const [status, want] of [[200, true], [400, false], [401, false], [403, false], [429, true], [503, true]]) {
      globalThis.fetch = async () => new Response("{}", { status });
      assert.equal(await checkKey("K"), want, String(status));
    }
    globalThis.fetch = async () => { throw new TypeError("offline"); };
    assert.equal(await checkKey("K"), true);
  } finally { globalThis.fetch = f; }
});

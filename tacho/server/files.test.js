import test from "node:test";
import assert from "node:assert/strict";
import { serve } from "./files.js";

const files = { "/tacho/index.html": ["text/html; charset=utf-8", Buffer.from("한글").toString("base64")], "/assets/a.js": ["text/javascript; charset=utf-8", btoa("1")] };
const get = (p, method = "GET") => serve(files, new Request(`https://x.dev${p}`, { method }));

test("화면 파일을 종류에 맞게 내보낸다", async () => {
  const r = get("/tacho/");
  assert.equal(await r.text(), "한글");
  assert.equal(r.headers.get("Cache-Control"), "no-cache");
  assert.match(get("/assets/a.js").headers.get("Cache-Control"), /immutable/);
  assert.equal(await get("/tacho/", "HEAD").text(), "");
});
test("없는 주소, 빗금 없는 주소, 다른 방법", () => {
  assert.equal(get("/tacho?a=1").headers.get("Location"), "https://x.dev/tacho/?a=1");
  for (const p of ["/none", "/assets/", "/constructor", "/__proto__"]) assert.equal(get(p).status, 404);
  assert.equal(get("/tacho/", "POST").status, 405);
});

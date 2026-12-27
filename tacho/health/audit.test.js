import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { audit, compare } from "./audit.js";
import { fromAI, merge } from "../lib/receipt.js";

const body = (o = {}) => JSON.stringify({ interval: 10, limit: -10, truck: "1호차", rows: [{ time: "07:37", temp: -20.1 }, { time: "07:47", temp: null }], ...o });
const state = (r = {}, o = {}) => {
  const rec = { id: "a", date: "2026-12-26", version: 1, body: body(), ...r };
  return { records: [rec], last: new Map([["a", { ...rec }]]), counts: { records: 1, known: 1 }, settings: { limit: "-10", trucks: '["1호차","2호차"]' }, admins: 1, photos: new Set(["a"]), today: "2026-12-27", ...o };
};

test("멀쩡한 기록은 조용하다", () => {
  assert.deepEqual(audit(state()), { bad: [], note: [] });
  assert.deepEqual(audit(state({}, { records: [], last: new Map(), counts: { records: 0, known: 0 }, photos: new Set() })), { bad: [], note: [] });
});
test("깨진 기록을 찾는다", () => {
  for (const r of [{ body: "{" }, { body: body({ rows: [] }) }, { body: body({ limit: null }) }, { body: body({ rows: [{ time: "07:37", temp: "-20" }] }) }, { body: body({ rows: [{ time: "07:37", temp: -200 }] }) }, { date: "2027-05-01" }, { date: "x" }])
    assert.match(audit(state(r)).bad[0] ?? "", /1건/, JSON.stringify(r));
});
test("이력과 다르게 바뀐 기록과 사라진 기록을 찾는다", () => {
  const s = state();
  s.last.get("a").body = body({ truck: "2호차" });
  assert.equal(audit(s).bad.length, 1);
  assert.match(audit(state({}, { counts: { records: 1, known: 3 } })).bad[0], /2건/);
});
test("설정과 관리자, 사진 없음을 본다", () => {
  assert.equal(audit(state({}, { admins: 0, settings: { limit: "", trucks: "[" } })).bad.length, 3);
  assert.equal(audit(state({}, { photos: new Set() })).note.length, 1);
  assert.match(audit(state({}, { settings: { limit: "10" } })).bad[0], /영상 10/);
});
test("시험 사진 정답과 견준다", () => {
  const want = JSON.parse(readFileSync(new URL("./sample.json", import.meta.url)));
  const ai = (f = (x) => x) => fromAI({ date: want.date, interval: 10, rows: want.rows.map(([time, temp], i) => ({ time, temp: f(temp, i) })) });
  const flip = (t, i) => (i === 3 ? "9.8" : t);
  assert.equal(compare(ai(), want), "");
  assert.equal(compare(ai(flip), want), "온도 1칸");
  assert.equal(compare(merge(ai(), ai(flip)), want), ""); // 앱이 비워 두고 사람에게 묻는 칸
  assert.equal(compare({ ...ai(), rows: ai().rows.slice(1) }, want), "줄 수");
});

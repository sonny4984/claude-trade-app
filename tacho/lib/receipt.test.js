import test from "node:test";
import assert from "node:assert/strict";
import { DEFAULT_LIMIT, cleanTemp, cleanTime, cleanDate, fromAI, merge, check, summarize, typeTime } from "./receipt.js";

// 실제 기록지(2022-11-02)에 찍힌 순서 그대로: 최근 시간이 위
const PRINTED = [
  ["09:25", "19.0"], ["09:17", "19.4"], ["09:07", "23.9"], ["08:57", "18.6"],
  ["08:47", "24.3"], ["08:37", "18.6"], ["08:27", "23.1"], ["08:17", "19.0"],
  ["08:07", "17.5"], ["07:57", "21.2"], ["07:47", "20.7"], ["07:37", "20.2"],
];
const ai = (sign = "", over = {}) => ({
  date: "2022-11-02", interval: 10,
  rows: PRINTED.map(([time, t]) => ({ time, temp: sign + t })), ...over,
});
const nums = (d) => d.rows.map((r) => ({ time: r.time, temp: r.temp === "" ? null : Number(r.temp) }));

test("온도: 찍힌 부호를 그대로 두고 여러 모양의 빼기를 읽는다", () => {
  for (const m of ["-19.0", "−19.0", "–19.0", "－19.0", "- 19.0", " -19.0℃", "-19,0"]) assert.equal(cleanTemp(m), "-19.0", m);
  assert.equal(cleanTemp("19.0"), "19.0");
  assert.equal(cleanTemp("+3.5"), "3.5");
  assert.equal(cleanTemp(-19), "-19.0");
  for (const bad of [null, undefined, "", "--", "1?.0", "abc", "19.0 -18.0", NaN, "-"]) assert.equal(cleanTemp(bad), "", String(bad));
});

test("시간과 날짜: 있을 수 없는 값은 빈칸", () => {
  assert.equal(cleanTime("7:37"), "07:37");
  assert.equal(cleanTime("24:10"), "");
  assert.equal(cleanTime("09:65"), "");
  assert.equal(cleanDate("2022년 11월 02일"), "2022-11-02");
  assert.equal(cleanDate("2022-02-30"), "");
});

test("출발부터 도착 순서로 뒤집는다", () => {
  const d = fromAI(ai("-"));
  assert.equal(d.rows.length, 12);
  assert.deepEqual([d.rows[0].time, d.rows[0].temp], ["07:37", "-20.2"]);
  assert.deepEqual([d.rows[11].time, d.rows[11].temp], ["09:25", "-19.0"]);
});

test("보내 주신 기록지: 영하로 찍혔을 때의 요약", () => {
  const s = summarize(nums(fromAI(ai("-"))), DEFAULT_LIMIT, 10);
  assert.equal(s.avg, -20.5);
  assert.deepEqual([s.warm, s.warmAt, s.cold, s.coldAt], [-17.5, "08:07", -24.3, "08:47"]);
  assert.deepEqual([s.start, s.end, s.minutes, s.over, s.status], ["07:37", "09:25", 108, 0, "ok"]);
});

test("보내 주신 기록지: 빼기가 없으면 영상 그대로이고 모두 이상이다", () => {
  const d = fromAI(ai(""));
  const s = summarize(nums(d), DEFAULT_LIMIT, 10);
  assert.deepEqual([s.avg, s.over, s.status], [20.5, 12, "over"]);
  assert.ok(check(d, "2022-11-02").warnings.some((w) => w.includes("영상")));
});

test("한 AI가 빼기를 놓치면 칸을 비우고 저장을 막는다", () => {
  const b = ai("-"); b.rows[3].temp = "18.6";
  const d = merge(fromAI(ai("-")), fromAI(b));
  const bad = d.rows.filter((r) => r.choices);
  assert.equal(bad.length, 1);
  assert.deepEqual([bad[0].time, bad[0].temp, bad[0].choices], ["08:57", "", ["-18.6", "18.6"]]);
  assert.ok(check(d, "2022-11-02").errors.length);
});

test("한쪽만 못 읽은 칸도 사람이 고른다. 둘 다 못 읽으면 빈칸이다", () => {
  const a = ai("-"), b = ai("-");
  a.rows[0].temp = null; a.rows[1].temp = null; b.rows[1].temp = "?";
  const d = merge(fromAI(a), fromAI(b));
  assert.deepEqual(d.rows[11].choices, ["-19.0"]);
  assert.equal(d.rows[10].temp, ""); assert.equal(d.rows[10].choices, undefined);
});

test("한 AI에만 있는 줄도 제자리에 넣고 확인을 받는다", () => {
  const a = ai("-"); a.rows.splice(5, 1);
  const d = merge(fromAI(a), fromAI(ai("-")));
  assert.equal(d.rows.length, 12);
  assert.equal(d.rows[6].time, "08:37");
  assert.deepEqual(d.rows[6].choices, ["-18.6"]);
});

test("날짜가 서로 다르면 비우고 막는다", () => {
  const d = merge(fromAI(ai("-")), fromAI(ai("-", { date: "2022-11-07" })));
  assert.equal(d.date, "");
  assert.deepEqual(d.dateChoices, ["2022-11-02", "2022-11-07"]);
  assert.ok(check(d, "2022-11-02").errors.length);
});

test("둘이 같으면 막지 않는다. 마지막 8분 간격은 정상이다", () => {
  const d = merge(fromAI(ai("-")), fromAI(ai("-")));
  assert.deepEqual(check(d, "2022-11-02"), { errors: [], warnings: [] });
});

test("줄이 빠지면 정상이라고 하지 않는다", () => {
  const a = ai("-"); a.rows.splice(4, 1);
  const d = fromAI(a);
  assert.ok(check(d, "2022-11-02").warnings.some((w) => w.includes("08:37")));
  assert.equal(summarize(nums(d), -10, 10).status, "check");
});

test("빈칸이 있으면 정상이 아니라 확인 필요. 이상이 있으면 이상이 먼저다", () => {
  const rows = nums(fromAI(ai("-"))); rows[2].temp = null;
  assert.equal(summarize(rows, -10, 10).status, "check");
  assert.equal(summarize(rows, -18, 10).status, "over");
  assert.equal(summarize(nums(fromAI(ai("-"))), -10, 10).status, "ok");
});

test("영하 10도부터 이상이다. -10.0은 이상, -10.1은 정상", () => {
  assert.equal(DEFAULT_LIMIT, -10);
  const s = (temp) => summarize([{ time: "07:00", temp }], DEFAULT_LIMIT, 10).status;
  assert.deepEqual([-24.3, -10.1, -10, -9.9, 0, 19].map(s), ["ok", "ok", "over", "over", "over", "over"]);
});

test("읽은 온도가 하나도 없으면 평균이 없고 확인 필요다", () => {
  const s = summarize([{ time: "07:00", temp: null }], -18, 10);
  assert.deepEqual([s.avg, s.warm, s.cold, s.status], [null, null, null, "check"]);
  assert.ok(check({ date: "2022-11-02", interval: 10, rows: [{ time: "07:00", temp: "" }] }, "2022-11-02").errors.length);
});

test("자정을 넘긴 운행", () => {
  const d = fromAI({ date: "2022-11-02", interval: 10, rows: [["00:15", "-19.0"], ["00:05", "-19.0"], ["23:55", "-19.0"], ["23:45", "-19.0"]].map(([time, temp]) => ({ time, temp })) });
  assert.deepEqual(d.rows.map((r) => r.time), ["23:45", "23:55", "00:05", "00:15"]);
  assert.deepEqual(check(d, "2022-11-02"), { errors: [], warnings: [] });
  assert.equal(summarize(nums(d), -18, 10).minutes, 30);
});

test("시간 순서가 뒤섞이거나 겹치면 저장을 막는다", () => {
  const rows = (ts) => ({ date: "2022-11-02", interval: 10, rows: ts.map((time) => ({ time, temp: "-19.0" })) });
  assert.ok(check(rows(["07:00", "07:20", "07:10"]), "2022-11-02").errors.length);
  assert.ok(check(rows(["07:00", "07:00"]), "2022-11-02").errors.length);
  assert.ok(check(rows(["07:00", ""]), "2022-11-02").errors.length);
});

test("날짜가 오늘이 아니거나 온도가 터무니없으면 알린다", () => {
  assert.ok(check(fromAI(ai("-")), "2026-12-23").warnings.some((w) => w.includes("날짜")));
  const a = ai("-"); a.rows[0].temp = "-190.0";
  assert.ok(check(fromAI(a), "2022-11-02").errors.length);
});

test("AI가 엉뚱한 답을 주면 null", () => {
  for (const x of [null, {}, { rows: [] }, { rows: "x" }, { rows: [{ time: null, temp: null }] }]) assert.equal(fromAI(x), null);
});

test("오늘보다 뒤인 날짜는 저장을 막고, 지난 날짜는 알리기만 한다", () => {
  const d = (date) => ({ date, interval: 10, rows: [{ time: "07:37", temp: "-20.2" }] });
  assert.match(check(d("2026-12-28"), "2026-12-27").errors[0], /뒤/);
  assert.deepEqual(check(d("2026-12-26"), "2026-12-27").errors, []);
  assert.equal(check(d("2026-12-26"), "2026-12-27").warnings.length, 1);
  assert.equal(check(d("2026-12-26"), "2026-12-27", true).warnings.length, 0); // 고칠 때는 지난 날짜가 당연하다
  assert.equal(check(d("2026-12-28"), "2026-12-27", true).errors.length, 1);
});

test("기록 간격을 다르게 읽으면 짧은 쪽으로 봐서 빠진 줄을 놓치지 않는다", () => {
  const a = { date: "2026-12-27", interval: 100, rows: [{ time: "07:37", temp: "-20.2" }, { time: "07:57", temp: "-20.0" }] };
  const m = merge(a, { ...a, interval: 10 });
  assert.equal(m.interval, 10);
  assert.equal(check(m, "2026-12-27").warnings.length, 1);
});

test("시간은 기록지처럼 24시간으로 적는다. 숫자만 눌러도 쌍점이 들어간다", () => {
  const press = (keys, from = "") => [...keys].reduce((v, k) => typeTime(v + k), from);
  assert.equal(press("1407"), "14:07");
  assert.equal(press("907"), "09:07");
  assert.equal(press("0007"), "00:07");
  assert.equal(press("14:07"), "14:07");
  assert.equal(press("1:07"), "1:07");
  assert.equal(press("14079"), "14:07"); // 더 눌러도 바뀌지 않는다
  // 뒤에서부터 지울 수 있다
  let v = "14:07";
  const seen = [];
  while (v) seen.push((v = typeTime(v.slice(0, -1))));
  assert.deepEqual(seen, ["14:0", "14:", "14", "1", ""]);
  // 가운데만 고쳐도 나머지는 그대로다
  assert.equal(typeTime("1:07"), "1:07");
  assert.equal(typeTime("15:07"), "15:07");
  assert.equal(typeTime("오후 2시"), "2");
  // 다 적은 시간은 하루 어느 때든 그대로 남는다
  for (let m = 0; m < 1440; m++) {
    const t = `${String(Math.floor(m / 60)).padStart(2, "0")}:${String(m % 60).padStart(2, "0")}`;
    assert.equal(typeTime(t), t);
    assert.equal(press(t.replace(":", "")), t);
  }
});

test("적다 만 시간과 없는 시간은 저장되지 않는다", () => {
  for (const time of ["", "1", "14", "14:", "14:0", "25:00", "14:60"]) {
    const { errors } = check({ date: "2026-12-01", interval: 10, rows: [{ time, temp: "-19.0" }] }, "2026-12-27");
    assert.ok(errors.some((e) => e.includes("시간")), time);
  }
});

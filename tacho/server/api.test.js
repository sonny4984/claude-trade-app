import test from "node:test";
import assert from "node:assert/strict";
import { DatabaseSync } from "node:sqlite";
import { handle } from "./api.js";
import { audit, gather } from "../health/audit.js";

// D1과 같은 모양의 시험용 저장소
function d1() {
  const s = new DatabaseSync(":memory:");
  const stmt = (sql, args = []) => ({
    bind: (...a) => stmt(sql, a),
    first: async () => s.prepare(sql).get(...args) ?? null,
    all: async () => ({ results: s.prepare(sql).all(...args) }),
    run: async () => ({ meta: { changes: Number(s.prepare(sql).run(...args).changes) } }),
    sql, args,
  });
  return {
    raw: s, prepare: (sql) => stmt(sql),
    batch: async (list) => {
      s.exec("BEGIN");
      try { const r = list.map((x) => ({ meta: { changes: Number(s.prepare(x.sql).run(...x.args).changes) } })); s.exec("COMMIT"); return r; } catch (e) { s.exec("ROLLBACK"); throw e; }
    },
  };
}
const SETUP = "correct-horse-battery";
async function start() {
  const env = { DB: d1(), SETUP_CODE: SETUP };
  const call = async (code, method, path, body) => {
    const r = await handle(new Request(`https://x/tacho/api/${path}`, { method, headers: code ? { authorization: `Bearer ${code}` } : {}, body: body && JSON.stringify(body) }), env);
    return { status: r.status, data: await r.json() };
  };
  const admin = (await call(null, "POST", "setup", { setup: SETUP, name: "관리자" })).data.code;
  const add = async (name, role) => (await call(admin, "POST", "people", { name, role })).data;
  const d = await add("기사1", "driver"), d2 = await add("기사2", "driver"), v = await add("사무실", "viewer");
  return { env, call, admin, driver: d.code, driver2: d2.code, viewer: v.code, ids: { d: d.id, v: v.id } };
}
const PHOTO = "data:image/jpeg;base64,AAAA";
const rec = (id, date = "2026-12-23", temp = -20.2) => ({ id: `record-${id}`, date, interval: 10, truck: "1호차", rows: [{ time: "07:37", temp }, { time: "07:47", temp: null }, { time: "07:57", temp: -19 }] });
const post = (x, who, r, more) => x.call(who, "POST", "records", { record: r, photo: PHOTO, ...more });

test("설정 암호 없이는 관리자를 만들 수 없다", async () => {
  const env = { DB: d1() };
  const go = (setup) => handle(new Request("https://x/tacho/api/setup", { method: "POST", body: JSON.stringify({ setup, name: "나" }) }), env).then((r) => r.status);
  assert.equal(await go(""), 503);
  env.SETUP_CODE = "short"; assert.equal(await go("short"), 503);
  env.SETUP_CODE = SETUP; assert.equal(await go("wrong"), 403); assert.equal(await go(SETUP), 200);
});

test("코드가 없거나 틀리면 아무것도 볼 수 없다", async () => {
  const x = await start();
  for (const p of ["me", "records", "people", "records/record-1/photo", "records/record-1/history"])
    for (const c of [null, "AAAA-BBBB-CCCC", "' OR 1=1 --"]) assert.equal((await x.call(c, "GET", p)).status, 401, p);
  assert.equal((await x.call(x.driver.toLowerCase().replaceAll("-", " "), "GET", "me")).data.name, "기사1");
  assert.ok(!JSON.stringify(x.env.DB.raw.prepare("SELECT * FROM people").all()).includes(x.driver)); // 코드 원문은 저장하지 않는다
});

test("기사가 넣은 기록과 사진을 사무실이 본다", async () => {
  const x = await start();
  assert.equal((await post(x, x.driver, rec(1))).status, 200);
  const [r] = (await x.call(x.viewer, "GET", "records")).data;
  assert.deepEqual([r.by, r.date, r.limit, r.version, r.rows], ["기사1", "2026-12-23", -10, 1, rec(1).rows]);
  assert.equal((await x.call(x.viewer, "GET", "records/record-1/photo")).data.photo, PHOTO);
});

test("역할마다 할 수 있는 일", async () => {
  const x = await start();
  await post(x, x.driver, rec(1));
  assert.equal((await post(x, x.viewer, rec(2, "2026-12-24"))).status, 403);
  for (const who of [x.driver, x.viewer]) {
    assert.equal((await x.call(who, "PUT", "records/record-1", { version: 1, record: rec(1) })).status, 403);
    assert.equal((await x.call(who, "DELETE", "records/record-1?version=1")).status, 403);
    assert.equal((await x.call(who, "PUT", "settings", { limit: 5 })).status, 403);
    assert.equal((await x.call(who, "GET", "people")).status, 403);
    assert.equal((await x.call(who, "POST", "people", { name: "x", role: "admin" })).status, 403);
    assert.equal((await x.call(who, "PUT", `people/${x.ids.d}`, { role: "admin" })).status, 403);
  }
  assert.equal((await post(x, x.driver, rec(3), { replaceIds: ["record-1"] })).status, 403);
});

test("사진 읽기 키는 입력하는 사람에게만 내려간다", async () => {
  const x = await start();
  await x.call(x.admin, "PUT", "settings", { key: "SECRET", limit: -15 });
  assert.equal((await x.call(x.driver, "GET", "me")).data.key, "SECRET");
  assert.ok(!JSON.stringify((await x.call(x.viewer, "GET", "me")).data).includes("SECRET"));
  await post(x, x.driver, { ...rec(1), limit: 50 });
  assert.equal((await x.call(x.viewer, "GET", "records")).data[0].limit, -15); // 기준은 서버 것을 쓴다
});

test("같은 날 기록을 모르고 저장하면 막고, 알고 저장하면 둘 다 남는다", async () => {
  const x = await start();
  await post(x, x.driver, rec(1));
  const r = await post(x, x.driver2, rec(2));
  assert.deepEqual([r.status, r.data.same], [409, true]);
  assert.equal((await x.call(x.viewer, "GET", "records")).data.length, 1);
  assert.equal((await x.call(x.viewer, "GET", "records/record-2/photo")).data.photo, null);
  assert.equal((await post(x, x.driver2, rec(2), { knownIds: ["record-1"] })).status, 200);
  assert.equal((await x.call(x.viewer, "GET", "records")).data.length, 2);
});

test("두 사람이 동시에 보내도 하나만 들어간다", async () => {
  const x = await start();
  const s = await Promise.all([post(x, x.driver, rec(1)), post(x, x.driver2, rec(2))]);
  assert.deepEqual(s.map((r) => r.status).sort(), [200, 409]);
});

test("통신이 끊겨 다시 보내도 한 번만 저장되고, 남의 기록 번호는 쓸 수 없다", async () => {
  const x = await start();
  await post(x, x.driver, rec(1)); assert.equal((await post(x, x.driver, rec(1))).status, 200);
  assert.equal((await x.call(x.viewer, "GET", "records")).data.length, 1);
  assert.equal((await x.call(x.viewer, "GET", "records/record-1/history")).data.length, 1);
  assert.equal((await post(x, x.driver2, rec(1, "2026-12-23", -5))).status, 409);
  assert.equal((await x.call(x.viewer, "GET", "records")).data[0].rows[0].temp, -20.2);
});

test("고치면 전과 후가 내역에 남고, 늦게 고친 쪽은 막힌다", async () => {
  const x = await start();
  await post(x, x.driver, rec(1));
  const e = await x.call(x.admin, "PUT", "records/record-1", { version: 1, record: rec(1, "2026-12-23", -9) });
  assert.deepEqual([e.data.version, e.data.by, e.data.editedBy, e.data.rows[0].temp], [2, "기사1", "관리자", -9]);
  assert.equal((await x.call(x.admin, "PUT", "records/record-1", { version: 1, record: rec(1) })).status, 409);
  const h = (await x.call(x.viewer, "GET", "records/record-1/history")).data;
  assert.deepEqual(h.map((k) => [k.action, k.by, k.rows[0].temp]), [["create", "기사1", -20.2], ["edit", "관리자", -9]]);
});

test("지우기와 바꾸기는 목록에서만 사라지고 내역은 남는다", async () => {
  const x = await start();
  await post(x, x.driver, rec(1));
  assert.equal((await post(x, x.admin, rec(2), { replaceIds: ["record-1"] })).status, 200);
  assert.deepEqual((await x.call(x.viewer, "GET", "records")).data.map((r) => r.id), ["record-2"]);
  assert.equal((await x.call(x.admin, "DELETE", "records/record-2?version=9")).status, 409);
  assert.equal((await x.call(x.admin, "DELETE", "records/record-2?version=1")).status, 200);
  assert.equal((await x.call(x.viewer, "GET", "records")).data.length, 0);
  assert.equal((await x.call(x.admin, "GET", "records/record-1/history")).data[1].action, "replace");
  assert.equal((await x.call(x.admin, "GET", "records/record-2/history")).data[1].action, "delete");
  assert.equal((await post(x, x.driver, rec(3))).status, 200);
});

test("틀린 숫자는 서버도 받지 않는다", async () => {
  const x = await start();
  const bad = [
    { ...rec(1), date: "2026-02-30" }, { ...rec(1), rows: [] }, { ...rec(1), rows: [{ time: "25:00", temp: -1 }] },
    { ...rec(1), rows: [{ time: "07:00", temp: "-19" }] }, { ...rec(1), rows: [{ time: "07:00", temp: -190 }] }, { ...rec(1), rows: [{ time: "07:00" }] },
    { ...rec(1), rows: [{ time: "07:10", temp: -1 }, { time: "07:00", temp: -1 }] }, { ...rec(1), id: "../x" }, null,
  ];
  for (const r of bad) assert.equal((await post(x, x.driver, r)).status, 400, JSON.stringify(r));
  assert.equal((await post(x, x.driver, rec(1), { photo: "javascript:alert(1)" })).status, 400);
  assert.equal((await x.call(x.viewer, "GET", "records")).data.length, 0);
});

test("막은 사람은 바로 못 들어오고, 새 코드를 주면 옛 코드는 끊긴다", async () => {
  const x = await start();
  await x.call(x.admin, "PUT", `people/${x.ids.v}`, { active: false });
  assert.equal((await x.call(x.viewer, "GET", "records")).status, 401);
  const n = (await x.call(x.admin, "PUT", `people/${x.ids.d}`, { newCode: true })).data.code;
  assert.equal((await x.call(x.driver, "GET", "me")).status, 401);
  assert.equal((await x.call(n, "GET", "me")).data.role, "driver");
  const me = (await x.call(x.admin, "GET", "me")).data.id;
  assert.equal((await x.call(x.admin, "PUT", `people/${me}`, { role: "viewer" })).status, 400);
});

test("어느 차인지 남고, 없는 차로는 저장할 수 없다", async () => {
  const x = await start();
  assert.deepEqual((await x.call(x.driver, "GET", "me")).data.trucks, ["1호차", "2호차"]);
  for (const truck of ["", undefined, "3호차"]) assert.equal((await post(x, x.driver, { ...rec(1), truck })).status, 400);
  await post(x, x.driver, { ...rec(1), truck: "2호차" });
  assert.equal((await x.call(x.viewer, "GET", "records")).data[0].truck, "2호차");
  for (const trucks of [["가"], ["가", "가"], ["", "나"], "x"]) assert.equal((await x.call(x.admin, "PUT", "settings", { trucks })).status, 400);
  await x.call(x.admin, "PUT", "settings", { trucks: ["12가3456", "78나9012"] });
  // 차 이름을 바꿔도 옛 기록은 저장 당시 이름을 지키고, 고칠 수도 있다
  assert.equal((await x.call(x.admin, "PUT", "records/record-1", { version: 1, record: { ...rec(1), truck: "2호차" } })).status, 200);
  assert.equal((await x.call(x.admin, "PUT", "records/record-1", { version: 2, record: { ...rec(1), truck: "1호차" } })).status, 400);
  const e = await x.call(x.admin, "PUT", "records/record-1", { version: 2, record: { ...rec(1), truck: "78나9012" } });
  assert.equal(e.data.truck, "78나9012");
  assert.deepEqual((await x.call(x.admin, "GET", "records/record-1/history")).data.map((h) => h.truck), ["2호차", "2호차", "78나9012"]);
});

test("옮긴 기록은 옛 기준을 유지하고 내역에 표시된다", async () => {
  const x = await start();
  await post(x, x.admin, { ...rec(1), limit: -18, truck: undefined }, { imported: true });
  assert.equal((await x.call(x.viewer, "GET", "records")).data[0].limit, -18);
  assert.equal((await x.call(x.viewer, "GET", "records/record-1/history")).data[0].action, "import");
});

test("신호가 끊긴 뒤 내용을 고쳐 다시 보내면 옛 내용을 두고 저장됐다고 하지 않는다", async () => {
  const x = await start();
  await post(x, x.driver, rec(1));
  assert.equal((await post(x, x.driver, rec(1))).status, 200); // 같은 내용이면 이미 된 것이다
  for (const changed of [rec(1, undefined, -15), { ...rec(1), truck: "2호차" }, rec(1, "2026-12-22")]) {
    const r = await post(x, x.driver, changed, { knownIds: ["record-1"] });
    assert.equal(r.status, 409);
    assert.match(r.data.error, /이미 저장/);
  }
  assert.equal((await x.call(x.driver, "GET", "records")).data[0].rows[0].temp, -20.2);
  // 기준 온도만 바뀐 것은 내용이 바뀐 것이 아니다
  await x.call(x.admin, "PUT", "settings", { limit: -12 });
  assert.equal((await post(x, x.driver, rec(1))).status, 200);
  // 관리자가 고친 뒤 처음 내용이 다시 와도 고친 것이 남는다
  await x.call(x.admin, "PUT", "records/record-1", { version: 1, record: rec(1, undefined, -11) });
  assert.equal((await post(x, x.driver, rec(1))).data.rows[0].temp, -11);
  await x.call(x.admin, "DELETE", "records/record-1?version=2");
  assert.equal((await post(x, x.driver, rec(1))).status, 409);
});

test("오늘보다 뒤인 날짜는 받지 않는다", async () => {
  const x = await start();
  assert.equal((await post(x, x.driver, rec(1, "2062-12-27"))).status, 400);
  await post(x, x.driver, rec(2));
  assert.equal((await x.call(x.admin, "PUT", "records/record-2", { version: 1, record: rec(2, "2062-12-27") })).status, 400);
});

test("매일 점검: 넣고 고치고 바꾸고 지운 뒤에도 헛경보가 없고, 망가지면 알린다", async () => {
  const x = await start();
  const look = async () => audit(await gather(async (sql) => x.env.DB.raw.prepare(sql).all(), "2026-12-27"));
  const quiet = { bad: [], note: [] };
  assert.deepEqual(await look(), quiet); // 기록이 하나도 없을 때
  for (const [i, day] of ["2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24"].entries()) assert.equal((await post(x, x.driver, rec(i + 1, day))).status, 200);
  assert.equal((await x.call(x.admin, "PUT", "settings", { limit: -12, trucks: ["11가1111", "22나2222"] })).status, 200);
  assert.equal((await x.call(x.admin, "PUT", "records/record-1", { version: 1, record: { ...rec(1, "2026-12-20", -15.5) } })).status, 200);
  assert.equal((await x.call(x.admin, "DELETE", "records/record-2?version=1")).status, 200);
  assert.equal((await post(x, x.admin, { ...rec(9), truck: "11가1111" }, { replaceIds: ["record-3"] })).status, 200);
  assert.equal((await post(x, x.admin, { ...rec(10, "2022-11-02"), truck: "" }, { imported: true })).status, 200);
  assert.deepEqual(await look(), quiet);
  x.env.DB.raw.exec("UPDATE records SET body = replace(body, '-15.5', '15.5') WHERE id = 'record-1'");
  assert.match((await look()).bad[0], /1건.*2026-12-20/);
  x.env.DB.raw.exec("DELETE FROM records WHERE id = 'record-4'");
  assert.match((await look()).bad[1], /사라진 기록이 1건/);
});

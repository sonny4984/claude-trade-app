import { check, summarize, cleanTemp } from "../lib/receipt.js";

/** 점검에 쓸 것을 저장소에서 모은다. ask(SQL)은 줄 목록을 돌려준다 */
export async function gather(ask, today) {
  const [settings, admins, records, last, counts, photos] = await Promise.all([
    ask("SELECT key, value FROM settings"),
    ask("SELECT count(*) AS n FROM people WHERE active = 1 AND role = 'admin'"),
    ask("SELECT id, date, body, version FROM records WHERE deleted_at IS NULL"),
    ask("SELECT record_id AS id, version, date, body FROM history h WHERE version = (SELECT max(version) FROM history WHERE record_id = h.record_id)"),
    ask("SELECT (SELECT count(*) FROM records) AS records, (SELECT count(*) FROM (SELECT DISTINCT record_id FROM history)) AS known"),
    ask("SELECT id FROM photos"),
  ]);
  return {
    records, counts: counts[0], admins: admins[0].n, today,
    settings: Object.fromEntries(settings.map((r) => [r.key, r.value])),
    last: new Map(last.map((h) => [h.id, h])), photos: new Set(photos.map((p) => p.id)),
  };
}

/** 저장된 기록이 멀쩡한지 본다. 숫자는 고치지 않고 이상한 점만 돌려준다 */
export function audit({ records, last, counts, settings, admins, photos, today }) {
  const bad = [], note = [];
  if (!admins) bad.push("들어올 수 있는 관리자가 없습니다.");
  const limit = settings.limit === undefined ? -10 : Number(settings.limit);
  if (settings.limit === "" || !Number.isFinite(limit)) bad.push("이상 온도 기준이 숫자가 아닙니다.");
  else if (limit > 0) bad.push(`이상 온도 기준이 영상 ${limit}℃로 되어 있어 온도가 올라가도 정상으로 나옵니다.`);
  let trucks;
  try { trucks = JSON.parse(settings.trucks ?? '["1호차","2호차"]'); } catch { /* 아래에서 알린다 */ }
  if (!Array.isArray(trucks) || trucks.length !== 2 || !trucks.every(Boolean)) bad.push("차 이름 설정이 깨졌습니다.");

  const broken = new Set();
  for (const r of records) {
    try {
      const b = JSON.parse(r.body);
      const rows = b.rows.map((x) => ({ time: x.time, temp: x.temp === null ? "" : typeof x.temp === "number" ? cleanTemp(x.temp) || "?" : "?" }));
      if (!Number.isFinite(b.limit) || check({ date: r.date, interval: b.interval, rows }, today).errors.length) broken.add(r.id);
      else summarize(b.rows, b.limit, b.interval);
      const h = last.get(r.id);
      if (!h || h.version !== r.version || h.date !== r.date || h.body !== r.body) broken.add(r.id);
    } catch { broken.add(r.id); }
  }
  if (broken.size) bad.push(`깨졌거나 고친 이력과 다른 기록이 ${broken.size}건 있습니다. (${records.filter((r) => broken.has(r.id)).map((r) => r.date).slice(0, 5).join(", ")})`);
  if (counts.known > counts.records) bad.push(`이력에는 있는데 사라진 기록이 ${counts.known - counts.records}건 있습니다.`);
  const bare = records.filter((r) => !photos.has(r.id));
  if (bare.length) note.push(`사진이 없는 기록이 ${bare.length}건 있습니다. (${bare.map((r) => r.date).slice(0, 5).join(", ")})`);
  return { bad, note };
}

/** 시험 사진을 읽은 값과 정답을 견준다 */
export function compare(got, want) {
  const rows = want.rows.map(([time, temp]) => ({ time, temp: cleanTemp(temp) })).reverse();
  if (got.date !== want.date && !got.dateChoices) return "날짜";
  if (got.rows.length !== rows.length) return "줄 수";
  // 두 AI가 다르게 읽은 칸은 앱이 비워 두고 사람에게 묻는다. 조용히 틀린 숫자만 문제다
  const wrong = rows.filter((r, i) => got.rows[i].time !== r.time || (!got.rows[i].choices && got.rows[i].temp !== r.temp));
  return wrong.length ? `온도 ${wrong.length}칸` : "";
}

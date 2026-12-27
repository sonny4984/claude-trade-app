// 기록지 숫자를 다루는 규칙. 화면이나 네트워크와 무관하게 시험할 수 있다.
//
// 부호 규칙: 영하이면 기계가 '-'를 찍는다. 앱은 부호를 붙이거나 떼지 않는다.

export const MIN_TEMP = -60;
export const MAX_TEMP = 60;

// 이 온도까지 오르면 이상으로 본다(같은 값도 이상)
export const DEFAULT_LIMIT = -10;
export const isOver = (temp, limit) => temp !== null && temp >= limit;

export function cleanTemp(v) {
  if (typeof v === "number") return Number.isFinite(v) ? cleanTemp(v.toFixed(1)) : "";
  const s = String(v ?? "")
    .replace(/[−–—－‐‑]/g, "-")
    .replace(/,/g, ".")
    .replace(/℃|°C?/gi, "")
    .trim();
  const m = /^([+-]?)\s*(\d{1,3}(?:\.\d{1,2})?)$/.exec(s);
  if (!m) return "";
  const n = Number(m[2]);
  return (m[1] === "-" && n !== 0 ? "-" : "") + n.toFixed(1);
}

export function cleanTime(v) {
  const m = /^\s*(\d{1,2})\s*:\s*(\d{2})\s*$/.exec(String(v ?? ""));
  if (!m || +m[1] > 23 || +m[2] > 59) return "";
  return `${m[1].padStart(2, "0")}:${m[2]}`;
}

/** 시간 칸에 적는 대로 다듬는다. 기록지처럼 24시간으로 적고, 숫자만 눌러도 쌍점이 들어간다 */
export function typeTime(v) {
  const s = String(v ?? "").replace(/[^\d:]/g, "");
  const at = s.indexOf(":");
  if (at > 0) return `${s.slice(0, Math.min(at, 2))}:${s.slice(at + 1).replace(/:/g, "").slice(0, 2)}`;
  let d = s.replace(/:/g, "");
  if (d.length > 1 && d[0] > "2") d = `0${d}`; // 907은 09:07이다
  return d.length > 2 ? `${d.slice(0, 2)}:${d.slice(2, 4)}` : d;
}

export function cleanDate(v) {
  const m = /^\s*(\d{4})\D+(\d{1,2})\D+(\d{1,2})\D*$/.exec(String(v ?? ""));
  if (!m) return "";
  const [y, mo, d] = [+m[1], +m[2], +m[3]];
  const t = new Date(Date.UTC(y, mo - 1, d));
  if (t.getUTCMonth() !== mo - 1 || t.getUTCDate() !== d) return "";
  return `${y}-${String(mo).padStart(2, "0")}-${String(d).padStart(2, "0")}`;
}

const mins = (t) => +t.slice(0, 2) * 60 + +t.slice(3);

// 앞 시간에서 뒤 시간까지 몇 분인지. 자정을 넘으면 다음 날로 본다. 거꾸로면 음수
function gap(a, b) {
  const d = mins(b) - mins(a);
  return d < -720 ? d + 1440 : d > 720 ? d - 1440 : d;
}

/** AI가 준 JSON → { date, interval, rows:[{time,temp}] } (시작 → 끝 순서). 쓸 수 없으면 null */
export function fromAI(json) {
  if (!json || !Array.isArray(json.rows)) return null;
  let rows = json.rows
    .map((r) => ({ time: cleanTime(r?.time), temp: cleanTemp(r?.temp) }))
    .filter((r) => r.time || r.temp);
  if (!rows.some((r) => r.time)) return null;
  const times = rows.map((r) => r.time).filter(Boolean);
  let dir = 0;
  for (let i = 1; i < times.length; i++) dir += Math.sign(gap(times[i - 1], times[i]));
  if (dir < 0) rows = rows.reverse();
  const n = Math.round(Number(json.interval));
  return { date: cleanDate(json.date), interval: n > 0 && n <= 240 ? n : 10, rows };
}

/** 두 번 읽은 결과를 합친다. 다른 칸은 비우고 choices에 후보를 남겨 사람이 고르게 한다 */
export function merge(a, b) {
  // 간격이 다르면 짧은 쪽으로 본다. 그래야 빠진 줄을 놓치지 않는다
  const out = { ...a, interval: Math.min(a.interval, b.interval), rows: a.rows.map((r) => ({ ...r })) };
  if (a.date !== b.date) {
    out.date = "";
    out.dateChoices = [a.date, b.date].filter(Boolean);
  }
  const used = new Set();
  let after = -1; // b의 바로 앞줄이 out에서 놓인 자리
  for (const rb of b.rows) {
    let i = out.rows.findIndex((r, k) => !used.has(r) && k > after && r.time === rb.time);
    if (i < 0) {
      out.rows.splice(after + 1, 0, { time: rb.time, temp: "", choices: rb.temp ? [rb.temp] : [] });
      i = after + 1;
    } else {
      const r = out.rows[i];
      if (r.temp !== rb.temp) {
        r.choices = [r.temp, rb.temp].filter(Boolean);
        r.temp = "";
      }
    }
    used.add(out.rows[i]);
    after = i;
  }
  for (const r of out.rows) {
    if (!used.has(r)) {
      r.choices = r.temp ? [r.temp] : [];
      r.temp = "";
    }
  }
  return out;
}

const gapsOf = (rows, interval) => {
  const out = [];
  for (let i = 1; i < rows.length; i++) {
    if (!rows[i - 1].time || !rows[i].time) continue;
    const g = gap(rows[i - 1].time, rows[i].time);
    if (g > interval) out.push([rows[i - 1].time, rows[i].time, g]);
  }
  return out;
};

/** errors가 있으면 저장할 수 없다. warnings는 보고 넘어갈 수 있다. editing: 저장한 기록을 고치는 중 */
export function check(draft, today, editing = false) {
  const errors = [];
  const warnings = [];
  const { rows, date, interval } = draft;
  const temps = rows.map((r) => cleanTemp(r.temp));

  if (!cleanDate(date)) errors.push("날짜를 넣어 주세요.");
  else if (cleanDate(date) > today) errors.push("날짜가 오늘보다 뒤입니다. 기록지의 날짜를 확인해 주세요.");
  if (!rows.length) errors.push("기록이 한 줄도 없습니다.");
  const doubt = rows.filter((r) => r.choices).length;
  if (doubt) errors.push(`두 번 읽은 값이 다른 줄이 ${doubt}개 있습니다. 사진을 보고 맞는 값을 골라 주세요.`);
  if (rows.some((r) => !cleanTime(r.time))) errors.push("시간이 비었거나 잘못된 줄이 있습니다.");
  if (rows.some((r, i) => String(r.temp ?? "").trim() && !temps[i])) errors.push("온도가 숫자가 아닌 줄이 있습니다.");
  if (temps.some((t) => t && (+t < MIN_TEMP || +t > MAX_TEMP))) errors.push("온도가 너무 크거나 작은 줄이 있습니다.");
  if (rows.length && !doubt && !temps.some(Boolean)) errors.push("온도가 하나도 없습니다.");
  for (let i = 1; i < rows.length; i++) {
    const [p, q] = [cleanTime(rows[i - 1].time), cleanTime(rows[i].time)];
    if (p && q && gap(p, q) <= 0) {
      errors.push(`시간 순서가 맞지 않습니다. (${p} 다음에 ${q})`);
      break;
    }
  }

  const above = temps.filter((t) => t && +t > 0).length;
  if (above) warnings.push(`영상 온도가 ${above}개 있습니다. 기록지에 빼기(-)가 찍혀 있는지 꼭 확인해 주세요.`);
  const blanks = temps.filter((t) => !t).length - doubt;
  if (blanks > 0) warnings.push(`온도를 읽지 못한 빈칸이 ${blanks}개 있습니다.`);
  for (const [p, q, g] of gapsOf(rows, interval).slice(0, 3)) {
    warnings.push(`${p}과 ${q} 사이가 ${g}분입니다. 빠진 줄이 있는지 확인해 주세요.`);
  }
  if (!editing && cleanDate(date) && date < today) warnings.push("기록지 날짜가 " + cleanDate(date) + "입니다. 오늘이 아닙니다. 지난 기록지이거나 기계 시계가 틀렸을 수 있습니다.");
  return { errors, warnings };
}

const round1 = (n) => Math.sign(n) * (Math.round(Math.abs(n) * 10 + 1e-9) / 10) || 0;

/** rows: [{time, temp:number|null}] 시작 → 끝 순서 */
export function summarize(rows, limit, interval = 10) {
  const seen = rows.filter((r) => r.temp !== null);
  let minutes = 0;
  for (let i = 1; i < rows.length; i++) minutes += gap(rows[i - 1].time, rows[i].time);
  const pick = (f) => seen.reduce((m, r) => (m === null || f(r.temp, m.temp) ? r : m), null);
  const warm = pick((x, y) => x > y);
  const cold = pick((x, y) => x < y);
  const over = seen.filter((r) => isOver(r.temp, limit)).length;
  const blanks = rows.length - seen.length;
  const gaps = gapsOf(rows, interval).length;
  return {
    count: rows.length, blanks, gaps, over, minutes,
    start: rows[0]?.time ?? "", end: rows[rows.length - 1]?.time ?? "",
    avg: seen.length ? round1(seen.reduce((s, r) => s + Math.round(r.temp * 10), 0) / 10 / seen.length) : null,
    warm: warm?.temp ?? null, warmAt: warm?.time ?? "",
    cold: cold?.temp ?? null, coldAt: cold?.time ?? "",
    status: over ? "over" : blanks || gaps || !seen.length ? "check" : "ok",
  };
}

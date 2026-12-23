import React, { useState } from "react";
import { summarize, isOver } from "./lib/receipt.js";

export const deg = (n) => (n === null ? "없음" : `${n < 0 ? "−" : ""}${Math.abs(n).toFixed(1)}`);

const W = 360;
const L = 38; // 눈금 글자 자리
const R = 10;
const T = 14;

// 보기 좋은 눈금: 값과 기준선이 모두 들어가게 5도 단위로 맞춘다
function scale(values, h, b) {
  const lo = Math.floor((Math.min(...values) - 1) / 5) * 5;
  const hi = Math.ceil((Math.max(...values) + 1) / 5) * 5;
  const step = hi - lo > 40 ? 20 : hi - lo > 20 ? 10 : 5;
  const ticks = [];
  for (let v = Math.ceil(lo / step) * step; v <= hi; v += step) ticks.push(v);
  return { y: (v) => T + ((hi - v) / (hi - lo)) * (h - T - b), ticks };
}

function Frame({ h, y, ticks, limit, label, children, onPick }) {
  const pick = (e) => {
    const box = e.currentTarget.getBoundingClientRect();
    onPick(((e.clientX - box.left) / box.width) * W);
  };
  return (
    <svg className="chart" viewBox={`0 0 ${W} ${h}`} role="img" aria-label={label} onPointerDown={pick} onPointerMove={(e) => e.pointerType === "mouse" && pick(e)}>
      {ticks.map((v) => (
        <g key={v}>
          <line x1={L} x2={W - R} y1={y(v)} y2={y(v)} className="grid" />
          {Math.abs(y(v) - y(limit)) > 9 && <text x={L - 6} y={y(v) + 4} textAnchor="end" className="tick">{v < 0 ? `−${-v}` : v}</text>}
        </g>
      ))}
      {children}
      <line x1={L} x2={W - R} y1={y(limit)} y2={y(limit)} className="limit" />
      <text x={L - 6} y={y(limit) + 4} textAnchor="end" className="tick limit-tick">{limit < 0 ? `−${-limit}` : limit}</text>
    </svg>
  );
}

/** 한 번 운행의 온도 변화 */
export function DayChart({ rows, limit }) {
  const [sel, setSel] = useState(null);
  const seen = rows.filter((r) => r.temp !== null);
  if (!seen.length) return null;
  const H = 210, B = 26;
  const { y, ticks } = scale([...seen.map((r) => r.temp), limit], H, B);
  const x = (i) => (rows.length === 1 ? (L + W - R) / 2 : L + 10 + (i / (rows.length - 1)) * (W - R - L - 20));
  // 못 읽은 칸에서는 선을 잇지 않는다
  let d = "", pen = false;
  rows.forEach((r, i) => {
    if (r.temp === null) { pen = false; return; }
    d += `${pen ? "L" : "M"}${x(i).toFixed(1)} ${y(r.temp).toFixed(1)}`;
    pen = true;
  });
  const show = rows[sel];
  const every = Math.ceil(rows.length / 5);
  return (
    <figure>
      <Frame h={H} y={y} ticks={ticks} limit={limit} label="운행 시간별 온도 그래프. 같은 값이 아래 표에 있습니다."
        onPick={(px) => setSel(rows.reduce((m, _, i) => (Math.abs(x(i) - px) < Math.abs(x(m) - px) ? i : m), 0))}>
        {show && <line x1={x(sel)} x2={x(sel)} y1={T} y2={H - B} className="cross" />}
        <path d={d} className="line" />
        {rows.map((r, i) => r.temp !== null && (
          <circle key={i} cx={x(i)} cy={y(r.temp)} r={isOver(r.temp, limit) ? 5.5 : 4} className={isOver(r.temp, limit) ? "dot over" : "dot"} />
        ))}
        {rows.map((r, i) => (i % every === 0 && rows.length - 1 - i >= every * 0.7) || i === rows.length - 1
          ? <text key={i} x={x(i)} y={H - 6} textAnchor="middle" className="tick">{r.time}</text> : null)}
      </Frame>
      <figcaption aria-live="polite">
        {show ? <><b>{show.time}</b> {show.temp === null ? "읽지 못한 칸" : `${deg(show.temp)}℃${isOver(show.temp, limit) ? ", 온도 이상" : ""}`}</> : "점을 누르면 그때 온도가 나옵니다. 점선까지 오르면 이상입니다."}
      </figcaption>
    </figure>
  );
}

/** 한 달: 날마다 가장 낮은 온도부터 가장 높은 온도까지를 막대로 그린다. 기준 이상으로 오른 부분만 빨갛다 */
export function MonthChart({ month, records }) {
  const [sel, setSel] = useState(null);
  const items = records.map((r) => ({ r, s: summarize(r.rows, r.limit, r.interval), day: +r.date.slice(8) })).filter((i) => i.s.warm !== null);
  if (items.length < 2) return null;
  const limit = items[items.length - 1].r.limit;
  const H = 180, B = 24;
  const days = new Date(+month.slice(0, 4), +month.slice(5), 0).getDate();
  const { y, ticks } = scale([...items.flatMap((i) => [i.s.warm, i.s.cold]), limit], H, B);
  const slot = (W - R - L) / days;
  const pos = items.map((it) => {
    const same = items.filter((o) => o.day === it.day);
    return L + slot * (it.day - 0.5) + (same.indexOf(it) - (same.length - 1) / 2) * 4;
  });
  const show = items[sel];
  return (
    <figure>
      <Frame h={H} y={y} ticks={ticks} limit={limit} label="이달의 날짜별 최저, 최고 온도 그래프. 같은 값이 아래 목록에 있습니다."
        onPick={(px) => setSel(pos.reduce((m, p, i) => (Math.abs(p - px) < Math.abs(pos[m] - px) ? i : m), 0))}>
        {items.map(({ r, s }, i) => {
          const w = items.some((o, k) => k !== i && o.day === items[i].day) ? 3 : 6;
          const top = y(s.warm), bot = Math.max(y(s.cold), top + 3), cut = Math.min(Math.max(y(r.limit), top), bot);
          return (
            <g key={r.id} opacity={show && sel !== i ? 0.4 : 1}>
              <rect x={pos[i] - w / 2} y={top} width={w} height={bot - top} rx={w / 2} className="range" />
              {s.over > 0 && <rect x={pos[i] - w / 2} y={top} width={w} height={Math.max(cut - top, 4)} rx={w / 2} className="range over" />}
            </g>
          );
        })}
        {[1, 8, 15, 22, days].map((n) => <text key={n} x={L + slot * (n - 0.5)} y={H - 5} textAnchor="middle" className="tick">{n}일</text>)}
      </Frame>
      <figcaption aria-live="polite">
        {show ? <><b>{show.day}일</b> {deg(show.s.cold)}℃ ~ {deg(show.s.warm)}℃, 평균 {deg(show.s.avg)}℃</> : "막대는 그날의 최저부터 최고 온도입니다. 점선까지 오르면 빨갛게 보입니다."}
      </figcaption>
    </figure>
  );
}

import { summarize, isOver } from "./receipt.js";

export const STATUS_TEXT = { ok: "정상", over: "온도 이상", check: "확인 필요" };
const BLUE = "#0B3B8F";
const RED = "#C62828";

const head = (names) => names.map((value) => ({ value, fontWeight: "bold", color: "#FFFFFF", backgroundColor: BLUE, align: "center" }));
const num = (value, format = "0.0", more = {}) => (value === null ? { value: "", ...more } : { value, type: Number, format, ...more });

/** 월별 엑셀에 들어갈 시트 두 장. records는 날짜 순서로 넣는다 */
export function sheets(records) {
  const who = records.some((r) => r.by); // 공유 앱에서만 입력한 사람이 있다
  const days = [head(["날짜", ...(who ? ["차"] : []), "시작", "끝", "기록 시간(분)", "기록 수", "평균(℃)", "최고(℃)", "최저(℃)", "이상 기준(℃ 이상)", "이상 횟수", "빈칸 수", "판정", ...(who ? ["입력", "고침"] : [])])];
  const all = [head(["날짜", ...(who ? ["차"] : []), "시간", "온도(℃)", "이상 기준(℃ 이상)", "판정"])];
  for (const r of records) {
    const s = summarize(r.rows, r.limit, r.interval);
    const mark = s.status === "over" ? { color: RED, fontWeight: "bold" } : {};
    days.push([
      { value: r.date }, ...(who ? [{ value: r.truck || "" }] : []), { value: s.start }, { value: s.end }, num(s.minutes, "0"), num(s.count, "0"),
      num(s.avg), num(s.warm), num(s.cold), num(r.limit), num(s.over, "0"), num(s.blanks, "0"),
      { value: STATUS_TEXT[s.status], ...mark },
      ...(who ? [{ value: r.by || "" }, { value: r.editedBy || "" }] : []),
    ]);
    for (const x of r.rows) {
      const over = isOver(x.temp, r.limit);
      const m = over ? { color: RED, fontWeight: "bold" } : {};
      all.push([{ value: r.date }, ...(who ? [{ value: r.truck || "" }] : []), { value: x.time }, num(x.temp, "0.0", m), num(r.limit), { value: x.temp === null ? "못 읽음" : over ? "온도 이상" : "정상", ...m }]);
    }
  }
  const w = (list) => list.map((width) => ({ width }));
  return [
    { sheet: "날짜별 정리", data: days, columns: w([12, ...(who ? [13] : []), 8, 8, 13, 9, 10, 10, 10, 18, 10, 9, 11, 12, 12]), stickyRowsCount: 1 },
    { sheet: "시간별 온도", data: all, columns: w([12, ...(who ? [13] : []), 8, 10, 18, 11]), stickyRowsCount: 1 },
  ];
}

export async function monthFile(month, records) {
  const { default: write } = await import("write-excel-file/browser");
  const blob = await write(sheets(records)).toBlob();
  return new File([blob], `냉동탑차_온도기록_${month}.xlsx`, { type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" });
}

import React, { useEffect, useRef, useState } from "react";
import { DEFAULT_LIMIT, isOver, cleanTemp, fromAI, merge, check, summarize, cleanTime, typeTime } from "./lib/receipt.js";
import { checkKey, readTwice } from "./lib/gemini.js";
import { SHARED, allRecords, getPhoto, saveRecord, deleteRecord } from "./lib/store.js";
import { call, getCode, setCode } from "./lib/remote.js";
import { Login, People, Move, InKakao, ROLE } from "./Team.jsx";
import { monthFile, STATUS_TEXT } from "./lib/excel.js";
import { DayChart, MonthChart, deg } from "./Charts.jsx";

const KEY = "gemini_api_key"; // 결과통보서 앱과 같은 이름이라 한 번만 넣으면 된다
const LIMIT = "tacho_limit";
const load = (k) => { try { return localStorage.getItem(k) || ""; } catch { return ""; } };
const keep = (k, v) => { try { localStorage.setItem(k, v); return true; } catch { return false; } };
const localLimit = () => { const s = cleanTemp(load(LIMIT)); return s ? Number(s) : DEFAULT_LIMIT; };

const today = () => {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
};
const dayName = (date) => `${+date.slice(5, 7)}월 ${+date.slice(8)}일 (${"일월화수목금토"[new Date(`${date}T00:00`).getDay()]})`;
const span = (m) => `${Math.floor(m / 60) ? `${Math.floor(m / 60)}시간 ` : ""}${m % 60}분`;
const when = (iso) => new Date(iso).toLocaleString("ko-KR", { month: "long", day: "numeric", hour: "numeric", minute: "2-digit" });
const standalone = () => matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
const byDate = (a, b) => (a.date + a.rows[0].time).localeCompare(b.date + b.rows[0].time);

function shrink(file) {
  return new Promise((resolve, reject) => {
    const url = URL.createObjectURL(file);
    const img = new Image();
    img.onload = () => {
      const k = Math.min(1, 1600 / Math.max(img.width, img.height));
      const c = document.createElement("canvas");
      c.width = Math.round(img.width * k);
      c.height = Math.round(img.height * k);
      const g = c.getContext("2d");
      g.fillStyle = "#fff";
      g.fillRect(0, 0, c.width, c.height);
      g.imageSmoothingQuality = "high";
      g.drawImage(img, 0, 0, c.width, c.height);
      URL.revokeObjectURL(url);
      resolve(c.toDataURL("image/jpeg", 0.75));
    };
    img.onerror = () => { URL.revokeObjectURL(url); reject(new Error("이 사진을 열 수 없습니다. 다시 찍어 주세요.")); };
    img.src = url;
  });
}

/* 화면에서는 부호와 숫자를 나눠 다룬다. 아이폰 숫자판에는 빼기가 없기 때문이다 */
const split = (temp) => ({ neg: temp.startsWith("-"), abs: temp.replace("-", "") });
const joined = (r) => (r.abs.trim() ? (r.neg ? "-" : "") + r.abs.trim() : "");
let seq = 0;
const toForm = (d) => {
  const neg = d.rows.filter((r) => r.temp.startsWith("-")).length >= d.rows.filter((r) => r.temp && !r.temp.startsWith("-")).length;
  return { ...d, rows: d.rows.map((r) => ({ ...r, ...(r.temp ? split(r.temp) : { neg, abs: "" }), id: ++seq })) };
};
const toDraft = (f) => ({ ...f, rows: f.rows.map((r) => ({ time: cleanTime(r.time) || r.time, temp: joined(r), ...(r.choices && { choices: r.choices }) })) });
const blankForm = () => toForm({ date: today(), interval: 10, rows: [{ time: "", temp: "" }] });

export default function App() {
  const [records, setRecords] = useState(null);
  const [view, setView] = useState({ name: "home" });
  const [month, setMonth] = useState(today().slice(0, 7));
  const [note, setNote] = useState("");

  // 혼자 쓸 때는 이 폰의 주인이 관리자다
  const [me, setMe] = useState(SHARED ? null : { role: "admin" });
  const [stuck, setStuck] = useState("");
  const [entry, setEntry] = useState(SHARED && !getCode() ? " " : ""); // 비어 있지 않으면 들어가기 화면

  const latest = useRef(0); // 늦게 도착한 옛 목록이 새 목록을 덮지 않게 한다
  const thisMonth = useRef(month); // 앱을 켜 둔 채 달이 바뀌면 새 달로 넘긴다. 일부러 지난달을 보고 있으면 그대로 둔다

  const refresh = async () => {
    const turn = ++latest.current;
    const [was, is] = [thisMonth.current, today().slice(0, 7)];
    if (was !== is) { thisMonth.current = is; setMonth((m) => (m === was ? is : m)); }
    if (!SHARED) {
      return allRecords().then((r) => setRecords(r.sort(byDate)), () => {
        setRecords([]);
        setNote("이 창에서는 기록을 저장할 수 없습니다. 비공개 창을 닫고 일반 창에서 열어 주세요.");
      });
    }
    try {
      const [who, r] = await Promise.all([call("GET", "me"), allRecords()]);
      if (turn !== latest.current) return;
      setMe(who);
      setRecords(r.sort(byDate));
      setStuck("");
      setEntry("");
    } catch (e) {
      if (turn !== latest.current) return;
      if (e.status === 401) { setCode(""); setMe(null); setRecords(null); setEntry(e.message); } else setStuck(e.message);
    }
  };
  useEffect(() => { if (!SHARED || getCode()) refresh(); }, []);
  // 다른 사람이 넣은 기록이 보이게, 앱으로 돌아올 때마다 새로 불러온다
  useEffect(() => {
    if (!SHARED) return undefined;
    const f = () => document.visibilityState === "visible" && getCode() && refresh();
    document.addEventListener("visibilitychange", f);
    return () => document.removeEventListener("visibilitychange", f);
  }, []);
  useEffect(() => { window.scrollTo(0, 0); }, [view]);
  const go = (name, rest) => setView({ name, ...rest });
  const home = (msg = "") => { setNote(msg); go("home"); };

  // 안드로이드의 뒤로 가기가 앱을 닫지 않고 앞 화면으로 가게 한다. 목록이 아닌 화면에서는 방문 기록에 한 칸을 끼워 둔다
  const trap = useRef(false);
  const leave = useRef(null); // 저장 전 화면이 정말 나갈지 묻는 함수
  const back = useRef(null);
  back.current = () => {
    if (view.name === "review" && leave.current) { history.pushState(null, ""); trap.current = true; leave.current(); } else if (view.name === "people") go("settings");
    else home();
  };
  useEffect(() => {
    const f = () => { if (trap.current) { trap.current = false; back.current(); } };
    window.addEventListener("popstate", f);
    return () => window.removeEventListener("popstate", f);
  }, []);
  useEffect(() => {
    const inside = view.name !== "home";
    if (inside === trap.current) return;
    trap.current = inside;
    if (inside) history.pushState(null, ""); else history.back();
  }, [view]);

  const onPhoto = async (file) => {
    if (!file) return;
    setNote("");
    try { go("review", { photo: await shrink(file) }); } catch (e) { setNote(e.message); }
  };

  if (entry) return <Login message={entry.trim()} onEnter={async () => { await refresh(); go("home"); }} />;
  if (!records || !me) {
    return stuck ? <main><p className="note bad" role="alert">{stuck}</p><button className="wide main" onClick={refresh}>다시 불러오기</button></main> : <main><p className="empty">불러오는 중입니다.</p></main>;
  }
  const limit = SHARED ? me.limit : localLimit();
  const key = SHARED ? me.key : load(KEY);
  const admin = me.role === "admin";
  if (view.name === "review") {
    return (
      <Review key={view.photo?.length} {...view} {...{ records, limit, admin, apiKey: key, refresh, leave, trucks: me.trucks ?? [] }}
        onCancel={() => (view.record ? go("detail", { id: view.record.id }) : home())}
        onSettings={() => go("settings")}
        onSaved={async (rec, saved, gone) => {
          // 서버가 저장했다고 답한 기록은 바로 목록에 넣는다. 목록을 다시 받다가 신호가 끊겨도 저장된 것이 보인다
          if (saved) { latest.current++; setStuck(""); setRecords((l) => [...l.filter((r) => r.id !== saved.id && !gone.includes(r.id)), saved].sort(byDate)); } else await refresh();
          setMonth(rec.date.slice(0, 7)); setNote("저장했습니다."); go("detail", { id: rec.id });
        }} />
    );
  }
  if (view.name === "settings") {
    return <Settings {...{ me, limit, apiKey: key, records }} onDone={async (msg) => { if (SHARED && msg) await refresh(); home(msg); }} onPeople={() => go("people")} onMoved={refresh}
      onLeave={() => { setCode(""); setMe(null); setRecords(null); setEntry(" "); }} />;
  }
  if (view.name === "people") return <People me={me} onBack={() => go("settings")} />;
  const rec = view.name === "detail" && records.find((r) => r.id === view.id);
  if (rec) {
    return (
      <Detail key={rec.id + rec.version} rec={rec} note={note} admin={admin} onBack={() => home()}
        onEdit={(photo) => { setNote(""); go("review", { photo, record: rec }); }}
        onDelete={async () => {
          try { await deleteRecord(rec); latest.current++; setRecords((l) => l.filter((r) => r.id !== rec.id)); await refresh(); home("기록을 지웠습니다."); } catch (e) { if (SHARED) await refresh(); setNote(SHARED ? e.message : "지우지 못했습니다. 다시 눌러 주세요."); }
        }} />
    );
  }
  return <Home {...{ records, month, setMonth, note: stuck || note, onPhoto, go, setNote, me, hasKey: !!key, refresh }} />;
}

function Camera() {
  return (
    <svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="2" strokeLinejoin="round">
      <path d="M3 8h4l2-3h6l2 3h4v11H3z" /><circle cx="12" cy="13" r="3.6" />
    </svg>
  );
}

function PhotoButton({ onPhoto, camera, className, children }) {
  return (
    <label className={className}>
      <input type="file" accept="image/*" {...(camera && { capture: "environment" })}
        onChange={(e) => { const f = e.target.files[0]; e.target.value = ""; onPhoto(f); }} />
      {children}
    </label>
  );
}

function Status({ s }) {
  return <span className={`status ${s}`}><i aria-hidden="true">{{ ok: "✓", over: "!", check: "?" }[s]}</i>{STATUS_TEXT[s]}</span>;
}

function Home({ records, month, setMonth, note, setNote, onPhoto, go, me, hasKey, refresh }) {
  const writer = me.role !== "viewer";
  const [busy, setBusy] = useState(false);
  const mine = records.filter((r) => r.date.startsWith(month));
  const sums = mine.map((r) => summarize(r.rows, r.limit, r.interval));
  const n = (s) => sums.filter((x) => x.status === s).length;
  const move = (k) => {
    const d = new Date(+month.slice(0, 4), +month.slice(5) - 1 + k, 1);
    setMonth(`${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}`);
  };
  const excel = async () => {
    setBusy(true);
    setNote("");
    try {
      const file = await monthFile(month, mine);
      if (matchMedia("(pointer: coarse)").matches && navigator.canShare?.({ files: [file] })) {
        try { await navigator.share({ files: [file] }); return; } catch (e) { if (e.name === "AbortError") return; }
      }
      const a = document.createElement("a");
      a.href = URL.createObjectURL(file);
      a.download = file.name;
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 60000);
    } catch {
      setNote("엑셀을 만들지 못했습니다. 앱을 완전히 닫았다가 다시 열고 눌러 주세요.");
    } finally {
      setBusy(false);
    }
  };
  const apple = /iPhone|iPad/.test(navigator.userAgent);
  return (
    <>
      <header className="top">
        <h1>냉동탑차 온도기록</h1>
        <button className="plain" onClick={() => go("settings")}>설정</button>
      </header>
      <main className={writer ? "with-bar" : ""}>
        <InKakao />
        {me.full > 0.8 && <p className="note bad">저장 공간이 {Math.round(me.full * 100)}% 찼습니다. 다 차면 저장할 수 없으니 미리 정리해야 합니다.</p>}
        {note && <p className="note" role="status">{note}</p>}
        {((writer && !hasKey) || !records.length) && (
          <section className="start">
            <h2>처음 쓰는 방법</h2>
            <ol>
              {!standalone() && (
                <li>{apple
                  ? "웹브라우저의 공유 단추(네모에 위 화살표)를 누르고 ‘홈 화면에 추가’를 고르세요. 그다음부터는 바탕화면에 생긴 아이콘으로만 여세요."
                  : "웹브라우저 메뉴(⋮ 또는 ≡)에서 ‘홈 화면에 추가’를 고르세요. 그다음부터는 바탕화면에 생긴 아이콘으로만 여세요."}</li>
              )}
              {me.role === "admin" && <li>{hasKey ? "사진 읽기 키를 넣었습니다." : <><button className="link" onClick={() => go("settings")}>사진 읽기 키 넣기</button> (무료, 한 번만)</>}</li>}
              {SHARED && me.role === "admin" && <li><button className="link" onClick={() => go("people")}>함께 쓸 사람 넣기</button></li>}
              {me.role === "driver" && !hasKey && <li>아직 사진 읽기 키가 없습니다. 관리자에게 설정에서 넣어 달라고 하세요. 그 전에는 직접 적을 수 있습니다.</li>}
              {!writer && <li>기사가 기록지를 찍어 저장하면 여기에 나타납니다.</li>}
              {writer && <li>아래 ‘사진 찍기’를 눌러 기록지를 찍으세요. 글자가 화면에 가득 차게, 그림자 없이 찍으면 잘 읽습니다.</li>}
            </ol>
          </section>
        )}
        <nav className="month" aria-label="달 고르기">
          <button onClick={() => move(-1)} aria-label="지난달">‹</button>
          <h2>{month.slice(0, 4)}년 {+month.slice(5)}월</h2>
          <button onClick={() => move(1)} aria-label="다음 달" disabled={month >= today().slice(0, 7)}>›</button>
        </nav>
        {mine.length ? (
          <>
            <p className="tally">
              운행 <b>{mine.length}번</b>{n("over") > 0 && <>, 온도 이상 <b className="red">{n("over")}번</b></>}{n("check") > 0 && <>, 확인 필요 <b>{n("check")}번</b></>}
              {n("ok") === mine.length && ", 모두 정상"}
            </p>
            <MonthChart key={month} month={month} records={mine} />
            <ul className="days">
              {mine.map((r, i) => ({ r, s: sums[i] })).reverse().map(({ r, s }) => (
                <li key={r.id}>
                  <button onClick={() => { setNote(""); go("detail", { id: r.id }); }}>
                    <span className="when"><b>{dayName(r.date)}</b><small>{s.start} ~ {s.end}</small>{r.by && <small>{[r.truck, r.by].filter(Boolean).join(", ")}</small>}</span>
                    <span className="avg"><b>{deg(s.avg)}</b><small>평균 ℃</small></span>
                    <Status s={s.status} />
                  </button>
                </li>
              ))}
            </ul>
            <button className="wide" onClick={excel} disabled={busy}>{busy ? "엑셀 만드는 중" : `${+month.slice(5)}월 엑셀 받기`}</button>
          </>
        ) : <p className="empty">이달에 저장한 기록이 없습니다.{writer && " 기록지를 찍으면 여기에 날짜별로 쌓입니다."}</p>}
        {SHARED && <button className="link again" onClick={async () => { setNote(""); await refresh(); }}>새로 불러오기</button>}
      </main>
      {writer && <div className="bar">
        <PhotoButton camera className="shoot" onPhoto={onPhoto}><Camera />사진 찍기</PhotoButton>
        <PhotoButton className="album" onPhoto={onPhoto}>앨범에서</PhotoButton>
      </div>}
    </>
  );
}

function Review({ photo, record, records, limit, admin, apiKey, refresh, leave, trucks: now, onCancel, onSaved, onSettings }) {
  const newId = useRef(`${Date.now()}-${Math.random().toString(36).slice(2, 10)}`); // 다시 저장해도 같은 번호라 두 번 들어가지 않는다
  const [form, setForm] = useState(() => record
    ? toForm({ date: record.date, interval: record.interval, rows: record.rows.map((r) => ({ time: r.time, temp: r.temp === null ? "" : cleanTemp(r.temp) })) })
    : null);
  // 평소 쓰는 차가 먼저 골라져 있다. 이름이 바뀌기 전 기록을 고칠 때는 옛 이름도 고를 수 있게 둔다
  const trucks = record?.truck && !now.includes(record.truck) ? [...now, record.truck] : now;
  const [truck, setTruck] = useState(record ? record.truck || "" : now[0] || "");
  const [state, setState] = useState(record ? "ready" : "reading");
  const [msg, setMsg] = useState("");
  const [once, setOnce] = useState(false);
  const [zoom, setZoom] = useState(false);
  const [menu, setMenu] = useState(null);
  const [ask, setAsk] = useState(null);
  const [tried, setTried] = useState(false);
  const [saving, setSaving] = useState(false);
  const alive = useRef(true);
  const problems = useRef(null);

  const read = async () => {
    setState("reading");
    setMsg("기록지를 읽는 중입니다. 보통 10~30초 걸립니다.");
    try {
      const got = await readTwice({ base64: photo.split(",")[1], mimeType: "image/jpeg" }, apiKey, { accept: fromAI, onStatus: (m) => alive.current && setMsg(m) });
      if (!alive.current) return;
      setOnce(got.length < 2);
      setForm(toForm(got.length < 2 ? got[0] : merge(got[0], got[1])));
      setState("ready");
    } catch (e) {
      if (!alive.current) return;
      setMsg(e.message);
      setState("failed");
    }
  };
  useEffect(() => { alive.current = true; if (!record) read(); return () => { alive.current = false; leave.current = null; }; }, []);

  // 적은 것이 있는데 저장하지 않았으면 묻고 나간다
  const unsaved = state === "ready" && !records.some((r) => r.id === newId.current);
  const out = () => {
    if (saving) return;
    if (!unsaved) { onCancel(); return; }
    setAsk({ title: "저장하지 않고 나갈까요?", text: record ? "고친 내용이 사라집니다." : "찍은 사진과 적은 숫자가 사라집니다.", actions: [["저장하지 않고 나가기", onCancel]] });
  };
  leave.current = out;
  useEffect(() => {
    if (!unsaved) return undefined;
    const f = (e) => { e.preventDefault(); e.returnValue = ""; };
    window.addEventListener("beforeunload", f);
    return () => window.removeEventListener("beforeunload", f);
  }, [unsaved]);

  if (state !== "ready") {
    return (
      <>
        <header className="top"><h1>{state === "reading" ? "사진 읽는 중" : "읽지 못했습니다"}</h1><button className="plain" onClick={out}>취소</button></header>
        <main>
          <p className={state === "failed" ? "note bad" : "note"} role="status">{msg}</p>
          {state === "failed" && (
            <div className="choices">
              {apiKey ? <button className="wide main" onClick={read}>다시 읽기</button> : admin && <button className="wide main" onClick={onSettings}>설정 열기</button>}
              <button className="wide" onClick={() => { setForm(blankForm()); setState("ready"); }}>사진 보고 직접 적기</button>
            </div>
          )}
          <img className="full" src={photo} alt="찍은 기록지" />
        </main>
      </>
    );
  }

  const draft = toDraft(form);
  const { errors, warnings } = check(draft, today(), !!record);
  if (trucks.length && !trucks.includes(truck)) errors.push("어느 차인지 골라 주세요.");
  if (once) warnings.unshift("이번에는 한 번만 읽었습니다. 숫자를 한 줄씩 꼭 비교해 주세요.");
  const setRow = (id, patch) => setForm((f) => ({ ...f, rows: f.rows.map((r) => (r.id === id ? { ...r, ...patch } : r)) }));
  const typed = (r, v) => {
    const s = v.replace(/[−–—－]/g, "-");
    setRow(r.id, { abs: s.replace(/-/g, "").replace(",", "."), choices: undefined, ...(s.includes("-") && { neg: true }) });
  };
  // 화면은 사진과 같은 순서(최근이 위)라서 '아래에 넣기'는 시간상 앞에 넣는 것이다
  const insert = (id) => { setMenu(null); setForm((f) => { const i = f.rows.findIndex((r) => r.id === id); const rows = [...f.rows]; rows.splice(i, 0, { id: ++seq, time: "", neg: f.rows[i].neg, abs: "" }); return { ...f, rows }; }); };
  const onTop = () => setForm((f) => ({ ...f, rows: [...f.rows, { id: ++seq, time: "", neg: f.rows.at(-1)?.neg ?? true, abs: "" }] }));
  const remove = (id) => { setMenu(null); setForm((f) => ({ ...f, rows: f.rows.filter((r) => r.id !== id) })); };

  const store = async (replaceIds) => {
    setAsk(null);
    setSaving(true);
    const rec = {
      id: record?.id ?? newId.current,
      date: form.date, interval: Number(form.interval) || 10, limit: record?.limit ?? limit, savedAt: new Date().toISOString(), ...(trucks.length && { truck }), ...(record?.version && { version: record.version }),
      rows: draft.rows.map((r) => ({ time: r.time, temp: cleanTemp(r.temp) === "" ? null : Number(cleanTemp(r.temp)) })),
    };
    try {
      const saved = await saveRecord(rec, photo, { edit: !!record, replaceIds, knownIds: same.map((r) => r.id) });
      if (!SHARED) navigator.storage?.persist?.().catch(() => {});
      await onSaved(rec, SHARED && saved, replaceIds);
    } catch (e) {
      setSaving(false);
      if (SHARED) {
        if (e.same) await refresh(); // 방금 들어온 같은 날 기록을 불러와 다음 저장 때 묻는다
        setAsk({ title: "저장하지 못했습니다", text: `${e.message} 적은 내용은 그대로 있습니다.`, actions: [] });
        return;
      }
      setAsk({ title: "저장하지 못했습니다", text: "폰 저장 공간이 부족한지 확인하고 다시 저장해 주세요. 적은 내용은 그대로 있습니다.", actions: [] });
    }
  };
  const same = records.filter((r) => r.date === form.date && r.id !== record?.id);
  const askSame = () => same.length && form.date !== record?.date
    ? setAsk({
      title: `${dayName(form.date)} 기록이 이미 있습니다`,
      text: `저장된 기록은 ${same.map((r) => `${r.rows[0].time} ~ ${r.rows.at(-1).time}${r.by ? ` (${[r.truck, r.by].filter(Boolean).join(", ")})` : ""}`).join(", ")}입니다.${admin ? "" : " 잘못 저장한 기록이면 관리자에게 지워 달라고 하세요."}`,
      actions: [...(admin && !record ? [["이번 것으로 바꾸기", () => store(same.map((r) => r.id))]] : []), ["둘 다 남기기", () => store([])]],
    })
    : store([]);
  const save = () => {
    setTried(true);
    if (errors.length) { (document.querySelector(".doubt") || problems.current)?.scrollIntoView({ block: "center" }); return; }
    // 걸리는 것이 하나라도 있으면 그냥 저장되지 않게 한 번 더 묻는다
    if (warnings.length) {
      setAsk({ title: "저장하기 전에 확인해 주세요", list: warnings, actions: [["확인했습니다. 저장", askSame], ...(once ? [["한 번 더 읽기", () => { setAsk(null); setTried(false); read(); }]] : [])] });
    } else askSame();
  };

  return (
    <>
      <header className="top"><h1>{record ? "기록 고치기" : "숫자 확인"}</h1><button className="plain" onClick={out}>취소</button></header>
      {photo && (
        <div className={zoom ? "photo zoom" : "photo"}>
          <img src={photo} alt="찍은 기록지. 숫자와 비교하세요." />
          <button onClick={() => setZoom(!zoom)}>{zoom ? "작게" : "크게"}</button>
        </div>
      )}
      <main className="with-bar">
        {(errors.length > 0 || warnings.length > 0) && (
          <ul className="problems" ref={problems}>
            {errors.map((e) => <li key={e} className={tried ? "bad now" : "bad"}>{e}</li>)}
            {warnings.map((w) => <li key={w} className={w.startsWith("영상") ? "bad" : ""}>{w}</li>)}
          </ul>
        )}
        {trucks.length > 0 && (
          <fieldset className="trucks">
            <legend>운행한 차</legend>
            {trucks.map((t) => <label key={t}><input type="radio" name="truck" checked={truck === t} onChange={() => setTruck(t)} /><span>{t}</span></label>)}
          </fieldset>
        )}
        <div className="fields">
          <label>날짜<input type="date" value={form.date} onChange={(e) => setForm({ ...form, date: e.target.value, dateChoices: undefined })} /></label>
          <label>기록 간격(분)<input inputMode="numeric" value={form.interval} onChange={(e) => setForm({ ...form, interval: e.target.value.replace(/\D/g, "").slice(0, 3) })} /></label>
        </div>
        {form.dateChoices?.length > 0 && (
          <p className="pick">날짜를 다르게 읽었습니다. 맞는 것을 고르세요.
            {form.dateChoices.map((d) => <button key={d} onClick={() => setForm({ ...form, date: d, dateChoices: undefined })}>{d}</button>)}
          </p>
        )}
        <p className="hint">사진과 같은 순서입니다. 틀린 숫자는 눌러서 고치세요.</p>
        <ul className="rows">
          <li className="add"><button onClick={onTop}>맨 위에 줄 넣기</button></li>
          {[...form.rows].reverse().map((r) => (
            <li key={r.id} className={r.choices ? "doubt" : ""}>
              <div className="row">
                <input className="time" inputMode="numeric" autoComplete="off" aria-label="시간" placeholder="시간" value={r.time} onChange={(e) => setRow(r.id, { time: typeTime(e.target.value) })} />
                <div className="val">
                  <button className={r.neg ? "sign" : "sign plus"} onClick={() => setRow(r.id, { neg: !r.neg })} aria-label={`${r.neg ? "영하" : "영상"}, 누르면 바뀝니다`}>{r.neg ? "영하 −" : "영상 +"}</button>
                  <input className="temp" inputMode="decimal" aria-label={`${r.time} 온도`} placeholder="빈칸" value={r.abs} onChange={(e) => typed(r, e.target.value)} />
                  <button className="more" aria-label={`${r.time} 줄 넣기, 지우기`} aria-expanded={menu === r.id} onClick={() => setMenu(menu === r.id ? null : r.id)}>⋮</button>
                </div>
              </div>
              {r.choices && (
                <p className="pick">{r.choices.length > 1 ? "두 번 읽은 값이 다릅니다." : "한 번만 읽힌 줄입니다."} 사진을 보고 고르세요.
                  {r.choices.map((c) => <button key={c} onClick={() => setRow(r.id, { ...split(c), choices: undefined })}>{deg(Number(c))}</button>)}
                  <button onClick={() => setRow(r.id, { abs: "", choices: undefined })}>빈칸</button>
                  {r.choices.length < 2 && <button onClick={() => remove(r.id)}>없는 줄</button>}
                </p>
              )}
              {menu === r.id && <p className="pick"><button onClick={() => insert(r.id)}>아래에 줄 넣기</button><button onClick={() => remove(r.id)}>이 줄 지우기</button></p>}
            </li>
          ))}
        </ul>
      </main>
      <div className="bar">
        <button className="shoot" onClick={save} disabled={saving}>{saving ? "저장하는 중" : errors.length ? "고칠 곳 보기" : truck ? `${truck} 기록으로 저장` : "사진과 같습니다. 저장"}</button>
      </div>
      {ask && <Ask {...ask} onClose={() => setAsk(null)} />}
    </>
  );
}

function Ask({ title, text, list, actions, onClose }) {
  const ref = useRef(null);
  useEffect(() => { ref.current.showModal(); }, []);
  return (
    <dialog ref={ref} onClose={onClose} aria-labelledby="ask">
      <h2 id="ask">{title}</h2>
      {text && <p>{text}</p>}
      {list && <ul>{list.map((w) => <li key={w}>{w}</li>)}</ul>}
      {actions.map(([label, run]) => <button key={label} className="wide main" onClick={run}>{label}</button>)}
      <button className="wide" onClick={onClose}>다시 보기</button>
    </dialog>
  );
}

function Detail({ rec, note, admin, onBack, onEdit, onDelete }) {
  const [photo, setPhoto] = useState(null);
  const [photoNote, setPhotoNote] = useState(SHARED ? "사진을 불러오는 중입니다." : "");
  const [past, setPast] = useState(null);
  const [pastNote, setPastNote] = useState("");
  const [ask, setAsk] = useState(false);
  const s = summarize(rec.rows, rec.limit, rec.interval);
  useEffect(() => { getPhoto(rec.id).then((p) => { setPhoto(p); setPhotoNote(p ? "" : "저장한 사진이 없습니다."); }, (e) => setPhotoNote(SHARED ? `사진을 불러오지 못했습니다. ${e.message}` : "")); }, [rec.id]);
  return (
    <>
      <header className="top"><h1>{dayName(rec.date)}</h1><button className="plain" onClick={onBack}>목록</button></header>
      <main>
        {note && <p className="note" role="status">{note}</p>}
        <div className="verdict">
          <Status s={s.status} />
          <p>
            {s.over > 0 && `${deg(rec.limit)}℃까지 오르거나 더 높은 기록이 ${s.count}개 중 ${s.over}개입니다. `}
            {s.blanks > 0 && `읽지 못한 빈칸이 ${s.blanks}개 있습니다. `}
            {s.gaps > 0 && "기록 간격보다 긴 빈 시간이 있습니다. "}
            {s.status === "ok" && `모든 기록이 ${deg(rec.limit)}℃보다 낮습니다.`}
          </p>
        </div>
        <dl className="stats">
          <div className="lead"><dt>평균</dt><dd>{deg(s.avg)}<small>℃</small></dd></div>
          <div><dt>가장 높음{s.warmAt && ` ${s.warmAt}`}</dt><dd>{deg(s.warm)}</dd></div>
          <div><dt>가장 낮음{s.coldAt && ` ${s.coldAt}`}</dt><dd>{deg(s.cold)}</dd></div>
          <div className="time"><dt>기록 시간</dt><dd>{s.start} ~ {s.end}, {span(s.minutes)}</dd></div>
        </dl>
        <DayChart rows={rec.rows} limit={rec.limit} />
        <table>
          <thead><tr><th>시간</th><th>온도(℃)</th><th>판정</th></tr></thead>
          <tbody>
            {rec.rows.map((r, i) => (
              <tr key={i} className={isOver(r.temp, rec.limit) ? "over" : ""}>
                <td>{r.time}</td><td>{r.temp === null ? "빈칸" : deg(r.temp)}</td><td>{r.temp === null ? "못 읽음" : isOver(r.temp, rec.limit) ? "이상" : "정상"}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {photo ? <img className="full" src={photo} alt="저장한 기록지 사진" /> : photoNote && <p className="hint">{photoNote}</p>}
        {rec.by && (
          <section className="past">
            <p>{rec.truck && <><b>{rec.truck}</b> 운행<br /></>}<b>{rec.by}</b> 입력, {when(rec.savedAt)}{rec.editedBy && <><br /><b>{rec.editedBy}</b> 고침, {when(rec.editedAt)}</>}</p>
            {rec.editedBy && !past && <button className="link" onClick={() => call("GET", `records/${rec.id}/history`).then(setPast, (e) => setPastNote(e.message))}>고친 내역 보기</button>}
            {pastNote && !past && <p className="hint">{pastNote}</p>}
            {past && <History list={past} />}
          </section>
        )}
        {admin && <>
          <button className="wide" onClick={() => onEdit(photo)}>고치기</button>
          <button className="wide danger" onClick={() => setAsk(true)}>이 기록 지우기</button>
        </>}
      </main>
      {ask && <Ask title="이 기록을 지울까요?" text={SHARED ? "모든 사람의 목록에서 사라집니다. 누가 지웠는지는 서버에 남습니다." : "사진과 숫자가 함께 지워지고 되돌릴 수 없습니다."} actions={[["지우기", onDelete]]} onClose={() => setAsk(false)} />}
    </>
  );
}

/** 고칠 때마다 무엇이 어떻게 바뀌었는지 */
function History({ list }) {
  const t = (v) => (v === null ? "빈칸" : v === undefined ? "없음" : deg(v));
  return (
    <ul>
      {list.map((h, i) => {
        const p = list[i - 1];
        const diff = [];
        if (p) {
          if (p.date !== h.date) diff.push(`날짜 ${p.date} → ${h.date}`);
          if (p.truck !== h.truck) diff.push(`차 ${p.truck || "없음"} → ${h.truck || "없음"}`);
          const [a, b] = [new Map(p.rows.map((r) => [r.time, r.temp])), new Map(h.rows.map((r) => [r.time, r.temp]))];
          for (const time of new Set([...a.keys(), ...b.keys()])) if (a.get(time) !== b.get(time)) diff.push(`${time} ${t(a.get(time))} → ${t(b.get(time))}`);
        }
        return <li key={h.version}><b>{h.by}</b> {{ create: "입력", import: "옮겨 넣음", edit: "고침" }[h.action] ?? "지움"}, {when(h.at)}{diff.map((d) => <span key={d}>{d}</span>)}</li>;
      })}
    </ul>
  );
}

function Settings({ me, limit, apiKey, records, onDone, onPeople, onLeave, onMoved }) {
  const [key, setKey] = useState(apiKey || "");
  const [busy, setBusy] = useState(false);
  const [trucks, setTrucks] = useState(me.trucks ?? []);
  const start = useRef(trucks);
  const now = split(cleanTemp(limit));
  const [neg, setNeg] = useState(limit <= 0);
  const [abs, setAbs] = useState(now.abs);
  const [err, setErr] = useState("");
  const [warm, setWarm] = useState(false); // 기준을 영상으로 바꾸는 것이 맞다고 한 번 확인했는지
  const stop = (m) => { window.scrollTo(0, 0); setErr(m); };
  const save = async () => {
    const t = cleanTemp((neg ? "-" : "") + abs);
    if (!t || Math.abs(+t) > 60) return stop("기준 온도를 숫자로 넣어 주세요. 예: 10");
    if (+t > 0 && +t !== limit && !warm) { setWarm(true); return stop(`이상 온도 기준이 영상 ${t}℃입니다. 영하 온도가 모두 정상으로 나옵니다. 맞으면 저장을 한 번 더 누르고, 아니면 ‘영상 +’를 눌러 영하로 바꾸세요.`); }
    const k = key.replace(/\s/g, "");
    if (!k && apiKey) return stop("사진 읽기 키가 비어 있습니다. 이대로 저장하면 아무도 사진을 읽지 못합니다. 키를 붙여 넣거나 취소를 누르세요.");
    if (k && k !== apiKey) {
      setBusy(true);
      const good = /^[\w.-]+$/.test(k) && (await checkKey(k));
      setBusy(false);
      if (!good) return stop("구글이 이 사진 읽기 키를 받지 않습니다. 키를 다시 복사해서 붙여 넣어 주세요.");
    }
    if (SHARED) {
      setBusy(true);
      // 바꾼 것만 보낸다. 다른 관리자가 그사이 바꾼 것을 옛 값으로 덮지 않는다
      const changed = { ...(Number(t) !== limit && { limit: Number(t) }), ...(k !== apiKey && { key: k }), ...(trucks.some((x, i) => x !== start.current[i]) && { trucks }) };
      try { await call("PUT", "settings", changed); } catch (e) { setBusy(false); return stop(e.message); }
      return onDone("설정을 저장했습니다.");
    }
    if (!keep(KEY, k) || !keep(LIMIT, t)) return setErr("설정을 저장하지 못했습니다. 비공개 창이면 일반 창에서 열어 주세요.");
    try { localStorage.removeItem("tacho_models"); } catch { /* 없어도 된다 */ }
    onDone("설정을 저장했습니다.");
  };
  return (
    <>
      <header className="top"><h1>설정</h1><button className="plain" onClick={() => onDone()}>취소</button></header>
      <main>
        {err && <p className="note bad" role="alert">{err}</p>}
        {SHARED && (
          <section>
            <h2>{me.name}</h2>
            <p>{ROLE[me.role]}로 들어와 있습니다. <button className="link" onClick={onLeave}>나가기</button></p>
          </section>
        )}
        {me.role !== "admin" ? <section><h2>이상 온도 기준</h2><p>{deg(limit)}℃까지 오르면 ‘온도 이상’으로 표시합니다. 기준은 관리자가 바꿀 수 있습니다.</p></section> : <>
        {SHARED && <>
          <button className="wide" onClick={onPeople}>함께 쓰는 사람</button>
          <section className="enter">
            <h2>차 이름</h2>
            <p>차 번호로 바꿔도 됩니다. 이미 저장한 기록에는 그때 이름이 남습니다.</p>
            {["평소에 쓰는 차", "쉬는 날 대신 쓰는 차"].map((l, i) => <label key={l}>{l}<input className="key" maxLength={12} value={trucks[i] ?? ""} onChange={(e) => setTrucks(trucks.map((x, k) => (k === i ? e.target.value : x)))} /></label>)}
          </section>
        </>}
        <section>
          <h2>이상 온도 기준</h2>
          <p>이 온도까지 오르면 ‘온도 이상’으로 표시합니다. 앞으로 저장하는 기록부터 적용됩니다.</p>
          <div className="row limit-row">
            <button className={neg ? "sign" : "sign plus"} onClick={() => { setNeg(!neg); setWarm(false); }} aria-label={`${neg ? "영하" : "영상"}, 누르면 바뀝니다`}>{neg ? "영하 −" : "영상 +"}</button>
            <input className="temp" inputMode="decimal" aria-label="기준 온도" value={abs} onChange={(e) => setAbs(e.target.value)} /><span>℃부터 이상</span>
          </div>
        </section>
        <section>
          <h2>사진 읽기 키</h2>
          <p>구글 Gemini의 무료 키입니다. <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noreferrer">구글에서 키 만들기</a>를 눌러 만든 뒤 복사해서 붙여 넣으세요.</p>
          <input className="key" type="password" autoComplete="off" aria-label="Gemini 키" placeholder="여기에 붙여 넣기" value={key} onChange={(e) => setKey(e.target.value)} />
        </section>
        {SHARED ? <Move records={records} onMoved={onMoved} /> : <section>
          <h2>기록 보관</h2>
          <p>기록과 사진은 이 폰에만 저장됩니다. 앱을 지우거나 폰을 바꾸면 사라지므로 매달 엑셀을 받아 두세요. 사진은 숫자를 읽을 때만 구글로 보냅니다.</p>
          <Move records={records} />
        </section>}
        <button className="wide main" onClick={save} disabled={busy}>저장</button>
        </>}
      </main>
    </>
  );
}

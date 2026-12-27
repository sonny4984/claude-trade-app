import React, { useEffect, useState } from "react";
import { SHARED, getPhoto } from "./lib/store.js";
import { call, pickCode, setCode, saveRecord } from "./lib/remote.js";

export const ROLE = { admin: "관리자", driver: "기사", viewer: "사무실" };
const CAN = { admin: "보기, 입력, 고치기, 사람 관리", driver: "보기, 입력", viewer: "보기" };

/** 폰이면 공유 창을 띄우고, 아니면 파일로 받거나 글을 복사한다 */
async function share(data) {
  if (matchMedia("(pointer: coarse)").matches && navigator.canShare?.(data)) {
    try { await navigator.share(data); return ""; } catch (e) { if (e.name === "AbortError") return ""; }
  }
  if (data.files) {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(data.files[0]);
    a.download = data.files[0].name;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 60000);
    return "";
  }
  try { await navigator.clipboard.writeText(data.text); return "복사했습니다. 보낼 곳에 붙여 넣으세요."; } catch { return "복사하지 못했습니다. 코드를 직접 적어 보내 주세요."; }
}

/** 카카오톡 안에서 열면 홈 화면에 추가할 수 없고, 넣은 코드도 따로 저장된다 */
export function InKakao() {
  if (!/KAKAOTALK/i.test(navigator.userAgent)) return null;
  return (
    <section className="fresh">
      <p className="note">지금 카카오톡 안에서 열려 있습니다. 웹브라우저로 열어야 홈 화면에 아이콘을 만들 수 있습니다.</p>
      <a className="wide main open" href={`kakaotalk://web/openExternal?url=${encodeURIComponent(location.href)}`}>웹브라우저로 열기</a>
    </section>
  );
}

export function Login({ message, onEnter }) {
  const [setup, setSetup] = useState(false);
  const [code, setText] = useState("");
  const [name, setName] = useState("");
  const [err, setErr] = useState(message);
  const [mine, setMine] = useState("");
  const [busy, setBusy] = useState(false);
  const go = async (e) => {
    e.preventDefault();
    setBusy(true);
    setErr("");
    try {
      if (setup) {
        const p = await call("POST", "setup", { setup: code, name }, "");
        setCode(p.code);
        setMine(p.code);
      } else {
        const c = pickCode(code);
        await call("GET", "me", null, c);
        setCode(c);
        await onEnter();
      }
    } catch (x) { setErr(x.message); }
    setBusy(false);
  };
  if (mine) {
    return (
      <>
        <header className="top"><h1>관리자 코드</h1></header>
        <main>
          <p>이 코드로 들어옵니다. 다시 보여 드리지 않으니 <b>지금 적어 두세요.</b></p>
          <p className="code">{mine}</p>
          <button className="wide main" onClick={onEnter}>적었습니다. 시작하기</button>
        </main>
      </>
    );
  }
  return (
    <>
      <header className="top"><h1>냉동탑차 온도기록</h1></header>
      <main>
        <InKakao />
        {err && <p className="note bad" role="alert">{err}</p>}
        <form onSubmit={go} className="enter">
          <h2>{setup ? "관리자 만들기" : "들어가기"}</h2>
          <label>{setup ? "설정 암호" : "입장 코드"}
            <input className="key" value={code} onChange={(e) => setText(e.target.value)} type={setup ? "password" : "text"} autoComplete="off" autoCapitalize={setup ? "off" : "characters"} spellCheck={false} placeholder={setup ? "Cloudflare에 넣은 암호" : "XXXX-XXXX-XXXX"} />
          </label>
          {setup && <label>이름<input className="key" value={name} maxLength={20} onChange={(e) => setName(e.target.value)} /></label>}
          <button className="wide main" disabled={busy || !code.trim() || (setup && !name.trim())}>{setup ? "만들기" : "들어가기"}</button>
        </form>
        <p className="hint">{setup ? "앱을 처음 만들었거나 관리자 코드를 잃어버렸을 때만 씁니다." : "코드는 한 번만 넣으면 됩니다. 모르면 관리자에게 물어보세요. 홈 화면에 추가한 뒤 그 아이콘으로 열어서 넣으세요."}</p>
        <button className="link again" onClick={() => { setSetup(!setup); setErr(""); setText(""); }}>{setup ? "입장 코드로 들어가기" : "처음 설정하기 (관리자)"}</button>
      </main>
    </>
  );
}

export function People({ me, onBack }) {
  const [list, setList] = useState(null);
  const [name, setName] = useState("");
  const [role, setRole] = useState("driver");
  const [fresh, setFresh] = useState(null); // 방금 만든 코드. 이때 한 번만 보인다
  const [msg, setMsg] = useState("");
  const [open, setOpen] = useState("");
  const get = () => call("GET", "people").then(setList, (e) => setMsg(e.message));
  useEffect(() => { get(); }, []);
  const run = async (f) => { setMsg(""); try { await f(); await get(); } catch (e) { setMsg(e.message); } };
  const add = (e) => {
    e.preventDefault();
    run(async () => { setFresh(await call("POST", "people", { name, role })); setName(""); });
  };
  const change = (p, body) => run(async () => {
    const r = await call("PUT", `people/${p.id}`, body);
    setFresh(r.code ? { ...p, code: r.code } : null);
    setOpen("");
  });
  const text = fresh && `냉동탑차 온도기록\n${location.origin}/tacho/\n${fresh.name}님 입장 코드: ${fresh.code}\n웹브라우저로 열어 홈 화면에 추가한 뒤, 그 아이콘으로 열어 코드를 넣으세요.`;
  return (
    <>
      <header className="top"><h1>함께 쓰는 사람</h1><button className="plain" onClick={onBack}>설정</button></header>
      <main>
        {msg && <p className="note" role="status">{msg}</p>}
        {fresh && (
          <section className="fresh">
            <h2>{fresh.name}님 입장 코드</h2>
            <p className="code">{fresh.code}</p>
            <p>다시 보여 드리지 않습니다. 본인에게만 보내 주세요.</p>
            <button className="wide main" onClick={async () => setMsg(await share({ text }))}>주소와 코드 보내기</button>
          </section>
        )}
        <form onSubmit={add} className="enter">
          <h2>사람 넣기</h2>
          <label>이름<input className="key" value={name} maxLength={20} onChange={(e) => setName(e.target.value)} /></label>
          <fieldset>
            <legend>할 수 있는 일</legend>
            {Object.keys(ROLE).reverse().map((r) => <label key={r}><input type="radio" name="role" checked={role === r} onChange={() => setRole(r)} /><span><b>{ROLE[r]}</b> {CAN[r]}</span></label>)}
          </fieldset>
          <button className="wide main" disabled={!name.trim()}>넣고 코드 만들기</button>
        </form>
        {list && (
          <ul className="days people">
            {list.map((p) => (
              <li key={p.id} className={p.active ? "" : "off"}>
                <button onClick={() => setOpen(open === p.id ? "" : p.id)} aria-expanded={open === p.id} disabled={p.id === me.id}>
                  <b>{p.name}</b><span>{p.id === me.id ? "나, " : ""}{p.active ? ROLE[p.role] : "막음"}</span>
                </button>
                {open === p.id && (
                  <p className="pick">
                    {p.active ? <>
                      {Object.keys(ROLE).filter((r) => r !== p.role).map((r) => <button key={r} onClick={() => change(p, { role: r })}>{ROLE[r]}로</button>)}
                      <button onClick={() => change(p, { newCode: true })}>새 코드</button>
                      <button onClick={() => change(p, { active: false })}>못 들어오게</button>
                    </> : <button onClick={() => change(p, { active: true, newCode: true })}>다시 쓰게 하기</button>}
                  </p>
                )}
              </li>
            ))}
          </ul>
        )}
        <p className="hint">그만둔 사람은 ‘못 들어오게’를 누르세요. 기사나 관리자였다면 사진 읽기 키도 새로 만들어 바꾸는 것이 안전합니다.</p>
      </main>
    </>
  );
}

/** 폰에만 저장하던 기록을 공유 앱으로 옮긴다. 옛 앱에서는 파일을 만들고, 공유 앱에서는 그 파일을 넣는다 */
export function Move({ records, onMoved }) {
  const [msg, setMsg] = useState("");
  const [busy, setBusy] = useState(false);
  const make = async () => {
    setBusy(true);
    try {
      const all = [];
      for (const r of records) all.push({ ...r, photo: await getPhoto(r.id) });
      setMsg(await share({ files: [new File([JSON.stringify({ app: "tacho", records: all })], "냉동탑차_옮기기.json", { type: "application/json" })] }));
    } catch { setMsg("파일을 만들지 못했습니다. 다시 눌러 주세요."); }
    setBusy(false);
  };
  const put = async (file) => {
    if (!file) return;
    setBusy(true);
    let n = 0, total = 0;
    try {
      const data = JSON.parse(await file.text().catch(() => ""));
      if (data?.app !== "tacho" || !Array.isArray(data.records)) throw new Error("옮기기 파일이 아닙니다.");
      total = data.records.length;
      const known = records.map((r) => r.id);
      for (const { photo, ...r } of data.records) {
        setMsg(`옮기는 중입니다. ${n}/${total}`);
        await saveRecord(r, photo, { imported: true, knownIds: known });
        known.push(r.id);
        n++;
      }
      setMsg(`${n}개를 옮겼습니다.`);
    } catch (e) {
      setMsg(`${e instanceof SyntaxError ? "옮기기 파일이 아닙니다." : e.message}${total ? ` ${total}개 중 ${n}개를 옮겼습니다. 다시 넣으면 나머지를 옮깁니다.` : ""}`);
    }
    await onMoved();
    setBusy(false);
  };
  return (
    <div className="move">
      <h2>{SHARED ? "폰에 저장했던 기록 옮기기" : "공유 앱으로 옮기기"}</h2>
      {msg && <p className="note" role="status">{msg}</p>}
      {SHARED ? <>
        <p>예전 앱의 설정에서 만든 옮기기 파일을 고르세요.</p>
        <label className="wide file"><input type="file" accept=".json,application/json" disabled={busy} onChange={(e) => { const f = e.target.files[0]; e.target.value = ""; put(f); }} />파일 고르기</label>
      </> : <button className="wide" onClick={make} disabled={busy || !records.length}>{records.length ? `기록 ${records.length}개를 파일로 만들기` : "옮길 기록이 없습니다"}</button>}
    </div>
  );
}

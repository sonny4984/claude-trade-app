// 공유 서버에 저장한다. local.js와 같은 이름의 함수를 내놓는다.
const CODE = "tacho_code";
export const getCode = () => { try { return localStorage.getItem(CODE) || ""; } catch { return ""; } };
export const setCode = (c) => { if (c) localStorage.setItem(CODE, c); else localStorage.removeItem(CODE); };

/** 카톡 글을 통째로 붙여 넣어도 코드만 꺼낸다 */
export const pickCode = (text) => /[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}(?![A-Z0-9])/i.exec(text)?.[0] ?? String(text).trim();

export async function call(method, path, body, code = getCode()) {
  const ac = new AbortController();
  const t = setTimeout(() => ac.abort(), 40000);
  let res, data;
  try {
    res = await fetch(`/tacho/api/${path}`, {
      method, signal: ac.signal, headers: { Authorization: `Bearer ${encodeURIComponent(code)}`, ...(body && { "Content-Type": "application/json" }) }, body: body && JSON.stringify(body),
    });
    data = await res.json();
  } catch {
    throw Object.assign(new Error("서버에 연결하지 못했습니다. 인터넷을 확인하고 다시 눌러 주세요."), { offline: true });
  } finally {
    clearTimeout(t);
  }
  if (!res.ok) throw Object.assign(new Error(data?.error || "처리하지 못했습니다. 다시 눌러 주세요."), { status: res.status, same: data?.same });
  return data;
}

export const allRecords = () => call("GET", "records");
export const getPhoto = (id) => call("GET", `records/${id}/photo`).then((r) => r.photo);
export const saveRecord = (rec, photo, { edit, ...opts } = {}) =>
  edit ? call("PUT", `records/${rec.id}`, { record: rec, version: rec.version }) : call("POST", "records", { record: rec, photo, ...opts });
export const deleteRecord = (rec) => call("DELETE", `records/${rec.id}?version=${rec.version}`);

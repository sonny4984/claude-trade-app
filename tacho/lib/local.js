// 기록과 사진을 이 기기에만 저장한다. 목록을 빨리 열려고 사진은 따로 둔다.
let opening;
function open() {
  opening ??= new Promise((resolve, reject) => {
    const q = indexedDB.open("tacho", 1);
    q.onupgradeneeded = () => {
      q.result.createObjectStore("records", { keyPath: "id" });
      q.result.createObjectStore("photos", { keyPath: "id" });
    };
    q.onsuccess = () => resolve(q.result);
    q.onerror = () => reject(q.error);
  }).catch((e) => { opening = undefined; throw e; });
  return opening;
}

async function tx(mode, run) {
  const db = await open();
  return new Promise((resolve, reject) => {
    const t = db.transaction(["records", "photos"], mode);
    const q = run(t.objectStore("records"), t.objectStore("photos"));
    t.oncomplete = () => resolve(q?.result); // 실제로 다 적힌 뒤에만 성공으로 본다
    t.onerror = t.onabort = () => reject(t.error || new Error("저장이 중단되었습니다."));
  });
}

export const allRecords = () => tx("readonly", (r) => r.getAll());
export const getPhoto = (id) => tx("readonly", (_, p) => p.get(id)).then((x) => x?.photo ?? null);
/** replaceIds: 같은 날 기록을 바꿀 때 함께 지울 것. 한 번에 처리해서 중간에 꺼져도 둘 다 잃지 않는다 */
export const saveRecord = (rec, photo, { replaceIds = [] } = {}) =>
  tx("readwrite", (r, p) => {
    for (const id of replaceIds) { r.delete(id); p.delete(id); }
    r.put(rec);
    if (photo) p.put({ id: rec.id, photo });
  });
export const deleteRecord = ({ id }) => tx("readwrite", (r, p) => { r.delete(id); p.delete(id); });

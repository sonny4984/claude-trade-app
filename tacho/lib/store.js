// 어디에 저장할지는 만들 때 정한다(vite.shared.config.js). 공유용이 아니면 이 폰에만 저장한다.
import * as local from "./local.js";
import * as remote from "./remote.js";

export const SHARED = import.meta.env.VITE_SHARED === "1";
export const { allRecords, getPhoto, saveRecord, deleteRecord } = SHARED ? remote : local;

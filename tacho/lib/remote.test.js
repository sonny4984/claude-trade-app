import test from "node:test";
import assert from "node:assert/strict";
import { pickCode } from "./remote.js";

test("카톡 글을 통째로 붙여도 코드만 꺼낸다", () => {
  const msg = "냉동탑차 온도기록 https://tacho.naengtap.workers.dev/tacho/ 박기사님 입장 코드: 67YA-GEZ9-DRUG 웹브라우저로 열어 홈 화면에 추가한 뒤, 그 아이콘으로 열어 코드를 넣으세요.";
  assert.equal(pickCode(msg), "67YA-GEZ9-DRUG");
  assert.equal(pickCode(" 67ya gez9 drug "), "67ya gez9 drug");
  assert.equal(pickCode("67ya-gez9-drug"), "67ya-gez9-drug");
});

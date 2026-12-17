# 기초 회로이론과 전자소자 (4주 과정 교재)

- `textbook_circuits.pdf`: 104쪽, 188×257mm, 2도(검정 + 파랑)
- 구성: 1장 회로의 기본 개념 · 2장 기본 법칙 · 3장 회로 해석 · 4장 회로 정리 · 5장 커패시터와 인덕터 · 6장 1차 회로 · 7장 교류 회로 기초 · 8장 반도체와 다이오드 · 부록 A 수학 기초 · 부록 B 연습문제 해답
- 장 구성(시중 회로이론 교재 형식 참고): 장 표지(주요 개념·학습 목표·들어가며) → 절 본문 + 여백 메모 → 예제/풀이 → 연습(답) → 요약 및 복습 → 복습 문제(4지선다) → 절별 연습문제 + 서술 문제
- 원본 교재 내용·그림 복제 없음. 그림은 전부 `src/figs.py`로 직접 그림

## 다시 만들기
```
cd src
npm install katex @fontsource/noto-serif-kr @fontsource/noto-sans-kr pagedjs@0.4.3 playwright
python3 build.py            # ch*.txt + apA.txt → book.html (수식은 KaTeX 미리 렌더)
mkdir -p out && node print.js $PWD/book.html $PWD/out/book.pdf all
node chk.js $PWD/book.html  # 여백 메모 겹침·넘침 검사
```

# 전자공학 기초 (제2판) — 4주 과정 교재

- `textbook_v2.pdf`: 152쪽, 188×257mm, 2도(검정 + 파랑), PDF 책갈피·차례 링크 포함
- 구성: 1장 회로의 기본 개념 · 2장 기본 법칙 · 3장 회로 해석 · 4장 회로 정리 · **5장 전기장과 자기장(신설)** · 6장 커패시터와 인덕터 · 7장 1차 회로 · 8장 교류 회로 기초 · 9장 반도체와 다이오드 · **10장 디지털 논리 기초(신설)** · 부록 A 수학 기초(+확률·통계, 벡터) · **부록 B C 언어 기초(신설)** · 부록 C 연습문제 해답 · **찾아보기**
- 장 구성(시중 회로이론 교재 형식 참고): 장 표지(주요 개념·학습 목표·먼저 읽을 것·들어가며) → 절 본문 + 여백 메모 → 예제/풀이 → 연습(답) → 요약 및 복습 → 복습 문제 → 절별 연습문제 + 서술 문제(★ = 면접 빈출)
- 제1판 대비 바뀐 점과 이유: `critique.md` · 날짜별 진도: `../schedule_1217_0114.pdf`
- 원본 교재 내용·그림 복제 없음. 그림은 전부 `src/figs.py`로 직접 그림

## 다시 만들기
```
cd src
npm install katex @fontsource/noto-serif-kr @fontsource/noto-sans-kr pagedjs@0.4.3 playwright
python3 build.py                              # ch*.txt + apA·apB → book.html (KaTeX 미리 렌더, 찾아보기 생성)
mkdir -p out && node print.js $PWD/book.html $PWD/out/book.pdf all
python3 outline.py out/book.pdf out/book_v2.pdf   # 차례 → PDF 책갈피
node chk.js $PWD/book.html                    # 여백 메모 겹침·넘침 검사
```

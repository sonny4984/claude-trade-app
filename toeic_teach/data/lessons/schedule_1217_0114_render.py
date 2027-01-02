from schedule_1217_0114_data import WEEKS, RULES
import html
def row(d):
    date, wd, blk, con, math, prob, q, etc = d
    cls = ' class="sat"' if wd == '토' else (' class="sun"' if wd == '일' else '')
    if date == '1/14':
        return f'<tr class="dday"><td class="dt">{date}<span>{wd}</span></td><td colspan="6">{con}</td></tr>'
    qs = q.replace(' · ', ' <i>/</i> ')
    return (f'<tr{cls}><td class="dt">{date}<span>{wd}</span></td><td class="blk">{blk}</td><td>{con}</td><td>{math}</td>'
            f'<td>{prob}</td><td class="q">{qs}</td><td class="etc">{etc}</td></tr>')
body = ''
for title, days in WEEKS:
    body += f'<tr class="wk"><td colspan="7">{title}</td></tr>' + ''.join(row(d) for d in days)
rules = ''.join(f'<div class="r"><b>{k}</b><span>{v}</span></div>' for k, v in RULES)
H = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>일정표 12/17~1/14</title>
<link rel="stylesheet" href="../book/node_modules/@fontsource/noto-sans-kr/400.css"><link rel="stylesheet" href="../book/node_modules/@fontsource/noto-sans-kr/700.css"><link rel="stylesheet" href="../book/node_modules/@fontsource/noto-sans-kr/900.css"><style>
@page{{ size:A4 landscape; margin:10mm 10mm 10mm 10mm; }}
body{{ font-family:'Noto Sans KR',sans-serif; color:#1a1a1a; margin:0; font-size:8.2pt; line-height:1.4; }}
h1{{ font:900 16pt 'Noto Sans KR'; margin:0 0 1mm; }} .sub{{ color:#555; font-size:8.6pt; margin-bottom:3mm; }}
.sub b{{ color:#1f4e9c; }}
.rules{{ display:grid; grid-template-columns:1fr 1fr; gap:1.2mm 6mm; margin-bottom:3.5mm; border-top:1.5pt solid #1f4e9c; border-bottom:0.6pt solid #1f4e9c; padding:2mm 0; }}
.r{{ display:flex; gap:2mm; }} .r b{{ flex:0 0 22mm; color:#1f4e9c; }}
table{{ width:100%; border-collapse:collapse; }}
th{{ background:#1f4e9c; color:#fff; font-weight:700; text-align:left; padding:1.3mm 1.6mm; font-size:8pt; }}
td{{ border-bottom:0.4pt solid #c8d2e3; padding:0.9mm 1.6mm; vertical-align:top; }}
tr{{ break-inside:avoid; }}
tr.wk td{{ background:#eaf0f9; color:#1f4e9c; font-weight:900; font-size:8.8pt; padding:1.4mm 1.6mm; border-bottom:0.8pt solid #1f4e9c; }}
tr.sat td{{ background:#fff8ec; }} tr.sun td{{ background:#f6f6f6; }}
td.dt{{ font-weight:900; white-space:nowrap; width:13mm; }} td.dt span{{ font-weight:400; color:#666; margin-left:1mm; }}
td.blk{{ width:20mm; color:#555; font-size:7.6pt; }}
td.q{{ width:66mm; font-size:7.8pt; }} td.q i{{ color:#9fb3d6; font-style:normal; }}
td.etc{{ width:38mm; }} td.etc b, td b{{ color:#b4361e; }}
tr.dday td{{ background:#1f4e9c; color:#fff; font-weight:900; font-size:10pt; }} tr.dday td.dt span{{ color:#dbe6f7; }} tr.dday td b{{ color:#fff; }}
.foot{{ margin-top:2.5mm; color:#555; font-size:7.6pt; }}
</style></head><body>
<h1>인천대 전자공학전공 면접까지 · 12/17(목) ~ 1/14(목)</h1>
<div class="sub">교재 = <b>『전자공학 기초』 제2판</b>(textbook_circuits/textbook_v2.pdf) · 강의 = BOS 회로이론 · EBSi 미적Ⅰ/통합과학2 · 1블록 = 50분 (알바 날 4 · 토 6 · 일 3) · <b>1/6부터 새 단원 0</b></div>
<div class="rules">{rules}</div>
<table><thead><tr><th>날짜</th><th>블록</th><th>개념 (강의 → 책)</th><th>수학</th><th>책 연습문제</th><th>예상 질문 3 (인성 · 전공 · 그날/약한 것)</th><th>행정 · 테스트</th></tr></thead>
<tbody>{body}</tbody></table>
<div class="foot">질문 코드 = interview_bank.md (P 인성 · E 전공 · K 강원대 기출). ★ = 책 서술 문제 중 면접 빈출. 밀리면 이 표를 고치지 말고 "밀렸을 때" 규칙대로 — 새벽 작업이 매일 이 표 기준으로 그날 자료를 만든다.</div>
</body></html>'''
open('schedule_1217_0114.html', 'w', encoding='utf-8').write(H)
# 마크다운 (굿노트용)
md = '# 인천대 면접까지 일정표 (12/17 목 ~ 1/14 목)\n\n교재: 『전자공학 기초』 제2판 · 1블록 = 50분 (알바 날 4 · 토 6 · 일 3) · **1/6부터 새 단원 0**\n\n## 규칙\n\n' + '\n'.join(f'- **{k}**: {v}' for k, v in RULES) + '\n'
for title, days in WEEKS:
    md += f'\n## {title}\n\n| 날짜 | 개념 (강의 → 책) | 수학 | 연습문제 | 예상 질문 3 | 행정·테스트 |\n|---|---|---|---|---|---|\n'
    for d in days:
        date, wd, blk, con, math, prob, q, etc = d
        clean = lambda x: x.replace('<b>', '**').replace('</b>', '**')
        md += f'| {date} {wd} | {clean(con)} | {math} | {prob} | {q} | {clean(etc)} |\n'
md += '\n## 체크\n\n- [ ] 12/21 상명 원서 서류 확인\n- [ ] 12/22~28 상명 원서 접수\n- [ ] 1/7 인천대 면접 공지 확인\n- [ ] 1/13 준비물·서류·가는 길\n'
open('schedule_1217_0114.md', 'w', encoding='utf-8').write(md)
print('ok')

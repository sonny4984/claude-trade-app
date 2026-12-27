exec(open('/home/user/claude-trade-app/toeic_teach/data/lessons/lecture_src/cap1226/gen_hand_summary.py').read().split("\nfork=")[0])
P=lambda s:f'<mark>{s}</mark>';B=lambda s:f'<mark class="b">{s}</mark>'
# 길: 막힘 정도에 따라 차 수
def lane(k):
    car=lambda x,y:f'<path d="M{x} {y}h4l4-8h12l5 8h5v8h-30z"/><circle cx="{x+8}" cy="{y+9}" r="3" fill="#222"/><circle cx="{x+23}" cy="{y+9}" r="3" fill="#222"/>'
    s='<svg viewBox="0 0 330 104" width="262"><g fill="none" stroke="#222" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
    if k==0:s+='<path d="M6 14H324M6 90H324"/>'+''.join(car(x,y) for x,y in((20,40),(80,66),(130,36),(190,64),(240,38),(285,68)))
    else:s+='<path d="M6 14h90l34 24h70l34-24h90M6 90h90l34-24h70l34 24h90"/>'+car(20,38)+car(20,70)+car(62,52)+car(152,50)+car(262,50)
    return s+'</g></svg>'
def row(pic,n,lo,hi,z,i):
    return f'<tr><td>{pic}<b>{n}</b></td><td>{lo}</td><td>{hi}</td><td>{z}</td><td>{i}</td></tr>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Gaegu,"Noto Sans CJK KR",sans-serif;color:#1c1c1c;font-size:19px;line-height:1.35;word-break:keep-all}
.pg{width:210mm;height:297mm;padding:11mm 13mm 8mm;display:flex;flex-direction:column;gap:11px;page-break-after:always;overflow:hidden}
h1{font-size:31px;margin:0;border-bottom:1.6px solid #333;padding-bottom:4px;line-height:1.2}h2{font-size:24px;margin:4px 0 0}
table{border-collapse:collapse;width:100%}td,th{border:1.4px solid #555;padding:7px 9px;text-align:center;vertical-align:middle}th{background:#f1f3f5}td.l{text-align:left}
.d{display:block;margin:0 auto;width:88px;height:60px}mark{background:linear-gradient(transparent 25%,#ffc2d9 25%,#ffc2d9 92%,transparent 92%);color:inherit;font-weight:700}
mark.b{background:linear-gradient(transparent 25%,#bfe3ff 25%,#bfe3ff 92%,transparent 92%)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px;text-align:center}.two>div{border:1.8px solid #333;border-radius:14px;padding:8px}
.y{background:#fff8e1;border-radius:12px;padding:10px 14px}.up{color:#d6336c;font-weight:700;font-size:23px}.dn{color:#2b7bd6;font-weight:700;font-size:23px}
.ln{border-bottom:1px dashed #999;padding:7px 0 3px}footer{margin-top:auto;border-top:1.4px solid #333;padding-top:5px;text-align:center;font-size:16px;color:#555}'''
U='<span class="up">↑ 커진다</span>';D='<span class="dn">↓ 작아진다</span>'
p1=f'''<div class="pg"><h1>주파수를 올리면 전류는 어떻게 될까?</h1>
<h2>1. 먼저 이것 하나: 방해와 전류는 항상 반대</h2>
<div class="two"><div>{lane(0)}<br>길이 넓다 (방해 ↓)<br>차가 많이 지나간다 ({B('전류 ↑')})</div><div>{lane(1)}<br>길이 막힌다 (방해 ↑)<br>차가 조금만 지나간다 ({P('전류 ↓')})</div></div>
<div class="y">헷갈리면 나눠 보기: 전류 = 전압 ÷ 방해<br>60V ÷ 20Ω = <b>3A</b> &nbsp;→&nbsp; 방해가 60Ω으로 커지면 60V ÷ 60Ω = <b>1A</b></div>
<h2>2. 주파수를 올리면 (= 더 빨리 흔들면)</h2>
<table><tr><th style="width:21%">부품</th><th>천천히 흔들 때</th><th>빨리 흔들 때</th><th style="width:17%">방해</th><th style="width:17%">전류</th></tr>
{row(cart,'코일','천천히 밀고<br>당기면 쉽다','빨리 밀고<br>당기면 힘들다',U,D)}
{row(tank,'커패시터','물이 꽤 차서<br>더 붓기 힘들다','찰 틈이 없어서<br>술술 들어간다',D,U)}
{row(road,'저항','울퉁불퉁한 길','그래도 똑같이<br>울퉁불퉁한 길','<b>그대로</b>','<b>그대로</b>')}</table>
<div>외우는 법: <b>코일만 외운다.</b> 코일은 방해 ↑, 전류 ↓. 커패시터는 전부 반대. </div>
<h2>3. 면접에서는 이렇게</h2>
<div class="y">Q. 교류 전원에 코일을 연결하고 주파수를 높이면 인덕턴스는? (2025 기출)<br>
<b>"인덕턴스는 {P('변하지 않습니다')}. 대신 유도 리액턴스가 {P('커져서')}, 전압이 같다면 전류는 {P('작아집니다')}."</b></div>
<div class="ln">가리고 써 보기:</div>
<footer>1/2</footer></div>'''
rw=lambda a,b,c:f'<tr><td class="l">{a}</td><td class="l">{b}</td><td class="l">{c}</td></tr>'
p2=f'''<div class="pg"><h1>비전공자는 실제로 뭘 받았을까?</h1>
<div>우리가 모은 인천대 후기 중 <b>비전공자에 가까운 글 5개</b>.</div>
<table style="font-size:17.5px"><tr><th style="width:25%">누구</th><th style="width:36%">전공 질문</th><th>인성 질문</th></tr>
{rw('<b>경영 → 전자, 합격</b>','전기자기학 아나 · sin, cos, log 미분 · 벡터 · 맥스웰 · 프로그래밍','지원동기 · 수업 따라올 수 있나 · 마지막 말')}
{rw('경영 → 전자 (2025)','확률과 통계 공식','전공 바꾼 이유 · 수학 배운 적 있나')}
{rw('학점은행 컴공, 합격','키르히호프 <b>하나만</b>','지원동기 · 기억나는 수업 · 경험 · 계획 · 포부')}
{rw('비전공 학사편입 (2025 전후)',P('코일 + 주파수')+' · 포인터 · 고등학교 확통 공식','수업 따라올 수 있나 · 군대')}
{rw('수학 과목이 없던 전공 (2025)','회로 설명 뒤 '+P('주파수가 변하면?')+' · 프로그래밍','수학 없이 따라올 수 있나')}</table>
<div style="font-size:16.5px;color:#555">아래 두 글은 같은 사람일 수도 있음. 글이 5개뿐이라 "이만큼은 나왔다"까지만 믿기.</div>
<h2>그래서 어디까지 할까?</h2>
<table style="font-size:17.5px"><tr><th style="width:25%">깊이</th><th>무엇</th></tr>

<tr><td class="l">{P('말이 술술 나오게')}</td><td class="l"><b>인성</b>: 지원동기, 수업 따라올 수 있나, 기억나는 수업, 마지막 말<br><b>전공</b>: 키르히호프, sin·cos·log 미분, 코일 + 주파수, 맥스웰 한 줄씩, 프로그래밍</td></tr>
<tr><td class="l">{B('한두 문장만')}</td><td class="l">R·L·C 특징, 테브난, 임피던스, 선형회로와 중첩<br>(전공자 글이거나 누가 받았는지 모르는 질문)</td></tr>
<tr><td class="l"><b>안 해도 됨</b></td><td class="l">임피던스 합치는 계산, 병렬에서 빼는 계산, 노튼 회로 계산<br>(우리가 모은 비전공자 글에는 없었음)</td></tr></table>
<h2>점수로 봐도</h2>
<div class="y">태도·의사표현 20 + 적합성·발전가능성 30 = <b>50점</b> &nbsp;/&nbsp; 전공지식 = <b>30점</b><br>전공은 <b>정의 한 줄 + 방향(커진다, 작아진다)</b>까지면 되고, 남는 힘은 인성으로!</div>
<footer>2/2</footer></div>'''
open('x.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><style>{css}</style>{p1}{p2}')

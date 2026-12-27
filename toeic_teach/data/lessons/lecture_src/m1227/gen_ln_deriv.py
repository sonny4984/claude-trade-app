import math
exec(open('fq.py').read().split("def lane(k)")[0])
css=open('fq.py').read().split("css='''")[1].split("'''")[0]
R,Bl='#d6336c','#2b7bd6'
def t(x,y,s,sz=20,c='#1c1c1c',a='middle',b=400):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" stroke="none" text-anchor="{a}" font-weight="{b}">{s}</text>'
X=lambda v:60+v*58;Y=lambda v:185-v*62
def graph():
    s='<svg viewBox="0 0 700 262" width="670" style="display:block;margin:0 auto"><g fill="none" stroke="#222" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
    s+=f'<path d="M30 {Y(0)}H680M672 {Y(0)-6}l9 6l-9 6M{X(0)} 250V14M{X(0)-6} 22l6-9l6 9"/>'+t(690,Y(0)+24,'x',21)+t(X(0)+26,24,'ln x',21,Bl,b=700)
    pts=[(.36+i*.08) for i in range(125)]
    s+='<path d="M'+' L'.join(f'{X(v):.1f} {Y(math.log(v)):.1f}' for v in pts if v<=10.3)+f'" stroke="{Bl}" stroke-width="4"/>'
    for v,w,l in((1,.45,'1'),(2,.62,'1/2'),(5,1.25,'1/5'),(10,1.0,'1/10')):
        y=math.log(v)
        s+=f'<path d="M{X(v-w)} {Y(y-w/v)}L{X(v+w*(.35 if v==10 else 1))} {Y(y+w/v*(.35 if v==10 else 1))}" stroke="{R}" stroke-width="4.5"/><circle cx="{X(v)}" cy="{Y(y)}" r="6" fill="{R}" stroke="#fff"/><path d="M{X(v)} {Y(0)-5}v10"/>'+t(X(v),Y(0)+27,str(v),20)
        s+=t(X(v)+(-14 if v==1 else -8),Y(y)-(26 if v==1 else 20 if v==2 else 18),'기울기 '+l,19,R,'end' if v in(1,2) else 'middle',700) if v not in(1,) else t(X(1)+12,Y(0)+52,'기울기 1',19,R,'start',700)
    return s+t(X(2.75),Y(0)+52,'어릴 때: 쑥쑥 큰다',19,'#555','start')+t(X(6.3),Y(1.05),'나이 들수록: 조금씩만 큰다',19,'#555','start')+'</g></svg>'
f=lambda a,b:f'<span style="display:inline-block;vertical-align:middle;text-align:center;line-height:1.1"><span style="display:block;border-bottom:1.6px solid #222;padding:0 5px">{a}</span><span style="display:block;padding:0 5px">{b}</span></span>'
p1=f'''<div class="pg"><h1>로그 미분: ln x를 미분하면?</h1>
<h2>1. 로그가 뭐였지? "몇 번 곱했어?"</h2>
<table><tr><th>질문</th><th>답</th><th>로그로 쓰면</th></tr>
<tr><td>2를 몇 번 곱해야 8이 돼? (2 × 2 × 2)</td><td><b>3번</b></td><td>log<sub>2</sub> 8 = 3</td></tr>
<tr><td>10을 몇 번 곱해야 100이 돼? (10 × 10)</td><td><b>2번</b></td><td>log<sub>10</sub> 100 = 2</td></tr>
<tr><td><b>e</b>를 몇 번 곱해야 x가 돼?</td><td>ln x번</td><td>{B('ln x')} &nbsp;(자연로그)</td></tr></table>
<div>e는 2.718…이라는 <b>그냥 숫자</b>야. 원주율 π = 3.14…처럼 이름이 붙은 수. ln은 "밑이 e인 로그"의 줄임말이고.</div>
<h2>2. ln x 그래프는 키 크는 그래프</h2>
{graph()}
<div class="y">미분 = <b>그 순간의 기울기</b> = 그때 얼마나 빨리 크고 있나<br>x가 커질수록 그래프가 눕는다 → 기울기가 {P('작아진다')}</div>
<h2>3. 기울기만 모아 보면</h2>
<table><tr><th>x</th><td>1</td><td>2</td><td>5</td><td>10</td><td>x</td></tr><tr><th>기울기</th><td>1</td><td>{f(1,2)}</td><td>{f(1,5)}</td><td>{f(1,10)}</td><td>{P('1/x')}</td></tr></table>
<div style="text-align:center;font-size:23px"><b>x분의 1.</b> 그래서 ln x를 미분하면 {P('1/x')}</div>
<footer>1/2</footer></div>'''
g=lambda v:(math.log(v+.01)-math.log(v))/.01
print([round(math.log(v),4) for v in(1,1.01,2,2.01,10,10.01)],[round(g(v),4) for v in(1,2,10)])
rr=lambda v,fr:f'<tr><td>{v} → {v+.01:.2f}</td><td>{math.log(v):.4f} → {math.log(v+.01):.4f}</td><td>{math.log(v+.01)-math.log(v):.4f} ÷ 0.01</td><td><b>약 {g(v):.2f}</b></td><td>{fr}</td></tr>'
p2=f'''<div class="pg"><h1>진짜 1/x인지 숫자로 확인하기</h1>
<div>어제 쓴 미분의 정의 그대로야. <b>[나중 − 처음] ÷ h</b>, 그리고 h를 아주 작게. 여기서는 h = 0.01.</div>
<table><tr><th>x를 조금 늘리면</th><th>ln x 값 (계산기)</th><th>나중 − 처음</th><th>기울기</th><th>1/x</th></tr>{rr(1,'1')}{rr(2,'0.5')}{rr(10,'0.1')}</table>
<div>딱 맞지? 증명은 몰라도 돼. 이 표는 "왜 믿어도 되나"만 보여 주는 거야.</div>
<h2>세 개를 한 번에</h2>
<table style="font-size:21px"><tr><th>원래</th><th>미분하면</th><th>외우는 법</th></tr>
<tr><td>sin x</td><td>cos x</td><td>사인 → 코사인, 그대로</td></tr>
<tr><td>cos x</td><td>{P('−')} sin x</td><td>코사인은 {P('마이너스')}가 붙는다</td></tr>
<tr><td>ln x</td><td>{P('1/x')}</td><td>x가 커질수록 작아진다</td></tr></table>
<h2>면접에서는 이렇게</h2>
<div class="y">Q. sin, cos, log를 미분하면 뭐가 되나요? (2025 기출, 경영 → 전자 합격자도 받음)<br>
<b>"사인을 미분하면 {P('코사인')}, 코사인을 미분하면 {P('마이너스 사인')}입니다. 자연로그 x를 미분하면 {P('x분의 1')}입니다."</b></div>
<div style="font-size:17.5px;color:#444">꼬리 "ln이 아니라 log₁₀이면요?" → 1/x에 <b>1/(ln 10)</b>이 더 곱해진다. (이건 여유 있을 때만)</div>
<h2>가리고 풀어 보기</h2>
<div class="ln">① x = 4일 때 ln x의 기울기는?</div><div class="ln">② 기울기가 1/100이 되는 x는?</div><div class="ln">③ 코사인을 미분하면?</div><div class="ln">④ ln x를 미분하면? 말로 읽으면?</div>
<footer>2/2</footer></div>'''
open('x.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><style>{css}</style>{p1}{p2}')

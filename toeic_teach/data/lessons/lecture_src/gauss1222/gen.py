import math
def arrow(x1,y1,x2,y2,c='#d22'):
    a=math.atan2(y2-y1,x2-x1);p=[(x2,y2)]+[(x2-9*math.cos(a+s),y2-9*math.sin(a+s)) for s in(.45,-.45)]
    return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{c}" stroke-width="2.4"/><polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in p)}" fill="{c}"/>'
def burst(cx,cy,n,r0,r1):return ''.join(arrow(cx+r0*math.cos(t),cy+r0*math.sin(t),cx+r1*math.cos(t),cy+r1*math.sin(t)) for t in [2*math.pi*(k+.5)/n for k in range(n)])
def ball(cx,cy,r):return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#e8f0ff" fill-opacity=".55" stroke="#2a6bd4" stroke-width="2.4" stroke-dasharray="7 5"/>'
def q(cx,cy,r,t):return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#d22"/><text x="{cx}" y="{cy+6}" text-anchor="middle" font-size="17" fill="#fff">{t}</text>'
def cap(x,a,b):return f'<text x="{x}" y="212" text-anchor="middle" font-size="15" fill="#123">{a}</text><text x="{x}" y="233" text-anchor="middle" font-size="13" fill="#555">{b}</text>'
s='<svg viewBox="0 0 690 245" width="100%">'
s+=ball(115,100,56)+burst(115,100,4,15,90)+q(115,100,14,'+')+cap(115,'① 전하가 안에 있음','4개가 뚫고 나감')
s+=ball(345,100,56)+burst(345,100,8,20,90)+q(345,100,18,'++')+cap(345,'② 전하가 2배','8개가 뚫고 나감 (2배)')
s+=ball(575,100,56)+''.join(arrow(487,y,663,y) for y in(72,100,128))+cap(575,'③ 안에 전하가 없음','3개 들어오고 3개 나감 = 0')
s+='</svg>'
open('body.html','w').write(f'''<div class="page"><h1>맥스웰 1번 식: 전기장의 가우스 법칙</h1>
<div class="sub">12/22 · 식 없이 그림으로만 · 정식으로는 12/27에 배움</div>
<div class="box"><b>한 문장</b>: 풍선을 뚫고 나가는 전기장의 양을 보면, 풍선 <b>안에 전하가 얼마나 있는지</b> 알 수 있다.</div>
<h2>🏠 비유: 스프링클러와 그물</h2>
<div style="font-size:14.5px;line-height:1.65">스프링클러를 그물로 완전히 감싸면, 그물을 뚫고 나가는 물의 양은 <b>스프링클러가 내뿜는 양</b>과 똑같아.<br>
그물이 크든 작든, 동그랗든 네모나든 상관없어. 물은 어차피 다 뚫고 나가니까.</div>
<table class="tl" style="margin-top:8px"><tr><th>비유</th><th>정식 용어</th><th>뜻</th></tr>
<tr><td>스프링클러</td><td><b>전하</b></td><td style="text-align:left">전기를 띤 것. 전기장을 만들어 냄</td></tr>
<tr><td>뿜는 물</td><td><b>전기장</b></td><td style="text-align:left">전하 주위에서 전기적인 힘이 미치는 공간 (그림에서는 빨간 화살표)</td></tr>
<tr><td>그물</td><td><b>폐곡면</b></td><td style="text-align:left">빈틈없이 닫힌 면. 풍선이라고 생각하면 됨</td></tr></table>
<h2>그림으로 보기 (파란 점선 = 풍선, 빨간 화살표 = 전기장)</h2>{s}
<h2>🎙️ 면접에서는 두 문장이면 돼</h2>
<div class="ans" style="font-size:14.5px;line-height:1.6">전기장의 가우스 법칙은 닫힌 면을 통과해 나가는 전기장의 총량이 그 안에 있는 전하의 양에 비례한다는 법칙입니다. 즉, 전하가 전기장을 만든다는 뜻입니다.</div>
<h2>맥스웰 4개 중 지금 내 위치</h2>
<table class="tl"><tr><th style="width:12%">번호</th><th>한 줄</th><th style="width:24%">상태</th></tr>
<tr><td>1</td><td style="text-align:left">전하가 전기장을 만든다</td><td><b>이 카드</b></td></tr>
<tr><td>2</td><td style="text-align:left">자석의 N극과 S극은 따로 떼어낼 수 없다</td><td>12/27</td></tr>
<tr><td>3</td><td style="text-align:left">변하는 자기장이 전기장을 만든다 (패러데이 = 발전기)</td><td><b>오늘 이미 함 ✓</b></td></tr>
<tr><td>4</td><td style="text-align:left">전류와 변하는 전기장이 자기장을 만든다</td><td>12/27</td></tr></table>
<div class="foot">gauss_1222 · 1/1</div></div>''')

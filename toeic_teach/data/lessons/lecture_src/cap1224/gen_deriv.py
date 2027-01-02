import math
f='font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif"'
# left: y=x^2 with secant/tangent, x in[0,2.3]
X=lambda x:90+x*180
Y=lambda y:520-y*78
cur='M'+' L'.join(f'{X(i/40):.1f} {Y((i/40)**2):.1f}' for i in range(0,93))
h=1.0
s=f'''<path d="M90 540V90M70 520H540" stroke="#333" stroke-width="3"/><path d="{cur}" fill="none" stroke="#111" stroke-width="5"/>
<path d="M{X(.6)} {Y(-.2)}L{X(2.2)} {Y(4.6)}" stroke="#1d5fd1" stroke-width="5"/>
<path d="M{X(.5)} {Y(0)}L{X(2.4)} {Y(3.8)}" stroke="#d62828" stroke-width="5"/>
<path d="M{X(1)} {Y(1)}H{X(2)}V{Y(4)}" fill="none" stroke="#0a8f3c" stroke-width="4" stroke-dasharray="9 7"/>
<circle cx="{X(1)}" cy="{Y(1)}" r="9"/><circle cx="{X(2)}" cy="{Y(4)}" r="9"/>
<text x="{X(1.5)}" y="{Y(1)+32}" font-size="25" fill="#0a8f3c" text-anchor="middle">가로 h</text>
<text x="{X(2)+14}" y="{Y(2.2)}" font-size="23" fill="#0a8f3c">세로</text><text x="{X(2)+14}" y="{Y(2.2)+30}" font-size="23" fill="#0a8f3c">f(x+h)−f(x)</text>
<text x="{X(1)}" y="550" font-size="24" text-anchor="middle">x</text><text x="{X(2)}" y="550" font-size="24" text-anchor="middle">x+h</text>
<text x="115" y="140" font-size="21" fill="#1d5fd1">파란 선: 두 점의 기울기 (평균)</text><text x="115" y="176" font-size="21" fill="#d62828">빨간 선: h → 0일 때 기울기 (순간)</text>'''
U=lambda t:680+t*70
g=lambda t:math.exp(-((t-3.6)/1.5)**2)
V=lambda y:520-y*300
c2='M'+' L'.join(f'{U(i/20):.1f} {V(g(i/20)):.1f}' for i in range(0,127))
t0=3.6-1.5/math.sqrt(2);y0=g(t0);sl=2*(3.6-t0)/2.25*y0
s+=f'''<path d="M680 540V90M660 520H1140" stroke="#333" stroke-width="3"/><path d="{c2}" fill="none" stroke="#111" stroke-width="5"/>
<path d="M{U(t0-.75)} {V(y0-.75*sl)}L{U(t0+.75)} {V(y0+.75*sl)}" stroke="#d62828" stroke-width="6"/><circle cx="{U(t0)}" cy="{V(y0)}" r="9"/>
<path d="M{U(2.6)} {V(1)}H{U(4.6)}" stroke="#0a8f3c" stroke-width="6"/><circle cx="{U(3.6)}" cy="{V(1)}" r="9"/>
<text x="{U(3.6)}" y="{V(1)-52}" font-size="25" fill="#0a8f3c" text-anchor="middle">꼭대기: 긴장도 최대</text><text x="{U(3.6)}" y="{V(1)-20}" font-size="25" fill="#0a8f3c" text-anchor="middle">미분값 = 0</text>
<text x="{U(t0)-32}" y="{V(y0)-22}" font-size="23" fill="#d62828" text-anchor="end">가장 가파름</text><text x="{U(t0)-32}" y="{V(y0)+8}" font-size="23" fill="#d62828" text-anchor="end">미분값 최대</text>
<text x="700" y="110" font-size="22">긴장도</text><text x="1130" y="552" font-size="22" text-anchor="end">시간</text>'''
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="740" {f} fill="#111"><rect width="1160" height="740" fill="#fff"/><rect width="1160" height="60" fill="#17406d"/><text x="30" y="41" font-size="28" fill="#fff" font-weight="700">미분의 정의 (기출 2020·2025)</text><text x="680" y="41" font-size="28" fill="#fff" font-weight="700">네 예시: 긴장도 그래프</text>
<path d="M620 60V580" stroke="#bbb" stroke-width="2" stroke-dasharray="8 8"/>{s}
<rect x="40" y="590" width="1080" height="125" fill="#fff7e0" stroke="#e0a800" stroke-width="3"/>
<text x="75" y="664" font-size="38" font-weight="700">f ′(x) =</text><text x="235" y="657" font-size="38">lim</text><text x="235" y="693" font-size="24">h → 0</text>
<text x="450" y="645" font-size="33" text-anchor="middle">f(x+h) − f(x)</text><path d="M330 659H570" stroke="#111" stroke-width="4"/><text x="450" y="699" font-size="33" text-anchor="middle">h</text>
<text x="640" y="645" font-size="28">← 세로 변화량</text><text x="640" y="697" font-size="28">← 가로 변화량</text></svg>'''
open('x.html','w').write(f'<body style="margin:0">{svg}')

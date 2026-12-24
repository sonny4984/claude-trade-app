import math
def t(x,y,s,sz=26,c='#111',a='start',b=400):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{b}">{s}</text>'
R,B,GR,OR='#d62828','#1d5fd1','#0a8f3c','#e07b00'
f='font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif"'
def bar(x,s):return f'<rect x="{x}" width="570" height="58" fill="#17406d"/>'+t(x+24,39,s,27,'#fff',b=700)
s=bar(0,'ln x: 갈수록 완만해진다')+bar(590,'sin x: 꼭대기에서 평평하다')
X=lambda x:70+x*88
Y=lambda y:380-y*105
s+=f'<path d="M70 520V90M50 380H555" stroke="#333" stroke-width="3"/>'
s+='<path d="M'+' L'.join(f'{X(i/40):.1f} {Y(math.log(i/40)):.1f}' for i in range(11,216))+'" fill="none" stroke="#111" stroke-width="5"/>'
for x,c,l,dx,dy in [(1,R,'x=1, 기울기 1',22,28),(2,OR,'x=2, 기울기 1/2',14,42),(4,GR,'x=4, 기울기 1/4',-70,46)]:
    d=.62 if x==1 else .8
    s+=f'<path d="M{X(x-d)} {Y(math.log(x)-d/x)}L{X(x+d)} {Y(math.log(x)+d/x)}" stroke="{c}" stroke-width="6"/><circle cx="{X(x)}" cy="{Y(math.log(x))}" r="8"/>'+t(X(x)+dx,Y(math.log(x))+dy,l,23,c,b=700)
U=lambda d:660+d*1.25
V=lambda y:300-y*150
s+=f'<path d="M660 520V90M640 300H1140" stroke="#333" stroke-width="3"/>'
s+='<path d="M'+' L'.join(f'{U(d):.1f} {V(math.sin(math.radians(d))):.1f}' for d in range(0,361,4))+'" fill="none" stroke="#111" stroke-width="5"/>'
s+=f'<path d="M{U(40)} {V(1)}H{U(140)}" stroke="{GR}" stroke-width="6"/><circle cx="{U(90)}" cy="{V(1)}" r="9"/>'+t(U(90)+40,V(1)-22,'꼭대기 90°: 기울기 ?',25,GR,'middle',700)+t(U(90),332,'90°',22,a='middle')+t(U(180)+32,286,'180°',22,a='middle')+t(U(360)-10,286,'360°',22,a='middle')
s+='<rect x="20" y="545" width="530" height="80" rx="10" fill="#fff3e0"/><rect x="610" y="545" width="530" height="80" rx="10" fill="#e9f7ee"/>'+t(285,597,'(ln x)′ = 1/x',36,OR,'middle',700)+t(875,597,'(sin x)′ = cos x',36,GR,'middle',700)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="645" {f} fill="#111"><rect width="1160" height="645" fill="#fff"/><path d="M580 58V640" stroke="#bbb" stroke-width="2"/>{s}</svg>'''
open('x.html','w').write(f'<body style="margin:0">{svg}')

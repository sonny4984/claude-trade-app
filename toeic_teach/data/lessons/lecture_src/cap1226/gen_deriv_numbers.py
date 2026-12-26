def t(x,y,s,sz=26,c='#111',a='start',b=400):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{b}">{s}</text>'
R,B,GR,OR='#d62828','#1d5fd1','#0a8f3c','#c96a00'
X=lambda x:90+(x-2)*190
Y=lambda y:470-(y-3)*25
s='<rect width="1160" height="58" fill="#17406d"/>'+t(24,39,'y = x², x = 3에서 순간의 기울기: h를 점점 줄여 보기',27,'#fff',b=700)
s+='<path d="M70 490H520M90 510V80" stroke="#333" stroke-width="3"/>'
s+='<path d="M'+' L'.join(f'{X(2+i/20):.1f} {Y((2+i/20)**2):.1f}' for i in range(0,45))+'" fill="none" stroke="#111" stroke-width="5"/>'
s+=f'<path d="M{X(3)} {Y(9)}H{X(4)}" stroke="{B}" stroke-width="5"/><path d="M{X(4)} {Y(9)}V{Y(16)}" stroke="{R}" stroke-width="5"/><path d="M{X(3)} {Y(9)}L{X(4)} {Y(16)}" stroke="{OR}" stroke-width="5" stroke-dasharray="12 8"/>'
for x in (3,4):s+=f'<circle cx="{X(x)}" cy="{Y(x*x)}" r="9"/>'
s+=t(X(3)-16,Y(9)-10,'처음 (3, 9)',24,a='end',b=700)+t(X(4)-18,Y(16)-4,'나중 (4, 16)',24,a='end',b=700)
s+=t((X(3)+X(4))/2,Y(9)+34,'가로 h = 1',24,B,'middle',700)+t(X(4)+12,Y(12.3),'세로',24,R,b=700)+t(X(4)+12,Y(12.3)+30,'7',30,R,b=700)
s+=t(290,560,'기울기 = 세로 ÷ 가로 = 7 ÷ 1 = 7',26,OR,'middle',700)
x0=590
s+=t(x0,112,'h',24,B,b=700)+t(x0+85,112,'나중 − 처음 (세로)',24,R,b=700)+t(x0+375,112,'÷ h = 기울기',24,OR,b=700)+f'<path d="M{x0-10} 128H1140" stroke="#999" stroke-width="2"/>'
for i,(h,a,g) in enumerate([('1','4² − 9 = 16 − 9 = 7','7'),('0.1','3.1² − 9 = 0.61','6.1'),('0.01','3.01² − 9 = 0.0601','6.01')]):
    y=180+i*70;s+=t(x0,y,h,28,B,b=700)+t(x0+85,y,a,26)+t(x0+430,y,g,32,OR,b=700)
s+=t(x0,395,'0에 아주 가까이',26,B,b=700)+t(x0+290,395,'→',30)+f'<rect x="{x0+390}" y="352" width="110" height="60" rx="8" fill="#fff" stroke="{GR}" stroke-width="4"/>'+t(x0+445,394,'?',34,GR,'middle',700)
s+=f'<rect x="{x0-10}" y="450" width="560" height="130" rx="10" fill="#e9f7ee"/>'+t(x0+12,495,'가로를 0에 가깝게 줄일 때',25)+t(x0+12,533,'기울기가 다가가는 값 = 미분값',27,GR,b=700)+t(x0+12,566,'식으로: [ f(3+h) − f(3) ] ÷ h, h → 0',22,'#444')
open('x.html','w').write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1160" height="600" font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif" fill="#111"><rect width="1160" height="600" fill="#fff"/><path d="M570 58V600" stroke="#ccc" stroke-width="2"/>{s}</svg>')

import math
def t(x,y,s,sz=26,c='#111',a='start',b=400):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{b}">{s}</text>'
R,B,GR,OR='#d62828','#1d5fd1','#0a8f3c','#c96a00'
def wave(x,y,n):return '<path d="M'+' L'.join(f'{x+i} {y-34*math.sin(2*math.pi*n*i/200):.1f}' for i in range(201))+f'" fill="none" stroke="{OR}" stroke-width="5"/><path d="M{x} {y}H{x+200}" stroke="#aaa" stroke-width="2"/>'
def bar(x,y,w,c):return f'<rect x="{x}" y="{y}" width="260" height="26" rx="6" fill="#eee"/><rect x="{x}" y="{y}" width="{w}" height="26" rx="6" fill="{c}"/>'
def tank(x,y,f):return f'<rect x="{x}" y="{y+100-f}" width="90" height="{f}" fill="#9dc6f3"/><path d="M{x} {y}V{y+100}H{x+90}V{y}" fill="none" stroke="#111" stroke-width="6"/>'
s='<rect width="1160" height="58" fill="#17406d"/>'+t(24,39,'코일과 커패시터: 주파수를 올리면 왜 반대로 될까?',27,'#fff',b=700)
s+=t(130,105,'전류의 모양',25,OR,'middle',700)+t(480,105,'코일: 변화를 막는다',27,R,'middle',700)+t(910,105,'커패시터: 전하를 쌓는다',27,B,'middle',700)
s+='<path d="M20 125H1140M20 355H1140M20 590H1140M265 75V590M695 75V590" stroke="#bbb" stroke-width="2"/>'
for y0,n,lab in ((125,1,'주파수 낮음'),(355,4,'주파수 높음')):
    s+=t(130,y0+45,lab,25,b=700,a='middle')+wave(30,y0+115,n)
    lo=n==1
    s+=t(290,y0+45,'전류가 천천히 변함' if lo else '전류가 아주 빨리 변함',25)
    s+=t(290,y0+82,'→ 자기장도 천천히 변함' if lo else '→ 자기장도 빨리 변함',25)
    s+=t(290,y0+119,'→ 막는 전압이 작음' if lo else '→ 막는 전압이 큼',25,R,b=700)
    s+=t(290,y0+185,'방해',24,b=700)+bar(350,y0+165,60 if lo else 240,R)
    s+=tank(720,y0+30,88 if lo else 28)
    s+=t(835,y0+45,'한 방향으로 오래 흐름' if lo else '금방 방향이 바뀜',25)
    s+=t(835,y0+82,'→ 많이 쌓임' if lo else '→ 조금만 쌓임',25)
    s+=t(835,y0+119,'→ 밀어내는 힘이 큼' if lo else '→ 밀어내는 힘이 작음',25,B,b=700)
    s+=t(720,y0+185,'방해',24,b=700)+bar(780,y0+165,240 if lo else 60,B)
s+='<rect x="20" y="608" width="1120" height="76" rx="10" fill="#e9f7ee"/>'+t(580,656,'코일은 빠른 변화를 싫어하고, 커패시터는 꽉 차는 것을 싫어한다',27,GR,'middle',700)
open('x.html','w').write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1160" height="700" font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif" fill="#111"><rect width="1160" height="700" fill="#fff"/>{s}</svg>')

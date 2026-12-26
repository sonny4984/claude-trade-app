R,B,G='#d62828','#1d5fd1','#777'
def zz(x,y,n,l):
    return f'<path d="M{x-45} {y}l8 -14 15 28 15 -28 15 28 15 -28 15 28 7 -14" fill="none" stroke="#111" stroke-width="5"/><text x="{x}" y="{y-30}" font-size="26" text-anchor="middle">{l}</text>'
def zv(x,y,l):
    return f'<path d="M{x} {y-45}l14 8 -28 15 28 15 -28 15 28 15 -28 15 14 7" fill="none" stroke="#111" stroke-width="5"/><text x="{x+28}" y="{y+9}" font-size="26">{l}</text>'

GR='#0a8f3c';OR='#e07b00'
def w(d,c):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="7"/>'
def t(x,y,s,sz=26,c='#111',a='start',b=400):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{b}">{s}</text>'
def term(x,y,l):return f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="#111" stroke-width="4"/>'+t(x+16,y+9,l,26)
def bat(x,m,l):return f'<path d="M{x-30} {m-14}h60" stroke="#111" stroke-width="6"/><path d="M{x-16} {m+14}h32" stroke="#111" stroke-width="10"/>'+t(x+38,m+9,l)
def cs(x,m):return f'<circle cx="{x}" cy="{m}" r="32" fill="#fff" stroke="#111" stroke-width="5"/><path d="M{x} {m+18}V{m-6}" stroke="#111" stroke-width="5"/><path d="M{x} {m-22}l-10 18h20z"/>'+t(x+40,m+9,'3A')

P='#8a2be2'
def ah(x,y,r,c):return f'<path d="M0 -12L18 0L0 12z" fill="{c}" transform="translate({x} {y}) rotate({r})"/>'
def ln(x1,y1,x2,y2,c):return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="6"/>'
f='font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif"'
def bar(x,s):return f'<rect x="{x}" width="570" height="58" fill="#17406d"/>'+t(x+24,39,s,27,'#fff',b=700)
s=bar(0,'직렬: 전압이 더해진다')+bar(590,'병렬: 전류가 더해진다')
# series
L,T,D,Q=80,170,390,460;m=280
s+=w(f'M{L} {m-14}V{T}H125',R)+zz(170,T,0,'')+w(f'M215 {T}H315',B)+zz(360,T,0,'')+w(f'M405 {T}H{Q}V{D}H{L}V{m+14}',G)
s+=bat(L,m,'8V')+t(170,T-28,'4Ω',26,a='middle')+t(360,T-28,'4Ω',26,a='middle')+t(170,T+52,'4V',30,R,'middle',700)+t(360,T+52,'4V',30,R,'middle',700)+t(265,T+52,'+',30,R,'middle',700)
s+=ln(260,350,350,350,OR)+ah(255,350,180,OR)+t(300,330,'전류 1A',25,OR,'middle')
# parallel
L,T,D,M,Q=670,130,390,860,1030;m=260
s+=w(f'M{L} {m-14}V{T}H{Q}V{m-45}',R)+w(f'M{M} {T}V{m-45}',R)+w(f'M{L} {m+14}V{D}H{Q}V{m+45}',G)+w(f'M{M} {m+45}V{D}',G)+bat(L,m,'8V')+zv(M,m,'4Ω')+zv(Q,m,'4Ω')
s+=ln(M-30,160,M-30,200,OR)+ah(M-30,200,90,OR)+t(M-44,192,'2A',30,OR,'end',700)+ln(Q-30,160,Q-30,200,OR)+ah(Q-30,200,90,OR)+t(Q-44,192,'2A',30,OR,'end',700)+t((M+Q)//2-12,m+75,'+',34,OR,'middle',700)
s+=t(850,425,'각 저항에 똑같이 8V',25,R,'middle')
def box(x,c,a):return f'<rect x="{x}" y="450" width="530" height="225" rx="10" fill="{c}"/>'+''.join(t(x+24,492+i*46,l,sz,col,b=bb) for i,(l,sz,col,bb) in enumerate(a))
s+=box(20,'#fdeeee',[('전체 전압 = 4V + 4V = 8V',26,R,700),('전체 전류 = 1A (그대로)',26,'#111',400),('총저항 = 전체 전압 ÷ 전체 전류',26,'#111',400),('= 8 ÷ 1 = 8Ω',32,'#111',700)])
s+=box(610,'#fff3e0',[('전체 전압 = 8V (그대로)',26,'#111',400),('전체 전류 = 2A + 2A = 4A',26,OR,700),('총저항 = 전체 전압 ÷ 전체 전류',26,'#111',400),('= 8 ÷ 4 = 2Ω',32,'#111',700)])
s+=t(580,722,'식은 똑같다: 총저항 = 전체 전압 ÷ 전체 전류. 더해지는 것만 다르다!',28,'#17406d','middle',700)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="750" {f} fill="#111"><rect width="1160" height="750" fill="#fff"/><path d="M580 58V680" stroke="#bbb" stroke-width="2"/>{s}</svg>'''
open('x.html','w').write(f'<body style="margin:0">{svg}')

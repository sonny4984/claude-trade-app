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

def orig(ox,oy,V,r1,r2,rl):
    T,D=oy+80,oy+280;L,M,A,Q=ox+50,ox+255,ox+335,ox+430;m=(T+D)//2
    return w(f'M{L} {m-14}V{T}H{ox+103}',R)+w(f'M{L} {m+14}V{D}H{Q}V{m+45}',G)+bat(L,m,V)+zz(ox+148,T,0,r1)+w(f'M{ox+193} {T}H{Q}V{m-45}',B)+w(f'M{M} {T}V{m-45}',B)+w(f'M{M} {m+45}V{D}',G)+zv(M,m,r2)+zv(Q,m,rl)+term(A,T,'')+term(A,D,'')+t(A,T-18,'a',26,a='middle')+t(A,D+36,'b',26,a='middle')+t(Q+28,m+40,'(부하)',22,'#555')
def eqT(ox,oy,rl):
    T,D=oy+80,oy+280;L,A,Q=ox+50,ox+335,ox+430;m=(T+D)//2
    return w(f'M{L} {m-14}V{T}H{ox+123}',R)+w(f'M{L} {m+14}V{D}H{Q}V{m+45}',G)+bat(L,m,'Vth = ?')+zz(ox+168,T,0,'Rth = ?')+w(f'M{ox+213} {T}H{Q}V{m-45}',B)+zv(Q,m,rl)+term(A,T,'')+term(A,D,'')+t(A,T-18,'a',26,a='middle')+t(A,D+36,'b',26,a='middle')+t(Q-30,m+9,'I = ?',26,OR,'end',700)
def eqN(ox,oy,rl):
    T,D=oy+80,oy+280;L,M,A,Q=ox+50,ox+205,ox+350,ox+430;m=(T+D)//2
    return w(f'M{L} {m-32}V{T}H{Q}V{m-45}',B)+w(f'M{L} {m+32}V{D}H{Q}V{m+45}',G)+w(f'M{M} {T}V{m-45}',B)+w(f'M{M} {m+45}V{D}',G)+cs(L,m).replace('3A','').replace('','')+t(L+40,m+9,'I<tspan font-size="18" dy="6">N</tspan><tspan dy="-6"> = ?</tspan>',26)+zv(M,m,'R<tspan font-size="18" dy="6">N</tspan><tspan dy="-6"> = ?</tspan>')+zv(Q,m,rl)+term(A,T,'')+term(A,D,'')+t(A,T-18,'a',26,a='middle')+t(A,D+36,'b',26,a='middle')+t(Q-30,m+9,'I = ?',26,OR,'end',700)
f='font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif"'
def bar(x,s):return f'<rect x="{x}" width="570" height="60" fill="#17406d"/>'+t(x+24,41,s,27,'#fff',b=700)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="860" {f} fill="#111"><rect width="1160" height="860" fill="#fff"/>{bar(0,'문제 1. 테브난으로 바꾸기')}{bar(590,'문제 2. 노튼으로 바꾸기')}
{t(24,108,'■ 원래 회로',25,b=700)}{t(614,108,'■ 원래 회로',25,b=700)}
{orig(30,100,'12V','3Ω','6Ω','2Ω')}{orig(620,100,'20V','4Ω','4Ω','3Ω')}
<path d="M580 70V850" stroke="#bbb" stroke-width="2"/><path d="M0 445H1160" stroke="#bbb" stroke-width="2" stroke-dasharray="8 8"/>
{t(24,492,'■ 바꾼 회로 (? 3개 채우기)',25,b=700)}{t(614,492,'■ 바꾼 회로 (? 3개 채우기)',25,b=700)}
{eqT(30,490,'2Ω')}{eqN(620,490,'3Ω')}</svg>'''
open('x.html','w').write(f'<body style="margin:0">{svg}')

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
# panel1
def p1(ox,oy):
    T,D=oy+90,oy+290;L,M,Q=ox+60,ox+270,ox+430;m=(T+D)//2
    return t(ox,oy+18,'① 부하 4Ω을 떼고 a-b 전압 = Vth',27,b=700)+w(f'M{L} {m-14}V{T}H{ox+118}',R)+w(f'M{L} {m+14}V{D}H{Q}',G)+bat(L,m,'12V')+zz(ox+163,T,0,'2Ω')+w(f'M{ox+208} {T}H{Q}',B)+w(f'M{M} {T}V{m-32}',B)+w(f'M{M} {m+32}V{D}',G)+cs(M,m)+term(Q,T,'a')+term(Q,D,'b')+t(Q-6,m-6,'Vth',26,OR,'middle',700)+t(Q-6,m+28,'= 18V',26,OR,'middle',700)
def p2(ox,oy):
    T,D=oy+90,oy+290;L,M,Q=ox+60,ox+270,ox+430;m=(T+D)//2
    return t(ox,oy+18,'② 전원을 끄고 a-b에서 본 저항 = Rth',27,b=700)+w(f'M{ox+118} {T}H{L}V{D}H{Q}',G)+zz(ox+163,T,0,'2Ω')+w(f'M{ox+208} {T}H{Q}',B)+t(L+14,m+9,'전압원 ?',25,GR)+w(f'M{M} {T}V{T+42}',B)+w(f'M{M} {D-42}V{D}',G)+f'<circle cx="{M}" cy="{T+46}" r="7" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="{M}" cy="{D-46}" r="7" fill="#fff" stroke="#111" stroke-width="4"/>'+t(M,m+9,'전류원 ?',25,GR,'middle')+term(Q,T,'a')+term(Q,D,'b')+t(Q+4,m+9,'Rth = ?',27,OR,'middle',700)
def p3(ox,oy):
    T,D=oy+90,oy+290;L,Q=ox+60,ox+430;m=(T+D)//2
    return t(ox-10,oy+4,'③ 간단해진 회로에 4Ω을 다시 붙이기',27,b=700)+f'<rect x="{ox-10}" y="{T-68}" width="290" height="{D-T+92}" fill="#eef5ff" stroke="{B}" stroke-width="3" stroke-dasharray="10 7"/>'+w(f'M{L} {m-14}V{T}H{ox+118}',R)+w(f'M{L} {m+14}V{D}H{Q}V{m+45}',G)+bat(L,m,'Vth = 18V')+zz(ox+163,T,0,'Rth = ?')+w(f'M{ox+208} {T}H{Q}V{m-45}',B)+zv(Q,m,'4Ω')+term(ox+310,T,'')+term(ox+310,D,'')+t(ox+310,T-18,'a',26,a='middle')+t(ox+310,D+38,'b',26,a='middle')+f'<path d="M{Q-24} {m-40}V{m+22}" stroke="{OR}" stroke-width="6"/><path d="M{Q-24} {m+38}l-11 -18h22z" fill="{OR}"/>'+t(Q-44,m+9,'I = ?',27,OR,'end',700)
f='font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif"'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="820" {f} fill="#111"><rect width="1160" height="820" fill="#fff"/><rect width="1160" height="60" fill="#17406d"/><text x="30" y="41" font-size="28" fill="#fff" font-weight="700">테브난 정리: 아까 중첩으로 푼 회로를 테브난으로 다시</text>
{p1(50,100)}{p2(610,100)}<path d="M570 80V420M0 430H1160" stroke="#bbb" stroke-width="2"/>{p3(330,470)}</svg>'''
open('x.html','w').write(f'<body style="margin:0">{svg}')

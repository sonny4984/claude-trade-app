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

def base(ox,oy,on):
    T,D=oy,oy+200;L,M,A=ox+50,ox+265,ox+380;m=(T+D)//2
    s=zz(ox+148,T,0,'3Ω')+w(f'M{ox+193} {T}H{A}',B)+w(f'M{M} {T}V{m-45}',B)+w(f'M{M} {m+45}V{D}',G)+(zv(M,m,'6Ω') if on else zv(M,m,'')+t(M-26,m+9,'6Ω',26,a='end'))
    if on:s+=w(f'M{L} {m-14}V{T}H{ox+103}',R)+w(f'M{L} {m+14}V{D}H{A}',G)+bat(L,m,'12V')
    else:s+=w(f'M{ox+103} {T}H{L}V{D}H{A}',G)
    return s+term(A,T,'a')+term(A,D,'b')
def arr(d,x,y,r,c):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M0 -12L18 0L0 12z" fill="{c}" transform="translate({x} {y}) rotate({r})"/>'
f='font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif"'
def bar(y,s):return f'<rect y="{y}" width="1160" height="54" fill="#17406d"/>'+t(24,y+37,s,27,'#fff',b=700)
s=bar(0,'EXAMPLE 1단계. Vth: 부하를 떼고, 전원이 켜진 채로')
s+=base(40,140,1)+arr('M125 190H255V290H135',135,290,180,OR)
s+=t(520,130,'전류가 도는 길: 12V → 3Ω → 6Ω → 12V',26)+t(520,170,'한 줄로 이어지니까 직렬 = 9Ω ✓ (네가 한 것)',26,GR,b=700)+t(520,232,'Vth = 6Ω에 걸리는 전압',28)+t(520,282,'= 12 × 6 ÷ (3 + 6) = 8V',32,OR,b=700)
s+=bar(400,'EXAMPLE 2단계. Rth: 전원을 끄고, a에서 b로 걸어가 보기')
s+=base(40,540,0)
s+=arr('M405 566H350V712H375',378,712,0,OR)+arr('M400 500H56V766H375',378,766,0,GR)
s=s.replace(zz(188,540,0,'3Ω'),zz(188,540,0,''))+t(188,585,'3Ω',26,a='middle')
s+=t(520,520,'a에서 출발하면 갈림길이 나온다',26)+t(520,566,'길 1: 6Ω을 지나 b로',26,OR,b=700)+t(520,608,'길 2: 3Ω을 지나 (꺼진 전원 = 전선) b로',26,GR,b=700)+t(520,660,'길이 2개 = 병렬!',30,b=700)+t(520,712,'Rth = 3 × 6 ÷ (3 + 6) = 2Ω',32,OR,b=700)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="800" {f} fill="#111"><rect width="1160" height="800" fill="#fff"/>{s}</svg>'''
open('x.html','w').write(f'<body style="margin:0">{svg}')

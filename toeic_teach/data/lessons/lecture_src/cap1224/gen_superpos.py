R,B,G='#d62828','#1d5fd1','#777'
def zz(x,y,n,l):
    return f'<path d="M{x-45} {y}l8 -14 15 28 15 -28 15 28 15 -28 15 28 7 -14" fill="none" stroke="#111" stroke-width="5"/><text x="{x}" y="{y-30}" font-size="26" text-anchor="middle">{l}</text>'
def zv(x,y,l):
    return f'<path d="M{x} {y-45}l14 8 -28 15 28 15 -28 15 28 15 -28 15 14 7" fill="none" stroke="#111" stroke-width="5"/><text x="{x+28}" y="{y+9}" font-size="26">{l}</text>'
def c(ox,oy,v,i,ti,lab):
    T,D=oy+80,oy+300;L,M,Q=ox+60,ox+270,ox+430;m=(T+D)//2;s=f'<text x="{ox+20}" y="{oy+20}" font-size="27" font-weight="700">{ti}</text>'
    lc=R if v else G
    if v: s+=f'<path d="M{L} {m-14}V{T}H{ox+118}" fill="none" stroke="{R}" stroke-width="7"/><path d="M{L} {m+14}V{D}" stroke="{G}" stroke-width="7"/><path d="M{L-30} {m-14}h60" stroke="#111" stroke-width="6"/><path d="M{L-16} {m+14}h32" stroke="#111" stroke-width="10"/><text x="{L+38}" y="{m+9}" font-size="26">12V</text>'
    else: s+=f'<path d="M{L} {D}V{T}H{ox+118}" fill="none" stroke="{G}" stroke-width="7"/><text x="{L+14}" y="{m+9}" font-size="24" fill="#0a8f3c">전압원 단락</text>'
    s+=zz(ox+163,T,0,'2Ω')
    s+=f'<path d="M{ox+208} {T}H{Q}V{m-45}" fill="none" stroke="{B}" stroke-width="7"/><path d="M{Q} {m+45}V{D}H{L}" fill="none" stroke="{G}" stroke-width="7"/>'+zv(Q,m,'4Ω')
    if i: s+=f'<path d="M{M} {T}V{m-32}" stroke="{B}" stroke-width="7"/><path d="M{M} {m+32}V{D}" stroke="{G}" stroke-width="7"/><circle cx="{M}" cy="{m}" r="32" fill="#fff" stroke="#111" stroke-width="5"/><path d="M{M} {m+18}V{m-6}" stroke="#111" stroke-width="5"/><path d="M{M} {m-22}l-10 18h20z"/><text x="{M+40}" y="{m+9}" font-size="26">3A</text>'
    else: s+=f'<path d="M{M} {T}V{T+45}" stroke="{B}" stroke-width="7"/><path d="M{M} {D-45}V{D}" stroke="{G}" stroke-width="7"/><circle cx="{M}" cy="{T+48}" r="7" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="{M}" cy="{D-48}" r="7" fill="#fff" stroke="#111" stroke-width="4"/><text x="{M}" y="{m+9}" font-size="24" fill="#0a8f3c" text-anchor="middle">전류원 개방</text>'
    s+=f'<path d="M{Q-24} {m+50}V{m+88}" stroke="#e07b00" stroke-width="6"/><path d="M{Q-24} {m+102}l-11 -18h22z" fill="#e07b00"/><text x="{Q-44}" y="{m+88}" font-size="26" fill="#e07b00" text-anchor="end">{lab}</text>'
    return s
f='font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif"'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="960" {f} fill="#111"><rect width="1160" height="960" fill="#fff"/><rect width="1160" height="64" fill="#17406d"/><text x="30" y="43" font-size="30" fill="#fff" font-weight="700">문제: 4Ω에 흐르는 전류 I는? (중첩의 원리)</text>
{c(300,110,1,1,'■ 원래 회로','I = ?')}
<line x1="0" y1="470" x2="1160" y2="470" stroke="#bbb" stroke-width="2"/>
{c(30,510,1,0,'① 12V만 켜기','I₁ = ?')}{c(610,510,0,1,'② 3A만 켜기','I₂ = ?')}
<text x="580" y="905" font-size="32" text-anchor="middle" font-weight="700">I = I₁ + I₂ = ?</text></svg>'''
open('x.html','w').write(f'<body style="margin:0">{svg}')

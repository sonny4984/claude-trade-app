R='#c62828';G='#777';B='#1f5fbf';K='#222'
def t(x,y,s,c=K,z=24,a='start',w=400): return f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{w}">{s}</text>'
def l(x1,y1,x2,y2,c,w=5): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def ar(x1,y1,x2,y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{B}" stroke-width="4" marker-end="url(#a)"/>'
def rv(x,y): # vertical zigzag 90 tall
    p=' '.join(f'{x+(-15 if i%2 else 15)},{y+7.5+i*12.5:.1f}' for i in range(7))
    return f'<polyline points="{x},{y} {p} {x},{y+90}" fill="none" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
T,Bo=130,420
s=f'<defs><marker id="a" markerWidth="5" markerHeight="5" refX="3.5" refY="2.5" orient="auto"><path d="M0,0 L5,2.5 L0,5 z" fill="{B}"/></marker></defs>'
s+=t(30,48,'저항 3개 병렬 회로',K,30,w=700)+t(970,48,'기출 전기 2020 변형',G,20,'end')
s+=l(130,T,830,T,R)+l(130,Bo,830,Bo,G)+l(130,T,130,252,R)+l(130,290,130,Bo,G)
s+=f'<line x1="98" y1="255" x2="162" y2="255" stroke="{K}" stroke-width="5"/><line x1="114" y1="287" x2="146" y2="287" stroke="{K}" stroke-width="9"/>'+t(88,280,'12V',K,28,'end',700)+t(170,250,'+',R,26)+t(170,304,'−',G,26)
for x,n,v in((400,'1','12Ω'),(600,'2','6Ω'),(800,'3','4Ω')):
    s+=l(x,T,x,250,R)+rv(x,250)+l(x,340,x,Bo,G)+t(x+28,304,v,K,28,w=700)+ar(x-26,165,x-26,222)+t(x-40,202,f'I<tspan font-size="17" dy="6">{n}</tspan>',B,26,'end')
    if x<800: s+=f'<circle cx="{x}" cy="{T}" r="8" fill="{K}"/><circle cx="{x}" cy="{Bo}" r="8" fill="{K}"/>'
s=s.replace(l(130,T,830,T,R),l(130,T,800,T,R)).replace(l(130,Bo,830,Bo,G),l(130,Bo,800,Bo,G))
s+=ar(205,T-22,275,T-22)+t(240,T-36,'전체 전류 I',B,22,'middle')+t(880,T+8,'12V',R,24)+t(880,Bo+8,'0V',G,24)
s+=f'<rect x="30" y="462" width="940" height="150" rx="12" fill="#f4f8fb" stroke="#b9cdd6"/>'
for i,q in enumerate(('1) 총저항은 몇 Ω?','2) I₁, I₂, I₃은 각각 몇 A?','3) 전체 전류 I는 몇 A? (I₁ + I₂ + I₃과 같은지 확인)')): s+=t(56,503+i*42,q,K,25)
open('par3.html','w').write(f'<body style="margin:0;background:#fff"><svg id="s" width="1000" height="635" viewBox="0 0 1000 635" font-family="Noto Sans KR,Noto Sans CJK KR,sans-serif">{s}</svg></body>')

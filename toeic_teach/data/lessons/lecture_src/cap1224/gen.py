def bulb(x,y,on):
    c='#ffd54a' if on else '#e3e3e3'
    r=''.join(f'<line x1="{x+a}" y1="{y+b}" x2="{x+c1}" y2="{y+d}" stroke="#f0a500" stroke-width="5"/>' for a,b,c1,d in [(-46,-32,-62,-44),(46,-32,62,-44),(0,-52,0,-70)]) if on else ''
    return r+f'<circle cx="{x}" cy="{y}" r="36" fill="{c}" stroke="#333" stroke-width="4"/><path d="M{x-24} {y-24}L{x+24} {y+24}M{x+24} {y-24}L{x-24} {y+24}" stroke="#333" stroke-width="3"/>'
def circ(ox,kind):
    red,blue,gray='#d62828','#1d5fd1','#777'
    s=''
    L,R,T,B=ox+70,ox+470,200,440
    on=kind=='L'
    s+=f'<path d="M{L} 300V{T}H{ox+230}" fill="none" stroke="{red}" stroke-width="7"/>'
    s+=f'<path d="M{ox+310} {T}H{R}V{285 if kind=="L" else 306}" fill="none" stroke="{gray if on else red}" stroke-width="7"/>' if on else f'<path d="M{ox+310} {T}H{R}V306" fill="none" stroke="{red}" stroke-width="7"/>'
    s+=f'<path d="M{R} {365 if on else 334}V{B}H{L}V328" fill="none" stroke="{gray}" stroke-width="7"/>'
    s+=f'<line x1="{L-34}" y1="300" x2="{L+34}" y2="300" stroke="#111" stroke-width="6"/><line x1="{L-18}" y1="328" x2="{L+18}" y2="328" stroke="#111" stroke-width="10"/><text x="{L+46}" y="322" font-size="26">직류 V</text>'
    s+=bulb(ox+270,T,on)
    if on:
        s+=f'<path d="M{R} 285'+''.join(f'a14 10 0 0 1 0 20' for _ in range(4))+f'" fill="none" stroke="#111" stroke-width="6"/><text x="{R-24}" y="335" font-size="28" text-anchor="end">코일</text>'
        s+=f'<path d="M{ox+340} 168H{ox+420}" stroke="#0a8f3c" stroke-width="7"/><path d="M{ox+440} 168l-24 -14v28z" fill="#0a8f3c"/><text x="{ox+390}" y="145" font-size="26" fill="#0a8f3c" text-anchor="middle">전류 흐름</text>'
    else:
        s+=f'<line x1="{R-46}" y1="306" x2="{R+46}" y2="306" stroke="#111" stroke-width="8"/><line x1="{R-46}" y1="334" x2="{R+46}" y2="334" stroke="#111" stroke-width="8"/><text x="{R-60}" y="330" font-size="28" text-anchor="end">커패시터</text>'
        for k in (-30,-10,10,30): s+=f'<text x="{R+k}" y="297" font-size="24" fill="{red}" text-anchor="middle">{"+" }</text><text x="{R+k}" y="358" font-size="26" fill="{blue}" text-anchor="middle">−</text>'
        s+=f'<text x="{ox+390}" y="165" font-size="26" fill="#b00" text-anchor="middle">전류 0</text>'
    return s
f='font-family="Noto Sans CJK KR,Noto Sans KR,sans-serif"'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="960" {f} fill="#111"><rect width="1160" height="960" fill="#fff"/>
<rect x="0" y="0" width="1160" height="64" fill="#17406d"/><text x="30" y="43" font-size="30" fill="#fff" font-weight="700">직류를 오래 연결하면: 코일과 커패시터는 정반대</text>
{circ(20,'L')}{circ(600,'C')}<line x1="580" y1="90" x2="580" y2="560" stroke="#bbb" stroke-width="2" stroke-dasharray="8 8"/>
<text x="290" y="500" font-size="32" font-weight="700" text-anchor="middle">코일 = 그냥 전선 (단락)</text><text x="290" y="542" font-size="25" text-anchor="middle" fill="#444">전류가 안 변하니 막을 게 없다</text>
<text x="870" y="500" font-size="32" font-weight="700" text-anchor="middle">커패시터 = 끊어진 선 (개방)</text><text x="870" y="542" font-size="25" text-anchor="middle" fill="#444">전하가 다 차서 더 못 들어간다</text>
<rect x="0" y="580" width="1160" height="52" fill="#17406d"/><text x="30" y="616" font-size="28" fill="#fff" font-weight="700">문제 2: 커패시터는 딱 1개. 통만 더 큰 걸로 바꾼 것</text>
<g font-size="28" text-anchor="middle"><rect x="150" y="740" width="150" height="130" fill="#9cc7f5"/><path d="M150 690V870H300V690" fill="none" stroke="#111" stroke-width="6"/><text x="225" y="815">6 C</text><text x="225" y="912">C = 2F</text>
<path d="M330 740H390" stroke="#d62828" stroke-width="4"/><text x="430" y="750" fill="#d62828">3V</text><text x="530" y="820" font-size="50">→</text>
<rect x="650" y="740" width="300" height="130" fill="#9cc7f5"/><path d="M650 690V870H950V690" fill="none" stroke="#111" stroke-width="6"/><text x="800" y="820" font-size="40">? C</text><text x="800" y="912">C = 4F</text><path d="M975 740H1035" stroke="#d62828" stroke-width="4"/><text x="1075" y="750" fill="#d62828">3V</text></g>
<text x="580" y="948" font-size="22" text-anchor="middle" fill="#555">통 넓이 = 커패시턴스 C · 물 높이 = 전압 V · 물의 양 = 전하 Q</text></svg>'''
open('x.html','w').write(f'<body style="margin:0">{svg}')

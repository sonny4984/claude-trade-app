src=open('gen.py').read().split("def still(mv)")[0];exec(src)
s='<rect width="1180" height="660" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
s+=t(40,60,'전구는 언제 켜질까?',42,a='start',b=700)+t(40,102,'코일(전선을 감은 것)에 전구를 이었어. 전원은 없고 자석만 있어.',27,'#555','start')+'<path d="M40 122H1140" stroke="#999" stroke-width="2"/>'
def sc(x,l,cap,mx,mv):
    o=f'<rect x="{x}" y="150" width="350" height="400" rx="18" stroke="#bbb"/>'+t(x+34,196,l,38,R,b=700)
    c=x+190;y=310
    cl=''.join(f'<ellipse cx="{c+i*20}" cy="{y}" rx="14" ry="56" stroke="#b35c00" stroke-width="5"/>' for i in range(6))
    back=''.join(f'<path d="M{c+i*20} {y-56}a14 56 0 0 1 0 112" stroke="#b35c00" stroke-width="5"/>' for i in range(6))
    o+=cl+mag(x+mx,y,0,116,42)+(back if l=='C' else '')
    o+=f'<path d="M{c} {y+56}V{y+150}H{c+34}M{c+100} {y+56}V{y+150}H{c+66}"/>'
    o+=f'<circle cx="{c+50}" cy="{y+138}" r="22" fill="#fff"/>'+t(c+50,y+147,'?',28,b=700)
    if mv:o+=f'<path d="M{x+40} {y-50}h92M{x+118} {y-62}l14 12l-14 12" stroke="{R}" stroke-width="6"/>'
    return o+t(x+175,528,cap,27,b=700)
s+=sc(40,'A','자석을 가만히 두었다',80,0)+sc(415,'B','자석을 밀어 넣는 중',80,1)+sc(790,'C','다 넣고 멈췄다',240,0)
s+=t(590,612,'켜지는 것을 모두 골라 봐: A · B · C',34,Bl,b=700)+'</g>'
open('t.html','w').write('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1180" height="660" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

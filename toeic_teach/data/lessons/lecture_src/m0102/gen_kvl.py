# 전압 법칙: 한 바퀴 돌면 제자리 (hand/ 폴더에서 실행)
exec(open('gen.py').read().split("def still(mv)")[0]);O='#e8590c'
W,H=1180,700
s=f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
s+=t(40,64,'회로를 한 바퀴 돌면 높이가 어떻게 변할까?',42,a='start',b=700)
g,top,mid=520,160,280
s+=f'<rect x="40" y="96" width="1100" height="470" rx="20" fill="#f6f8fb" stroke="none"/><path d="M70 {g}H1110" stroke="#9aa5b1" stroke-dasharray="4 10"/>'+t(1106,g+34,'높이 0V',26,'#6b7785',a='end',b=700)
# 길
s+=f'<path d="M90 {g}H230" stroke-width="8"/><path d="M230 {g}V{top}" stroke="{R}" stroke-width="9"/><path d="M230 {top}H470" stroke-width="8"/><path d="M470 {top}V{mid}" stroke="{Bl}" stroke-width="9"/><path d="M470 {mid}H740" stroke-width="8"/><path d="M740 {mid}V{g}" stroke="{Bl}" stroke-width="9"/><path d="M740 {g}H900" stroke-width="8"/>'
s+=f'<path d="M212 {top+26}L230 {top+2}L248 {top+26}" stroke="{R}" stroke-width="7"/><path d="M452 {mid-26}L470 {mid-2}L488 {mid-26}M722 {g-26}L740 {g-2}L758 {g-26}" stroke="{Bl}" stroke-width="7"/>'
s+=t(262,350,'건전지에서',28,R,a='start',b=700)+t(262,392,'12V 올라간다',34,R,a='start',b=700)
s+=t(500,206,'첫째 저항에서',28,Bl,a='start',b=700)+t(500,246,'4V 내려간다',34,Bl,a='start',b=700)
s+=t(772,384,'둘째 저항에서',28,Bl,a='start',b=700)+t(772,430,'?V 내려간다',40,Bl,a='start',b=700)
s+=f'<circle cx="90" cy="{g}" r="13" fill="#222"/><circle cx="900" cy="{g}" r="13" fill="#222"/>'+t(90,g-28,'출발',28,b=700)+t(960,g-28,'다시 제자리',28,b=700)
s+=f'<rect x="40" y="590" width="1100" height="84" rx="16" fill="#222" stroke="none"/>'+t(590,646,'12  −  4  −  ?  =  0 ,   제자리로 왔으니까 합은 0',38,'#fff',b=700)+'</g>'
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

# 맥스웰 한 줄 그림 카드 (hand/ 폴더에서 실행)
exec(open('gen.py').read().split("def still(mv)")[0]);G='#2b8a3e'
W,H=1180,900
s=f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
def cell(x,y,ttl,sub,bg,pic):return f'<rect x="{x}" y="{y}" width="542" height="300" rx="20" fill="{bg}" stroke="none"/>'+pic+t(x+271,y+222,ttl,38,b=700)+t(x+271,y+268,sub,27,'#444')
# 1 풍선과 머리카락
x,y=40,180
p=f'<path d="M{x+170} {y+128}q-8 22 4 44" /><ellipse cx="{x+170}" cy="{y+76}" rx="46" ry="54" fill="#fff"/>'+''.join(t(x+a,y+b,'−',34,R,b=700) for a,b in((152,66),(188,66),(152,104),(188,104)))
p+=f'<circle cx="{x+366}" cy="{y+122}" r="42" fill="#fff"/><circle cx="{x+352}" cy="{y+118}" r="3.4" fill="#222"/><circle cx="{x+380}" cy="{y+118}" r="3.4" fill="#222"/><path d="M{x+354} {y+138}q12 9 24 0"/>'+''.join(f'<path d="M{x+332+i*11} {y+98-i*3+max(0,i-3)*6}Q{x+300+i*8} {y+62-i*2} {x+246+i*7} {y+56+i*7-14}"/>' for i in range(6))
s+=cell(x,y,'전하는 전기장','쌓여서 가만히 있는 전하','#ffe9ef',p)
# 2 전자석과 클립
x=598
p=f'<path d="M{x+150} {y+70}h190l22 11l-22 11h-190z" fill="#cfd4da"/><path d="M{x+150} {y+56}v50" stroke-width="9"/>'+''.join(f'<path d="M{x+184+i*24} {y+104}q-14-24 6-48" stroke="#b35c00" stroke-width="6"/>' for i in range(6))
p+=f'<path d="M{x+184} {y+104}v52h52M{x+310} {y+56}v-22h84v122h-66" stroke="#b35c00" stroke-width="4"/><path d="M{x+248} {y+136}v40M{x+248} {y+156}h-14M{x+316} {y+144}v24M{x+316} {y+156}h14" stroke-width="5"/>'
p+=''.join(f'<path d="M{x+a} {y+b}v26q0 8 7 8t7-8v-34q0-6-5-6t-5 6v28" stroke="#5a6b7b"/>' for a,b in((362,98),(384,92)))
s+=cell(x,y,'전류는 자기장','흐르는 전류가 자석을 만든다','#e6f1ff',p)
# 3 변하면 서로 만든다
x,y=40,500
p=f'<path d="M{x+64} {y+52}h92M{x+76} {y+42}l-12 10l12 10M{x+144} {y+42}l12 10l-12 10" stroke="{R}" stroke-width="5"/>'+mag(x+110,y+104,0,120,46)+coil(x+214,y+104,5,50)+f'<path d="M{x+214} {y+154}v22h202v-28M{x+266} {y+154}v6h118v-12"/><g transform="translate({x+400} {y+92}) scale(1.6)">'+bulb(0,0,1)+'</g>'
s+=cell(x,y,'변하면 서로 만든다','발전기: 자석이 움직여야 켜진다','#fff6d6',p)
# 4 자석
x=598
p=mag(x+271,y+48,0,200,46)+f'<path d="M{x+271} {y+80}v22M{x+262} {y+93}l9 10l9-10" stroke="#777"/>'+mag(x+186,y+138,0,124,46)+mag(x+356,y+138,0,124,46)
s+=cell(x,y,'자석은 못 나눈다','잘라도 N극과 S극이 같이','#e9f7ea',p)
s+=t(40,66,'맥스웰은 이 한 줄이면 돼',44,a='start',b=700)+f'<rect x="40" y="92" width="1100" height="66" rx="14" fill="#222" stroke="none"/>'+t(590,136,'전하는 전기장, 전류는 자기장, 변하면 서로 만들고, 자석은 못 나눈다',35,'#fff',b=700)+t(590,856,'헷갈릴 때: 가만히 있으면 전기장, 흐르면 자기장',34,R,b=700)+'</g>'
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

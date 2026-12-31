em=open('em3.py').read();em=em[em.index('import math as m'):em.index('y1,y2=')]
exec(open('gen.py').read().split("def still(mv)")[0]);G='#2b8a3e'
exec(em)
W,H=1180,1090
s=f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
s+=t(40,64,'맥스웰 네 문장: 그림 보고 빈칸 채우기',42,a='start',b=700)+'<path d="M40 86H1140" stroke="#999" stroke-width="2"/>'
def blank(x,y,n,w=130):return f'<rect x="{x}" y="{y-34}" width="{w}" height="46" rx="9" fill="#fffbd6" stroke="#e0c200" stroke-dasharray="8 7"/>'+t(x+w/2,y-1,n,28,R,b=700)
def cell(x,y,n,pic,l1,l2):return f'<rect x="{x}" y="{y}" width="540" height="190" rx="16" stroke="#bbb"/>'+pic+f'<circle cx="{x+226}" cy="{y+68}" r="19" fill="{G}" stroke="none"/>'+t(x+226,y+77,n,27,'#fff',b=700)+l1+l2
T=lambda x,y,q:t(x,y,q,30,a='start',b=700)
def head(y,q,c,bg):return f'<rect x="40" y="{y}" width="1100" height="50" rx="12" fill="{bg}" stroke="none"/>'+t(590,y+35,q,29,c,b=700)
s+=head(108,'가만히 있을 때의 규칙','#444','#f1f1f1')
y=172;s+=cell(40,y,'1',ray(130,y+95),blank(296,y+80,'가')+T(434,y+80,'가 있으면'),T(262,y+132,'주변에 전기장이 생긴다'))
s+=cell(600,y,'2',mag(696,y+95,0,136,48),T(858,y+80,'자석의 N극과 S극은'),T(822,y+132,'따로')+blank(886,y+132,'나',170))
s+=head(386,'서로를 만드는 규칙','#1b5e2a','#e6f6e8')
y=450;s+=cell(40,y,'3',mag(96,y+108,0,76,34)+coil(162,y+108,4,38)+f'<path d="M62 {y+60}h68M71 {y+52}l-9 8l9 8M121 {y+52}l9 8l-9 8" stroke="{R}" stroke-width="4"/>',blank(296,y+80,'다')+T(434,y+80,'이 변하면'),T(262,y+132,'전기장이 생긴다'))
yy=y+20
s+=cell(600,y,'4',f'<path d="M696 {yy+138}V{yy+14}M685 {yy+30}l11-16l11 16" stroke="{Bl}" stroke-width="6"/><path d="M687 {yy+66}a56 19 0 1 0 18 0" stroke="{G}" stroke-width="4"/><path d="M716 {yy+57}l-11 9l13 8" stroke="{G}" stroke-width="4"/>',T(858,y+78,'전류나 변하는')+'',blank(822,y+126,'라')+T(960,y+126,'이 자기장을'))
s+=T(822,y+174,'만든다')
# 전파
y=664;s+=f'<rect x="40" y="{y}" width="1100" height="214" rx="18" fill="#e8f4ff" stroke="none"/>'
s+=f'<rect x="86" y="{y+42}" width="66" height="122" rx="12" fill="#fff"/><path d="M108 {y+56}h22"/>'+f'<path d="M1040 {y+166}l34-110l34 110M1052 {y+128}h44M1062 {y+94}h24"/><circle cx="1074" cy="{y+46}" r="9" fill="{R}"/>'
its=(('전기장',R),('자기장',G),('전기장',R),('자기장',G))
for q,(a,c) in enumerate(its):
    x=196+q*202;s+=f'<rect x="{x}" y="{y+62}" width="150" height="64" rx="32" fill="#fff" stroke="{c}"/>'+t(x+75,y+104,a,30,c,b=700)
    s+=f'<path d="M{x+158} {y+94}h32M{x+180} {y+84}l11 10l-11 10" stroke="#555" stroke-width="4"/>'
s+=t(590,y+40,'3번과 4번이 번갈아 서로를 만들면',29,b=700)+t(590,y+178,'선이 없어도 멀리 퍼진다 = 전파 (휴대폰, 와이파이)',31,Bl,b=700)
s+=t(40,936,'답 고르기',34,Bl,'start',700)+t(40,986,'보기:   자기장   ·   못 뗀다   ·   전기장   ·   전하',32,a='start',b=700)+t(40,1040,'가, 나, 다, 라 순서대로 보내기',29,'#555','start')+'</g>'
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

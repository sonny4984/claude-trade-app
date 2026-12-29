src=open('gen.py').read().split("def still(mv)")[0];exec(src)
W,H=1180,1500
s=f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
s+=t(40,64,'교통카드에는 배터리가 없다. 그런데 왜 "삑" 할까?',42,a='start',b=700)+'<path d="M40 86H1140" stroke="#999" stroke-width="2"/>'
def wave(x,y,n=3):return ''.join(f'<path d="M{x-i*26} {y-34-i*6}q-16 {34+i*6} 0 {68+i*12}" stroke="{Bl}" stroke-width="5"/>' for i in range(n))
def arr(x,y,l=60):return f'<path d="M{x} {y}h{l}M{x+l-14} {y-12}l14 12l-14 12" stroke-width="5"/>'
# 1 card
s+=f'<rect x="60" y="150" width="270" height="170" rx="18" fill="#fff8e1"/>'+''.join(f'<rect x="{78+i*9}" y="{168+i*9}" width="{234-i*18}" height="{134-i*18}" rx="12" stroke="#b35c00" stroke-width="3.4"/>' for i in range(4))+'<rect x="172" y="218" width="46" height="34" rx="5" fill="#ddd"/>'+t(195,242,'칩',22,b=700)
s+=t(195,360,'교통카드 속',30,b=700)+t(195,394,'코일 + 칩 (배터리 없음)',25,'#555')
s+=wave(462,235)+t(420,136,'변하는 자기장',25,Bl,b=700)
s+='<rect x="510" y="140" width="150" height="190" rx="18" fill="#eef"/><rect x="532" y="162" width="106" height="54" rx="8" fill="#fff"/>'+t(585,199,'1,500',26)+'<circle cx="585" cy="272" r="28" stroke-width="3"/>'+t(585,360,'버스 단말기',30,b=700)+t(585,394,'자기장을 계속 바꾼다',25,'#555')
s+=f'<rect x="710" y="140" width="430" height="254" rx="18" fill="#e8f4ff" stroke="none"/>'
for i,(a,c) in enumerate((('단말기가 자기장을 바꾼다',Bl),('카드 속 코일이 알아챈다','#b35c00'),('코일에 전압이 생긴다',R),('칩이 켜진다. 삑!','#1c1c1c'))):
    s+=t(925,184+i*62,a,29,c,b=700)
    if i<3:s+=f'<path d="M925 {196+i*62}v18M917 {207+i*62}l8 8l8-8" stroke-width="3"/>'
# 2 power plant
s+='<path d="M40 440H1140" stroke="#ccc" stroke-width="2"/>'+t(40,496,'카페 콘센트 전기도 똑같이 만든다',38,a='start',b=700)
y=640
s+=mag(140,y,-25,130,46)+f'<path d="M70 {y-66}q70-50 140 0M192 {y-82}l18 16l-24 6" stroke="{R}" stroke-width="5"/>'+t(140,y+110,'자석을 돌린다',28,b=700)+t(140,y+144,'물, 바람, 증기로',24,'#555')
s+=coil(250,y,6,56)+t(290,y+110,'코일',28,'#b35c00',b=700)
s+=arr(350,y)
s+=''.join(f'<path d="M{500+i*130} {y+70}L{520+i*130} {y-70}L{540+i*130} {y+70}M{496+i*130} {y-40}h48"/>' for i in range(2))+f'<path d="M430 {y-20}Q470 {y-20} 498 {y-40}Q575 {y-10} 628 {y-40}Q700 {y-20} 730 {y-20}"/>'+t(585,y+110,'전선을 타고 와서',28,b=700)
s+=f'<rect x="745" y="{y-62}" width="110" height="120" rx="14" fill="#fff8e1"/><circle cx="800" cy="{y-2}" r="36" fill="#fff"/><circle cx="787" cy="{y-2}" r="5" fill="#222"/><circle cx="813" cy="{y-2}" r="5" fill="#222"/>'+t(800,y+110,'콘센트',28,b=700)
s+=arr(880,y)+f'<rect x="980" y="{y-72}" width="76" height="140" rx="14" fill="#fff"/><path d="M1006 {y-58}h24"/><path d="M1024 {y-34}l-18 34h22l-14 34" stroke="{R}" stroke-width="5"/>'+t(1018,y+110,'내 휴대폰',28,b=700)
# 3 words
s+='<path d="M40 820H1140" stroke="#ccc" stroke-width="2"/>'+t(40,876,'알아야 할 단어는 세 개뿐',38,a='start',b=700)
for i,(a,b1,b2,f,c) in enumerate((('자기장','자석의 힘이','미치는 공간','#e8f4ff',Bl),('코일','전선을 여러 번','돌돌 감은 것','#fff1dd','#b35c00'),('전압','전류를 흐르게','미는 힘','#ffe3ee',R))):
    x=40+i*372;s+=f'<rect x="{x}" y="906" width="356" height="170" rx="18" fill="{f}" stroke="none"/>'+t(x+178,958,a,38,c,b=700)+t(x+178,1006,b1,28)+t(x+178,1044,b2,28)
# 4 one line
s+=f'<rect x="40" y="1112" width="1100" height="130" rx="18" fill="#fffbd6" stroke="none"/>'+t(590,1166,'코일 옆에서 자기장이 변하면, 코일에 전압이 생긴다',38,b=700)+t(590,1216,'이 한 줄이 "패러데이 법칙", 이 현상이 "전자기 유도"',28,'#555')
s+=t(40,1304,'그럼 맞혀 봐',36,Bl,'start',700)+t(40,1356,'1. 교통카드에서 "자석을 돌리는 것"과 같은 역할은?   단말기 / 칩 / 카드 색깔',29,a='start')+t(40,1404,'2. 자석을 코일 옆에 두고 안 움직이면 휴대폰이 충전될까?   된다 / 안 된다',29,a='start')+t(40,1452,'3. 그 이유:  __________ 이 변하지 않아서',29,a='start')+'</g>'
open('t.html','w').write('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1180" height="1500" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

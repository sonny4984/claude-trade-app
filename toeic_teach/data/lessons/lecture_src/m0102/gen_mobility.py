# 온도와 전자 이동도 그림 카드 (hand/ 폴더에서 실행)
exec(open('gen.py').read().split("def still(mv)")[0])
W,H=1180,760
s=f'<rect width="{W}" height="{H}" fill="#fff"/><defs><marker id="m" markerWidth="5" markerHeight="5" refX="3" refY="2.5" orient="auto"><path d="M0,0L5,2.5L0,5z" fill="{Bl}" stroke="none"/></marker></defs><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
def atom(x,y,hot):
    a=f'<circle cx="{x}" cy="{y}" r="21" fill="{"#ffd0c2" if hot else "#dbe9f7"}"/>'+t(x,y+8,'원자',15,'#333',b=700)
    if hot: a+=f'<path d="M{x-29} {y-15}q-9 15 0 30M{x+29} {y-15}q9 15 0 30M{x-38} {y-11}q-7 11 0 22M{x+38} {y-11}q7 11 0 22" stroke="{R}" stroke-width="2.6"/>'
    return a
def panel(x,hot):
    p=f'<rect x="{x}" y="96" width="542" height="440" rx="20" fill="{"#fff3ee" if hot else "#f1f7fd"}" stroke="none"/>'
    p+=t(x+271,144,'뜨거울 때' if hot else '차가울 때',38,R if hot else Bl,b=700)
    for r,y in enumerate((205,315,425)):
        for c in range(4): p+=atom(x+90+c*120+(0 if r%2==0 else 0),y,hot)
    if hot: d=f'M{x+34} 262L{x+112} 244L{x+150} 288L{x+214} 240L{x+262} 290L{x+226} 352L{x+298} 372L{x+352} 350L{x+392} 384'
    else: d=f'M{x+34} 260L{x+496} 260'
    p+=f'<path d="{d}" stroke="{Bl}" stroke-width="5" marker-end="url(#m)"/><circle cx="{x+34}" cy="{262 if hot else 260}" r="13" fill="{Bl}" stroke="none"/>'+t(x+34,(262 if hot else 260)+7,'−',22,'#fff',b=700)
    return p+t(x+271,500,'원자가 크게 흔들려 자꾸 부딪힌다' if hot else '원자가 얌전해서 쭉 지나간다',28,'#222',b=700)
s+=t(40,62,'온도가 오르면 전자가 지나가기 어려워진다',42,a='start',b=700)+panel(40,0)+panel(598,1)
for i,(a,b) in enumerate((('온도','오른다'),('원자','더 흔들린다'),('전자','더 자주 부딪힌다'),('이동도','감소한다'))):
    x=40+i*282;last=i==3
    s+=f'<rect x="{x}" y="566" width="254" height="100" rx="16" fill="{"#222" if last else "#fff6d6"}" stroke="none"/>'+t(x+127,606,a,27,'#ffe066' if last else '#8a6d00',b=700)+t(x+127,645,b,30,'#fff' if last else '#222',b=700)
    if not last: s+=f'<path d="M{x+259} 616h16M{x+268} 608l9 8l-9 8" stroke-width="4"/>'
s+=t(590,722,'이동도 = 전압을 걸었을 때 전자가 얼마나 잘 움직이나',32,R,b=700)+'</g>'
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

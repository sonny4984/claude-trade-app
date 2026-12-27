exec(open('th.py').read().split('def panel')[0])
def man(x,y,l):return f'<circle cx="{x}" cy="{y}" r="26" fill="#fff"/><path d="M{x-9} {y-4}v3M{x+9} {y-4}v3M{x-9} {y+9}q9 8 18 0"/>'+t(x,y-38 if y<250 else y+58,l,30,a='middle',b=700)
s=t(40,52,'악수는 모두 몇 번?',38,b=700)+'<path d="M40 68H860" stroke-width="2" stroke="#999"/>'
s+=t(40,108,'네 명이 서로 한 번씩만 악수한다.',28)
P={'가':(170,200),'나':(400,200),'다':(170,400),'라':(400,400)}
s+=f'<path d="M202 200H368" stroke="{R}" stroke-width="5"/>'+t(285,186,'1번',24,R,'middle',700)
s+=''.join(man(*P[k],k) for k in P)
s+='<rect x="510" y="150" width="350" height="290" rx="16" fill="#fff8e1" stroke="none"/>'
for i,l in enumerate(('"가와 나"를 이었어.','나머지 짝도 선으로','전부 이어 보자.','','조심: "가-나"와 "나-가"는','같은 악수라서 한 번!')):s+=t(534,196+i*42,l,26,b=700 if i in(5,) else 400)
s+=t(40,520,'모두 (      )번',34,b=700)
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="900" height="550" font-family="Gaegu,Noto Sans CJK KR,sans-serif"><rect width="900" height="550" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{s}</g></svg>')

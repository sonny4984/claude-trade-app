src=open('gen.py').read().split("def still(mv)")[0];exec(src)
W,H=1180,1330
s=f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
s+=t(40,64,'전기자기학 공식 45개 중 면접엔 3개만',42,a='start',b=700)+'<path d="M40 86H1140" stroke="#999" stroke-width="2"/>'
s+=f'<rect x="40" y="106" width="1100" height="62" rx="14" fill="#f1f1f1" stroke="none"/>'+t(590,147,'시트의 전계 = 전기장,  자계 = 자기장  (같은 말)',30,'#444',b=700)
def frac(x,y,a,b,w,c='#1c1c1c'):return t(x,y-14,a,40,c,b=700)+f'<path d="M{x-w/2} {y}h{w}" stroke-width="3.5"/>'+t(x,y+40,b,40,c,b=700)
def box(y,h,n,title,c,tag):
    return f'<rect x="40" y="{y}" width="1100" height="{h}" rx="18" stroke="#bbb"/><rect x="60" y="{y+20}" width="58" height="42" rx="10" fill="{c}" stroke="none"/>'+t(89,y+51,n,28,'#fff',b=700)+t(134,y+53,title,34,c,'start',700)+t(1116,y+51,tag,25,'#777','end',700)
# 1 패러데이
y=190;s+=box(y,306,'30','패러데이 법칙',R,'기출: 전기 2025 · 발전기 원리')
s+=mag(150,y+170,0,120,44)+coil(262,y+170,5,48)+f'<path d="M92 {y+118}h116M104 {y+108}l-12 10l12 10M196 {y+108}l12 10l-12 10" stroke="{R}" stroke-width="5"/>'+t(210,y+264,'자석이 왔다 갔다',27,b=700)
s+=t(430,y+172,'e',50,R,b=700)+t(474,y+170,'=',40)+t(526,y+172,'−N',44,b=700)+frac(606,y+158,'dΦ','dt',70,Bl)
s+=t(690,y+110,'e',32,R,'start',700)+t(740,y+110,'생기는 전압',30,a='start')
s+=t(690,y+154,'N',32,'#1c1c1c','start',700)+t(740,y+154,'코일 감은 횟수',30,a='start')
s+=t(690,y+198,'dΦ/dt',32,Bl,'start',700)+t(790,y+198,'자기장이 변하는 빠르기',30,a='start')
s+=f'<rect x="390" y="{y+226}" width="730" height="58" rx="12" fill="#fffbd6" stroke="none"/>'+t(755,y+265,'"코일 속 자기장이 변하면 전압이 생깁니다"',32,b=700)
# 2 코일
y=516;s+=box(y,306,'33','코일이 버티는 전압',Bl,'기출: 전자 2025 · 코일과 주파수')
s+=f'<path d="M78 {y+170}h70M316 {y+170}h50"/>'+''.join(f'<path d="M{148+i*42} {y+170}a21 30 0 0 1 42 0" stroke="#b35c00" stroke-width="5"/>' for i in range(4))
s+=f'<path d="M86 {y+112}h92M166 {y+102}l12 10l-12 10" stroke="{Bl}" stroke-width="5"/>'+t(132,y+98,'늘어나는 전류',26,Bl,b=700)
s+=f'<path d="M352 {y+112}h-92M272 {y+102}l-12 10l12 10" stroke="{R}" stroke-width="5"/>'+t(306,y+98,'버틴다',26,R,b=700)+t(222,y+232,'전류가 바뀌면',27,b=700)+t(222,y+264,'반대로 버틴다',27,b=700)
s+=t(430,y+172,'e',50,R,b=700)+t(474,y+170,'=',40)+t(526,y+172,'−L',44,b=700)+frac(606,y+158,'di','dt',70,Bl)
s+=t(690,y+110,'e',32,R,'start',700)+t(740,y+110,'버티는 전압',30,a='start')
s+=t(690,y+154,'L',32,'#1c1c1c','start',700)+t(740,y+154,'인덕턴스 (코일마다 정해진 값)',30,a='start')
s+=t(690,y+198,'di/dt',32,Bl,'start',700)+t(790,y+198,'전류가 변하는 빠르기',30,a='start')
s+=f'<rect x="390" y="{y+226}" width="730" height="58" rx="12" fill="#fffbd6" stroke="none"/>'+t(755,y+265,'"주파수가 높으면 전류가 빨리 변해 더 버팁니다"',32,b=700)
# 3 맥스웰
G='#2b8a3e';y=842;s+=box(y,446,'42','맥스웰 방정식: 식 말고 네 문장',G,'기출: 전자·전기 2025, 2026')
def cell(x,yy,n,l1,l2,pic):
    return f'<rect x="{x}" y="{yy}" width="525" height="150" rx="14" fill="#f3faf4" stroke="none"/>'+pic+t(x+200,yy+64,f'{n}. {l1}',30,a='start',b=700)+t(x+232,yy+106,l2,30,a='start',b=700)
import math as m
def ray(cx,cy):
    return f'<circle cx="{cx}" cy="{cy}" r="19" fill="#ffe3ee"/>'+t(cx,cy+11,'+',32,R,b=700)+''.join(f'<path d="M{cx+27*m.cos(k):.0f} {cy+27*m.sin(k):.0f}L{cx+54*m.cos(k):.0f} {cy+54*m.sin(k):.0f}M{cx+54*m.cos(k)-10*m.cos(k-.5):.0f} {cy+54*m.sin(k)-10*m.sin(k-.5):.0f}L{cx+54*m.cos(k):.0f} {cy+54*m.sin(k):.0f}L{cx+54*m.cos(k)-10*m.cos(k+.5):.0f} {cy+54*m.sin(k)-10*m.sin(k+.5):.0f}" stroke="{R}"/>' for k in[j*m.pi/3 for j in range(6)])
y1,y2=y+80,y+242
s+=cell(56,y1,1,'전하가 있으면','전기장이 생긴다',ray(150,y1+75))
s+=cell(599,y1,2,'자석의 N극과 S극은','따로 못 뗀다',mag(690,y1+75,0,130,46))
s+=cell(56,y2,3,'자기장이 변하면','전기장이 생긴다',mag(112,y2+88,0,72,32)+coil(174,y2+88,4,36)+f'<path d="M80 {y2+48}h66M88 {y2+41}l-8 7l8 7M138 {y2+41}l8 7l-8 7" stroke="{R}" stroke-width="4"/>')
s+=cell(599,y2,4,'전류나 변하는 전기장이','자기장을 만든다',f'<path d="M690 {y2+132}V{y2+18}M680 {y2+32}l10-14l10 14" stroke="{Bl}" stroke-width="6"/><path d="M682 {y2+64}a52 17 0 1 0 16 0" stroke="{G}" stroke-width="4"/><path d="M708 {y2+56}l-10 8l12 7" stroke="{G}" stroke-width="4"/>')
s+=t(590,y+428,'3번이 맨 위의 패러데이 법칙이다',28,G,b=700)+'</g>'
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

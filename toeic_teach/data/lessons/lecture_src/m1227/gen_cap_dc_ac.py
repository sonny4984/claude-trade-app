exec(open('th.py').read().split('def panel')[0])
def bucket(x,y,lv,col=B):
    # lv 0~1 물 높이
    h=y+110-100*lv;d=16*(1-(h-y)/110)
    s=f'<path d="M{x} {y}L{x+16} {y+112}H{x+104}L{x+120} {y}"/>'
    if lv>0:s+=f'<path d="M{x+16-d+3} {h}q24-10 {(88+2*d)/2-3} 0t{(88+2*d)/2-3} 0L{x+102} {y+110}H{x+18}z" fill="#bfe0ff" stroke="{col}" stroke-width="2.4"/>'
    return s
def ar(x,y,dn,c=B):
    return f'<path d="M{x} {y}v52M{x-10} {y+(40 if dn else 12)}l10 {12 if dn else -12}l10 {-12 if dn else 12}" stroke="{c}" stroke-width="4.5"/>'
s=t(30,48,'커패시터 = 물통: 언제 막히고 언제 흐를까?',36,b=700)
s+='<path d="M30 64H1150M590 84V560" stroke-width="2" stroke="#999"/>'
s+=t(30,108,'1. 직류 = 한쪽으로만 계속 붓기',29,b=700)+t(620,108,'2. 교류 = 붓고 빼고 반복',29,b=700)
for i,(lv,l) in enumerate(((.2,'처음'),(.6,'차는 중'),(1,'꽉 참!'))):
    x=40+i*180;s+=bucket(x,210,lv)+t(x+60,366,l,26,R if i==2 else '#1c1c1c','middle',700)
    if i<2:s+=ar(x+60,142,1)+f'<path d="M{x+134} 270h28M{x+152} 261l10 9l-10 9" stroke="#999"/>'
    else:s+=ar(x+60,142,1,'#bbb')+f'<path d="M{x+36} 146l48 44M{x+84} 146l-48 44" stroke="{R}" stroke-width="5"/>'
for i,(lv,dn,l) in enumerate(((.5,1,'붓기'),(.3,0,'빼기'),(.5,1,'또 붓기'))):
    x=630+i*180;s+=bucket(x,210,lv)+t(x+60,366,l,26,a='middle',b=700)+ar(x+60,142,dn,B if dn else '#e8590c')
    if i<2:s+=f'<path d="M{x+134} 270h28M{x+152} 261l10 9l-10 9" stroke="#999"/>'
def box(x,a,h,c,w):return f'<rect x="{x}" y="396" width="530" height="146" rx="14" fill="#fff" stroke-width="2.4"/>'+t(x+20,438,a,26)+f'<rect x="{x+16}" y="474" width="{w}" height="30" fill="{c}" stroke="none"/>'+t(x+20,500,h,30,b=700)
s+=box(30,'꽉 차면 더 못 들어간다','전류가 멈춘다 = 끊어진 선','#ffc2d9',340)+box(620,'꽉 찰 틈이 없어서 계속 움직인다','전류가 계속 흐른다','#bfe0ff',250)
s+='<rect x="30" y="574" width="1120" height="66" rx="14" fill="#fff8e1" stroke="none"/>'+t(590,617,'더 빨리 붓고 빼면(주파수 ↑) 더 안 차니까 → 방해가 작아진다',29,a='middle',b=700)
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1180" height="660" font-family="Gaegu,Noto Sans CJK KR,sans-serif"><rect width="1180" height="660" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{s}</g></svg>')

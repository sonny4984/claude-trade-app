# 코일과 커패시터: 직류와 교류 비교 (hand/ 폴더에서 실행)
exec(open('gen.py').read().split("def still(mv)")[0]);O='#b35c00'
W,H=1180,900
s=f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
s+=t(40,62,'코일은 변화를 막고, 커패시터는 꽉 차면 막는다',42,a='start',b=700)
X=(190,675);Y=(150,520);CW,CH=465,350
for x,a,b,c in((X[0],'직류 (건전지)','한 방향, 그대로',Bl),(X[1],'교류 (콘센트)','방향이 계속 바뀜',R)):
    s+=t(x+CW/2-70,122,a,32,c,b=700)+t(x+CW/2+110,122,b,24,'#555')
def graph(x,y,ac):
    g=f'<path d="M{x} {y-44}V{y+44}M{x} {y}H{x+150}" stroke="#9aa5b1" stroke-width="2.4"/>'
    if ac:g+=f'<path d="M{x} {y}q18 -62 36 0t36 0t36 0t36 0" stroke="{R}" stroke-width="5"/>'
    else:g+=f'<path d="M{x} {y-26}H{x+146}" stroke="{Bl}" stroke-width="5"/>'
    return g+t(x+75,y+72,'전류' if not ac else '전류',22,'#555')
def cap(x,y,full):
    c=f'<path d="M{x-62} {y}h46M{x+16} {y}h46" stroke-width="5"/><path d="M{x-16} {y-50}v100M{x+16} {y-50}v100" stroke-width="8"/>'
    if full:c+=''.join(t(x-34,y-26+i*26,'+',28,R,b=700)+t(x+36,y-26+i*26,'−',28,Bl,b=700) for i in(0,2))
    else:c+=f'<path d="M{x-58} {y-72}h104M{x+34} {y-82}l12 10l-12 10M{x+46} {y+74}h-104M{x-46} {y+64}l-12 10l12 10" stroke="{O}" stroke-width="5"/>'
    return c
def cell(i,j,bg,pic,l1,l2,v,vc):
    x,y=X[j],Y[i]
    return f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="20" fill="{bg}" stroke="none"/>'+pic+t(x+CW/2,y+214,l1,28,b=700)+t(x+CW/2,y+252,l2,28,b=700)+f'<rect x="{x+30}" y="{y+276}" width="{CW-60}" height="56" rx="14" fill="{vc}" stroke="none"/>'+t(x+CW/2,y+315,v,30,'#fff',b=700)
for y,n,m in((Y[0],'코일','전선을 감은 것'),(Y[1],'커패시터','전하를 모으는 통')):
    s+=t(100,y+170,n,38,b=700)+t(100,y+206,m,21,'#555')
G='#2b8a3e'
s+=cell(0,0,'#f1f7fd',graph(X[0]+50,Y[0]+84,0)+coil(X[0]+300,Y[0]+90,6,46),'전류가 안 변한다','자기장도 가만히 있다','안 막는다 (그냥 전선)',G)
x=X[1];y=Y[0]
s+=cell(0,1,'#fff3ee',graph(x+50,y+84,1)+coil(x+300,y+90,6,46)+f'<path d="M{x+276} {y+30}h112M{x+288} {y+20}l-12 10l12 10M{x+376} {y+20}l12 10l-12 10" stroke="{O}" stroke-width="5"/>','전류가 변하니 자기장도 변한다','변화를 막는 전압이 생긴다','계속 막는다',R)
s+=cell(1,0,'#f1f7fd',cap(X[0]+CW/2,Y[1]+94,1),'처음에는 들어가다가','꽉 차면 더 못 들어간다','완전히 막는다 (전류 0)',R)
s+=cell(1,1,'#fff3ee',cap(X[1]+CW/2,Y[1]+94,0),'찼다가 비었다가를 반복한다','꽉 찰 틈이 없다','막기는 해도 계속 흐른다',G)
s+='</g>'
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

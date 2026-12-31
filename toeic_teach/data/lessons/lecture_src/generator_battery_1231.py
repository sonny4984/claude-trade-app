src=open('gen.py').read().split("def still(mv)")[0];exec(src)
W,H=1180,1010
s=f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
s+=t(40,64,'발전기는 아주 큰 건전지다',42,a='start',b=700)+'<path d="M40 86H1140" stroke="#999" stroke-width="2"/>'
def cell(x,y,name,val,c):
    bg={'있다':'#ffe3ee','없다':'#f1f1f1','?':'#fffbd6'}[val]
    return f'<rect x="{x}" y="{y}" width="150" height="104" rx="14" fill="{bg}" stroke="{"#e0c200" if val=="?" else "none"}" {"stroke-dasharray=\'8 8\'" if val=="?" else ""}/>'+t(x+75,y+40,name,26,'#444',b=700)+t(x+75,y+86,val,36,c,b=700)
def outlet(x,y,on):
    o=f'<rect x="{x}" y="{y}" width="92" height="100" rx="13" fill="#fff8e1"/><circle cx="{x+46}" cy="{y+50}" r="31" fill="#fff"/>'+t(x+46,y-12,'220V',26,R,b=700)
    return o+(f'<rect x="{x+31}" y="{y+35}" width="31" height="31" rx="7" fill="#333"/>' if on else f'<circle cx="{x+35}" cy="{y+50}" r="4.5" fill="#222"/><circle cx="{x+57}" cy="{y+50}" r="4.5" fill="#222"/>')
def gen(x,y):
    return f'<circle cx="{x}" cy="{y}" r="44" fill="#e8f4ff"/>'+mag(x,y,-25,58,22)+f'<path d="M{x-30} {y-56}a62 62 0 0 1 60 0M{x+20} {y-68}l10 12l-15 4" stroke="{R}" stroke-width="4"/>'+t(x,y+78,'발전기',26,b=700)
P=((40,'1. 서랍 속 건전지','네가 맞힌 것'),(414,'2. 안 꽂은 콘센트','뒤에 발전기가 있다'),(788,'3. 전구를 꽂음','뒤에 발전기가 있다'))
for i,(x,h,sub) in enumerate(P):
    s+=f'<rect x="{x}" y="112" width="352" height="520" rx="18" stroke="#bbb"/>'+t(x+176,160,h,32,b=700)+t(x+176,196,sub,25,'#777')
    if i==0:
        s+=f'<path d="M{x+66} 282h220v110h-220z" stroke="#999"/><rect x="{x+52}" y="392" width="248" height="52" rx="6" fill="#eadbc8" stroke="#8a6d4b"/><path d="M{x+154} 418h44" stroke="#8a6d4b" stroke-width="7"/><rect x="{x+110}" y="312" width="118" height="52" rx="6" fill="#ffe066"/><rect x="{x+228}" y="327" width="11" height="22" fill="#ddd"/>'+t(x+128,347,'−',30,b=700)+t(x+212,347,'+',30,b=700)+t(x+176,266,'1.5V',26,R,b=700)
    else:
        s+=gen(x+66,330)+f'<path d="M{x+110} 330H{x+158}"/>'+outlet(x+158,280,i==2)
        if i==2:s+=f'<path d="M{x+218} 330C{x+262} 330 {x+256} 400 {x+298} 388V364" stroke="{Bl}" stroke-width="5"/><g transform="translate({x+298} 328) scale(1.2) translate(0 0)">'+bulb(0,0,1)+'</g>'
    s+=cell(x+18,500,'전압',('있다','?','?')[i],R)+cell(x+184,500,'전류',('없다','?','?')[i],'#777' if i==0 else R)
s+=f'<rect x="40" y="660" width="1100" height="112" rx="18" fill="#e8f4ff" stroke="none"/>'+t(590,706,'건전지: 1.5V가 있고, 길을 이으면 흐른다',32,b=700)+t(590,750,'콘센트: 220V가 있고, 길을 이으면 흐른다',32,b=700)
s+=t(40,830,'빈칸을 채워 봐',36,Bl,'start',700)+t(40,882,'2번 그림:  전압 (있다 / 없다)   전류 (있다 / 없다)',30,a='start')+t(40,930,'3번 그림:  전압 (있다 / 없다)   전류 (있다 / 없다)',30,a='start')+t(40,978,'그럼 발전기 혼자서 만드는 것은?   전압 / 전류',32,R,'start',700)+'</g>'
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

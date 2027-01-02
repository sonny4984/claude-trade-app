src=open('gen.py').read().split("def still(mv)")[0];exec(src)
W,H=1180,1240
s=f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
s+=t(40,64,'전압과 전류: 수도꼭지로 보기',42,a='start',b=700)+'<path d="M40 86H1140" stroke="#999" stroke-width="2"/>'
def tap(x,y,on):
    o=f'<rect x="{x}" y="{y}" width="190" height="56" fill="#bcdcff"/><path d="M{x+190} {y-8}h70q44 0 44 44v44h-56v-30q0-10-10-10h-48z" fill="#ddd"/>'
    for i in range(3):o+=f'<path d="M{x+18+i*56} {y+28}h34M{x+42+i*56} {y+19}l10 9l-10 9" stroke="{R}" stroke-width="5"/>'
    cx=x+232
    o+=(f'<path d="M{cx} {y-8}v-26M{cx} {y-58}v48" stroke-width="7"/>' if on else f'<path d="M{cx} {y-8}v-26M{cx-34} {y-36}h68" stroke-width="7"/>')
    if on:
        for i in range(3):o+=f'<path d="M{x+262+i*14} {y+86}v92" stroke="{Bl}" stroke-width="6"/>'
        o+=f'<path d="M{x+230} {y+192}q46 16 92 0" stroke="{Bl}" stroke-width="5"/>'
    return o
def plug(x,y,on):
    o=f'<rect x="{x}" y="{y}" width="116" height="122" rx="14" fill="#fff8e1"/><circle cx="{x+58}" cy="{y+61}" r="38" fill="#fff"/>'
    o+=t(x+58,y-14,'220V',27,R,b=700)
    if on:
        o+=f'<rect x="{x+38}" y="{y+42}" width="40" height="38" rx="8" fill="#333"/><path d="M{x+78} {y+61}C{x+150} {y+61} {x+150} {y+120} {x+214} {y+92}" stroke="{Bl}" stroke-width="6"/><rect x="{x+214}" y="{y-4}" width="70" height="128" rx="13" fill="#fff"/><path d="M{x+254} {y+26}l-16 32h20l-13 32" stroke="{R}" stroke-width="5"/>'
    else:o+=f'<circle cx="{x+45}" cy="{y+61}" r="5" fill="#222"/><circle cx="{x+71}" cy="{y+61}" r="5" fill="#222"/>'
    return o
for x,on,h,c in((40,0,'잠겼다 = 아무것도 안 꽂음','#777'),(605,1,'열었다 = 휴대폰을 꽂음',Bl)):
    s+=f'<rect x="{x}" y="112" width="535" height="720" rx="18" stroke="#bbb"/>'+t(x+267,162,h,33,c,b=700)
    s+=tap(x+90,250,on)+(t(x+458,408,'물이 흐른다',26,Bl,b=700) if on else t(x+400,378,'안 흐른다',26,'#777',b=700))
    s+=t(x+176,346,'미는 힘은 있다',26,R,b=700)
    s+=f'<path d="M{x+30} 474h475" stroke="#ddd" stroke-width="2"/>'+plug(x+(110 if on else 200),536,on)
    s+=f'<rect x="{x+24}" y="690" width="235" height="118" rx="14" fill="#ffe3ee" stroke="none"/>'+t(x+141,736,'전압 (미는 힘)',27,R,b=700)+t(x+141,784,'있다',36,R,b=700)
    s+=f'<rect x="{x+276}" y="690" width="235" height="118" rx="14" fill="{"#e8f4ff" if on else "#f1f1f1"}" stroke="none"/>'+t(x+393,736,'전류 (흐름)',27,Bl if on else '#777',b=700)+t(x+393,784,'있다' if on else '없다',36,Bl if on else '#777',b=700)
s+=f'<rect x="40" y="862" width="1100" height="116" rx="18" fill="#fffbd6" stroke="none"/>'+t(590,910,'전압은 먼저 있고, 전류는 길이 이어지면 그때 흐른다',37,b=700)+t(590,956,'발전기는 "미는 힘"을 만드는 기계 → 전압',30,'#555')
s+=t(40,1036,'그럼 맞혀 봐',36,Bl,'start',700)+t(40,1088,'1. 건전지를 서랍에 넣어 두었다. 건전지에 있는 것은?   전압 / 전류',30,a='start')+t(40,1138,'2. 스위치를 켜서 전구가 켜졌다. 새로 생긴 것은?   전압 / 전류',30,a='start')+t(40,1188,'3. 발전기가 코일에 만드는 것은?   전압 / 전류',30,a='start')+'</g>'
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

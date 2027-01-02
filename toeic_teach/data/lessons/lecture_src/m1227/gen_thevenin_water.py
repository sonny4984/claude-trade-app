def t(x,y,s,sz=26,c='#1c1c1c',a='start',b=400):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" stroke="none" text-anchor="{a}" font-weight="{b}">{s}</text>'
R,B='#d6336c','#2b7bd6'
def panel(x,off):
    s=f'<g transform="translate({x} 0)">'
    # 펌프 상자
    s+='<path d="M24 176q80-6 160 0l2 128q-80 8-162 0z"/>'
    s+=t(104,212,'펌프',26,a='middle',b=700)
    if off:s+=t(104,262,'OFF',36,R,'middle',700)+'<path d="M40 288L168 192" stroke="'+R+'" stroke-width="4"/>'
    else:s+=t(104,262,'ON',36,B,'middle',700)+'<path d="M70 284h64M122 274l12 10l-12 10" stroke="'+B+'"/>'
    # 관: 넓다가 좁아짐
    s+='<path d="M186 214h70q14 0 20 14h64q6-14 20-14h50M186 270h70q14 0 20-14h64q6 14 20 14h50"/>'
    if not off:
        s+=f'<path d="M200 230h50M206 254h44M286 242h50M368 230h40M368 254h36" stroke="{B}"/>'
        # 압력계 + 떼어 낸 샤워기
        s+=f'<circle cx="446" cy="242" r="36" fill="#fff"/><path d="M446 242l17-19" stroke="{R}" stroke-width="5"/>'+t(446,318,'압력계',24,a='middle',b=700)
        s+=f'<g transform="translate(400 112)"><path d="M0 0q22-26 44 0l12 14H-12zM-4 24l-4 10M12 24v11M28 24v11M46 24l5 10"/></g>'+t(470,120,'샤워기는',23,R)+t(470,146,'떼기!',26,R,b=700)
        s+=f'<path d="M462 160q8 20-2 38M451 189l8 11l10-8" stroke="{R}" stroke-dasharray="6 6"/>'
    else:
        s+=f'<path d="M308 180v40M300 211l8 10l8-10" stroke="{R}"/>'+t(308,142,'얼마나 좁은지',24,R,'middle',700)+t(308,170,'만 본다',24,R,'middle',700)
        s+='<circle cx="470" cy="232" r="15"/><path d="M465 230v2M475 230v2M465 239q5 4 10 0M470 247v34M470 281l-12 24M470 281l13 23M470 259l-24-4M470 259l20 8"/><circle cx="434" cy="250" r="11"/><path d="M442 258l5 6"/>'
    return s+'</g>'
s=t(30,48,'테브난: 물로 이해하기',36,b=700)
s+='<path d="M30 64H1150M590 84V530" stroke-width="2" stroke="#999"/>'
s+=t(30,108,'1. 전압 = 물을 미는 힘',29,b=700)+t(620,108,'2. 저항 = 관이 좁은 정도',29,b=700)
s+=panel(16,0)+panel(606,1)
def box(x,a,b,c):return f'<rect x="{x}" y="346" width="530" height="180" rx="14" fill="#fff" stroke-width="2.4"/>'+t(x+20,386,'왜?',26,R,b=700)+t(x+72,386,a,25)+t(x+72,418,b,25)+f'<rect x="{x+16}" y="452" width="{c[2]}" height="28" fill="#ffc2d9" stroke="none"/>'+t(x+20,476,c[0],29,b=700)+t(x+20,512,c[1],23,'#555')
s+=box(30,'샤워기를 달면 물이 흘러 버려서','미는 힘이 약해 보인다',('부하를 떼고 → 전압','샤워기 = 부하 (전기를 쓰는 부품)',262))
s+=box(620,'펌프가 밀고 있으면','관이 좁은지만 따로 볼 수 없다',('전원을 끄고 → 저항','펌프 = 전원',262))
s+='<rect x="30" y="556" width="1120" height="80" rx="14" fill="#e8f4ff" stroke="none"/>'+t(590,590,'"원"은 만들어 내는 곳. 전압원은 전압을 만드니까 "원"이 붙고,',26,a='middle')+t(590,622,'저항은 막기만 하니까 그냥 저항!',28,a='middle',b=700)
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1180" height="660" font-family="Gaegu,Noto Sans CJK KR,sans-serif"><rect width="1180" height="660" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{s}</g></svg>')

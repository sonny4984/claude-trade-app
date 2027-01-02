import math
src=open('ln.py').read().split("X=lambda")[0];exec(src)
RR,BB='#ffb3c7','#bcdcff'
def mag(cx,cy,a=0,w=96,h=34):
    n=f'<g transform="translate({cx} {cy}) rotate({a})"><rect x="{-w/2}" y="{-h/2}" width="{w/2}" height="{h}" fill="{BB}"/><rect x="0" y="{-h/2}" width="{w/2}" height="{h}" fill="{RR}"/>'
    f=lambda x,l:f'<g transform="translate({x} 0) rotate({-a})">'+t(0,7,l,20,b=700)+'</g>'
    return n+f(-w/4,'S')+f(w/4,'N')+'</g>'
def coil(x,y,n=5,r=34):
    return ''.join(f'<ellipse cx="{x+i*13}" cy="{y}" rx="9" ry="{r}" stroke="#b35c00" stroke-width="3.4"/>' for i in range(n))
def bulb(x,y,on):
    s=f'<circle cx="{x}" cy="{y}" r="17" fill="{"#ffe066" if on else "#fff"}"/><path d="M{x-7} {y+17}h14v9h-14zM{x-6} {y+2}l4-6l4 6l4-6"/>'
    if on:s+=''.join(f'<path d="M{x+24*math.cos(k)} {y+24*math.sin(k)}L{x+33*math.cos(k)} {y+33*math.sin(k)}" stroke="#e8a800" stroke-width="3"/>' for k in(-2.7,-2.1,-1.57,-1.0,-.4))
    return s
def svg(w,h,s,width):return f'<svg viewBox="0 0 {w} {h}" width="{width}" style="display:block;margin:0 auto"><g fill="none" stroke="#222" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{s}</g></svg>'
def still(mv):
    s=mag(62,92)+coil(158,92)+f'<path d="M158 126v26h108v-86M210 126v12h42v-72" stroke="#222"/>'
    s=mag(62,92)+coil(158,92)+'<path d="M158 126v30h108V80M210 126v14h42V80"/>'+bulb(259,54,mv)
    if mv:s+=f'<path d="M30 58h66M40 50l-10 8l10 8M86 50l10 8l-10 8" stroke="{R}" stroke-width="4"/>'+t(63,42,'왔다 갔다',19,R,b=700)
    else:s+=t(63,58,'가만히',19,'#555',b=700)
    return svg(300,166,s,286)
def rot():
    s=''
    for i,(a,l,c) in enumerate(((0,'N극이 코일 쪽','세다'),(90,'옆으로 돌아감','거의 없다'),(180,'S극이 코일 쪽','세다 (반대 방향)'),(270,'또 돌아감','거의 없다'))):
        x=i*178;s+=mag(x+58,86,a,86,30)+coil(x+124,86,3,30)
        s+=f'<path d="M{x+22} 32q36-24 72 0M{x+84} 25l10 7l-3-12" stroke="{R}" stroke-width="3.4"/>'
        s+=t(x+84,158,l,18,b=700)+t(x+84,182,c,18,R if '세다' in c else '#777')
        if i<3:s+=f'<path d="M{x+165} 86h14M{x+173} 80l7 6l-7 6" stroke="#999"/>'
    return svg(712,192,s,690)
def chain():
    s='';its=(('돌린다','회전'),('자기장이 변한다','코일이 알아챈다'),('전압이 생긴다','패러데이 법칙'))
    for i,(a,b) in enumerate(its):
        x=4+i*238;s+=f'<rect x="{x}" y="6" width="206" height="74" rx="14" fill="{["#fff8e1","#e8f4ff","#ffe3ee"][i]}"/>'+t(x+103,40,a,24,b=700)+t(x+103,66,b,18,'#555')
        if i<2:s+=f'<path d="M{x+212} 43h20M{x+224} 35l9 8l-9 8" stroke-width="3.4"/>'
    return svg(690,86,s,680)
def src3():
    # 물, 바람, 증기 → 날개
    s=''
    for i,(l,m) in enumerate((('물이 떨어진다','수력 발전'),('바람이 분다','풍력 발전'),('뜨거운 증기가 민다','화력 · 원자력 발전'))):
        x=i*232;cx,cy=x+150,58
        s+=f'<circle cx="{cx}" cy="{cy}" r="6"/>'+''.join(f'<path d="M{cx} {cy}q{26*math.cos(k)-9*math.sin(k):.1f} {26*math.sin(k)+9*math.cos(k):.1f} {42*math.cos(k):.1f} {42*math.sin(k):.1f}"/>' for k in[j*math.pi/3 for j in range(6)])
        if i==0:s+=f'<path d="M{x+30} 14q48 0 64 34M{x+30} 28q36 0 50 32M{x+84} 40l10 9l4-13" stroke="{Bl}" stroke-width="3.6"/>'
        if i==1:s+=f'<path d="M{x+26} 40q18-12 34 0t34 0M{x+26} 60q18-12 34 0t34 0M{x+26} 80q18-12 34 0t34 0" stroke="#7a8a99" stroke-width="3.6"/>'
        if i==2:s+=f'<path d="M{x+30} 90v-14h30v14zM{x+37} 68q-7-9 0-17t0-17M{x+53} 68q-7-9 0-17t0-17M{x+66} 44h28M{x+85} 36l9 8l-9 8" stroke="#e8590c" stroke-width="3.4"/>'
        s+=t(x+110,130,l,19,b=700)+t(x+110,153,m,18,'#555')
    return svg(696,162,s,660)
css+='h2{margin-top:6px}'
p1=f'''<div class="pg"><h1>발전기는 어떻게 전기를 만들까?</h1>
<h2>1. 코일은 "변화"만 알아채는 사람</h2>
<div class="two"><div>{still(0)}자석이 가만히 있으면<br><b>아무 일도 없다</b></div><div>{still(1)}자석이 움직이면<br>{P('전기가 생긴다!')}</div></div>
<div class="y">자석 주변에는 자석의 힘이 미치는 <b>자기장</b>이 있어. 코일은 자기장이 <b>있는지</b>가 아니라 <b>변하는지</b>에 반응해.<br>자기장이 변하면 코일에 전압이 생긴다 = {P('패러데이 법칙')}</div>
<h2>2. 그럼 계속 움직이게 하려면? 돌리면 되지!</h2>
<div>손으로 왔다 갔다 하면 팔이 아프잖아. 자석을 {P('회전')}시키면 끝없이 변해. 아래는 코일이 느끼는 자기장이야.</div>
{rot()}
<div>세다 → 없다 → 반대로 세다 → 없다. <b>계속 변하니까 전기도 계속 나온다.</b><br>방향이 자꾸 바뀌니까 나오는 전기도 방향이 바뀌는 {B('교류')}야.</div>
<h2>3. 세 칸만 외우기</h2>
{chain()}
<footer>1/2</footer></div>'''
p2=f'''<div class="pg"><h1>누가 돌려 줄까? + 면접 답</h1>
<h2>4. 발전소마다 다른 건 "돌리는 방법"뿐</h2>
{src3()}
<div class="y">빙글빙글 도는 에너지 = <b>운동 에너지</b> → 발전기 → <b>전기 에너지</b><br>발전기는 {P('운동 에너지를 전기 에너지로')} 바꾸는 장치야.</div>
<h2>5. 면접에서는 이렇게</h2>
<div class="y">Q. 발전기는 어떤 원리로 전기를 만드나요? (2025 기출)<br>
<b>"코일을 지나는 {P('자기장이 변하면')} 코일에 {P('전압')}이 생깁니다. 이것이 {P('패러데이 법칙')}입니다. 발전기는 자석이나 코일을 {P('회전')}시켜 자기장을 계속 변하게 해서, 운동 에너지를 전기 에너지로 바꿉니다."</b></div>
<table><tr><th style="width:44%">꼬리 질문</th><th>한 줄 답</th></tr>
<tr><td class="l">자석이 멈추면요?</td><td class="l">자기장이 변하지 않으니 전압이 생기지 않습니다.</td></tr>
<tr><td class="l">더 빨리 돌리면요?</td><td class="l">자기장이 더 빨리 변해서 전압이 커집니다.</td></tr></table>
<h2>가리고 풀어 보기</h2>
<div class="ln">① 자석을 코일 안에 넣고 가만히 두면 전기가 [ 생긴다 / 안 생긴다 ]</div>
<div class="ln">② 발전기에서 자석을 돌리는 이유는? 자기장을 계속</div>
<div class="ln">③ 자기장이 변하면 코일에 전압이 생기는 법칙의 이름은?</div>
<div class="ln">④ 발전기는 (　　　) 에너지를 (　　　) 에너지로 바꾼다</div>
<footer>2/2</footer></div>'''
open('x.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><style>{css}</style>{p1}{p2}')

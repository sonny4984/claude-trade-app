exec(open("../d15/th15.py").read())
O='#e07000'
def S(w,h,inner,k=0.9,x0=-60):return '<svg width="%d" height="%d" viewBox="%d 0 %d %d">%s</svg>'%(w*k,h*k,x0,w,h,inner)
def btype(I,par,ser,load,vtag=True,cur=''):
    # 전류원 x=60, 병렬 저항들, 직렬 ser, 부하 load(x=430)
    xs=[150+75*i for i in range(len(par))]; xr=xs[-1]
    s=ln([(60,104),(60,50),(xr+40,50)],R,5)+ln([(60,156),(60,210),(430,210)],G,5)
    s+=isrc(60,130,I)
    for x,r in zip(xs,par): s+=ln([(x,50),(x,85)],R,5)+zv(x,85,175)+ln([(x,175),(x,210)],G,5)+t(x+14,135,r,P,15)+'<circle cx="%d" cy="50" r="5" fill="%s"/><circle cx="%d" cy="210" r="5" fill="%s"/>'%(x,R,x,G)
    s+=zh(50,xr+40,xr+120)+t(xr+80,32,ser,P,15,'middle')+ln([(xr+120,50),(430,50),(430,85)],B,5)+zv(430,85,175)+ln([(430,175),(430,210)],G,5)+t(444,135,load,P,15)
    if vtag: s+=t(105,40,'V₁',R,15,'middle')+t(400,40,'V₂',B,15,'middle')
    return s+cur
def ctype(V,r1,r2,load,cur=''):
    s=ln([(60,106),(60,50),(110,50)],O,5)+vs(60,130,V)+zh(50,110,190)+t(150,32,r1,P,15,'middle')
    s+=ln([(190,50),(250,50)],R,5)+t(220,40,'V₁',R,15,'middle')+zh(50,250,330)+t(290,32,r2,P,15,'middle')
    s+=ln([(330,50),(430,50),(430,85)],B,5)+t(400,40,'V₂',B,15,'middle')+zv(430,85,175)+ln([(430,175),(430,210)],G,5)+t(444,135,load,P,15)
    s+=ln([(60,154),(60,210),(430,210)],G,5)
    return s+cur
dash=lambda x,y,w,h,c=GR:'<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="8 5" rx="8"/>'%(x,y,w,h,c)
# 변환 규칙 그림
def pairV(V,r):return ln([(60,106),(60,50),(110,50)],O,5)+vs(60,130,V)+zh(50,110,190)+t(150,32,r,P,15,'middle')+ln([(190,50),(220,50)],R,5)+ln([(60,154),(60,210),(220,210)],G,5)+term(225,50)+term(225,210)
def pairI(I,r):return ln([(60,104),(60,50),(150,50),(150,85)],R,5)+isrc(60,130,I)+zv(150,85,175)+t(164,135,r,P,15)+ln([(150,175),(150,210),(60,210),(60,156)],G,5)+ln([(150,50),(220,50)],R,5)+ln([(150,210),(220,210)],G,5)+term(225,50)+term(225,210)
rule='<div style="display:flex;align-items:center;justify-content:center;gap:6px">'+S(300,240,pairV('V','R'),0.62,-50)+'<div style="text-align:center;font-size:14px;line-height:1.6"><b style="color:#1a8a3a">I = V ÷ R →</b><br>(a→b, 이해 완료)<br><b style="color:#b040b0">← V = I × R</b><br>(b→c, 오늘 할 것)</div>'+S(300,240,pairI('I','R'),0.62,-50)+'</div>'
body=f'''<div class="page">
<h1>예제 4.3 그림 (b) → (c): 전원 변환을 거꾸로 한 번 더</h1>
<div class="sub">색: 빨강 = 위쪽 왼편 마디 V₁ · 파랑 = 부하 위 마디 V₂ · 회색 = 0V(바닥) · 주황 = 변환으로 새로 생긴 선</div>
<div class="box"><b>먼저 핵심</b>: 전원 변환은 <b>양방향</b>이야. R 값은 그대로 두고 자리만 바뀌어 (직렬 ⇄ 병렬).</div>
{rule}
<h2>1단계: (b)에서 3Ω, 6Ω이 왜 병렬?</h2>
{S(620,240,btype('4A',['3Ω','6Ω'],'2Ω','4Ω')+dash(118,62,150,130),0.82)}
<table class="tl"><tr><td style="width:8%">①</td><td>3Ω 양 끝 = <b style="color:#d22">빨강(V₁)</b> ↔ 회색. 6Ω 양 끝도 빨강 ↔ 회색. 4A도 빨강 ↔ 회색</td></tr>
<tr><td>②</td><td>양 끝이 같은 두 선 → <b>병렬</b>. 접기: 3∥6 = 18 ÷ 9 = <b>2Ω</b> (3보다 작나? ✓)</td></tr>
<tr><td>주의</td><td>오른쪽 2Ω은 양 끝이 빨강 ↔ <b>파랑</b>이라 같이 접으면 안 돼. 색이 다르면 병렬 아님</td></tr></table>
<h2>2단계: 접은 결과</h2>
{S(620,262,btype('4A',['2Ω'],'2Ω','4Ω')+dash(0,20,200,210,O)+t(100,252,'이 묶음 = "전류원 + 병렬 R"',O,14,'middle'),0.82)}
<p>점선 묶음을 봐. <b>4A와 병렬 2Ω</b>이야. 이건 a→b에서 만든 모양(전류원 + 병렬 R)이랑 똑같지? 그러니까 거꾸로 돌릴 수 있어.</p>
<div class="foot">ex_4_3 · 1/3</div></div>

<div class="page">
<h2 style="margin-top:0">3단계: 묶음을 전압원으로 되돌리기 (V = I × R)</h2>
<div style="display:flex;align-items:center;justify-content:center;gap:4px">{S(300,250,pairI('4A','2Ω'),0.7,-50)}<div style="font-size:16px;text-align:center"><b style="color:#b040b0">V = 4 × 2 = 8V</b><br>R 2Ω 그대로<br>병렬 → 직렬<br>⟶</div>{S(300,250,pairV('8V','2Ω'),0.7,-50)}</div>
<table class="tl"><tr><td style="width:8%">①</td><td>전압 = 전류 × 저항 = 4A × 2Ω = <b>8V</b> (a→b에서 12 ÷ 3 = 4 했던 걸 반대로)</td></tr>
<tr><td>②</td><td>2Ω은 값 그대로, 자리만 <b>전압원과 직렬</b>로 옮김</td></tr></table>
<h2>4단계: (c) 완성 → 한 바퀴 루프</h2>
{S(620,240,ctype('8V','2Ω (변환된 것)','2Ω (원래 것)','4Ω',arr(485,90,485,160,'i = 1A',493,130)),0.82)}
<table class="tl"><tr><td style="width:8%">①</td><td>이제 선이 <b>한 바퀴</b>뿐 → 전부 직렬 → 전류 하나. 저항 합 2 + 2 + 4 = <b>8Ω</b></td></tr>
<tr><td>②</td><td>i = 8V ÷ 8Ω = <b>1A</b>. 책 풀이의 "8 ÷ (4 + 4)"는 2 + 2를 먼저 묶어서 4로 쓴 것</td></tr></table>
<h2>검산: 마디 전압이 그대로인가?</h2>
<table><tr><th>마디</th><th>(b)에서</th><th>(c)에서</th></tr>
<tr><td style="color:#d22"><b>V₁</b></td><td>4A × (2∥6) = 4 × 1.5 = 6V</td><td>8 − 2 × 1 = 6V ✓</td></tr>
<tr><td style="color:#1f5fe0"><b>V₂</b></td><td>1A × 4Ω = 4V</td><td>6 − 2 × 1 = 4V ✓</td></tr></table>
<div class="warn" style="font-size:13px"><b>왜 이렇게 바꿔?</b> (b)는 갈래길이 있어서 전류 나누기를 해야 해. (c)는 한 바퀴라서 <b>나누기 한 번</b>(V ÷ 전체 R)이면 끝이야. 변환은 회로를 "한 바퀴"로 만드는 도구야.</div>
<div class="foot">ex_4_3 · 2/3</div></div>

<div class="page">
<h1>연습: (b) → (c) 같은 순서로</h1>
<div class="sub">순서: ① 색으로 병렬 찾기 → 접기 ② V = I × R로 전압원 ③ 한 바퀴 합 → i = V ÷ 합. 답은 아래</div>
<p><b>P1</b> 부하 4Ω 전류 i = ?</p>
{S(620,250,btype('6A',['3Ω','6Ω'],'2Ω','4Ω')+arr(485,90,485,160,'i = ?',493,130)+box(40,218,120,'병렬 = ___ Ω')+box(175,218,120,'V = ___ V',P)+box(310,218,100,'i = ___ A',B),0.82)}
<p><b>P2</b> 부하 3Ω 전류 i = ?</p>
{S(620,250,btype('3A',['4Ω','4Ω'],'1Ω','3Ω')+arr(485,90,485,160,'i = ?',493,130)+box(40,218,120,'병렬 = ___ Ω')+box(175,218,120,'V = ___ V',P)+box(310,218,100,'i = ___ A',B),0.82)}
<h2>답 (풀고 나서 보기)</h2>
<table class="tl"><tr><td style="width:8%">P1</td><td>3∥6 = <b>2Ω</b> → V = 6 × 2 = <b>12V</b> (직렬 2Ω) → 합 2 + 2 + 4 = 8Ω → i = 12 ÷ 8 = <b>1.5A</b></td></tr>
<tr><td>P2</td><td>4∥4 = <b>2Ω</b> → V = 3 × 2 = <b>6V</b> (직렬 2Ω) → 합 2 + 1 + 3 = 6Ω → i = 6 ÷ 6 = <b>1A</b></td></tr></table>
<div class="box">다 풀면 채팅으로 "P1 __, P2 __" + 한 줄: <b>b→c에서 8V는 어떻게 나왔어?</b></div>
<div class="foot">ex_4_3 · 3/3</div></div>'''
open('body.html','w').write(body)

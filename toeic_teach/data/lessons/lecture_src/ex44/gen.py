exec(open("../d15/th15.py").read())
def S(w,h,inner,k=0.85,x0=-70):return '<svg width="%d" height="%d" viewBox="%d 0 %d %d">%s</svg>'%(w*k,h*k,x0,w,h,inner)
def fig(mode,extra=''):
    lt=G if mode=='rth' else R
    s=''
    if mode=='rth': s+=ln([(60,50),(60,210)],G,5)+t(48,135,'단락(전선)',G,13,'end')
    else: s+=ln([(60,106),(60,50)],R,5)+vs(60,130,'24V')+ln([(60,154),(60,210)],G,5)
    s+=ln([(60,50),(110,50)],lt,5)+zh(50,110,190)+t(150,32,'4Ω',P,15,'middle')
    s+=ln([(190,50),(310,50)],B,5)+ln([(250,50),(250,85)],B,5)+zv(250,85,175)+ln([(250,175),(250,210)],G,5)+t(266,135,'12Ω',P,15)
    s+='<circle cx="250" cy="50" r="6" fill="%s"/>'%B
    s+=zh(50,310,390)+t(350,32,'1Ω',P,15,'middle')+ln([(390,50),(433,50)],B,5)+term(440,50)+t(455,55,'a',K,16)
    s+=ln([(60,210),(433,210)],G,5)+term(440,210)+t(455,215,'b',K,16)
    return s+extra
tag=lambda x,y,s,c:t(x,y,s,c,14,'middle')
body=f'''<div class="page">
<h1>예제 4.4 테브난: 왜 12/(4+12)이고, 왜 4∥12야?</h1>
<div class="sub">색: 빨강 = 24V 선 · 파랑 = 가운데 마디 · 회색 = 0V(바닥) · 오늘 푼 중첩 (b)·(c)랑 똑같은 모양이야</div>
<h2>① V<sub>Th</sub>: 단자 a-b를 열어둔 채로 전압 재기</h2>
{S(620,240,fig('vth',tag(350,80,'전류 0 → 전압 0',GR)+tag(150,80,'4Ω엔 6V',R)+arr(310,95,310,165,'18V',318,135,B)))}
<table class="tl">
<tr><td style="width:8%">1</td><td>a-b가 <b>열려 있음</b> → 1Ω 쪽으로 갈 길이 끊김 → 1Ω엔 <b>전류 0</b> → V = I × R = 0 × 1 = <b>0V</b>. 그래서 1Ω 양 끝이 <b style="color:#1f5fe0">같은 파랑</b></td></tr>
<tr><td>2</td><td>a도 파랑, 12Ω 위도 파랑 → <b>V<sub>Th</sub> = 12Ω 양 끝 전압</b></td></tr>
<tr><td>3</td><td>남은 길: 24V → 4Ω → 12Ω → 바닥. 한 길뿐 → <b>직렬</b> → 전압은 저항비 <b>그대로</b> 4 : 12 = 1 : 3으로 나눔</td></tr>
<tr><td>4</td><td>12Ω 몫 = <b>내 몫 ÷ 합 × 전원</b> = 12/(4+12) × 24 = 3/4 × 24 = <b>18V</b> ← 동그라미 친 12가 "내 몫"</td></tr>
<tr><td>검산</td><td>4Ω 몫 = 4/16 × 24 = 6V · 6 + 18 = 24 ✓</td></tr></table>
<div class="box" style="font-size:13.5px">오늘 푼 중첩 (b)랑 같은 식이야: 3/(6+3) × 12 = 4V. <b>직렬 = 저항비 그대로 = 내 몫/합 × 전원</b></div>
<div class="foot">ex_4_4 · 1/2</div></div>

<div class="page">
<h2 style="margin-top:0">② R<sub>Th</sub>: 24V를 끄고(전선) a-b에서 들여다보기</h2>
{S(620,240,fig('rth',arr(530,130,470,130,'',0,0,GR)+t(475,160,'a-b에서 봄',GR,13)))}
<table class="tl">
<tr><td style="width:8%">1</td><td>전압원 끄기 = 전압 0 = <b>전선</b>. 그러면 4Ω 왼쪽 끝이 바닥이랑 이어져서 <b>회색</b></td></tr>
<tr><td>2</td><td>4Ω 양 끝 = 회색 ↔ 파랑, 12Ω 양 끝 = 파랑 ↔ 회색. <b>양 끝이 같은 두 선</b> → <b>병렬</b> ← 동그라미 친 (4∥12)</td></tr>
<tr><td>3</td><td>접기: 4∥12 = 48 ÷ 16 = <b>3Ω</b> (4보다 작나? 3 &lt; 4 ✓)</td></tr>
<tr><td>4</td><td>a에서 들어가면 1Ω을 먼저 지나고 그다음 3Ω 묶음 → 한 줄로 이어짐 → <b>직렬</b> → 3 + 1 = <b>4Ω</b></td></tr></table>
<div class="box" style="font-size:13.5px">이것도 오늘 중첩 (c)랑 같아: 전압원 끄면 전선 → 6Ω, 3Ω이 병렬 → 2Ω. <b>전압원 끄기 = 전선 → 양 끝 색 보고 병렬 찾기</b></div>
<h2>③ 결과: 테브난 등가회로</h2>
<table><tr><th>V<sub>Th</sub></th><th>R<sub>Th</sub></th><th>부하 R<sub>L</sub> 연결</th></tr>
<tr><td><b>18V</b> (열고 잼, 직렬 나누기)</td><td><b>4Ω</b> (끄고 봄, 병렬 접기 + 1Ω)</td><td>i<sub>L</sub> = 18 ÷ (4 + R<sub>L</sub>) → 2Ω이면 3A</td></tr></table>
<h2>바로 확인: 책 연습 4.2</h2>
<p>10V, 직렬 2Ω, 병렬 2Ω, 단자 a-b. 위 ①②와 같은 순서로 V<sub>Th</sub>, R<sub>Th</sub> 구해서 채팅으로 보내. (답은 책 부록 C)</p>
<div class="foot">ex_4_4 · 2/2</div></div>'''
open('body.html','w').write(body)

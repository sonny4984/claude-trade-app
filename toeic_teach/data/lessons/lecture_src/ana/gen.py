exec(open("../d15/th15.py").read())
def S(w,h,inner,k=0.85,x0=0):return '<svg width="%d" height="%d" viewBox="%d 0 %d %d">%s</svg>'%(w*k,h*k,x0,w,h,inner)
W='#7fb8ff'
def road(x1,x2,y,h=40,c='#ddd'):return '<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>'%(x1,y-h/2,x2-x1,h,c)
def narrow(x1,x2,y,lab):return '<rect x="%d" y="%d" width="%d" height="14" fill="#c9a0dc" stroke="#b040b0" stroke-width="2"/>'%(x1,y-7,x2-x1)+t((x1+x2)/2,y-16,lab,P,14,'middle')
def car(x,y):return '<rect x="%d" y="%d" width="16" height="10" rx="3" fill="#1f5fe0"/>'%(x-8,y-5)
# 직렬 그림: 한 길에 좁은 구간 2개
ser=road(20,560,60)+narrow(140,240,60,'좁은 길 2')+narrow(340,540,60,'좁은 길 4')+''.join(car(x,60) for x in (50,80,290))+t(30,110,'차 100대가 들어가면 → 좁은 길 2도 100대, 좁은 길 4도 100대 (같은 길이니까)',K,13)+t(30,132,'힘든 정도(전압)는 길 길이대로 나눔: 2 : 4 = 1 : 2',R,13)
# 병렬 그림: 갈래길
par=road(20,150,90)+road(430,560,90)+'<polyline points="150,90 200,40 380,40 430,90" fill="none" stroke="#ddd" stroke-width="30"/><polyline points="150,90 200,140 380,140 430,90" fill="none" stroke="#ddd" stroke-width="30"/>'+narrow(240,340,40,'창구 1')+narrow(240,340,140,'창구 2')+car(60,90)+car(100,90)+car(210,40)+car(210,140)+t(30,185,'톨게이트 창구가 2개 → 하나일 때보다 훨씬 잘 빠짐 → 합친 저항은 더 작아짐',K,13)+t(30,207,'같은 창구 2개 = 막힘이 딱 절반 · 그래서 병렬 값은 항상 제일 작은 것보다 작음',GR,13)
def c42(mode,extra=''):
    s=''
    if mode=='off': s+=ln([(60,50),(60,210)],G,5)+t(48,135,'전선',G,14,'end')
    else: s+=ln([(60,106),(60,50)],R,5)+vs(60,130,'10V')+ln([(60,154),(60,210)],G,5)
    s+=ln([(60,50),(110,50)],G if mode=='off' else R,5)+zh(50,110,190)+t(150,32,'2Ω (위)',P,15,'middle')
    s+=ln([(190,50),(333,50)],B,5)+ln([(260,50),(260,85)],B,5)+zv(260,85,175)+ln([(260,175),(260,210)],G,5)+t(276,135,'2Ω (아래)',P,15)
    s+='<circle cx="260" cy="50" r="6" fill="%s"/>'%B+term(340,50)+t(355,55,'a',K,16)+ln([(60,210),(333,210)],G,5)+term(340,210)+t(355,215,'b',K,16)
    return s+extra
body=f'''<div class="page">
<h1>비유로 다시: 전기 = 물이 흐르는 길</h1>
<div class="sub">공식 외우기 전에 그림부터. 이 3개만 잡으면 4장이 다 풀려</div>
<table><tr><th>회로 말</th><th>비유</th><th>한 줄</th></tr>
<tr><td><b style="color:#d22">전압 V</b></td><td>물의 <b>높이 차</b> (언덕)</td><td>높은 데서 낮은 데로 흐름</td></tr>
<tr><td><b style="color:#1a8a3a">전류 I</b></td><td>흐르는 <b>물(차)의 양</b></td><td>1초에 몇 대 지나가나</td></tr>
<tr><td><b style="color:#b040b0">저항 R</b></td><td><b>좁은 길</b></td><td>숫자 클수록 더 막힘</td></tr></table>
<h2>도구 1: 직렬 = 한 줄로 이어진 길</h2>
{S(580,145,ser)}
<div class="box">그래서 직렬은 <b>저항비 그대로</b> 나눠: 내 몫 ÷ 합 × 전체. (긴 길이 더 힘든 것처럼 큰 저항이 전압을 더 가져감)</div>
<h2>도구 2: 병렬 = 갈래길 (톨게이트 창구)</h2>
{S(580,220,par)}
<div class="box">계산: <b>곱 ÷ 합</b>. 같은 값 두 개면 <b>절반</b> (4∥4 = 2, 2∥2 = <b>1</b>, 6∥6 = 3)</div>
<div class="foot">비유 · 1/3</div></div>

<div class="page">
<h1>전원 끄기 = 펌프·수도꼭지 끄기</h1>
<table><tr><th>전원</th><th>비유</th><th>끄면</th><th>회로에서</th></tr>
<tr><td>전압원</td><td>물을 위로 올리는 <b>펌프</b> (높이 차를 만듦)</td><td>높이 차 0 → 그냥 <b>평평한 길</b></td><td><b>전선</b></td></tr>
<tr><td>전류원</td><td>정해진 양을 내보내는 <b>수도꼭지</b></td><td>흐름 0 → <b>막힌 길</b></td><td><b>끊김</b></td></tr></table>
<h2>테브난 = 콘센트에서 본 집 배관</h2>
<p>집 안 배관이 아무리 복잡해도, 벽 콘센트 a-b에서 보면 딱 두 개로 보여: <b style="color:#d22">물탱크 하나 (V<sub>Th</sub>)</b> + <b style="color:#b040b0">좁은 관 하나 (R<sub>Th</sub>)</b>.</p>
<table class="tl">
<tr><td style="width:22%"><b>V<sub>Th</sub> 구하기</b></td><td><b>꼭지를 잠그고 높이를 재.</b> a-b를 열어두면 물이 안 흘러. 흐름이 없으면 좁은 길에서 높이가 안 떨어져. 그래서 a의 높이 = 가운데 마디 높이야.</td></tr>
<tr><td><b>R<sub>Th</sub> 구하기</b></td><td><b>펌프를 끄고 a-b에서 입으로 불어봐.</b> 얼마나 막혀 있나 = R<sub>Th</sub>. 펌프 자리가 평평한 길(전선)이 되니까, 갈래길이 생기면 병렬로 접어.</td></tr></table>
<div class="warn">외울 한 줄: <b>V<sub>Th</sub> = 열고 잰다 · R<sub>Th</sub> = 끄고 본다</b></div>
<div class="foot">비유 · 2/3</div></div>

<div class="page">
<h1>연습 4.2를 비유로 한 단계씩</h1>
<h2>① V<sub>Th</sub>: 열고 잰다 → 도구 1 (직렬)</h2>
{S(540,240,c42('on',arr(232,95,232,165,'5V',204,135,B)),0.75,-70)}
<p>a-b가 열려 있으니 물은 10V → 위 2Ω → 아래 2Ω → 바닥, <b>한 줄</b>로만 흘러. 길이가 2 : 2 = 1 : 1이니까 높이 10V를 <b>반반</b>: 아래 2Ω 몫 = 2/(2+2) × 10 = <b>5V</b> ✅ (너 맞혔어)</p>
<h2>② R<sub>Th</sub>: 끄고 본다 → 도구 2 (병렬)</h2>
{S(540,240,c42('off',arr(450,130,368,130,'',0,0,GR)+t(372,160,'a-b에서 불어봄',GR,13)),0.75,-70)}
<table class="tl">
<tr><td style="width:8%">1</td><td>펌프(10V) 끄기 → <b>평평한 길(전선)</b> → 왼쪽 세로선이 바닥이랑 같은 <b>회색</b></td></tr>
<tr><td>2</td><td>a에서 불면 바람이 <b>두 갈래</b>로 나뉨: 위 2Ω 지나 회색으로, 아래 2Ω 지나 회색으로 → <b>갈래길 = 병렬</b></td></tr>
<tr><td>3</td><td>같은 창구 2개 → 막힘이 절반 → 2∥2 = <b>1Ω</b> (곱 ÷ 합 = 4 ÷ 4 = 1 · 2보다 작나? ✓)</td></tr></table>
<div class="box" style="font-size:16px">답: <b>V<sub>Th</sub> = 5V, R<sub>Th</sub> = 1Ω</b> → 콘센트에서 보면 "5V 물탱크 + 1Ω 관"</div>
<div class="box">확인 1줄 (채팅): <b>"R<sub>Th</sub>에서 두 2Ω이 왜 병렬이야?"</b> → 비유로 대답해봐 (갈래길·창구 아무거나)</div>
<div class="foot">비유 · 3/3</div></div>'''
open('body.html','w').write(body)

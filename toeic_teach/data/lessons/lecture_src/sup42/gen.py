exec(open("../d15/th15.py").read())
def bx(x,y,w,s,c=GR):return '<rect x="%d" y="%d" width="%d" height="28" fill="white" stroke="%s" stroke-width="2" rx="5"/>'%(x,y,w,c)+t(x+w/2,y+19,s,c,14,'middle')
def tag(x,y,s,c):return '<rect x="%d" y="%d" width="%d" height="22" rx="11" fill="%s"/>'%(x,y,len(s)*8+14,c)+t(x+7+len(s)*4,y+16,s,'#fff',13,'middle')
def fig(V,Ra,Rb,I,mode,vn='v₂',top=None,ntop=None,labels=True,cur=None):
    # 좌표: 왼쪽 x=60, Ra 110-190, 마디 x=240, Rb 수직, 오른쪽 x=360, 위 y=50, 아래 y=210
    lt=R if mode in('full','b') else G
    nc=B
    s=''
    if mode=='c': s+=ln([(60,50),(60,210)],G,5)+t(48,135,'단락(전선)',G,13,'end')
    else: s+=ln([(60,106),(60,50)],lt,5)+ln([(60,154),(60,210)],G,5)+vs(60,130,V)
    s+=ln([(60,50),(110,50)],lt,5)+zh(50,110,190)+ln([(190,50),(360,50)],nc,5)+ln([(240,50),(240,85)],nc,5)+zv(240,85,175)+ln([(240,175),(240,210)],G,5)+ln([(60,210),(360,210)],G,5)
    s+='<circle cx="240" cy="50" r="6" fill="#1f5fe0"/>'+t(150,32,Ra,P,15,'middle')+t(256,135,Rb,P,15)+t(240,30,vn,B,15,'middle')
    if mode=='b': s+=ln([(360,50),(360,105)],nc,5)+term(360,112)+term(360,150)+ln([(360,157),(360,210)],G,5)+t(374,136,'개방(끊김)',G,13)
    else: s+=ln([(360,50),(360,104)],nc,5)+ln([(360,156),(360,210)],G,5)+isrc(360,130,I)
    if cur: s+=cur
    return s
def svg(w,h,inner,k=1.0):return '<svg width="%d" height="%d" viewBox="-70 0 %d %d">%s</svg>'%(w*k,h*k,w,h,inner)
F=lambda m,**kw: svg(520,240,fig('12V','6Ω','3Ω','1A',m,**kw),0.82)
# 문제
def prob_b(V,Ra,Rb,n):return svg(560,280,fig(V,Ra,Rb,'',"b",vn='v = ?')+bx(60,238,140,'전류 = ___ A')+bx(215,238,150,'%s 전압 = ___ V'%Rb,B),0.82)
def prob_c(I,Ra,Rb,n):return svg(560,280,fig('',Ra,Rb,I,"c",vn='v = ?')+bx(60,238,150,'%s∥%s = ___ Ω'%(Ra,Rb))+bx(225,238,130,'v = ___ V',B),0.82)
bonus=svg(560,280,fig('12V','2Ω','4Ω','3A','full',vn='v = ?')+bx(20,238,120,"v' = ___ V")+bx(150,238,120,"v'' = ___ V")+bx(280,238,110,'v = ___ V',B),0.82)
body=f'''<div class="page">
<h1>그림 4.2 (b)·(c) 다시: 중첩에서 "하나만 켠 회로" 푸는 법</h1>
<div class="sub">책 4.2절 예제 · 색: 빨강 = 12V 선 · 파랑 = 구하려는 마디 v₂ · 회색 = 0V(바닥)</div>
<div class="box"><b>먼저 규칙 2줄</b> (K2에서 했던 것): 전원을 끈다 = 값을 0으로 만든다.<br>① 전압원 끄기 → 전압 0 → <b>전선(단락)</b> &nbsp; ② 전류원 끄기 → 전류 0 → <b>끊김(개방)</b></div>
<div style="display:flex;justify-content:space-between"><div><p style="text-align:center"><b>(a) 원래</b></p>{svg(520,240,fig('12V','6Ω','3Ω','1A','full'),0.43)}</div><div><p style="text-align:center"><b>(b) 12V만</b></p>{svg(520,240,fig('12V','6Ω','3Ω','1A','b',vn="v₂'"),0.43)}</div><div><p style="text-align:center"><b>(c) 1A만</b></p>{svg(520,240,fig('12V','6Ω','3Ω','1A','c',vn="v₂''"),0.43)}</div></div>
<h2>(b) 12V만 켰다 → 1A 전류원은 끊김</h2>
{F('b',vn="v₂' = ?",cur=arr(120,70,180,70,'4/3 A',125,92))}
<table class="tl"><tr><td style="width:8%">1</td><td>오른쪽이 <b>끊겼으니</b> 전류가 갈 길이 하나뿐: 12V → 6Ω → 3Ω → 바닥. 한 길로만 흐르면 = <b>직렬</b></td></tr>
<tr><td>2</td><td>직렬은 <b>전류가 같고 전압을 나눠 가짐</b>. 저항비 6 : 3 = 2 : 1 → 12V를 <b>그대로(안 뒤집고)</b> 2 : 1로 → 6Ω에 8V, 3Ω에 <b>4V</b></td></tr>
<tr><td>3</td><td>v₂'는 3Ω 양 끝(파랑 ↔ 회색) 전압 = <b>4V</b>. 책 식 <b>3/(6+3) × 12</b> = "내 몫 ÷ 전체 × 전원" = 3/9 × 12 = 4</td></tr>
<tr><td>검산</td><td>전류 12 ÷ (6 + 3) = 4/3 A → 3Ω 전압 4/3 × 3 = 4V ✓ · 8 + 4 = 12V ✓</td></tr></table>
<div class="foot">sup_4_2 · 1/5</div></div>

<div class="page">
<h2 style="margin-top:0">(c) 1A만 켰다 → 12V 전압원은 전선</h2>
{F('c',vn="v₂'' = ?",cur=arr(295,90,295,165,'2/3 A',303,100)+arr(190,72,130,72,'1/3 A',135,94))}
<table class="tl"><tr><td style="width:8%">1</td><td>12V 자리가 <b>전선</b>이 됨 → 왼쪽 세로선이 바닥과 이어져서 <b>회색(0V)</b>. 그러면 6Ω의 왼쪽 끝도 회색</td></tr>
<tr><td>2</td><td>6Ω 양 끝 = 파랑 ↔ 회색, 3Ω 양 끝 = 파랑 ↔ 회색. <b>양 끝이 같은 두 선</b>이니까 = <b>병렬</b> (책: "같은 두 마디 사이에 있는 병렬")</td></tr>
<tr><td>3</td><td>병렬 접기: 6∥3 = 18 ÷ 9 = <b>2Ω</b> (3보다 작나? ✓). 1A가 2Ω 하나로 흐르는 것과 같음</td></tr>
<tr><td>4</td><td>v₂'' = 전류 × 저항 = 1 × 2 = <b>2V</b></td></tr>
<tr><td>검산</td><td>1A를 저항비 6 : 3 = 2 : 1을 <b>뒤집어</b> 1 : 2로 → 6Ω에 1/3 A, 3Ω에 2/3 A → 6Ω 전압 1/3 × 6 = 2V, 3Ω 전압 2/3 × 3 = 2V ✓ (병렬이라 같아야 함)</td></tr></table>
<h2>3) 더한다</h2>
<p>v₂ = v₂' + v₂'' = 4 + 2 = <b>6V</b>. 하나씩 켜서 구한 값을 더하면 원래 회로 값.</p>
<h2>한 장 정리</h2>
<table><tr><th>켠 것</th><th>끈 것 → 모양</th><th>남은 회로</th><th>식</th></tr>
<tr><td>전압원만 (b)</td><td>전류원 → <b>끊김</b></td><td>저항 둘이 <b>직렬</b></td><td>전압을 저항비 <b>그대로</b> 나눔: 내 몫/(합) × V</td></tr>
<tr><td>전류원만 (c)</td><td>전압원 → <b>전선</b></td><td>저항 둘이 <b>병렬</b></td><td>접어서 R<sub>병렬</sub> → v = I × R<sub>병렬</sub></td></tr></table>
<div class="warn" style="font-size:12.5px">자주 하는 실수: (c)에서 "6Ω이랑 3Ω이 위아래로 이어졌으니 직렬"이라고 보기. → <b>양 끝 색을 확인</b>해. 둘 다 파랑 ↔ 회색이면 병렬이야.</div>
<div class="foot">sup_4_2 · 2/5</div></div>

<div class="page">
<h1>연습 ① (b)형: 전압원만 켠 회로 (전류원은 끊김)</h1>
<div class="sub">풀이 순서: 끊김 확인 → 직렬 → 저항비 그대로 나누기 → 검산(더하면 전원 전압). 답은 p.5</div>
<p><b>B1</b></p>{prob_b('12V','2Ω','4Ω',1)}
<p><b>B2</b></p>{prob_b('10V','3Ω','2Ω',2)}
<p><b>B3</b></p>{prob_b('18V','6Ω','12Ω',3)}
<div class="foot">sup_4_2 · 3/5</div></div>

<div class="page">
<h1>연습 ② (c)형: 전류원만 켠 회로 (전압원은 전선)</h1>
<div class="sub">풀이 순서: 왼쪽 선이 회색 → 두 저항 양 끝 색 확인 → 병렬 접기 → v = I × R → 검산(전류 나누기). 답은 p.5</div>
<p><b>C1</b></p>{prob_c('3A','6Ω','3Ω',1)}
<p><b>C2</b></p>{prob_c('2A','4Ω','4Ω',2)}
<p><b>C3</b></p>{prob_c('1A','12Ω','6Ω',3)}
<div class="foot">sup_4_2 · 4/5</div></div>

<div class="page">
<h1>보너스 (b)+(c) 합치기 · 그리고 답</h1>
<p><b>보너스</b> 원래 회로에서 중첩으로 v 구하기: v' (12V만) + v'' (3A만)</p>{bonus}
<h2>답</h2>
<table class="tl">
<tr><td style="width:10%">B1</td><td>직렬 2 + 4 = 6Ω → 전류 12 ÷ 6 = <b>2A</b> · 비율 2 : 4 = 1 : 2 → 4Ω 전압 <b>8V</b> (= 4/6 × 12) · 검산 4 + 8 = 12 ✓</td></tr>
<tr><td>B2</td><td>3 + 2 = 5Ω → <b>2A</b> · 2Ω 전압 2/5 × 10 = <b>4V</b> · 검산 6 + 4 = 10 ✓</td></tr>
<tr><td>B3</td><td>6 + 12 = 18Ω → <b>1A</b> · 12Ω 전압 12/18 × 18 = <b>12V</b> · 검산 6 + 12 = 18 ✓</td></tr>
<tr><td>C1</td><td>6∥3 = <b>2Ω</b> → v = 3 × 2 = <b>6V</b> · 검산: 3A를 1 : 2로 → 6Ω 1A(6V), 3Ω 2A(6V) ✓</td></tr>
<tr><td>C2</td><td>4∥4 = 16 ÷ 8 = <b>2Ω</b> (같은 두 개면 반) → v = 2 × 2 = <b>4V</b> · 검산 1A씩, 1 × 4 = 4V ✓</td></tr>
<tr><td>C3</td><td>12∥6 = 72 ÷ 18 = <b>4Ω</b> → v = 1 × 4 = <b>4V</b> · 검산 12Ω 1/3 A(4V), 6Ω 2/3 A(4V) ✓</td></tr>
<tr><td>보너스</td><td>v' = 4/6 × 12 = <b>8V</b> (B1과 같음) · v'' = 3 × (2∥4) = 3 × 8/6 = <b>4V</b> · v = 8 + 4 = <b>12V</b></td></tr></table>
<div class="box"><b>다 풀면 채팅으로</b>: "B __/3, C __/3" + 틀린 번호. 그다음 원래 순서(노튼 영상 → p.51 → 3줄)로 돌아가.</div>
<div class="foot">sup_4_2 · 5/5</div></div>'''
open('body.html','w').write(body)

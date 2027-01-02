import re as _re
B='/home/user/claude-trade-app/toeic_teach/data/lessons/'
g={};exec(open(B+'lecture_src/m1227/gen.py').read().split("\nF='morning_1227'")[0],g)
z={q[1]:q for q in g['Q']};qcard,acard,c=g['qcard'],g['acard'],g['c'];T=c['T']
def rq(i,n,lab,memo=None,fill=0,tip=None):
    q=list(z[i]);q[0]=n;q[3]=lab
    if memo:q[8]=memo
    if fill!=0:q[10]=fill
    if tip:q[5]=tip
    return tuple(q)
Q=[
(1,'E14','전공','복습 ★ 최소3 (기출 25)','sin, cos, log를 미분하면 뭐가 되나요?',
 '어제 셋 다 맞힌 문제. 몸풀기로 한 번만 꺼내 보기.',
 ['sin → cos','cos → −sin','자연로그 x → x분의 1'],
 '사인을 미분하면 코사인, 코사인을 미분하면 마이너스 사인입니다. 자연로그 x를 미분하면 x분의 1입니다.',
 '꼬리 "왜 x분의 1이죠?" → 로그 그래프는 x가 커질수록 완만해져서 기울기도 x분의 1로 작아집니다.','책 A.2 p.131~132',None),
rq('P4',2,'새 ★ 최소3 · 사실만 적기 (기출 25)','답 카드의 문장은 아직 외우지 마. 네 사실 3개를 보내 주면 네 말투로 다시 만들어 줄게.',
 '① 전공 공부를 시작한 달: ______월 &nbsp; ② 자신 있게 설명할 개념 3개: ______, ______, ______ &nbsp; ③ 아직 부족한 것 1개: ______'),
rq('E20+',3,'복습 ★ 최소3 (기출 25)','순서는 돌린다 → 자기장이 변한다 → 전압이 생긴다. 꼬리 "자석이 멈추면요?" → 자기장이 변하지 않으므로 전압이 생기지 않습니다.',
 '자석을 돌리면 ______이 계속 변하고, 그러면 코일에 ______이 생긴다. 이것이 ______ 법칙이다.','코일은 변화만 알아채는 사람. 가만히 있으면 모르고, 움직여야 "어!" 하고 반응해. 그림은 어제 발전기 PDF 1쪽.'),
rq('E36',4,'복습 (카페 후기)','커패시터만 조심: 직류는 꽉 차면 멈춘다, 교류는 흐른다. "직렬"이 아니라 직류. 셋을 통째로 말하면 ⓑ.',None,'울퉁불퉁한 길 / 앞뒤로 흔드는 카트 / 물통. 그림은 어제 커패시터 물통 그림.'),
rq('E32',5,'복습 (25 정리글)','먼저 올리는 건 전압. 선형이라서 중첩을 쓸 수 있는 거야(순서 조심). 꼬리 "선형이 무슨 뜻이죠?" → 입력과 출력의 그래프가 원점을 지나는 직선이라는 뜻입니다.',0,'사과 1개 1000원, 2개 2000원이면 선형. "1+1 행사"가 끼면 선형이 아니야.'),
rq('E26',6,'복습 (기출 25)','방해가 커지면 전류는 무조건 작아져. 꼬리 "커패시터라면요?" → 반대로 방해가 작아져서 전류가 커집니다.'),
(7,'E20','전공','새 (오늘 개념, 기출 25·26)','맥스웰 방정식에 대해 아나요?',
 '전기와 자기의 규칙 4줄. 셋째 줄은 어제 배운 발전기야. 그림은 7쪽.',
 ['전하 → 전기장','자석은 N·S가 항상 함께','변하는 자기장 → 전기장 / 전류 → 자기장'],
 '맥스웰 방정식은 전기와 자기의 관계를 정리한 네 개의 식입니다. 첫째, 전하는 전기장을 만듭니다. 둘째, 자석의 N극과 S극은 따로 떼어 낼 수 없습니다. 셋째, 변하는 자기장은 전기장을 만듭니다. 넷째, 전류와 변하는 전기장은 자기장을 만듭니다.',
 '식은 안 외워도 돼. 꼬리 "어디에 쓰이나요?" → 셋째가 발전기의 원리입니다.','책 5장 p.69',
 '① 전하 → ______ &nbsp; ② 자석은 N·S가 항상 ______ &nbsp; ③ 변하는 ______ → 전기장 &nbsp; ④ 전류 → ______'),
(8,'E21','전공','복습 (25 확통 공식 대비 연습)','순열과 조합의 차이는 무엇인가요?',
 '회장·부회장 뽑기와 청소 당번 2명 뽑기. 둘은 뭐가 다를까?',
 ['순열: 순서 있음','조합: 순서 없음','5명 중 2명: 20 / 10'],
 '순열은 순서를 생각해서 뽑는 경우의 수이고, 조합은 순서를 생각하지 않고 뽑는 경우의 수입니다. 예를 들어 다섯 명 중 회장과 부회장을 뽑으면 20가지, 청소 당번 두 명을 뽑으면 10가지입니다.',
 '이 질문 문장은 내가 만든 거야(기출은 "확통 공식"까지만 알려짐). 어제 확통 5문제의 1·2번으로 연습.','확통 5문제 PDF',None),
rq('P27',9,'복습 · 빈칸형 (카페 후기)'),
rq('P2',10,'복습 · 장면 찾기 (기출 20·24·25·26)'),
]
R,BL='#d22','#1d5fd1'
A='<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>'
def pan(s):return f'<svg viewBox="0 0 300 150" width="300">{A}{s}</svg>'
def ch(x,y,l,col):return f'<circle cx="{x}" cy="{y}" r="17" fill="{col}"/>'+T(x,y+7,l,'#fff',22)
ln=lambda p,col,w=2.6,m=1:f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{w}"'+(' marker-end="url(#ar)"' if m else '')+'/>'
def mag(x,y,w=80):return f'<rect x="{x}" y="{y}" width="{w/2}" height="30" fill="#ffb3b3" stroke="#222" stroke-width="2"/><rect x="{x+w/2}" y="{y}" width="{w/2}" height="30" fill="#b9d4ff" stroke="#222" stroke-width="2"/>'+T(x+w/4,y+21,'N','#222',16)+T(x+w*3/4,y+21,'S','#222',16)
m1=pan(ln('M88 75H208',R)+ln('M84 62Q150 10 213 58',R)+ln('M84 88Q150 140 213 92',R)+ch(70,75,'+',R)+ch(228,75,'−',BL))
m2=pan(mag(100,14,100)+ln('M150 50V80','#555')+T(196,72,'잘라도','#555',15)+mag(50,96,84)+mag(166,96,84))
coil=''.join(f'<ellipse cx="{186+i*13}" cy="78" rx="9" ry="34" fill="none" stroke="#b35c00" stroke-width="3.4"/>' for i in range(5))
m3=pan(mag(42,63,90)+f'<path d="M52 44H122" stroke="{R}" stroke-width="3" fill="none" marker-start="url(#ar)" marker-end="url(#ar)"/>'+T(87,27,'움직이면',R,15)+coil+T(212,138,'전압!',R,17))
m4=pan(ln('M150 140V12','#d08000',5)+T(172,24,'전류','#b36b00',16,'start')+f'<ellipse cx="150" cy="80" rx="62" ry="20" fill="none" stroke="{BL}" stroke-width="2.8"/><ellipse cx="150" cy="80" rx="98" ry="34" fill="none" stroke="{BL}" stroke-width="2" stroke-dasharray="7 5"/><path d="M150 60V46" stroke="#d08000" stroke-width="5"/>'+T(264,80,'자기장',BL,15,'start').replace('x="264"','x="252"'))
F='morning_1228'
st=next(l for l in open(B+'lecture_src/m1223/gen.py').read().split('\n') if l.startswith("st='''"))[6:-3]
rows=''.join(f'<tr><td>Q{q[0]}</td><td>{q[2]}</td><td style="color:{"#d22" if "복습" in q[3] else "#1a8a3a"}">{q[3]}</td><td style="text-align:left">{q[4]}</td></tr>' for q in Q)
pg=lambda h,s,b,n:f'<div class="page"><h1>{h}</h1><div class="sub">{s}</div>{b}<div class="foot">{F} · {n}/7</div></div>'
cs=lambda f,a,b:''.join(f(q) for q in Q[a:b])
body=st+pg('예상 질문 10개 · 12/28 (L2 이틀째: 가볍게)','면접 1/14까지 17일 · ★ 최소3만 하면 오늘은 통과',f'''
<table><tr><th style="width:8%">번호</th><th style="width:9%">구분</th><th style="width:31%">새/복습</th><th>질문</th></tr>{rows}</table>
<div class="warn" style="font-size:12.8px"><b>냉정한 진단 (12/27 기준)</b>: 어제 테브난, 미분 정의가 ⓑ로, sin·cos·ln이 ⓑ+로 올랐어. 기출 전공 17개 중 8개가 ⓑ 이상, 딱 절반이야. 그런데 <b>인성은 13개 중 ⓑ가 0개</b>. 오늘 Q2에서 사실 3개만 적으면 0에서 벗어나.</div>
<div class="box" style="font-size:12.8px"><b>오늘 바꾼 것</b><br>
1. 첫 문제는 <b>이미 맞힌 것</b>. 시작이 쉬워야 다음이 돼.<br>
2. 인성은 문장을 외우지 말고 <b>사실만 적기</b>. 문장은 내가 네 말투로 만들어 줄게.<br>
3. 새 개념은 <b>맥스웰 네 줄</b> 하나(7쪽). 셋째 줄은 어제 배운 발전기라 이미 반은 아는 거야.</div>''',1)
body+=pg('질문 카드 ① · Q1~Q5 (답 없음)','Q2는 사실만, Q3은 빈칸만',cs(qcard,0,5),2)+pg('질문 카드 ② · Q6~Q10 (답 없음)','Q7·Q9는 빈칸, Q10은 장면만',cs(qcard,5,10),3)
body+=pg('답 카드 ① · ★ 최소3','1번 읽기 → 덮고 말하기 → 빠진 키워드만 다시',cs(acard,0,3),4)+pg('답 카드 ② · Q4~Q7','선택. 하나씩만 해도 돼',cs(acard,3,7),5)
body+=pg('답 카드 ③ · Q8~Q10 + 오늘 흐름','&nbsp;',cs(acard,7,10)+'''<h2>오늘 흐름</h2>
<table class="tl"><tr><td style="width:8%">1</td><td>Q1 몸풀기 (안 보고 한 번)</td></tr>
<tr><td>2</td><td>Q2 사실 3개 적어서 보내기 → 내가 답을 만들어 줌</td></tr>
<tr><td>3</td><td>Q3 발전기 빈칸 3개. <b>여기까지가 오늘 통과</b></td></tr>
<tr><td>4</td><td>힘이 남으면 7쪽 맥스웰 그림 → Q7 빈칸 → 나머지는 아무 순서로</td></tr></table>''',6)
cell=lambda n,h,p,t:f'<td style="width:50%;padding:6px 8px;vertical-align:top"><b style="font-size:15px;color:#0b6e75">{n}. {h}</b><div>{p}</div>{t}</td>'
body+=f'''<div class="page"><div class="exh"><span class="ext">오늘 개념</span><span class="exn">맥스웰 방정식: 전기와 자기의 규칙 네 줄</span></div>
<table><tr>{cell(1,'전하 → 전기장',m1,'+에서 나와서 −로 들어간다')}{cell(2,'자석은 N·S가 항상 함께',m2,'반으로 잘라도 또 N과 S가 생긴다')}</tr>
<tr>{cell(3,'변하는 자기장 → 전기장',m3,'어제 배운 <b>발전기</b>가 이거야 (패러데이 법칙)')}{cell(4,'전류 → 자기장',m4,'전선 주위에 자기장이 빙 둘러 생긴다<br>(변하는 전기장도 자기장을 만든다)')}</tr></table>
<div class="warn" style="font-size:13px"><b>외우는 순서</b>: 전기장 하나, 자석 하나, 그리고 서로 만들어 주기 둘.<br>3번은 자기 → 전기, 4번은 전기 → 자기. 서로 짝이야.</div>
<div class="box" style="font-size:13px"><b>어디까지?</b> 후기에 "매우 간결하게 답했다"는 글이 있어. 식은 안 써도 되고 <b>한 줄씩 말하기</b>까지만 하자.</div>
<div class="pr"><span style="color:#0b6e75">PRACTICE</span> <span style="font-size:13.5px">그림을 가리고 채우기<br>① 전하 → ____________ &nbsp;&nbsp; ② 자석은 N·S가 항상 ____________<br>③ 변하는 ____________ → 전기장 &nbsp;&nbsp; ④ 전류 → ____________<br>⑤ 발전기의 원리는 몇 번? ______</span></div>
<h2>영상 (선택)</h2>
<table class="tl"><tr><td style="width:24%">맥스웰 방정식</td><td><a href="https://www.youtube.com/watch?v=Xv2CRGTFa8M&t=81s">youtube.com/watch?v=Xv2CRGTFa8M</a><br><b>1:21~3:45만</b> (식 4개의 뜻). 4:30부터는 계산이라 건너뛰기</td></tr></table>
<div class="foot">{F} · 7/7</div></div>'''
open('body.html','w').write(body)

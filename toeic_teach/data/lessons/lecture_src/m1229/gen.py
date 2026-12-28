B='/home/user/claude-trade-app/toeic_teach/data/lessons/'
g={};exec(open(B+'lecture_src/m1228/gen.py').read(),g)   # 12/28 카드·맥스웰 그림 재사용 (body.html은 아래에서 다시 씀)
z={q[1]:q for q in g['Q']};qcard,acard=g['qcard'],g['acard'];rq0=g['rq'];g['z']=z
rq=lambda i,n,lab,*a,**k:rq0(i,n,lab,*a,**k)
Q=[
rq('E20+',1,'복습 ★ 최소3 (기출 25)',None,'자석이 가만히 있으면 전기가 [ 생긴다 / 안 생긴다 ]. 자석을 돌리면 ______이 계속 변해서 코일에 ______이 생긴다. ______ 법칙.','코일은 변화만 알아채는 사람. 그림은 발전기 PDF 1쪽.'),
rq('P4',2,'새 ★ 최소3 · 사실만 적기 (기출 25)'),
rq('E14',3,'복습 ★ 최소3 (기출 25)',tip='12/27에 셋 다 맞힌 문제. 이틀 지났는데도 남아 있는지만 확인.'),
rq('E20',4,'새 (오늘 개념, 기출 25·26)',None,'① 전하 → ______ &nbsp; ② 자석은 N·S가 항상 ______ &nbsp; ③ 변하는 ______ → 전기장 &nbsp; ④ 전류 → ______','전기와 자기의 규칙 4줄. 셋째 줄이 바로 Q1 발전기야. 그림은 7쪽.'),
(5,'E34','전공','새 (맥스웰과 한 묶음, 기출 25)','전기자기학에 대해 아나요?',
 '전기와 자기는 서로 만들어 주는 짝꿍. 한쪽이 변하면 다른 쪽이 생겨.',
 ['전기와 자기의 관계','서로 만들어 준다','맥스웰 방정식 4개로 정리'],
 '전기자기학은 전기와 자기의 관계를 다루는 학문입니다. 전류가 흐르면 자기장이 생기고, 반대로 자기장이 변하면 전압이 생깁니다. 이 관계를 네 개의 식으로 정리한 것이 맥스웰 방정식입니다.',
 '경영 → 전자 합격자가 받은 질문. 꼬리 "어디에 쓰이나요?" → 발전기와 모터에 쓰입니다.','책 5장 p.69',None),
rq('E36',6,'복습 (카페 후기)',tip='울퉁불퉁한 길 / 앞뒤로 흔드는 카트 / 물통. 그림은 12/27에 보낸 물통 그림.'),
rq('E32',7,'복습 (25 정리글)'),
rq('E26',8,'복습 (기출 25)'),
rq('P27',9,'복습 · 빈칸형 (카페 후기)'),
rq('P2',10,'복습 · 장면 찾기 (기출 20·24·25·26)','8쪽 아래 칸에 장면 하나만. 지어내지 않기, "주식"·"취업" 말하지 않기.'),
]
F='morning_1229';N=8;st=g['st']
rows=''.join(f'<tr><td>Q{q[0]}</td><td>{q[2]}</td><td style="color:{"#d22" if "복습" in q[3] else "#1a8a3a"}">{q[3]}</td><td style="text-align:left">{q[4]}</td></tr>' for q in Q)
pg=lambda h,s,b,n:f'<div class="page"><h1>{h}</h1><div class="sub">{s}</div>{b}<div class="foot">{F} · {n}/{N}</div></div>'
cs=lambda f,a,b:''.join(f(q) for q in Q[a:b])
body=st+pg('예상 질문 10개 · 12/29 (L2: 하나부터 다시)','면접 1/14까지 16일 · ★ 최소3만 하면 오늘은 통과',f'''
<table><tr><th style="width:8%">번호</th><th style="width:9%">구분</th><th style="width:31%">새/복습</th><th>질문</th></tr>{rows}</table>
<div class="warn" style="font-size:12.8px"><b>냉정한 진단</b>: 12/28 문제는 답이 없어서 등급은 12/27 그대로야. 기출 전공 17개 중 8개가 ⓑ 이상, <b>인성은 아직 0개</b>. 하루 비어도 괜찮은데, 이틀 연속은 다시 시작하기가 어려워져. 그래서 오늘은 <b>Q1 하나만이라도</b> 하자.</div>
<div class="box" style="font-size:12.8px"><b>오늘 바꾼 것</b><br>
1. 밀린 걸 얹지 않았어. 어제 문제를 거의 그대로 가져왔고, 새 개념도 어제 못 한 <b>맥스웰 네 줄</b> 그대로야.<br>
2. Q5(전기자기학)는 맥스웰을 하면 <b>같이 풀리는</b> 문제라 하나로 묶었어.<br>
3. 인성은 8쪽 <b>적는 종이</b>에 사실만 채우면 돼. 문장은 내가 만들어 줄게.</div>
<table class="tl"><tr><td style="width:24%">새 개념 날짜</td><td>12/29 맥스웰 → 12/30 벡터(내적·외적 한 번에) → 12/31 반도체. 하루 밀린 건 벡터를 합쳐서 메웠어</td></tr></table>''',1)
body+=pg('질문 카드 ① · Q1~Q5 (답 없음)','Q1·Q4는 빈칸, Q2는 사실만',cs(qcard,0,5),2)+pg('질문 카드 ② · Q6~Q10 (답 없음)','Q9는 빈칸, Q10은 장면만',cs(qcard,5,10),3)
body+=pg('답 카드 ① · ★ 최소3','1번 읽기 → 덮고 말하기 → 빠진 키워드만 다시',cs(acard,0,3),4)+pg('답 카드 ② · Q4~Q7','선택. Q4와 Q5는 한 묶음',cs(acard,3,7),5)
body+=pg('답 카드 ③ · Q8~Q10 + 오늘 흐름','&nbsp;',cs(acard,7,10)+'''<h2>오늘 흐름</h2>
<table class="tl"><tr><td style="width:8%">1</td><td>Q1 발전기. 채팅에 단어만 보내기</td></tr>
<tr><td>2</td><td>8쪽 종이에 사실 3개 (Q2) → 사진이나 채팅으로 보내기</td></tr>
<tr><td>3</td><td>Q3 한 번 말하기. <b>여기까지가 오늘 통과</b></td></tr>
<tr><td>4</td><td>힘이 남으면 7쪽 맥스웰 그림 → Q4 빈칸 → Q5. 등급은 채팅에서, 궁금한 건 바로 질문</td></tr></table>''',6)
mx='<div class="page"><div class="exh">'+g['body'].split('<div class="page"><div class="exh">')[-1]
body+=mx.replace('morning_1228 · 7/7',f'{F} · 7/{N}').replace('어제 배운 <b>발전기</b>가','Q1 <b>발전기</b>가')
W='<div style="border-bottom:1.5px dashed #999;height:34px"></div>'
box=lambda n,t,h,k=1:f'<div class="pr" style="padding:9px 12px;margin-top:9px"><b style="color:#0b6e75">{n}</b> <b style="font-size:14px">{t}</b><div style="font-size:12.5px;color:#666">{h}</div>{W*k}</div>'
body+=f'''<div class="page"><div class="exh"><span class="ext">적는 종이</span><span class="exn">인성은 문장 말고 사실부터</span></div>
<h2>Q2. 비전공자인데 전공 수업을 따라올 수 있겠어요?</h2>
{box('①','전공 공부를 시작한 때는?','몇 월인지만. 사실대로')}
{box('②','누가 물어봐도 설명할 수 있는 개념 3개는?','힌트: 지금 ⓑ 이상인 것 → 테브난, 미분, 직렬·병렬, 키르히호프, 코일')}
{box('③','아직 부족한 것 1개는? 어떻게 채울 거야?','솔직하게. 약점을 말하고 계획을 붙이면 점수가 돼')}
<table style="margin-top:12px"><tr><th>네가 적은 사실</th><th>이렇게 문장이 돼</th></tr>
<tr><td>① 시작한 때</td><td style="text-align:left">"(　)월부터 전공 기초를 공부하고 있습니다."</td></tr>
<tr><td>② 개념 3개</td><td style="text-align:left">"지금까지 (　), (　), (　)을 공부했습니다."</td></tr>
<tr><td>③ 부족한 것 + 계획</td><td style="text-align:left">"아직 (　)이 부족해서 (　)으로 보충하겠습니다."</td></tr></table>
<h2>Q10. 전자공학과에 지원한 동기는? (장면 하나만)</h2>
{box('④','전자나 반도체 쪽이 처음 궁금해진 순간은?','뉴스, 영상, 일하다가, 물건이 고장 나서… 뭐든 진짜 있었던 일. 언제 · 어디서 · 무엇을 보고',2)}
<div class="foot">{F} · 8/{N}</div></div>'''
open('body.html','w').write(body)

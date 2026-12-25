B='/home/user/claude-trade-app/toeic_teach/data/lessons/'
g={};exec(open(B+'lecture_src/m1224/gen.py').read().split("\nF='morning_1224'")[0],g)
y={q[1]:q for q in g['Q']};re,qcard,acard,c=g['re'],g['qcard'],g['acard'],g['c']
Q=[
(1,'E30+','전공','복습 ★ 최소3 (기출 20 전기과)','직렬과 병렬의 총저항은 어떻게 구하나요? 왜 그런가요?',
 '문이 한 줄이면 한 사람이 문을 전부 지나야 하고, 문이 나란히 있으면 나눠서 지나가.',
 ['직렬: 전류 같음 · 전압이 더해짐 → 합','병렬: 전압 같음 · 전류가 더해짐 → 역수의 합','4Ω 두 개: 8Ω / 2Ω'],
 '직렬은 전류가 같고 각 저항의 전압이 더해지므로 총저항은 저항의 합입니다. 병렬은 전압이 같고 각 길의 전류가 더해지므로 저항의 역수를 더합니다. 예를 들어 4옴 두 개는 직렬이면 8옴, 병렬이면 2옴입니다.',
 '12/24에 이유까지 이해했어. 오늘은 안 보고 통째로. 되면 ⓐ.','책 p.27~29',None),
(2,'E23','전공','복습 ★ 최소3 · 고르기형 (재학생 후기)','테브난 정리를 설명해 보세요.',
 '건전지. 속은 몰라도 "몇 볼트짜리인지"와 "속에 숨은 저항"만 알면 쓸 수 있어. 그림은 7쪽.',
 ['전압원 1개 + 저항 1개 직렬','전압: 부하를 떼고 두 단자에서 잰 전압','저항: 전원을 끄고 두 단자에서 본 저항'],
 '테브난 정리는 복잡한 회로를 전압원 하나와 저항 하나의 직렬로 바꾸는 정리입니다. 테브난 전압은 부하를 떼고 두 단자 사이에서 잰 전압이고, 테브난 저항은 전원을 모두 끄고 두 단자에서 본 저항입니다.',
 '고르기 정답: ① 떼고 ② 끄고 ③ 단락. 노튼은 먼저 꺼내지 않기.','책 4.4 p.47',
 '① 전압을 잴 때 부하는 [ 꽂아 둔 채 / 떼고 ] ② 저항을 볼 때 전원은 [ 켜 둔 채 / 끄고 ] ③ 전압원을 끄면 [ 단락 / 개방 ]'),
re(y['P27'],3,'새 ★ 최소3 · 빈칸형 (카페 후기)','실제로 배운 내용과 다르면 꼭 고쳐. 꼬리 질문이 바로 따라와. 답하기 전에 2초 쉬고 시작.'),
(4,'E14','전공','복습 ★★ 수학 (기출 25)','sin, cos, log를 미분하면 뭐가 되나요?',
 'ln x는 키 같은 그래프. 어릴 때 쑥쑥, 갈수록 조금씩 커. 그럼 기울기는 점점 어떻게 될까?',
 ['sin → cos','cos → −sin (마이너스!)','ln x → 1/x'],
 '사인을 미분하면 코사인, 코사인을 미분하면 마이너스 사인입니다. 자연로그 x를 미분하면 x분의 1입니다.',
 'sin·cos는 12/24에 맞았어. 오늘은 ln만. x = 10이면 기울기 1/10, sin 꼭대기(90°)의 기울기는 cos 90° = 0.','책 A.2 p.131~132 (sin 부분)',None),
re(y['E29'],5,'복습 ★★ 수학 (기출 20·25)','12/24에 뜻과 계산은 됐어. 빠진 건 식 하나: [f(x+h) − f(x)] ÷ h에서 h → 0. 종이에 그 식만 써 봐.'),
(6,'E39','전공','새 (오늘 개념, 후기 ⑪ 2026)','임피던스란 무엇인가요?',
 '길이 막히는 이유가 여러 개(공사·신호·사고)여도 결국 "얼마나 막히나" 하나로 말하잖아. 그 합친 값이 임피던스야.',
 ['교류에서 전류를 방해하는 정도 전체','저항 + 코일·커패시터의 리액턴스','단위 옴 · 전류 = 전압 ÷ 임피던스'],
 '임피던스는 교류 회로에서 전류의 흐름을 방해하는 정도를 모두 합친 값입니다. 저항과, 코일·커패시터의 리액턴스로 이루어지고 단위는 옴입니다. 예를 들어 교류 100볼트에서 임피던스가 50옴이면 전류는 2암페어입니다.',
 '"합친다"고 해서 숫자를 그냥 더하는 건 아니야. 합치는 계산은 안 해도 돼. 그림은 8쪽.','책 8.4 p.97~98',None),
(7,'E36','전공','새 (후기 ②)','저항, 코일, 커패시터의 가장 큰 특징은 무엇인가요?',
 '저항 = 늘 똑같은 언덕길 / 코일 = 회전문(빨리 흔들면 무거움) / 커패시터 = 물탱크(차면 멈춤).',
 ['저항: 주파수와 상관없이 같음','코일: 주파수 ↑ → 방해 ↑','커패시터: 전하 저장 · 주파수 ↑ → 방해 ↓'],
 '저항은 주파수와 관계없이 전류를 일정하게 방해합니다. 코일은 전류의 변화를 방해하는 소자라서 주파수가 높을수록 전류를 더 방해합니다. 커패시터는 전하를 저장하는 소자이고, 반대로 주파수가 높을수록 전류를 덜 방해합니다. 그래서 직류에서 시간이 지나면 코일은 단락, 커패시터는 개방처럼 됩니다.',
 '12/24에 "전류를 저장"이라고 썼지? 저장하는 건 <b>전하</b>야. 전하 = 물, 전류 = 물의 흐름.','책 6.1 p.74 · 8.4 p.97',None),
re(y['E26'],8,'복습 (기출 25)','빈칸은 다 맞았어. 오늘은 문장으로. 첫마디는 "인덕턴스는 변하지 않습니다".'),
re(y['P4'],9,'복습 · 빈칸형 (기출 25)','"열심히 하겠습니다"만 하면 ⓓ. 개념 이름이 증거야.'),
re(y['P10'],10,'새 · 빈칸형 (기출 24·25·26)'),
]
R,BL,G,P=c['R'],c['B'],c['G'],c['P'];L,T,zh,zv,ar=c['L'],c['T'],c['zz_h'],c['zz_v'],c['arrow']
def dot(x,yy,l):return f'<circle cx="{x}" cy="{yy}" r="5" fill="#fff" stroke="#222" stroke-width="2"/>'+T(x+13,yy+5,l,'#222',15,'start')
def th(off):
    s='<svg viewBox="0 0 330 235" width="325">';a,m,z,t,b=55,165,262,45,190
    top=G if off else R
    s+=L(a,t,75,t,top)+zh(t,75,130,P)+T(102,t-14,'3Ω',P,15)+L(130,t,z,t,BL)
    if off:s+=L(a,t,a,b,G,4)+T(a-10,122,'?','#d22',20,'end')
    else:s+=L(a,t,a,108,R)+L(a-15,108,a+15,108,'#222',3)+L(a-8,118,a+8,118,'#222',5)+L(a,118,a,b,G)+T(a-20,118,'12V','#222',14,'end')
    s+=L(m,t,m,88,BL)+zv(m,88,148,P)+L(m,148,m,b,G)+T(m-14,123,'6Ω',P,15,'end')+L(a,b,z,b,G)+dot(z,t,'a')+dot(z,b,'b')
    if off:s+=ar(z+4,75,z-40,75,'#d08000')+T(z+8,124,'저항 = ?','#b36b00',15)
    else:s+=ar(z,112,z,62,'#d08000')+ar(z,130,z,174,'#d08000')+T(z+4,126,'전압 = ?','#b36b00',15)
    return s+'</svg>'
def gr(k,col,name,ds):
    s='<svg viewBox="0 0 215 170" width="210">'+L(30,140,200,140,'#333',2)+L(30,140,30,20,'#333',2)
    s+=f'<path d="{ds}" fill="none" stroke="{col}" stroke-width="4"/>'+T(115,160,'주파수 →','#555',13)+T(36,16,'방해','#555',13)+T(125,32,name,col,15)
    return s+'</svg>'
xc='M'+' L'.join(f'{x} {140-1900/(x-14):.1f}' for x in range(34,198,4))
rows=''.join(f'<tr><td>Q{q[0]}</td><td>{q[2]}</td><td style="color:{"#d22" if "복습" in q[3] else "#1a8a3a"}">{q[3]}</td><td style="text-align:left">{q[4]}</td></tr>' for q in Q)
F='morning_1226'
st=next(l for l in open(B+'lecture_src/m1223/gen.py').read().split('\n') if l.startswith("st='''"))[6:-3]
body=st+f'''<div class="page">
<h1>예상 질문 10개 · 12/26 (L1 마지막 날: 가볍게 다시 시작)</h1>
<div class="sub">면접 1/14까지 19일 · 전부 기출·후기 문항 · ★ 최소3만 하면 오늘은 통과</div>
<table><tr><th style="width:8%">번호</th><th style="width:9%">구분</th><th style="width:31%">새/복습</th><th>질문</th></tr>{rows}</table>
<div class="warn" style="font-size:12.8px"><b>냉정한 진단 (12/24 기준)</b>: 직렬·병렬, 중첩, 코일은 ⓑ. 커패시터, 테브난, 미분 정의는 ⓒ. 셋 다 이해는 했는데 <b>한 줄씩 빠졌어</b>. 그리고 <b>인성은 12/20부터 0개</b>야. 오늘 Q3 하나는 꼭 하자.</div>
<div class="box" style="font-size:12.8px"><b>오늘 바꾼 것</b><br>
1. 순서: 아는 것(Q1) → 고르기(Q2) → 인성 빈칸(Q3). <b>여기까지가 최소3.</b> Q4부터는 선택이야.<br>
2. 말할 때: 질문 듣고 <b>2초 쉬기</b>, 문장 말고 <b>키워드 3개</b>만 외우기.<br>
3. 새 개념은 임피던스 하나. 발전기·높은 주파수는 내일로 옮겼어.</div>
<div class="foot">{F} · 1/8</div></div>
<div class="page"><h1>질문 카드 ① · Q1~Q5 (답 없음)</h1><div class="sub">Q2는 고르기 / Q3은 빈칸만</div>{''.join(qcard(q) for q in Q[:5])}<div class="foot">{F} · 2/8</div></div>
<div class="page"><h1>질문 카드 ② · Q6~Q10 (답 없음)</h1><div class="sub">Q9·Q10은 빈칸형</div>{''.join(qcard(q) for q in Q[5:])}<div class="foot">{F} · 3/8</div></div>
<div class="page"><h1>답 카드 ① · ★ 최소3</h1><div class="sub">1번 읽기 → 덮고 말하기 → 빠진 키워드만 다시</div>{''.join(acard(q) for q in Q[:3])}<div class="foot">{F} · 4/8</div></div>
<div class="page"><h1>답 카드 ② · Q4~Q7</h1><div class="sub">선택. 하나씩만 해도 돼</div>{''.join(acard(q) for q in Q[3:7])}<div class="foot">{F} · 5/8</div></div>
<div class="page"><h1>답 카드 ③ · Q8~Q10 + 오늘 흐름</h1><div class="sub">&nbsp;</div>{''.join(acard(q) for q in Q[7:])}
<h2>오늘 흐름</h2>
<table class="tl"><tr><td style="width:8%">1</td><td>답 카드 <b>1번만</b> 읽기 → <b>덮고 종이에 쓰기</b>(사진 보내기) 또는 말하기</td></tr>
<tr><td>2</td><td>카드로 확인 → <b>빠진 키워드만</b> 다시. 3번 해도 안 되면 ✗ 하고 넘어가기</td></tr>
<tr><td>3</td><td>채팅에서 내가 1개씩 물어봄 → 등급 + 빠진 점 1줄 → 궁금한 건 바로 질문</td></tr>
<tr><td>4</td><td><b>★ 3개 끝나면 오늘 통과.</b> 남는 힘이 있을 때만 Q4부터</td></tr></table>
<div class="foot">{F} · 6/8</div></div>
<div class="page"><div class="exh"><span class="ext">Q2 그림</span><span class="exn">테브난: 회로를 건전지 하나로 보기</span></div>
<table><tr><th style="width:36%">🔋 건전지에서 알고 싶은 것</th><th style="width:36%">알아내는 법</th><th>테브난 이름</th></tr>
<tr><td>몇 볼트짜리야?</td><td>아무것도 안 꽂고 양 끝 전압을 잰다</td><td>테브난 전압 V<sub>th</sub></td></tr>
<tr><td>속에 저항이 얼마나 숨어 있어?</td><td>전기 만드는 힘을 끄고 저항만 본다</td><td>테브난 저항 R<sub>th</sub></td></tr></table>
<div class="row"><div>{th(0)}<div class="cp">■ 그림 1 V<sub>th</sub>: a, b에 꽂혀 있던 부하는 어떻게 됐어?</div></div><div>{th(1)}<div class="cp">■ 그림 2 R<sub>th</sub>: 12V 전원 자리가 무엇으로 바뀌었어?</div></div></div>
<div class="pr"><span style="color:#0b6e75">PRACTICE</span> <span style="font-size:13px">그림 보고 고르기 (채팅으로 답만 보내기)<br>
① 전압을 잴 때 부하는 [ 꽂아 둔 채 / 떼고 ]<br>② 저항을 볼 때 전원은 [ 켜 둔 채 / 끄고 ]<br>③ 전압원을 끄면 [ 전선으로 잇기(단락) / 끊기(개방) ]</span></div>
<h2>고른 답을 문장으로 (12/24에 빠졌던 두 줄)</h2>
<div class="box" style="font-size:14px;line-height:2.1">테브난 전압은 ______를 ______ 두 단자 사이에서 잰 전압이고,<br>테브난 저항은 ______을 모두 ______ 두 단자에서 본 저항입니다.</div>
<div class="foot">{F} · 7/8</div></div>
<div class="page"><div class="exh"><span class="ext">오늘 개념</span><span class="exn">임피던스: 교류에서 전류를 방해하는 정도 전체</span></div>
<div class="eq">직류: 전류 = 전압 ÷ <b>저항</b> &nbsp;&nbsp;→&nbsp;&nbsp; 교류: 전류 = 전압 ÷ <b>임피던스</b> &nbsp;&nbsp;(100V ÷ 50Ω = 2A)</div>
<h2>방해하는 부품 3개, 주파수를 올리면?</h2>
<div class="row"><div>{gr(0,P,'저항 R','M30 85H198')}<div class="cp">■ 그림 1 늘 똑같다</div></div><div>{gr(1,R,'코일','M30 140L198 45')}<div class="cp">■ 그림 2 커진다 (2πfL)</div></div><div>{gr(2,BL,'커패시터',xc)}<div class="cp">■ 그림 3 작아진다 1/(2πfC)</div></div></div>
<table><tr><th></th><th>저항</th><th>코일</th><th>커패시터</th></tr>
<tr><td>주파수 ↑</td><td>그대로</td><td>방해 ↑</td><td>방해 ↓</td></tr>
<tr><td>직류 (시간이 지난 뒤)</td><td>그대로</td><td>전선 = 단락</td><td>끊김 = 개방</td></tr></table>
<div class="warn" style="font-size:13px">코일·커패시터의 방해는 <b>리액턴스</b>라고 불러. 저항과 리액턴스를 합친 게 <b>임피던스</b>야. 합치는 계산은 지금 안 해도 돼.</div>
<div class="pr"><span style="color:#0b6e75">PRACTICE</span> <span style="font-size:13px">둘 중 고르기<br>① 주파수를 올리면 전류를 덜 방해하는 것은 [ 코일 / 커패시터 ]<br>② 교류 100V, 임피던스 20Ω이면 전류는 [ 5A / 2000A ]</span></div>
<h2>영상 (선택)</h2>
<table class="tl"><tr><td style="width:24%">임피던스</td><td><a href="https://www.youtube.com/watch?v=LduSq4G5sPg">youtube.com/watch?v=LduSq4G5sPg</a><br><b>0:00~2:00, 4:00~4:50만</b>. 4:55부터는 안 배운 계산이라 건너뛰기</td></tr>
<tr><td>ln x 미분</td><td><a href="https://www.youtube.com/watch?v=upzEXuJ46HU">youtube.com/watch?v=upzEXuJ46HU</a><br><b>0:00~1:16, 5:07~5:27만</b>. 가운데 증명은 건너뛰기</td></tr></table>
<div class="foot">{F} · 8/8</div></div>'''
open('body.html','w').write(body)

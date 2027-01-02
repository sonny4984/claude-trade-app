B='/home/user/claude-trade-app/toeic_teach/data/lessons/'
def load(d):
    g={};s=open(B+f'lecture_src/{d}/gen.py').read()
    exec(s.split(f"\nF='morning_{d[1:]}'")[0] if d!='m1221' else s.split('\nos.chdir(_cwd)')[0],g);return g
g3=load('m1223'); e23=load('m1221')['e23']; y={q[1]:q for q in g3['Q']}; qcard,acard,c=g3['qcard'],g3['acard'],g3['c']
def re(q,n,nw,memo=None,fill=0):
    _,i,cc,_,qq,an,kw,a,m,p,f=q; return (n,i,cc,nw,qq,an,kw,a,memo or m,p,f if fill==0 else fill)
Q=[
re(y['P27'],1,'★ 최소3 · 빈칸형 (어제 넘어옴)'),
re(y['E26'],2,'★ 최소3 (기출 2025, 어제 넘어옴)','12/22에 고르기 2개 다 맞았어. 오늘은 문장으로. "인덕턴스가 커집니다"로 시작하면 바로 틀려.'),
re(y['E11·E3'],3,'복습 ★ 최소3 (E11 ⓑ)','12/22에 통째로 말해서 ⓑ. 남은 단어 3개: "한 마디에서" · "닫힌 경로를 한 바퀴" · 전압 "강하".'),
(4,'E38','전공','새 (오늘 개념)','커패시터가 뭔가요? 직류를 연결하면 어떻게 되나요?',
 '물탱크. 물(전하)을 모아 두는 통이야. 가득 차면 더 안 들어가고 물 흐름이 멈춰.',
 ['전하를 저장하는 부품 · 금속판 2개 사이 절연체','용량 C, 단위 패럿 · Q = CV','직류: 다 충전되면 전류 0 = 개방'],
 '커패시터는 전하를 저장하는 부품입니다. 두 금속판 사이에 전기가 통하지 않는 절연체를 넣은 구조이고, 저장되는 전하량은 Q = CV로 전압에 비례합니다. 예를 들어 2패럿에 3볼트를 걸면 6쿨롱이 저장됩니다. 직류를 연결하면 처음에는 전류가 흐르다가, 충전이 끝나면 전류가 흐르지 않아 개방된 것처럼 됩니다.',
 '커패시터(부품)와 커패시턴스(용량 값)는 인덕터/인덕턴스와 같은 관계야. 그림은 7쪽.','책 6.1 p.74',None),
re(y['E37'],5,'새 (어제 넘어옴)','12/22 그림 2개는 다 맞았어. 그림을 말로 옮기면 끝. "왜 가능해요?"는 12/26에.'),
re(y['P4'],6,'복습 · 빈칸형 (어제 넘어옴)','①②③은 12/22에 네가 직접 답한 것들이야. "열심히 하겠습니다"만 하면 ⓓ.'),
re(y['E35'],7,'복습 (ⓒ → 빈칸 다 맞음)'),
re(y['E29'],8,'복습 ★★ 수학 (ⓒ → 빈칸 다 맞음)','빠졌던 것은 식 하나야. f(x+h) − f(x)를 h로 나누고 h를 0으로.'),
(9,'E23','전공','복습 ⓒ (12/24 확인 예정)',e23[4],e23[5],e23[6],e23[7],'지난번에 빠진 것: 전압과 저항을 구하는 법 + 숫자. 노튼 얘기는 먼저 꺼내지 않기 (꼬리가 와).','책 4.4 p.47',None),
re(y['P10'],10,'새 · 빈칸형 (3일째 넘어옴)'),
]
R,BL,G,P=c['R'],c['B'],c['G'],c['P']; L,T,zh,ar=c['L'],c['T'],c['zz_h'],c['arrow']
def cc(stage):
    s='<svg viewBox="0 0 330 215" width="320">'; a,z,t,b=50,250,45,175
    full=stage==2
    s+=L(a,t,a,100,R)+L(a-15,100,a+15,100,'#222',3)+L(a-8,110,a+8,110,'#222',3)+L(a,110,a,b,G)+T(a-19,109,'3V','#222',14,'end')
    s+=L(a,t,110,t,R)+zh(t,110,170,P)+T(140,t-14,'R',P,14)+L(170,t,z,t,R if full else BL)+L(z,t,z,98,R if full else BL)+L(a,b,z,b,G)+L(z,116,z,b,G)
    s+=L(z-32,98,z+32,98,R if full else BL,5)+L(z-32,116,z+32,116,G,5)
    n=6 if full else 2
    for k in range(n):
        x=z-(n-1)*5+k*10; s+=T(x,92,'+',R,14)+T(x,132,'−',BL,14)
    s+=T(z+40,112,'C','#222',15,'start')
    if full: s+=T(140,t+34,'전류 0','#b36b00',14)+T(z+40,132,'3V','#222',13,'start')
    else: s+=ar(112,t+24,168,t+24,'#d08000')+T(140,t+45,'전류 흐름','#b36b00',14)
    s+=T(150,b+20,'0V',G,12)
    return s+'</svg>'
rows=''.join(f'<tr><td>Q{q[0]}</td><td>{q[2]}</td><td style="color:{"#d22" if "복습" in q[3] else "#1a8a3a"}">{q[3]}</td><td style="text-align:left">{q[4]}</td></tr>' for q in Q)
F='morning_1224'
st=next(l for l in open(B+'lecture_src/m1223/gen.py').read().split('\n') if l.startswith("st='''"))[6:-3]
body=st+f'''<div class="page">
<h1>예상 질문 10개 · 12/24 (L1 5일차: 기본 답 외우기)</h1>
<div class="sub">면접 1/14까지 21일 · 인성 3 + 전공 7 · 새 5 + 복습 5 · ★ 최소3 = 오늘 이것만은</div>
<table><tr><th style="width:8%">번호</th><th style="width:9%">구분</th><th style="width:27%">새/복습</th><th>질문</th></tr>{rows}</table>
<div class="warn" style="font-size:12.8px"><b>냉정한 진단</b>: 어제 채팅으로 온 답은 0개였어. 혼자 봤다면 그건 내가 몰라. 이틀째 안 꺼내면 12/22에 통째로 말한 것들이 흐려져. <b>인성은 5일째 0개</b>.</div>
<div class="box" style="font-size:12.8px"><b>오늘 바꾼 것</b><br>
1. 밀린 걸 다 얹지 않았어. 어제 10개 중 8개만 가져오고 새 개념은 <b>커패시터 하나</b>야.<br>
2. 시간이 없으면 <b>★ 3개만</b> 하고 끝내도 돼. Q1은 단어 2개만 치면 통과.<br>
3. 발전기·높은 주파수·직렬병렬은 내일(12/25)로 옮겼어.</div>
<div class="foot">{F} · 1/7</div></div>
<div class="page"><h1>질문 카드 ① · Q1~Q5 (답 없음)</h1><div class="sub">인성은 빈칸만 / 전공은 비유 보고 키워드 3개</div>{''.join(qcard(q) for q in Q[:5])}<div class="foot">{F} · 2/7</div></div>
<div class="page"><h1>질문 카드 ② · Q6~Q10 (답 없음)</h1><div class="sub">Q6·Q10은 빈칸형</div>{''.join(qcard(q) for q in Q[5:])}<div class="foot">{F} · 3/7</div></div>
<div class="page"><h1>답 카드 ① · ★ 최소3</h1><div class="sub">1번 읽기 → 덮고 말하기 → 빠진 키워드만 다시</div>{''.join(acard(q) for q in Q[:3])}<div class="foot">{F} · 4/7</div></div>
<div class="page"><h1>답 카드 ② · Q4~Q7</h1><div class="sub">숫자 예시까지 말해야 L1 통과</div>{''.join(acard(q) for q in Q[3:7])}<div class="foot">{F} · 5/7</div></div>
<div class="page"><h1>답 카드 ③ · Q8~Q10 + 오늘 흐름</h1><div class="sub">&nbsp;</div>{''.join(acard(q) for q in Q[7:])}
<h2>오늘 흐름 (문항마다 3~4분)</h2>
<table class="tl"><tr><td style="width:8%">1</td><td>답 카드 <b>1번만</b> 읽기 (인성은 빈칸만 떠올리기)</td></tr>
<tr><td>2</td><td><b>덮고 말하기</b> (녹음 / 채팅 / 종이) → 카드 확인 → <b>빠진 키워드만</b> 다시</td></tr>
<tr><td>3</td><td>3번 해도 안 되면 ✗ 하고 넘어가기 (내일 복습)</td></tr>
<tr><td>4</td><td>채팅에서 내가 1개씩 물어봄 → 등급 ⓐ~ⓓ + 빠진 점 1줄 → 궁금한 건 바로 질문</td></tr></table>
<div class="foot">{F} · 6/7</div></div>
<div class="page"><div class="exh"><span class="ext">오늘 개념</span><span class="exn">커패시터: 전하를 모아 두는 통</span></div>
<table><tr><th style="width:18%">🏠 물탱크</th><th style="width:24%">정식 용어</th><th>뜻</th></tr>
<tr><td>물</td><td>전하 Q</td><td style="text-align:left">단위 쿨롱(C)</td></tr>
<tr><td>물 높이</td><td>전압 V</td><td style="text-align:left">단위 볼트(V)</td></tr>
<tr><td>통의 넓이</td><td>커패시턴스 C</td><td style="text-align:left">얼마나 많이 담을 수 있나. 단위 패럿(F)</td></tr></table>
<div class="eq">Q = C × V &nbsp;&nbsp; (담긴 물 = 통 넓이 × 물 높이) &nbsp;&nbsp; 2F × 3V = 6C</div>
<h2>직류를 연결하면</h2>
<div class="row"><div>{cc(1)}<div class="cp">■ 그림 1 처음: 전하가 쌓이는 중이라 전류가 흐름</div></div><div>{cc(2)}<div class="cp">■ 그림 2 다 참: 통 높이 = 전지 높이 3V, 전류 0 (개방)</div></div></div>
<h2>인덕터와 짝으로 외우기</h2>
<table><tr><th></th><th>인덕터 (코일)</th><th>커패시터</th></tr>
<tr><td>값의 이름 · 단위</td><td>인덕턴스 L · 헨리(H)</td><td>커패시턴스 C · 패럿(F)</td></tr>
<tr><td>직류에서 (시간이 지난 뒤)</td><td>그냥 도선 = <b>단락</b></td><td>끊긴 것 = <b>개방</b></td></tr>
<tr><td>🏠</td><td>회전문</td><td>물탱크</td></tr></table>
<div class="pr"><span style="color:#0b6e75">PRACTICE</span> <span style="font-size:13px">둘 중 고르기 (채팅으로 답만 보내기)<br>
① 커패시터를 직류에 연결하고 한참 지나면 전류는 [ 계속 흐른다 / 0이 된다 ]<br>
② 같은 전압에서 C가 2배면 저장되는 전하는 [ 2배 / 절반 ]</span></div>
<div class="foot">{F} · 7/7</div></div>'''
open('body.html','w').write(body)

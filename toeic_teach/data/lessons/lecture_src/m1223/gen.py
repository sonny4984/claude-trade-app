import os
B='/home/user/claude-trade-app/toeic_teach/data/lessons/'
_g={}; exec(open(B+'lecture_src/m1222/gen.py').read().split("\nF='morning_1222'")[0],_g)
c={};exec(open(B+'sol_template/circuit_gen.py').read(),c)
y={q[1]:q for q in _g['Q']}; qcard,acard=_g['qcard'],_g['acard']
def re(q,n,nw,memo=None,fill=None,a=None,kw=None,an=None):
    _,i,cc,_,qq,an0,kw0,a0,m,p,_f=q; return (n,i,cc,nw,qq,an or an0,kw or kw0,a or a0,memo or m,p,fill)
Q=[
(1,'P27','인성','새 ★ 최소3 · 빈칸형','전적대에서 기억나는 수업 하나와, 거기서 뭘 배웠는지 말해 보세요.',
 '영화 보고 나서 "어땠어?" 하면 줄거리 전부 말고 기억나는 장면 하나만 말하잖아. 수업도 장면 하나면 돼.',
 ['수업 이름 1개','배운 것 1개 (진짜 배운 것만)','전자공부와 연결 1줄'],
 '(예 1) 미시경제학 수업이 기억에 남습니다. 하나를 더 만들 때 늘어나는 비용인 한계비용을 배웠는데, 지금 미분을 공부하면서 이것이 변화율, 즉 미분과 같은 생각이라는 것을 알았습니다. <br>(예 2) 컴퓨팅적사고 수업이 기억에 남습니다. 큰 문제를 작은 단계로 나누어 순서대로 푸는 방법을 배웠고, 지금 회로 문제를 풀 때도 단계를 나누어 풀고 있습니다.',
 '예시는 틀일 뿐이야. 실제로 배운 내용과 다르면 꼭 고쳐. 꼬리 질문이 바로 따라와. 후기 15건 중 10건이 성적표·수업 질문.','—',
 '(조직행위론 · 미시경제학 · 경제학원론 · 정보처리론 · 컴퓨팅적사고 · 재무관리 중 고르기) ① ______ 수업이 기억에 남습니다. 그 수업에서 ② ______을 배웠고, 지금 전자공학 공부의 ③ ______와 이어진다고 생각합니다.'),
re(y['P4'],2,'복습 ★ 최소3 · 빈칸형',memo='①②③은 어제 네가 직접 답한 것들이라 거짓말이 아니야. "열심히 하겠습니다"만 하면 ⓓ.',
   fill=y['P4'][10],kw=['부족한 건 인정','한 것 이름 3개: 키르히호프 · 중첩 · 미분','입학 후: 회로이론·전자기학 먼저 + 질문'],
   a='전공 지식이 동일계 학생보다 부족한 것은 맞습니다. 그래서 휴학하고 매일 전공 기초를 공부하고 있습니다. 지금까지 옴의 법칙과 키르히호프 법칙, 중첩과 테브난 정리, 발전기의 원리인 전자기 유도, 그리고 미분의 정의까지 공부했습니다. 입학하면 회로이론과 전자기학 같은 기초 과목을 먼저 확실히 하고, 모르는 것은 바로 질문하면서 따라가겠습니다.'),
(3,'E26','전공','새 ★ 최소3 (기출 2025)','교류 전원에 코일을 연결하고 주파수를 높이면 인덕턴스는 어떻게 되나요?',
 '회전문: 문의 무게(인덕턴스)는 그대로. 앞뒤로 빨리 흔들수록(주파수 높임) 힘든 정도(유도 리액턴스)가 커져.',
 ['첫 문장: 인덕턴스는 변하지 않습니다','커지는 것 = 유도 리액턴스 2πfL','전압이 같다면 전류는 줄어듦'],
 '인덕턴스는 변하지 않습니다. 코일의 모양과 재료로 정해지는 값이기 때문입니다. 대신 교류를 방해하는 정도인 유도 리액턴스가 커집니다. 유도 리액턴스는 2πfL이라 주파수에 비례하기 때문입니다. 그래서 전압이 같다면 전류는 줄어듭니다.',
 '어제 고르기 2개 다 맞음 → 오늘은 문장으로. "인덕턴스가 커집니다"로 시작하면 바로 틀려.','책 8.4 p.97~98 (리액턴스)',None),
(4,'E37','전공','새 (후기 기출)','중첩의 원리를 설명해 보세요.',
 '방에 스피커 2개. 하나씩만 켜서 소리를 재고 마지막에 더해.',
 ['전원 하나만 남기고 → 각각 전류 → 더하기','끄기: 전압원 단락 · 전류원 개방','숫자: 0.4A + 0.6A = 1A'],
 '중첩의 원리는 전원이 여러 개인 회로에서 전원을 하나씩만 남기고 각각의 전류를 구한 뒤, 모두 더하면 실제 전류가 된다는 원리입니다. 나머지 전원을 끌 때 전압원은 단락, 전류원은 개방으로 바꿉니다. 예를 들어 같은 방향으로 0.4암페어와 0.6암페어가 나오면 실제 전류는 1암페어이고, 방향이 반대면 뺍니다.',
 '어제 그림 2개는 다 맞았어. 그림을 말로 옮기면 끝. 틀린 계산은 7쪽. "왜 가능해요?"는 12/26에.','책 4.2 p.45 (중첩의 원리)',None),
re(y['E11·E3'],5,'복습 (E11 ⓑ · 안 보고)','어제 통째로 말하기 ⓑ. 남은 단어 3개: "한 마디에서" · "닫힌 경로를 한 바퀴" · 전압 "강하"(상하 아님).',
   kw=['KCL 한 마디에서 · 전하 보존','KVL 닫힌 경로 한 바퀴 · 에너지 보존','옴: 저항 2배 → 전류 절반'],
   a='키르히호프 전류 법칙은 한 마디에서 들어오는 전류의 합과 나가는 전류의 합이 같다는 법칙입니다. 전하 보존에 근거하고, 예를 들어 3암페어가 들어오면 1암페어와 2암페어로 나뉘어 나갑니다. 전압 법칙은 닫힌 경로를 한 바퀴 돌 때 전원 전압과 전압 강하의 합이 같다는 법칙으로, 에너지 보존에 근거합니다. 옴의 법칙은 V = IR이고, 같은 전압에서 저항이 두 배가 되면 전류는 절반이 됩니다.'),
re(y['E35'],6,'복습 (어제 ⓒ → 빈칸 다 맞음)','첫 문장 조심: "둘 다 내부저항이 없다" ✗. 전압원 0, 전류원 무한대.'),
re(y['E29'],7,'복습 ★★ 수학 (어제 ⓒ → 빈칸 다 맞음)','어제 빠졌던 것은 식 하나야. f(x+h) − f(x)를 h로 나누고 h를 0으로.'),
(8,'E20+','전공','복습 (어제 ⓑ)','발전기는 어떤 원리로 전기를 만드나요?',
 '코일은 변화만 알아채는 사람. 자석이 가만히 있으면 모르고, 움직여야 "어!" 하고 반응해. 발전기는 그걸 계속 돌려 주는 거야.',
 ['회전 → 자기장이 계속 변함','코일에 전압이 생김 = 패러데이 법칙','운동 에너지 → 전기 에너지 (교류)'],
 '발전기는 전자기 유도를 이용합니다. 코일을 지나는 자기장이 변하면 코일에 전압이 생기는데, 이것이 패러데이 법칙입니다. 발전기는 물이나 증기의 힘으로 자석이나 코일을 회전시켜 자기장을 계속 변하게 하고, 그 결과 방향이 주기적으로 바뀌는 교류 전압이 나옵니다. 즉 운동 에너지를 전기 에너지로 바꾸는 장치입니다.',
 '어제 빠진 단어: "회전". 순서는 전압이 먼저, 회로가 닫혀 있으면 전류.','—',None),
re(y['E22+'],9,'새 · 빈칸형 (어제 넘어옴)','빈칸 3개면 통과.',fill='높은 주파수 대역은 ① ______이 넓어서 한 번에 많은 데이터를 보낼 수 있고, ② ______를 작게 만들 수 있습니다. 대신 멀리 못 가고 장애물에 약해서 ③ ______을 촘촘하게 설치해야 합니다.'),
re(y['P10'],10,'새 · 빈칸형 (이틀 넘어옴)','15초. 새 이야기 꺼내지 않기.',fill=y['P10'][10]),
]
R,BL,G,P=c['R'],c['B'],c['G'],c['P']; L,T,zv,zh,ar,src=c['L'],c['T'],c['zz_v'],c['zz_h'],c['arrow'],c['src']
def cir(mode,v,r1,r2,i,cur,node,w=330):
    s=f'<svg viewBox="0 0 330 205" width="{w}">'; a,m,z,t,b=50,165,270,40,170
    left=G if mode==2 else R
    s+=L(a,t,75,t,left)+zh(t,75,130,P)+L(130,t,z,t,BL)+T(102,t-14,f'{r1}Ω',P,14)
    if mode==2: s+=L(a,t,a,b,G)+T(a-8,110,'단락',G,13,'end')
    else: s+=L(a,t,a,95,R)+L(a-15,95,a+15,95,'#222',3)+L(a-8,105,a+8,105,'#222',3)+L(a,105,a,b,G)+T(a-19,104,f'{v}V','#222',14,'end')
    if mode==1: s+=L(m,t,m,85,BL)+L(m,125,m,b,G)+f'<circle cx="{m}" cy="85" r="4" fill="#fff" stroke="#222" stroke-width="2"/><circle cx="{m}" cy="125" r="4" fill="#fff" stroke="#222" stroke-width="2"/>'+T(m+9,110,'개방','#555',13,'start')
    else: s+=L(m,t,m,85,BL)+L(m,125,m,b,G)+src(m,105,True,'',0)+T(m+26,110,f'{i}A','#1a9be0',14,'start')
    s+=L(z,t,z,72,BL)+zv(z,72,132,P)+L(z,132,z,b,G)+T(z+13,107,f'{r2}Ω',P,14,'start')+L(a,b,z,b,G)+T(m,b+20,'0V',G,12)+T(z-4,t-11,node,BL,13)
    s+=ar(z-17,70,z-17,128,'#d08000')+T(z-23,152,cur,'#b36b00',14,'end')
    return s+'</svg>'
rows=''.join(f'<tr><td>Q{q[0]}</td><td>{q[2]}</td><td style="color:{"#d22" if "복습" in q[3] else "#1a8a3a"}">{q[3]}</td><td style="text-align:left">{q[4]}</td></tr>' for q in Q)
F='morning_1223'
st='''<style>.qbox{border:1.5px solid #9db4dd;border-radius:8px;padding:7px 11px;margin:9px 0}.q{font-size:15px;color:#123c8c}.kw{display:inline-block;background:#e3ebfa;border-radius:10px;padding:2px 9px;margin:2px 5px 2px 0;font-size:12px}.ans{background:#f7faff;padding:4px 6px;border-radius:4px;margin:3px 0}table.tl td{text-align:left}.exh{display:flex;align-items:center;gap:10px;border-bottom:2px solid #0b6e75;padding-bottom:4px;margin-bottom:6px}.ext{background:#0b6e75;color:#fff;font-size:13px;padding:3px 10px;letter-spacing:1px}.exn{font-size:18px;color:#0b6e75}.gr{display:grid;grid-template-columns:1fr 46mm;gap:6mm}.mg{border-left:2px solid #f0a020;padding-left:8px;font-size:12px;line-height:1.5;color:#5a4300}.mg div{margin-bottom:12px}.cp{font-size:12px;color:#0b6e75;margin:0 0 4px}.eq{font-size:15.5px;text-align:center;margin:4px 0;padding:5px;background:#f4f8f8}.pr{border-top:3px solid #0b6e75;border-bottom:3px solid #0b6e75;padding:6px 4px;margin-top:8px;background:#fafafa}</style>'''
body=st+f'''<div class="page">
<h1>예상 질문 10개 · 12/23 (L1 4일차: 기본 답 외우기)</h1>
<div class="sub">면접 1/14까지 22일 · 인성 3 + 전공 7 · 새 5 + 복습 5 · ★ 최소3 = 오늘 이것만은</div>
<table><tr><th style="width:8%">번호</th><th style="width:9%">구분</th><th style="width:27%">새/복습</th><th>질문</th></tr>{rows}</table>
<div class="warn" style="font-size:12.8px"><b>냉정한 진단</b>: 어제 전공은 좋았어. 키르히호프 ⓒ→ⓑ, 직렬·병렬 ⓒ→ⓑ, 주파수 ⓒ→ⓑ, 발전기 ⓑ. 특히 두 개는 안 보고 통째로 말했어. 근데 <b>인성은 4일째 0개</b>야. 카페 후기 15건 중 14건이 자기소개·지원동기, 10건이 성적표·수업 질문이었어.</div>
<div class="box" style="font-size:12.8px"><b>오늘 바꾼 것</b><br>
1. 인성이 <b>맨 앞 Q1</b>. 수업 이름 6개 중 고르고 빈칸만 채우면 끝.<br>
2. 막히면 "모르겠어" → 내가 <b>둘 중 고르기</b>로 바꿔 줄게 (어제 코일 문제에서 통한 방법).<br>
3. <b>새 영상 없음.</b> 인덕터 영상은 어제 미리 봤어. 커패시터는 내일.</div>
<div class="foot">{F} · 1/7</div></div>
<div class="page"><h1>질문 카드 ① · Q1~Q5 (답 없음)</h1><div class="sub">인성은 빈칸만 / 전공은 비유 보고 키워드 3개</div>{''.join(qcard(q) for q in Q[:5])}<div class="foot">{F} · 2/7</div></div>
<div class="page"><h1>질문 카드 ② · Q6~Q10 (답 없음)</h1><div class="sub">Q9·Q10은 빈칸형</div>{''.join(qcard(q) for q in Q[5:])}<div class="foot">{F} · 3/7</div></div>
<div class="page"><h1>답 카드 ① · ★ 최소3</h1><div class="sub">1번 읽기 → 덮고 말하기 → 빠진 키워드만 다시</div>{''.join(acard(q) for q in Q[:3])}<div class="foot">{F} · 4/7</div></div>
<div class="page"><h1>답 카드 ② · Q4~Q7</h1><div class="sub">숫자 예시까지 말해야 L1 통과</div>{''.join(acard(q) for q in Q[3:7])}<div class="foot">{F} · 5/7</div></div>
<div class="page"><h1>답 카드 ③ · Q8~Q10 + 오늘 흐름</h1><div class="sub">&nbsp;</div>{''.join(acard(q) for q in Q[7:])}
<h2>오늘 흐름 (문항마다 3~4분)</h2>
<table class="tl"><tr><td style="width:8%">1</td><td>답 카드 <b>1번만</b> 읽기 (인성은 빈칸만 떠올리기)</td></tr>
<tr><td>2</td><td><b>덮고 말하기</b> (녹음 / 채팅 / 종이) → 카드 확인 → <b>빠진 키워드만</b> 다시</td></tr>
<tr><td>3</td><td>3번 해도 안 되면 ✗ 하고 넘어가기 (내일 복습)</td></tr>
<tr><td>4</td><td>채팅에서 내가 1개씩 물어봄 → 등급 ⓐ~ⓓ + 빠진 점 1줄 → 궁금한 건 바로 질문</td></tr></table>
<div class="foot">{F} · 6/7</div></div>
<div class="page"><div class="exh"><span class="ext">EXAMPLE</span><span class="exn">중첩의 원리: 어제 틀린 문제 (4.4A → 1A)</span></div>
<div class="gr"><div>
<p>그림 1에서 20Ω에 흐르는 전류 I를 중첩의 원리로 구하라.</p>
{cir(0,10,5,20,3,'I = ?','V₂')}<div class="cp">■ 그림 1 원래 회로 (빨강 10V, 파랑 V₂, 회색 0V)</div>
<div style="color:#0b6e75;font-size:14px">■ 풀이</div>
<p>① 전압원만 남긴다. 전류원은 <b>개방</b>. 길이 하나라 5Ω과 20Ω이 <b>직렬</b>이다.</p>
{cir(1,10,5,20,3,'0.4A','8V')}<div class="cp">■ 그림 2 전류원 개방</div>
<div class="eq">10 ÷ (5 + 20) = 0.4A</div>
<p>② 전류원만 남긴다. 전압원은 <b>단락</b>. 3A가 두 길로 갈라진다.</p>
{cir(2,10,5,20,3,'0.6A','12V')}<div class="cp">■ 그림 3 전압원 단락</div>
<div class="eq">3 × 5 ÷ (5 + 20) = 0.6A</div>
<p>③ 둘 다 아래 방향이니 더한다. <b>I = 0.4 + 0.6 = 1A</b></p>
</div><div class="mg" style="padding-top:4px">
<div>네 그림 2개(개방·단락)는 <b>둘 다 맞았어.</b> 틀린 건 계산 2곳뿐이야.</div>
<div style="margin-top:175px"><b>틀린 곳 1</b><br>10 ÷ 5 = 2A로 했어. 전류가 20Ω도 지나가니까 더해야 해.</div>
<div style="margin-top:235px"><b>틀린 곳 2</b><br>3 × 20/25 = 2.4A는 5Ω으로 가는 전류야. 20Ω 전류는 <b>반대쪽 저항 5</b>를 위에 써.</div>
<div><b>검산</b><br>저항이 큰 길에 전류가 적게 흘러야 정상. 20Ω 쪽 0.6A, 5Ω 쪽 2.4A ✓</div></div></div>
<div class="pr"><span style="color:#0b6e75">PRACTICE</span> <span style="font-size:13px">(선택) 전압원 12V, 5Ω 자리에 2Ω, 20Ω 자리에 4Ω, 전류원 3A이면 4Ω의 전류는?</span><div style="font-size:12px;text-align:right">Ans: 2 + 1 = 3A</div></div>
<div class="foot">{F} · 7/7</div></div>'''
open('body.html','w').write(body)

src=open('/home/user/claude-trade-app/toeic_teach/data/lessons/lecture_src/q1219/gen.py').read()
exec(src.split('def qcard')[0])   # Q (12/19)
old={q[1]:q for q in Q}
def rv(i,n,tag,page,memo_add=''):
    q=old[i]; return (n,i,q[2],tag,q[4],q[5],q[6],q[7],q[8]+memo_add,page)
NEW=[
(1,'P24','인성','새 ★★','(모르는 질문 받았을 때) 어떻게 답할래? — 예: "고등학교 확률과 통계 공식 하나 말해 보세요"',
 '길 묻는 사람한테 모르는 길이면 "저기 편의점까지는 알아요, 거기서부턴 확인해 볼게요". 제일 나쁜 건 아무 말 없이 서 있는 거야. 실제 비전공 지원자가 확통 공식에서 우물쭈물해서 "떨어졌다"고 느낀 후기가 있어.',
 ['5초 안에 솔직히 인정','아는 데까지 한 문장','언제·어떻게 채울지'],
 '죄송합니다, 그 공식은 지금 정확히 떠오르지 않습니다. 다만 경우의 수를 셀 때 순서를 따지면 순열, 순서를 따지지 않으면 조합을 쓴다는 것은 알고 있습니다. 입학 전까지 확률과 통계 기본 공식을 다시 정리해 두겠습니다.',
 '침묵, "잘 모르겠는데요…"로 끝내기 금지. 아는 척도 금지(꼬리에서 들킴). 이 틀은 어떤 질문에도 씀.','—'),
(2,'P4','인성','새 ★★','경영 전공인데 전자공학 수업을 따라올 수 있겠어요?',
 '늦게 출발한 마라톤. "늦은 건 맞아요"(인정) → "이미 이만큼 달렸어요"(구체적 거리) → "남은 코스는 이렇게 갈게요"(계획). 거리 숫자가 없으면 그냥 다짐이야.',
 ['부족한 건 인정','한 것 이름: 옴·키르히호프·테브난 / n·p형·다이오드 / 미분','입학 후: 회로이론·전자기학 먼저 + 질문'],
 '전공 지식이 동일계 학생보다 부족한 것은 맞습니다. 그래서 휴학하고 매일 전공 기초를 공부하고 있습니다. 지금까지 옴의 법칙, 키르히호프 법칙, 중첩 정리, 테브난 정리까지 회로이론 기초를 공부했고, n형과 p형 반도체, 다이오드 원리, 미분의 정의도 정리했습니다. 입학하면 회로이론과 전자기학 같은 기초 과목을 먼저 확실히 하고, 모르는 것은 바로 질문하면서 따라가겠습니다.',
 '"열심히 하겠습니다"만 하면 ⓓ. 과목·개념 이름이 증거. 경영→전자 합격자가 실제로 2번째로 받은 질문.','—'),
(3,'P9','인성','새 ★','프로그래밍 할 줄 아나요?',
 '요리에 비유하면: 레시피 앱(AI)이랑 같이 요리는 해 봤는데, 칼질(문법)은 아직 기초야. 해 본 요리(만든 앱)를 보여주고, 칼질은 어떻게 배울지 말하면 돼.',
 ['지금 수준 솔직히','AI와 앱 제작: 설계·오류 원인 찾기','입학 후 C 먼저 → Python'],
 '프로그래밍 문법을 처음부터 제대로 배운 수준은 아직 아닙니다. 다만 AI와 함께 업무 보고서 앱 같은 프로그램을 직접 만들어 실제로 쓰고 있고, 그 과정에서 기능을 설계하고 오류 원인을 찾는 일을 했습니다. 입학하면 하드웨어와 가까운 C언어를 먼저 제대로 배우고, 데이터 처리를 위해 Python도 공부하겠습니다.',
 '꼬리 "포인터 아나요?" → 지금은 P24 틀로 (포인터는 L3에서 따로).','—'),
(4,'E11','전공','새 ★','키르히호프 법칙을 설명해 보세요.',
 'KCL = 교차로: 들어온 차 수 = 나간 차 수 (차가 길 한가운데서 생기거나 사라지지 않음). KVL = 동네 한 바퀴 산책: 오르막·내리막을 다 더하면 출발점 높이로 돌아와서 0.',
 ['KCL: 마디로 들어온 전류 합 = 나간 합 (전하 보존)','KVL: 한 바퀴 돌면 전압 합 = 0 (에너지 보존)','숫자: 3A → 1A+2A / 10V = 6V+4V'],
 '키르히호프 법칙은 두 개입니다. 전류 법칙 KCL은 한 마디로 들어오는 전류의 합과 나가는 전류의 합이 같다는 법칙으로, 전하가 중간에 생기거나 사라지지 않는다는 전하 보존에서 나옵니다. 예를 들어 3암페어가 들어오면 1암페어와 2암페어로 나뉘어 나갑니다. 전압 법칙 KVL은 닫힌 경로를 한 바퀴 돌 때 전압의 합이 0이라는 법칙으로, 에너지 보존에서 나옵니다. 예를 들어 10볼트 전원에 저항 두 개가 직렬이면 6볼트와 4볼트처럼 합이 10볼트가 됩니다.',
 '"보존" 두 단어가 핵심. 꼬리(L2): "안 지켜지면 왜 안 돼요?" → 전하·에너지가 공짜로 생기게 되니까.','책 2.3절 p.24'),
(5,'E14','전공','새 ★★','sin, cos, log를 미분하면 뭐가 되나요?',
 '빙글빙글 4칸 회전판: sin → cos → −sin → −cos → 다시 sin. 미분 한 번 = 한 칸 이동. ln x는 x가 커질수록 그래프가 점점 누워서 기울기가 1/x로 작아져.',
 ['(sin x)′ = cos x','(cos x)′ = −sin x','(ln x)′ = 1/x (밑이 e인 자연로그)'],
 'sin x를 미분하면 cos x, cos x를 미분하면 마이너스 sin x가 됩니다. 그래서 sin을 네 번 미분하면 다시 sin으로 돌아옵니다. 밑이 e인 자연로그 ln x를 미분하면 1/x입니다. 교류 전기는 sin 모양으로 계속 바뀌기 때문에, 그 변화하는 속도를 계산할 때 이 미분을 씁니다.',
 'cos 미분에 마이너스 빠뜨리면 ⓓ. "왜 그렇게 돼요?"(유도)는 L2에서. 경영→전자 합격자 4번째 질문.','책 부록 A.2 p.131'),
]
NEW=[q for q in NEW]
REV=[rv('E3',6,'복습 ⓔ','책 2.1절 p.21'),rv('E1',7,'복습 ⓓ','책 1장'),rv('P2',8,'복습 ⓒ','—'),rv('E6',9,'복습 ⓒ','책 10장'),rv('P1',10,'복습 (어제 못 함)','—',' 어제 새로 받은 문항 → 오늘 첫 꺼내기.')]
Q=NEW+REV
def qcard(q):
    n,i,c,nw,qq,an,kw,a,m,pg=q
    tagc='#d22' if '복습' in nw else '#1a8a3a'
    return f'''<div class="qbox"><div class="q">Q{n}. {qq} <span style="font-size:11.5px;color:{tagc};font-weight:normal">[{c} · {nw} · {i}]</span></div>
<div style="font-size:13px;margin-top:4px">🏠 <b>비유</b>: {an}</div>
<div style="font-size:12px;color:#777;margin-top:3px">키워드 3개 먼저 떠올려 보기: ☐ ________ ☐ ________ ☐ ________</div></div>'''
def acard(q):
    n,i,c,nw,qq,an,kw,a,m,pg=q
    chips=''.join(f'<span class="kw">{k}</span>' for k in kw)
    return f'''<div class="qbox"><div class="q">Q{n}. {qq} <span style="font-size:11px;color:#666;font-weight:normal">📖 {pg}</span></div>
<div style="margin:3px 0">{chips}</div>
<div class="ans" style="font-size:12.6px;line-height:1.5">🎙️ {a}</div>
<div style="font-size:11.8px;color:#b05a00">⚠ {m}</div></div>'''
rows=''.join(f'<tr><td>Q{q[0]}</td><td>{q[2]}</td><td style="color:{"#d22" if "복습" in q[3] else "#1a8a3a"}">{q[3]}</td><td style="text-align:left">{q[4]}</td></tr>' for q in Q)
body=f'''<div class="page">
<h1>예상 질문 10개 · 12/20 (L1 1일차: 기본 답 외우기)</h1>
<div class="sub">면접 1/14까지 25일 · 인성 5 + 전공 5 · 새 5 + 복습 5</div>
<table><tr><th style="width:8%">번호</th><th style="width:9%">구분</th><th style="width:16%">새/복습</th><th>질문</th></tr>{rows}</table>
<div class="warn" style="font-size:13px"><b>냉정한 진단</b>: 어제 세트(q_1219) 10문항 등급 0개 = 아직 입으로 한 번도 안 꺼냄. 옴(ⓔ)·전류/전압(ⓓ)은 2주째 그대로. 새 거 늘리기 전에 오늘 복습 5개부터 입 밖으로.</div>
<div class="box" style="font-size:12.6px">새로 들어온 것: 어젯밤 찾은 <b>경영→전자 합격 후기</b>의 실제 질문 순서(지원동기 → <b>따라올 수 있나</b> → 전자기학 → <b>sin·cos·log 미분</b> → 벡터 → 맥스웰 → <b>프로그래밍</b> → 마지막 말) 중 L1에서 할 수 있는 3개를 오늘 넣었어. + 어떤 질문에도 쓰는 <b>모를 때 대처(P24)</b>.</div>
<div class="foot">morning_1220 · 1/6</div></div>
<div class="page"><h1>질문 카드 ① · 새 5 (답 없음)</h1><div class="sub">비유 보고 → 키워드 3개를 먼저 떠올려 봐</div>{''.join(qcard(q) for q in Q[:5])}<div class="foot">morning_1220 · 2/6</div></div>
<div class="page"><h1>질문 카드 ② · 복습 5 (답 없음)</h1><div class="sub">복습은 비유만 보고 바로 말해 보기 → 막히면 답 카드</div>{''.join(qcard(q) for q in Q[5:])}<div class="foot">morning_1220 · 3/6</div></div>
<div class="page"><h1>답 카드 ① · 새 인성 3</h1><div class="sub">키워드 칩 → 1번 읽기 → 덮고 말하기</div>{''.join(acard(q) for q in Q[:3])}<div class="foot">morning_1220 · 4/6</div></div>
<div class="page"><h1>답 카드 ② · 새 전공 2 + 복습 전공 2</h1><div class="sub">숫자 예시까지 말해야 L1 통과</div>{''.join(acard(q) for q in [Q[3],Q[4],Q[5],Q[6]])}<div class="foot">morning_1220 · 5/6</div></div>
<div class="page"><h1>답 카드 ③ · 복습 3 + 오늘 흐름</h1><div class="sub">복습은 어제 카드와 같은 답</div>{''.join(acard(q) for q in Q[7:])}
<h2>오늘 흐름 (문항마다 3~4분)</h2>
<table class="tl">
<tr><td style="width:8%">1</td><td>답 카드 <b>1번만</b> 읽기 (소리 내서 3번 X → 그건 다시 읽기라 효과 낮음)</td></tr>
<tr><td>2</td><td><b>덮고 말하기</b> (녹음 or 채팅에 타이핑) → 카드로 확인 → <b>빠진 키워드만</b> 다시</td></tr>
<tr><td>3</td><td>키워드 3개 다 나오면 통과. 3번 해도 안 되면 ✗ 하고 넘어가기 (내일 복습으로)</td></tr>
<tr><td>4</td><td>채팅에서 내가 1개씩 물어봄 → 등급 ⓐ~ⓓ + 빠진 점 + (L1은 꼬리 없음) → 궁금한 건 바로 질문</td></tr></table>
<div class="foot">morning_1220 · 6/6</div></div>'''
open('body.html','w').write(body)

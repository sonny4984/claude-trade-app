tri='''<svg width="170" height="120" viewBox="0 0 210 150"><polygon points="20,130 140,130 140,30" fill="#fff3f0" stroke="#d22" stroke-width="3"/>
<rect x="128" y="118" width="12" height="12" fill="none" stroke="#d22"/>
<text x="80" y="147" font-size="14" fill="#1f5fe0" text-anchor="middle">R = 3Ω</text>
<text x="148" y="85" font-size="14" fill="#b040b0">X = 4Ω</text>
<text x="60" y="72" font-size="14" fill="#222" text-anchor="middle">Z = 5Ω</text></svg>'''
body=f'''<div class="page">
<h1>임피던스 Z 공부법: 면접에 필요한 것만</h1>
<div class="sub">전기초보 다모여 [임피던스] 판서 정리 · 기출 E26★★ "교류에 코일, 주파수 ↑ → ?"로 바로 연결</div>
<h2 style="margin-top:4px">1) 한 줄 정의</h2>
<div class="box"><b>임피던스 Z = 교류에서 전류를 방해하는 것 전부를 합친 값</b> (단위 Ω). 직류의 I = V/R처럼 교류에서는 <b>I = V/Z</b>.<br>
방해꾼 3명: 저항 R + 코일의 방해 X<sub>L</sub> + 커패시터의 방해 X<sub>C</sub> (코일·커패시터의 방해 = <b>리액턴스</b>)</div>
<h2>2) 방해꾼 3명 비교 (이 표가 핵심)</h2>
<table><tr><th>부품</th><th>🏠 비유</th><th>방해 크기</th><th>주파수 f ↑ 이면</th><th>직류(f = 0)에서는</th></tr>
<tr><td style="color:#1f5fe0"><b>저항 R</b></td><td style="text-align:left">바닥 마찰: 언제나 똑같이 막음</td><td>R</td><td>그대로</td><td>그대로</td></tr>
<tr><td style="color:#d22"><b>코일 L</b></td><td style="text-align:left">무거운 회전문: 천천히 밀면 잘 돌지만 빠르게 방향을 바꾸면 버팀</td><td><b>X<sub>L</sub> = 2πfL</b></td><td><b>커짐</b> (f 2배 → 2배)</td><td>0 → <b>전선(단락)</b></td></tr>
<tr><td style="color:#1a8a3a"><b>커패시터 C</b></td><td style="text-align:left">고무막 칸막이: 한쪽으로 계속 밀면 막히고, 빠르게 왔다 갔다 하면 흔들려서 잘 전해짐</td><td><b>X<sub>C</sub> = 1/(2πfC)</b></td><td><b>작아짐</b> (f 2배 → 절반)</td><td>무한대 → <b>끊김(개방)</b></td></tr></table>
<div class="warn" style="font-size:13px">⚠ 함정 (E26): 주파수가 올라가도 <b>인덕턴스 L은 안 변해</b> (코일 고유의 값). 변하는 건 <b>리액턴스 X<sub>L</sub></b>. "인덕턴스가 커진다"고 하면 틀림.<br>
오늘 배운 거랑 연결: 직류에서 코일 = <b>단락</b>, 커패시터 = <b>개방</b>. 전원 끌 때 단락·개방 헷갈린 그거랑 같은 모양이야.</div>
<h2 style="margin-top:6px">3) 합치는 법: 그냥 더하지 않고 직각삼각형</h2>
<div style="display:flex;align-items:center;gap:12px">{tri}<div style="font-size:13px;line-height:1.7">
R과 X(= X<sub>L</sub> − X<sub>C</sub>)는 <b>직각</b>으로 놓여서 빗변이 Z.<br>
Z = √(R² + X²) → 3, 4면 <b>5</b> (역률 카드 3:4:5 삼각형과 같은 모양)<br>
판서의 <b>j</b>는 "직각 방향"이라는 표시야. 복소수는 아직 안 배웠으니까 <b>j 계산은 지금 건너뛰어</b>.</div></div>
<h2 style="margin-top:6px">4) 질문 → 답</h2>
<div class="qbox"><div class="q">Q1. "임피던스가 뭔가요?"</div><div class="ans" style="font-size:12.3px;line-height:1.45">🎙️ "임피던스는 교류 회로에서 전류의 흐름을 방해하는 정도를 모두 합친 값으로, 저항과 코일·커패시터의 리액턴스로 이루어집니다. 단위는 옴이고, 전류는 전압을 임피던스로 나눈 값입니다."</div></div>
<div class="qbox"><div class="q">Q2. (기출 ★★) "교류 전원에 코일을 연결하고 주파수를 높이면 어떻게 되나요?"</div><div class="ans" style="font-size:12.3px;line-height:1.45">🎙️ "코일의 유도성 리액턴스는 2πfL로 주파수에 비례합니다. 그래서 주파수가 높아지면 코일이 전류를 더 많이 방해해 전류가 줄어듭니다. 이때 인덕턴스 L은 코일 고유의 값이라 변하지 않고, 커지는 것은 리액턴스입니다."</div></div>
<div class="qbox"><div class="q">Q3. (꼬리) "커패시터는요? 직류에서는요?"</div><div class="ans" style="font-size:12.3px;line-height:1.45">🎙️ "커패시터는 반대로 리액턴스가 1/(2πfC)라 주파수가 높아지면 작아져서 전류가 잘 흐릅니다. 직류는 주파수가 0이라 코일은 전선처럼, 커패시터는 끊긴 것처럼 동작합니다."</div></div>
<div class="foot">z_1221 · 판서 해설</div></div>'''
open('body.html','w').write(body)

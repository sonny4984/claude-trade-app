import math
ox,oy,s=50,160,56
X=lambda x: ox+x*s; Y=lambda y: oy-y*s
pts=' '.join(f'{X(x):.1f},{Y(math.log(x)):.1f}' for x in [0.3+i*0.05 for i in range(95)])
svg=[f'<svg width="400" height="240" viewBox="0 0 400 240">',
f'<line x1="{ox}" y1="10" x2="{ox}" y2="236" stroke="#888"/><line x1="10" y1="{oy}" x2="395" y2="{oy}" stroke="#888"/>',
f'<text x="388" y="{oy+16}" font-size="13" fill="#888">x</text><text x="{ox+6}" y="22" font-size="13" fill="#888">y</text>',
f'<polyline points="{pts}" fill="none" stroke="#1f5fe0" stroke-width="3"/>',
f'<text x="{X(5.0)-40}" y="{Y(math.log(5))-12}" font-size="14" fill="#1f5fe0">y = ln x</text>']
for x0,c,lab in [(1,'#d22','기울기 1'),(2,'#1a8a3a','기울기 1/2'),(4,'#b040b0','기울기 1/4')]:
    m=1/x0; y0=math.log(x0); d=0.9
    svg.append(f'<line x1="{X(x0-d):.1f}" y1="{Y(y0-m*d):.1f}" x2="{X(x0+d):.1f}" y2="{Y(y0+m*d):.1f}" stroke="{c}" stroke-width="2.5"/>')
    svg.append(f'<circle cx="{X(x0):.1f}" cy="{Y(y0):.1f}" r="4" fill="{c}"/>')
    svg.append(f'<text x="{X(x0)-4:.1f}" y="{oy+16}" font-size="12" fill="{c}">{x0}</text>')
    svg.append(f'<text x="{X(x0)+(-78 if x0==1 else 4):.1f}" y="{Y(y0)+(-8 if x0==1 else 20):.1f}" font-size="13" fill="{c}" font-weight="bold">{lab}</text>')
svg.append('</svg>')
svg=''.join(svg)
body=f'''<div class="page">
<h1>로그 미분 처음부터: (ln x)′ = 1/x</h1>
<div class="sub">E14 Q1의 "log 미분"이 뭔지 · 결과 한 줄만 면접용, 유도는 영상 본 뒤에</div>
<h2 style="margin-top:4px">1) 로그 = "몇 번 곱했냐"</h2>
<table><tr><th>거듭제곱</th><th>로그로 쓰면</th><th>읽기</th></tr>
<tr><td>2 × 2 × 2 = 8 (2³ = 8)</td><td>log₂ 8 = <b>3</b></td><td>2를 <b>몇 번</b> 곱하면 8? → 3번</td></tr>
<tr><td>10 × 10 = 100 (10² = 100)</td><td>log₁₀ 100 = <b>2</b></td><td>10을 몇 번 곱하면 100? → 2번</td></tr>
<tr><td>e ≈ 2.718 을 곱하는 것</td><td><b>ln x</b> (= logₑ x)</td><td>밑이 e인 로그 = <b>자연로그</b></td></tr></table>
<div class="box">e는 2.718… 로 끝없이 이어지는 특별한 수야. 미분할 때 식이 제일 깔끔해져서 공학에서는 거의 이 밑(e)을 써.</div>
<h2>2) 미분 = 그래프의 기울기 → ln x는 갈수록 눕는다</h2>
<div style="display:flex;align-items:center;gap:8px">{svg}<div style="font-size:13.5px;line-height:1.75">
<span style="color:#d22">x = 1 → 기울기 1</span><br><span style="color:#1a8a3a">x = 2 → 기울기 1/2</span><br><span style="color:#b040b0">x = 4 → 기울기 1/4</span><br>
x가 커질수록 기울기가 <b>1/x</b>로 줄어듦<br><br><b>(ln x)′ = 1/x</b></div></div>
<h2>3) 🏠 비유: 용돈 인상 체감</h2>
<div class="box">용돈 <b>1만 원 → 2만 원</b>: "와, 두 배다!" (크게 느낌)<br>
용돈 <b>100만 원 → 101만 원</b>: 같은 1만 원인데 거의 못 느낌<br>
가진 게 <b>x</b>일 때 1만큼 더 받으면 느끼는 정도 ≈ <b>1/x</b>. 이 "느낌"이 ln x, 느낌이 늘어나는 속도가 1/x야.</div>
<h2>4) 질문 → 답</h2>
<div class="qbox"><div class="q">Q. "log를 미분하면 뭐가 되나요?"</div>
<div class="ans">🎙️ "밑이 e인 자연로그 ln x를 미분하면 <b>1/x</b>입니다. ln x 그래프는 x가 커질수록 점점 완만해지기 때문에 기울기가 1/x로 작아집니다."</div></div>
<div class="qbox"><div class="q">Q. (꼬리) "왜 1/x인지 유도할 수 있나요?"</div>
<div class="ans">🎙️ P24 틀: "죄송합니다, 유도 과정은 아직 정확히 정리하지 못했습니다. 다만 그래프가 갈수록 완만해져서 기울기가 1/x로 줄어든다는 것은 알고 있습니다. 입학 전까지 지수·로그함수의 미분을 다시 정리하겠습니다."</div></div>
<div class="warn">외울 것은 딱 2개: ① 로그 = 몇 번 곱했냐 ② (ln x)′ = 1/x. 유도는 영상 본 뒤에.</div>
</div>'''
open('body.html','w').write(body)

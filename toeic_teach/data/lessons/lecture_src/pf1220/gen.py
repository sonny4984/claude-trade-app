exec(open("../d15/th15.py").read())
def svg(w,h,inner,x0=0):return '<svg width="%d" height="%d" viewBox="%d 0 %d %d">%s</svg>'%(w,h,x0,w,h,inner)
# 전력 삼각형 3:4:5 (스케일 3)
tri = ('<polygon points="40,230 280,230 280,50" fill="#eef4ff" stroke="none"/>'
 + ln([(40,230),(280,230)],GR,5)+ln([(280,230),(280,50)],R,5)+ln([(40,230),(280,50)],B,5)
 + '<rect x="264" y="214" width="16" height="16" fill="none" stroke="#222" stroke-width="1.5"/>'
 + t(160,258,'유효전력 P = 80 (실제 일)',GR,15,'middle')
 + t(292,145,'무효전력',R,15)+t(292,165,'Pr = 60',R,15)+t(292,185,'(왔다 갔다)',R,13)
 + t(40,92,'피상전력 Pa = 100',B,15)+t(40,112,'(한전이 보내는 양)',B,13)
 + '<path d="M 95 230 A 55 55 0 0 0 84 197" fill="none" stroke="#222" stroke-width="2"/>'+t(100,215,'θ',K,16))
# 맥주잔
cup = ('<rect x="40" y="40" width="110" height="190" rx="8" fill="none" stroke="#222" stroke-width="3"/>'
 + '<rect x="43" y="105" width="104" height="122" fill="#f4c542"/>'
 + '<rect x="43" y="43" width="104" height="62" fill="#fff" stroke="#ccc" stroke-dasharray="4 3"/>'
 + t(95,80,'거품',G,15,'middle')+t(95,175,'맥주',K,16,'middle')
 + t(165,70,'= 무효전력 (자리만 차지)',R,14)+t(165,170,'= 유효전력 (실제로 마심)',GR,14)
 + t(165,250,'잔 전체 = 피상전력',B,14))
body=f'''<div class="page">
<h1>역률 cosθ 쉽게: "보낸 전기 중 실제로 일한 비율"</h1>
<div class="sub">훈쌤 역률 영상 2장면 해설 · ⚠ 면접 범위 밖(전기기사용) → 이해만 하고 외우진 마</div>
<h2>1) 비유: 맥주잔</h2>
<div style="display:flex;align-items:center;gap:10px">{svg(380,262,cup)}<div style="font-size:13.5px;line-height:1.7">
피상전력 = 잔 전체 (맥주 + 거품)<br>유효전력 = 맥주 (진짜 마시는 것)<br>무효전력 = 거품 (잔은 채우는데 마실 게 없음)<br>
<b>역률 = 맥주 ÷ 잔 전체</b><br>거품 없으면 역률 1 (100%)</div></div>
<h2>2) 영상 집 그림: 전열기 vs 모터</h2>
<table><tr><th>부하</th><th>안에 든 것</th><th>유효 P</th><th>무효 Pr</th><th>피상 Pa</th><th>역률 cosθ</th></tr>
<tr><td>전열기</td><td>저항 R만</td><td>100</td><td>0 (거품 없음)</td><td>100</td><td>100/100 = <b>1</b></td></tr>
<tr><td>모터</td><td>저항 R + 코일 L</td><td>80</td><td>60</td><td><b>100</b> (80+60 아님!)</td><td>80/100 = <b>0.8</b></td></tr></table>
<div class="box" style="font-size:13px">무효전력이 뭐냐면: 모터 속 <b>코일</b>은 전기를 잠깐 담아 뒀다가(자기장으로) 다시 돌려보내. 전선을 왔다 갔다만 하고 일은 안 해. 그래도 한전은 그만큼 전선으로 보내야 해서 <b>"보낸 양"이 커짐</b>.</div>
<h2>3) 왜 80 + 60 = 140이 아니라 100? → 직각삼각형</h2>
<div style="display:flex;align-items:center;gap:6px">{svg(420,262,tri,0)}<div style="font-size:13.2px;line-height:1.7">
유효(일)와 무효(왔다 갔다)는 <b>방향이 90° 다른 양</b>이라 그냥 못 더하고 <b>직각삼각형</b>으로 합쳐.<br>
빗변 = √(80² + 60²) = √10000 = <b>100</b><br>(3 : 4 : 5 삼각형!)<br>
<b>cosθ = 밑변 ÷ 빗변</b> = P ÷ Pa = 80 ÷ 100 = 0.8<br>→ 판서 식 P/√(P² + Pr²)가 바로 이거</div></div>
<h2>4) 판서 마지막 R/Z = R/√(R² + X²)는?</h2>
<p style="font-size:13.2px">같은 모양 삼각형을 <b>저항</b>으로 그린 것: 밑변 = 저항 R(일하는 방해), 높이 = 코일이 만드는 방해 X(리액턴스), 빗변 = 전체 방해 Z(임피던스). 그래서 cosθ = R/Z도 같은 값. → 임피던스·인덕터 영상 보고 나면 연결돼.</p>
<div class="warn" style="font-size:12.8px"><b>한 줄</b>: 역률 = 실제 일한 전력 ÷ 보낸 전력. 코일(모터)이 있으면 전기가 왔다 갔다 해서(무효) 역률이 1보다 작아짐. 두 전력은 직각이라 피타고라스로 합침.</div>
<div class="foot">pf_1220 · 1/1</div></div>'''
open('body.html','w').write(body)

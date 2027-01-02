import math
def fr(a,b): return f'<span class="fr"><span>{a}</span><span class="b">{b}</span></span>'
def graph(kind):
    W,H=330,190;cx,cy=165,(112 if kind=='sin' else 132);sx,sy=62,62
    X=[-2.4+i*0.04 for i in range(121)]
    f=math.sin if kind=='sin' else math.cos
    pts=' '.join(f'{cx+x*sx:.1f},{cy-f(x)*sy:.1f}' for x in X)
    s=f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}"><line x1="10" y1="{cy}" x2="320" y2="{cy}" stroke="#999"/><line x1="{cx}" y1="8" x2="{cx}" y2="182" stroke="#999"/>'
    s+=f'<polyline points="{pts}" fill="none" stroke="#1f5fae" stroke-width="3.2"/>'
    if kind=='sin':
        s+=f'<line x1="{cx-1.35*sx}" y1="{cy+1.35*sy}" x2="{cx+1.35*sx}" y2="{cy-1.35*sy}" stroke="#c8322b" stroke-width="2.6" stroke-dasharray="7 5"/><text x="258" y="34" class="r">기울기 1</text><text x="262" y="92" class="bl">sin h</text>'
        s+=f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="#c8322b"/>'
    else:
        s+=f'<line x1="{cx-1.5*sx}" y1="{cy-sy}" x2="{cx+1.5*sx}" y2="{cy-sy}" stroke="#c8322b" stroke-width="2.6" stroke-dasharray="7 5"/><text x="240" y="58" class="r">기울기 0</text><text x="252" y="112" class="bl">cos h</text>'
        s+=f'<circle cx="{cx}" cy="{cy-sy}" r="5.5" fill="#c8322b"/>'
    s+=f'<text x="312" y="{cy+17}" class="g">h</text><text x="{cx+6}" y="{cy+17}" class="g">0</text></svg>'
    return s
L='<span class="lim">lim<small>h→0</small></span>'
st=[("정의에 넣는다",f'(cos x)′ = {L} {fr("cos(x+h) − cos x","h")}',"미분의 정의에서 f(x) 자리에 cos x를 넣은 것뿐이다."),
("덧셈정리로 펼친다",f'= {L} {fr("cos x cos h − sin x sin h − cos x","h")}',"재료 ①. 코코 − 사사."),
("cos x끼리, sin x끼리 묶는다",f'= {L} {{ cos x · {fr("cos h − 1","h")} − sin x · {fr("sin h","h")} }}',"cos x cos h − cos x에서 cos x를 앞으로 빼면 (cos h − 1)이 남는다."),
("h를 0으로 보낸다",'= cos x · <b class="r2">0</b> − sin x · <b class="r2">1</b> = <b class="ans">− sin x</b>',"재료 ②, ③을 넣는다.")]
rows=''.join(f'<div class="st"><div class="no">{i+1}</div><div class="bd"><div class="h">{a}</div><div class="eq">{b}</div></div><div class="memo">{c}</div></div>' for i,(a,b,c) in enumerate(st))
open('cosd/t.html','w').write(f'''<meta charset="utf-8"><style>
*{{box-sizing:border-box}}body{{margin:0;background:#fff;font-family:"Noto Sans CJK KR","Noto Sans KR",sans-serif;color:#1b1b1b}}#c{{width:900px;padding:26px 30px 28px}}
.band{{background:#1f4e79;color:#fff;font-weight:700;font-size:21px;padding:9px 16px}}.q{{font-size:20px;margin:14px 2px 14px}}
.sec{{font-weight:700;font-size:18px;color:#1f4e79;margin:14px 0 8px}}.mat{{display:flex;gap:14px}}.m{{border:1.5px solid #cfd8e3;border-radius:6px;padding:10px 12px;flex:1}}.m .t{{font-weight:700;font-size:17px;margin-bottom:4px}}
.add{{border:1.5px solid #cfd8e3;border-radius:6px;padding:10px 14px;font-size:20px;margin-bottom:12px}}.add small{{color:#666;font-size:16px;margin-left:14px}}
svg text{{font-size:16px;font-family:inherit}}.r{{fill:#c8322b;font-weight:700}}.bl{{fill:#1f5fae;font-weight:700}}.g{{fill:#777;font-size:14px!important}}
.fr{{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.25;margin:0 4px}}.fr .b{{border-top:2px solid #1b1b1b;width:100%;text-align:center}}.fr span:first-child{{padding:0 6px}}
.lim{{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1;margin:0 3px}}.lim small{{font-size:13px;margin-top:3px}}
.st{{display:flex;gap:14px;align-items:center;border-top:1px solid #dde3ea;padding:11px 0}}.no{{width:32px;height:32px;border-radius:50%;background:#1f4e79;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none}}.bd{{flex:1}}.h{{font-weight:700;font-size:17px;margin-bottom:5px}}.eq{{font-size:21px;white-space:nowrap}}.memo{{width:215px;font-size:15px;color:#555;border-left:3px solid #e0a030;padding-left:10px;line-height:1.45;flex:none}}
.r2{{color:#c8322b}}.ans{{background:#fff2c9;padding:2px 8px}}.pr{{margin-top:14px;background:#eef4fa;border-left:6px solid #1f4e79;padding:12px 16px;font-size:18px;line-height:1.6}}</style>
<div id="c"><div class="band">EXAMPLE · 코사인 미분 유도 (인천대 전자 2020)</div>
<div class="q">미분의 정의를 써서 (cos x)′ = − sin x 가 되는 과정을 보여라.</div>
<div class="sec">■ 먼저 필요한 재료 3개</div>
<div class="add"><b>① 덧셈정리</b>&nbsp;&nbsp; cos(x + h) = cos x cos h − sin x sin h <small>코코 − 사사</small></div>
<div class="mat"><div class="m"><div class="t">② {fr("sin h","h")} → 1</div>{graph("sin")}</div><div class="m"><div class="t">③ {fr("cos h − 1","h")} → 0</div>{graph("cos")}</div></div>
<div style="font-size:16px;color:#555;margin-top:7px">h = 0에서의 기울기를 보면 된다. sin은 기울기 1로 올라가고, cos은 꼭대기라서 평평하다.</div>
<div class="sec">■ 풀이</div>{rows}
<div class="pr"><b>PRACTICE</b>&nbsp; 같은 방법으로 (sin x)′ 을 구하라. &nbsp;덧셈정리: sin(x + h) = sin x cos h + cos x sin h <br><b>Ans.</b> cos x</div></div>''')

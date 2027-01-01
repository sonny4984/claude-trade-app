K='stroke="#333" stroke-width="2" fill="none"'
def T(x,y,s,c='#333',z=15,a='middle'): return f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{a}">{s}</text>'
def Rh(x,y,l): # horizontal resistor 50 wide
    p=' '.join(f'{x+5+i*6.7:.1f},{y+(-8 if i%2 else 8)}' for i in range(0,7))
    return f'<polyline points="{x},{y} {p} {x+50},{y}" {K}/>'+T(x+25,y-15,l,'#b3261e',14)
AR='<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 z" fill="#1f5fbf"/></marker></defs>'
def ar(x1,y1,x2,y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#1f5fbf" stroke-width="2.5" marker-end="url(#a)"/>'
def bat(x,y): return f'<line x1="{x-12}" y1="{y-5}" x2="{x+12}" y2="{y-5}" {K}/><line x1="{x-6}" y1="{y+5}" x2="{x+6}" y2="{y+5}" stroke="#333" stroke-width="4"/>'
def S(b): return f'<svg viewBox="0 0 320 130" style="width:100%;height:44mm">{AR}{b}</svg>'
p1=S(f'<line x1="40" y1="112" x2="290" y2="112" {K}/><line x1="50" y1="122" x2="50" y2="12" {K}/><path d="M60,104 Q170,98 265,18" stroke="#0b6e75" stroke-width="3" fill="none"/><circle cx="140" cy="88" r="5" fill="#b3261e"/><circle cx="215" cy="57" r="5" fill="#b3261e"/><line x1="140" y1="88" x2="140" y2="112" stroke="#999" stroke-dasharray="4 3"/><line x1="215" y1="57" x2="215" y2="112" stroke="#999" stroke-dasharray="4 3"/>'+T(140,127,'x')+T(215,127,'x + h')+T(205,26,'y = f(x)','#0b6e75',14))
p2=S(''.join(f'<rect x="20" y="{y}" width="110" height="30" rx="6" fill="#eaf4f5" stroke="#0b6e75"/>'+T(75,y+21,s,'#0b6e75',17)+ar(142,y+15,190,y+15)+f'<rect x="200" y="{y}" width="100" height="30" rx="6" fill="#fff" stroke="#999" stroke-dasharray="5 4"/>'+T(250,y+21,'?','#999',17) for y,s in((6,'sin x'),(49,'cos x'),(92,'log x'))))
coil=''.join(f'<path d="M{170+i*18},25 a9,10 0 0 1 18,0" {K}/>' for i in range(4))
p3=S(f'<path d="M80,52 V25 H170 M242,25 H270 V112 H80 V88" {K}/><circle cx="80" cy="70" r="18" {K}/><path d="M69,70 q5.5,-12 11,0 q5.5,12 11,0" {K}/>{coil}'+T(206,50,'코일 L','#b3261e',14)+T(50,75,'교류','#333',14,'end')+T(175,92,'주파수를 높이면?','#1f5fbf',15))
p4=S(ar(12,62,62,62)+f'<circle cx="70" cy="62" r="6" fill="#333"/>'+ar(76,57,120,28)+ar(76,67,120,96)+T(34,52,'i₁','#1f5fbf')+T(92,30,'i₂','#1f5fbf')+T(92,108,'i₃','#1f5fbf')+f'<path d="M175,57 V25 H190 M240,25 H300 V105 H240 M190,105 H175 V67" {K}/>'+bat(175,62)+Rh(190,25,'')+Rh(190,105,'')+T(215,50,'R₁','#b3261e',14)+T(215,88,'R₂','#b3261e',14)+T(160,67,'V','#333',15,'end'))
p5=S(f'<path d="M10,65 H20 M70,65 H85 M135,65 H145" {K}/>'+Rh(20,65,'6Ω')+Rh(85,65,'3Ω')+T(78,112,'직렬')+f'<path d="M180,65 H200 V35 H215 M265,35 H280 V65 H300 M200,65 V95 H215 M265,95 H280 V65" {K}/>'+Rh(215,35,'6Ω')+Rh(215,95,'3Ω')+T(240,126,'병렬'))
p6=S(f'<rect x="20" y="20" width="110" height="90" rx="10" fill="#f3f3f3" stroke="#333" stroke-width="2"/>'+T(75,62,'전원과 저항이','#333',14)+T(75,82,'많은 회로','#333',14)+ar(142,65,178,65)+f'<rect x="188" y="20" width="62" height="90" rx="10" fill="#fff" stroke="#999" stroke-dasharray="5 4"/>'+T(219,73,'?','#999',24)+f'<path d="M250,35 H290 V48 M290,82 V95 H250" {K}/><rect x="281" y="48" width="18" height="34" {K}/>'+T(290,118,'부하','#333',13))
Q=[('미분의 정의는?','전자 20·25','말로 한 문장 + 식 하나',p1),
('sin, cos, log를 미분하면?','전자 25','세 개 다 (log는 자연로그)',p2),
('교류 전원에 코일을 연결하고 주파수를 높이면 인덕턴스는?','전자 25','인덕턴스는? 코일이 전류를 방해하는 정도는? 전류는?',p3),
('키르히호프의 두 법칙과 옴의 법칙은?','전자·전기 26','왼쪽 그림 한 문장, 오른쪽 그림 한 문장, 식 하나',p4),
('직렬과 병렬의 총저항은 어떻게 구하고, 왜 그런가요?','전기 20','이유를 말로 + 그림의 값 두 개 계산',p5),
('테브난 정리는?','재학생 후기','한 문장 + ? 칸에 그림 그리기',p6)]
st='''<style>.page{padding-top:11mm}.b{display:flex;align-items:center;gap:10px;border-bottom:2px solid #0b6e75;padding-bottom:4px;margin-bottom:7px}.b i{font-style:normal;background:#0b6e75;color:#fff;font-size:14px;padding:3px 11px}.b span{font-size:18px;color:#0b6e75}.b em{margin-left:auto;font-style:normal;font-size:12.5px;color:#666}
.g{display:grid;grid-template-columns:1fr 1fr;gap:5mm}.c{border:1.5px solid #9db4b7;border-radius:8px;padding:7px 10px;height:121mm;box-sizing:border-box;position:relative;overflow:hidden}.c h3{font-size:15px;line-height:1.35;margin:0;color:#111}.c .y{font-size:11.5px;color:#888;font-weight:400}.c .w{font-size:12.5px;color:#1f5fbf;margin:2px 0 3px}.ln{border-bottom:1px solid #dfe6e7;height:10mm}</style>'''
def card(i,q): return f'<div class="c"><h3>{i}. {q[0]} <span class="y">{q[1]}</span></h3><div class="w">쓸 것: {q[2]}</div>{q[3]}'+'<div class="ln"></div>'*5+'</div>'
h=st
for n in range(3):
    h+=f'<div class="page"><div class="b"><i>1/1 전공</i><span>안 보고 쓰기 6문제</span><em>모르면 비워 두기 · {n+1}/3</em></div><div style="display:grid;gap:6mm">'+''.join(card(i+1,Q[i]) for i in (2*n,2*n+1))+'</div></div>'
open('body.html','w').write(h)

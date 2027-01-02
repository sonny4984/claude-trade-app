S='<svg viewBox="0 0 120 84" class="d"><g fill="none" stroke="#222" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">%s</g></svg>'
def man(x,y,arm=''):return f'<circle cx="{x}" cy="{y}" r="7"/><path d="M{x-3} {y-1}v1M{x+3} {y-1}v1M{x-3} {y+3}q3 2 6 0M{x} {y+7}l-1 17M{x-1} {y+24}l-6 14M{x-1} {y+24}l7 13{arm}"/>'
road=S%('<path d="M4 72q8-13 16 0q9-15 18 0q8-12 16 0q9-15 18 0q8-13 16 0q9-14 18 0"/>'+man(50,22,'M50 35l-12 5M50 35l13-6')+'<path d="M66 12q4-6 7 0"/>')
cart=S%(man(24,28,'M24 41l18-1')+'<path d="M42 32l8 3l5 26h40l7-22H52M66 40l2 20M82 39l-2 21"/><circle cx="62" cy="70" r="5"/><circle cx="90" cy="70" r="5"/><path d="M58 16h36M64 10l-7 6l7 6M88 10l7 6l-7 6"/>')
tank=S%('<path d="M34 26l6 50h44l6-50"/><path d="M37 38q8-6 15 0t15 0t20-1" stroke="#2b7bd6"/><path d="M40 50h8M56 56h10M72 50h9M48 66h8" stroke="#2b7bd6"/><path d="M52 6l8 14M66 4l-2 14"/><text x="93" y="24" font-size="15" fill="#d6336c" stroke="none">꽉!</text>')
fork=S%('<path d="M4 34h34M4 50h34M38 34L80 8M48 42L88 18M38 50L80 78M48 42L88 66"/><path d="M10 42h20M24 37l6 5l-6 5M62 26l12-8M62 60l12 8" stroke="#2b7bd6"/>')
box=S%('<path d="M6 16q24-5 46 0l1 48q-24 4-47 0z"/><text x="17" y="50" font-size="30" stroke="none" fill="#222">??</text><path d="M58 40h12M65 35l6 5l-6 5"/><path d="M80 26h14M84 32h6M87 26V12h26v16M87 32v34h26V52M113 28l-5 4l10 4l-10 5l10 4l-5 7"/>')
hill=S%('<path d="M6 76q50 0 100-62"/><path d="M42 74L98 32" stroke="#d6336c"/>'+man(56,24,'M56 37l12-6M56 37l-10 4'))
fr=S%('<path d="M6 24h20l4-6l6 12l6-12l6 12l4-6h12l4-6l6 12l6-12l6 12l4-6h24"/><path d="M10 62h20M30 50v24M30 50h16l4-6l6 12l6-12l6 12l4-6h20V74H72l-4-6l-6 12l-6-12l-6 12l-4-6H30M92 62h20"/>')
won=S%('<ellipse cx="28" cy="34" rx="16" ry="6"/><path d="M12 34v26q16 11 32 0V34M12 46q16 11 32 0"/><ellipse cx="90" cy="26" rx="16" ry="6"/><path d="M74 26v36q16 11 32 0V26M74 38q16 11 32 0M74 50q16 11 32 0"/><path d="M70 14Q58 2 42 18M43 10l-1 9l9-1" stroke="#d6336c"/>')
P=lambda s:f'<mark>{s}</mark>'
B=lambda s:f'<mark class="b">{s}</mark>'
def it(n,t,star,src,pg,d,rows):
    return f'<section>{d}<h3>{n}. {t} <i>{"★"*star}</i> <small>[{pg}]</small></h3><div class="src">{src}</div>'+''.join(f'<p><b>{a}</b> | {b}</p>' for a,b in rows)+'</section>'
L=['<h2>A. 부품 3개</h2>',
 it(1,'저항',3,'카페 후기 "R·L·C의 가장 큰 특징"','p.97',road,[('한마디',P('전류를 방해')+'한다'),('주파수 ↑',P('일정')+' (안 변함)'),('암기','울퉁불퉁한 길. 어떻게 밀든 똑같다')]),
 it(2,'코일 (인덕터)',3,'2025 기출 "주파수를 높이면 인덕턴스는?"','p.97',cart,[('한마디','전류의 '+P('변화를 방해')+'한다'),('주파수 ↑','방해(유도 리액턴스) '+P('커진다')+', 전류 ↓'),('직류','변화가 없으니 그냥 전선'),('조심',B('인덕턴스 L은 안 변한다!')+' 커지는 건 리액턴스'),('암기','카트를 앞뒤로 빨리 흔들면 힘들다')]),
 it(3,'커패시터 (콘덴서)',3,'카페 후기 "R·L·C의 가장 큰 특징"','p.74',tank,[('한마디',P('전하를 저장')+'한다'),('주파수 ↑','방해 '+P('작아진다')+' (꽉 찰 틈이 없다)'),('직류','꽉 차면 끊어진 선, 전류 0'),('조심',B('전류가 아니라 전하!')),('암기','물통이 꽉 차면 멈춘다')]),
 it(4,'임피던스',2,'2026 후기 (전기 계열)','p.97',road,[('한마디','교류에서 전류를 '+P('방해하는 정도 전체')+', 단위 Ω'),('계산','전류 = 전압 ÷ 임피던스'),('숫자','60V ÷ 20Ω = 3A'),('조심',B('직류·교류')+'는 흐름, 직렬·병렬은 연결 방법')]).replace(road,''),
 '<div class="w"><b>안 보고 한 줄씩 써보기</b><p>저항은</p><p>코일은</p><p>커패시터는</p></div>']
R=['<h2>B. 회로 법칙</h2>',
 it(5,'직렬과 병렬',3,'2020 기출 "총저항 구하는 법"','p.27',fr,[('직렬',P('전류가 같다')+' → 전압을 더함 → 저항도 더함'),('병렬',P('전압이 같다')+' → 전류를 더함 → 역수를 더하고 '+B('다시 뒤집기')),('숫자','3Ω과 6Ω: 직렬 9Ω, 병렬 18 ÷ 9 = 2Ω')]),
 it(6,'키르히호프 법칙',3,'재학생 후기','p.24',fork,[('전류','들어온 합 = 나간 합 ('+P('전하 보존')+')'),('전압','닫힌 경로 한 바퀴의 합 = 0 ('+P('에너지 보존')+')')]),
 it(7,'테브난 정리',3,'재학생 후기','p.47',box,[('한마디','복잡한 회로 → '+P('전압원 1개 + 저항 1개, 직렬')),('전압','부하를 '+P('떼고')+' 잰 전압'),('저항','전원을 '+P('끄고')+' 구한 저항'),('조심',B('"저항원"이 아니라 저항!'))]),
 '<h2>C. 수학 · 인성</h2>',
 it(8,'미분의 정의',3,'2020 · 2025 기출','p.129',hill,[('한마디',P('순간의 기울기')),('식','[ f(x+h) − f(x) ] ÷ h, 그리고 h → 0'),('조심',B('나중 − 처음')+' 순서!'),('숫자','y = x², x = 1에서 2')]),
 it(9,'기억나는 수업: 재무관리',2,'후기 "성적표·들은 수업"','인성',won,[('한마디',P('현재가치')+' = 미래 돈을 지금 가치로'),('숫자','1년 뒤 110만 원 ÷ 1.1 = 지금 100만 원'),('조심',B('지금으로 올 때는 나누기')+', "주식"이라고 말하지 않기')])]
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Gaegu,"Noto Sans CJK KR","Noto Sans KR",sans-serif;color:#1c1c1c}
.pg{width:210mm;height:297mm;padding:9mm 10mm 7mm;background:#fff;display:flex;flex-direction:column}
header{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.5px solid #333;padding-bottom:3px;font-size:17px}header b{font-size:27px}
.c{display:grid;grid-template-columns:1fr 1fr;flex:1;margin-top:6px}.c>div:first-child{border-right:1.2px solid #bbb;padding-right:12px}.c>div:last-child{padding-left:12px}
h2{font-size:23px;margin:4px 0 4px}h3{font-size:20.5px;margin:0;line-height:1.15}h3 i{font-style:normal;font-size:14px}h3 small{font-weight:400;font-size:15px;color:#555}
.src{font-size:14.5px;color:#666;line-height:1.15;margin-bottom:1px}p{margin:0;font-size:17.6px;line-height:1.28;word-break:keep-all}
section{margin-bottom:13px;overflow:hidden}.d{float:right;width:104px;height:73px;margin:2px 0 2px 6px}
mark{background:linear-gradient(transparent 25%,#ffc2d9 25%,#ffc2d9 92%,transparent 92%);color:inherit;font-weight:700}mark.b{background:linear-gradient(transparent 25%,#bfe3ff 25%,#bfe3ff 92%,transparent 92%)}
small{white-space:nowrap}.w{border:1.8px solid #333;border-radius:14px 9px 16px 8px;padding:8px 12px 4px;font-size:18.5px}.w p{border-bottom:1px dashed #999;height:36px;padding-top:12px}
footer{border-top:1.5px solid #333;padding-top:5px;font-size:17.5px;text-align:center}'''
open('x.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><style>{css}</style><div class="pg"><header><b>전공 면접 총정리 (12/26까지)</b><span>안 보고 말하면 줄 쫙!</span></header><div class="c"><div>{"".join(L)}</div><div>{"".join(R)}</div></div><footer>분홍 = 꼭 말할 단어 &nbsp;·&nbsp; 파랑 = 자주 틀린 곳 &nbsp;·&nbsp; "암기" 줄은 면접에서 말하지 않기</footer></div>')

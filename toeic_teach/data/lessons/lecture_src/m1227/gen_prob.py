exec(open('gen.py').read().split("def mag")[0])
def svg(w,h,s,width):return f'<svg viewBox="0 0 {w} {h}" width="{width}" style="display:block;flex:none"><g fill="none" stroke="#222" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{s}</g></svg>'
def face(x,y,r=17,l=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/><path d="M{x-6} {y-3}v2M{x+6} {y-3}v2M{x-6} {y+6}q6 5 12 0"/>'+(t(x,y+r+20,l,18) if l else '')
ppl=lambda y:''.join(face(28+i*48,y,17,'가나다라'[i]) for i in range(4))
a1=svg(290,150,ppl(28)+'<rect x="34" y="92" width="96" height="48" rx="8" fill="#ffe3ee"/><rect x="156" y="92" width="96" height="48" rx="8" fill="#e8f4ff"/>'+t(82,123,'회장',21,b=700)+t(204,123,'부회장',21,b=700),270)
a2=svg(290,150,ppl(28)+'<rect x="34" y="92" width="218" height="48" rx="8" fill="#fff8e1"/>'+t(143,123,'청소 당번 2명',21,b=700),270)
coin=lambda x,l:f'<circle cx="{x}" cy="56" r="32" fill="#fff3bf"/><circle cx="{x}" cy="56" r="25" stroke-width="1.4"/>'+t(x,65,l,28,b=700)
a3=svg(290,112,coin(50,'?')+coin(143,'?')+coin(236,'?'),260)
a4='<table style="width:278px;flex:none;font-size:18px"><tr><th></th><th>지각</th><th>안 함</th></tr><tr><th>비 온 날</th><td>4일</td><td>6일</td></tr><tr><th>맑은 날</th><td>2일</td><td>18일</td></tr></table>'
a5=svg(290,120,'<rect x="24" y="14" width="104" height="92" rx="10" fill="#e8f4ff"/><rect x="162" y="14" width="104" height="92" rx="10" fill="#ffe3ee"/>'+t(76,56,'0점',28,b=700)+t(76,88,'확률 1/2',18)+t(214,56,'4점',28,b=700)+t(214,88,'확률 1/2',18),260)
def q(n,ti,pic,tx,ans):return f'<section><h2>{n}. {ti}</h2><div class="r">{pic}<div>{tx}<div class="ln">{ans}</div></div></div></section>'
css+='.r{display:flex;gap:20px;align-items:center}.r>div:last-child{flex:1}section{border-bottom:1.2px solid #bbb;padding-bottom:9px}h2{margin:0 0 5px!important;font-size:22px!important}.pg{gap:9px!important}'
body='<div class="pg"><h1>확통 몸풀기 5문제</h1><div>2025 "고등학교 확통 공식" 질문 대비 연습. (기출 아님) 공식을 몰라도 <b>세어 보면 돼.</b></div>'
body+=q(1,'순서가 있을 때',a1,'네 명 중에서 <b>회장 1명, 부회장 1명</b>을 뽑는다.<br>"가 회장, 나 부회장"과 "나 회장, 가 부회장"은 다르다.','모두 (　　　)가지')
body+=q(2,'순서가 없을 때',a2,'네 명 중에서 <b>청소 당번 2명</b>을 뽑는다.<br>"가, 나"와 "나, 가"는 같다. (악수 문제와 같아!)','모두 (　　　)가지')
body+=q(3,'적어도 한 번',a3,'동전을 <b>3번</b> 던진다.<br>앞면이 <b>적어도 한 번</b> 나올 확률은?<br><span style="color:#777;font-size:17px">힌트: 전체 1에서 "한 번도 안 나올 확률"을 빼기</span>','확률 = 1 − (　　　) = (　　　)')
body+=q(4,'~했을 때의 확률',a4,'30일 동안 적은 기록이다.<br><b>비가 왔을 때</b> 지각할 확률은?<br><span style="color:#777;font-size:17px">힌트: 비 온 날만 보기</span>','확률 = (　　　) ÷ (　　　)')
body+=q(5,'평균과 분산',a5,'0점 아니면 4점이 나오는 게임.<br>분산 = (제곱의 평균) − (평균의 제곱)','평균 (　　) 제곱의 평균 (　　) 분산 (　　)')
body+='<footer>모르면 비워 두기. 사진으로 보내거나 답만 적어 보내기</footer></div>'
open('x.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><style>{css}</style>{body}')

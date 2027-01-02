# 전공 진도표 (과외 친구에게 보여 주는 용도). 답은 내용 그대로, 오타와 띄어쓰기만 고침.
OK=[
(1,'미분의 정의는?','전자 20·25','1/2','미분이란 순간의 변화율을 말합니다. f′(x)란 f(x)라는 함수에 x라는 값일 때의 순간의 기울기. 이를 구하는 방법으로는 극한 lim, h를 0으로 보낼 때 f(x+h) − f(x)를 h로 나눈 값입니다. 예를 들어 저의 전자공학 관련 전공지식의 이해도를 식으로 만든다면 미분값이 매우 높게 나올 것이라 생각됩니다.','거의 완성. 예시는 "지금 높이는 낮지만 기울기는 가파르다"로 다듬기.'),
(2,'sin, cos, log를 미분하면?','전자 25','1/1','sin은 cos x, cos은 −sin x, log x는 x분의 1이 됩니다.','결과는 완성. 유도는 3번에 따로.'),
(11,'교류 전원에 코일을 연결하고 주파수를 높이면?','전자 25','1/2','인덕턴스는 변화하지 않고 유도 리액턴스가 늘어납니다. (중간 생략) 코일에 관련된 리액턴스는 유도 리액턴스이고, 주파수를 높이면 1초당 진동수가 늘어난다는 의미이기 때문에 유도 리액턴스가 늘어납니다.<br><i>그럼 전류는?</i> 전류는 더 작아집니다. 옴의 법칙으로 인해 저항이 커지면 전류가 작아지기 때문입니다.','인덕턴스 → 리액턴스 → 전류를 한 번에 이어서 말하기. 코일과 커패시터가 각각 무엇에 반응하는지는 아직 흐림.'),
(13,'키르히호프 법칙은?','전자·전기 26','1/2','(전류) 들어오는 전류는 나가는 전류와 같다이고, 이는 전하 보존 법칙으로 증명 가능합니다.<br>(전압) 닫힌 회로 안에서의 전압의 합은 0이다라는 것을 의미합니다. 에너지 보존 법칙으로도 증명 가능하고, 실제 문제에서는 V = IR이라는 옴의 법칙으로 연계해서 많이 쓰입니다.','"한 마디에서", "한 바퀴 돌면"을 넣기. "증명 가능"은 "~에서 나온 것"으로.'),
(14,'직렬과 병렬의 총저항, 왜 그런가?','전기 20','1/1, 1/2','직렬은 총저항의 합을 하면 됩니다. 병렬은 저항의 역수를 더하면 됩니다. 저항이 2개인 경우 합분의 곱을 하면 됩니다.<br><i>병렬은 왜 작아지나?</i> 전압은 동일하나, 회로가 하나 더 추가되면 전류가 더 늘어나게 되고, 옴의 법칙으로 인해 전류가 늘어나면 총저항이 작아지기 때문입니다.','"회로가 하나 더"가 아니라 "흐를 길이 하나 더". 역수를 더한 뒤 다시 뒤집는 것까지 말하기.'),
(10,'발전기는 어떤 원리로 전기를 만드나?','전자·전기 25','12/31','패러데이 법칙을 통해 자석을 돌려 코일 속 자기장을 바꾸고 있어 전압을 만듭니다. 전류는 닫힌 회로가 되는 상태가 되면 그때 흐르게 됩니다.','나오는 전기가 교류라는 말이 빠짐. 안 보고 다시 말해 본 적은 아직 없음.'),
(17,'테브난 정리는?','재학생 후기','1/2','복잡한 회로를 하나의 전압원 Vth, 하나의 저항 Rth로 간편하게 만든 정리를 말합니다. (수도꼭지와 물탱크 비유 생략) 직렬 구조로요.','왜 편한지(부하가 바뀌어도 다시 계산 안 함)가 빠짐. 숫자 문제에서 전구 저항을 빼고 계산함(직렬이니까 둘 다 더해야 함).'),
(16,'온도가 오르면 전자 이동도는?','전자 24','1/2','온도가 올라가면 이동도는 더 작아집니다. 온도가 올라가면 원자의 움직임이 커지기 때문에, 이동도, 전압을 주었을 때 전류가 이동하는 정도는 원자의 움직임에 방해를 받아 작아질 수밖에 없습니다.','오늘 처음 배움. "전류"가 아니라 "전자"가, "방해"가 아니라 "더 자주 부딪혀서".'),
]
HALF=[
(9,'맥스웰 방정식에 대해 아나?','전자 25·26','1/2','전하 근처에 무조건 전기장이 생긴다. N극과 S극은 분리할 수 없다. 여기까지밖에 생각이 안 난다.','전류 → 자기장, 자기장 변화 → 전기장, 첫 문장("전기와 자기의 관계를 정리한 네 개의 식"), 왜 중요한지.'),
(3,'cos 미분을 유도해 보라','전자 20','1/2','lim h를 0으로 보내고, 코사인의 덧셈정리 cos α cos β − sin α sin β로 정리할 수 있고, sin² + cos² = 1이 나오기 때문에 이를 다 정리하면 0 − sin이 나옵니다.','덧셈정리와 결론은 맞음. "정의에 cos x를 넣는다"와 "묶는다"가 빠졌고, 1은 sin² + cos²이 아니라 sin h / h에서 나옴.'),
(15,'선형회로란?','전자 25','12/27','선형회로란 중첩의 원리를 이용해 V = IR 식에서 I가 2배가 된다면 2배로 전류가 올라가는 회로를 말한다.','"전압이 2배면 전류도 2배"로 고치기. 중첩의 원리는 이유가 아니라 결과.'),
(4,'벡터에 대해 아나?','전자 25','1/1','벡터는 크기와 방향을 같이 가진 양. 두 벡터가 같다고 하려면 위치는 달라도 되지만 크기와 방향이 같아야 한다.<br><i>벡터일까 스칼라일까?</i> 온도는 스칼라, 힘과 자기장은 벡터 (맞음). 속도는 스칼라, 시간은 벡터 (둘 다 틀림)','속도와 속력 구분. 내적과 외적은 아직 안 배움.'),
(12,'휴대폰은 왜 높은 주파수를 쓰나?','전자 25','12/22','주파수는 1초에 반복되는 횟수라는 뜻까지만 답함.','왜 높은 것을 쓰는지는 아직 답해 본 적 없음.'),
]
NO=[(8,'전기자기학에 대해 아나?','전자 25','맥스웰과 같이 하면 됨. 오늘 부탁'),(6,'C언어 조건문','전자 20','1/5 예정'),(7,'포인터는 왜 쓰나?','전자 25','1/5 예정'),(5,'드모르간 법칙','전자 20','1/6 예정')]
EX=[('임피던스란?','전류를 방해하는 총합으로, 저항 R과 리액턴스로 볼 수 있습니다. 리액턴스는 유도 리액턴스, 용량 리액턴스로 나눌 수 있습니다.','"교류에서"를 넣기. 단위는 Ω'),
('분산이란?','그 값을 평균에서 빼고 제곱을 한 후 평균값을 낸 것. 여기에 루트를 씌우면 표준편차입니다.','뜻(평균에서 얼마나 퍼져 있나)부터 말하기'),
('조합과 순열은?','조합은 순서 없이 뽑는 것이고, 순열은 순서대로 뽑는 것을 말합니다.','예시를 들 때 헷갈림'),
('키르히호프가 안 지켜지면?','전하 보존 법칙에 어긋나기 때문에 안 됩니다.','전압 법칙은 에너지 보존')]
def card(x,c):
    n,q,src,d,a,m=x
    lab='남은 점' if c=='ok' else '빠진 것'
    return f'<div class="card {c}"><div class="top"><span class="n">{n}</span><b>{q}</b><span class="src">{src}</span></div><div class="a"><span class="lb">내 답<small>{d}</small></span><div>{a}</div></div><div class="m"><span class="lb">{lab}</span><div>{m}</div></div></div>'
def chips(L): return ''.join(f'<span class="chip"><i>{x[0]}</i>{x[1]}</span>' for x in L)
S=lambda L:[(x[0],s) for x,s in L]
okn=[(1,'미분의 정의'),(2,'sin·cos·log 미분'),(11,'코일과 주파수'),(13,'키르히호프'),(14,'직렬·병렬'),(10,'발전기'),(17,'테브난'),(16,'이동도')]
hn=[(9,'맥스웰'),(3,'cos 미분 유도'),(15,'선형회로'),(4,'벡터'),(12,'높은 주파수')]
nn=[(8,'전기자기학 (오늘)'),(6,'조건문 (1/5)'),(7,'포인터 (1/5)'),(5,'드모르간 (1/6)')]
bar=''.join('<i class="g"></i>' for _ in range(8))+''.join('<i class="y"></i>' for _ in range(5))+''.join('<i class="e"></i>' for _ in range(4))
html=f'''<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><title>전공 진도표</title><style>
@page{{size:A4;margin:14mm 14mm 13mm}}*{{box-sizing:border-box}}body{{margin:0;font-family:"Noto Sans CJK KR","Noto Sans KR",sans-serif;color:#1c1f23;font-size:12.6px;line-height:1.53}}
h1{{font-size:25px;margin:0 0 3px;letter-spacing:-.5px}}.sub{{color:#5b636d;margin:0 0 14px}}h2{{font-size:16.5px;margin:20px 0 9px;break-after:avoid}}h2 small{{font-weight:400;color:#5b636d;font-size:12.3px;margin-left:8px}}
.bar{{display:flex;gap:4px;margin:0 0 14px}}.bar i{{flex:1;height:16px;border-radius:3px}}.g{{background:#1e8e5a}}.y{{background:#e9a92c}}.e{{background:#d9dde2}}
.row{{display:flex;gap:14px;padding:11px 0;border-top:1px solid #dfe3e8;align-items:flex-start}}.row .k{{width:128px;flex:none;font-weight:700;font-size:14px}}.row .k small{{display:block;font-weight:400;color:#5b636d;font-size:11.5px}}.chip{{display:inline-block;border:1px solid #cfd5dc;border-radius:5px;padding:2px 10px 2px 7px;margin:0 6px 6px 0;font-size:13px}}.chip i{{font-style:normal;color:#6b737d;font-size:11px;margin-right:6px}}
.ask{{background:#eef4fb;border-radius:8px;padding:13px 18px 13px;margin-top:16px}}.ask h3{{margin:0 0 6px;font-size:15px}}.ask ol{{margin:0;padding-left:20px}}.ask li{{margin:4px 0;font-size:13.2px}}
.card{{border:1px solid #d5dae0;border-radius:8px;padding:7px 14px 8px;margin:0 0 7px;break-inside:avoid}}.top{{display:flex;align-items:baseline;gap:9px;font-size:14.3px;margin-bottom:3px}}.n{{font-size:11.5px;font-weight:700;color:#fff;border-radius:4px;padding:0 7px;line-height:19px}}.ok .n{{background:#1e8e5a}}.half .n{{background:#c98a12}}.src{{margin-left:auto;color:#6b737d;font-size:11.5px;white-space:nowrap}}
.a,.m{{display:flex;gap:12px}}.m{{margin-top:4px;padding-top:4px;border-top:1px dashed #d5dae0;color:#3d444c}}.lb{{width:52px;flex:none;font-weight:700;font-size:11.8px;color:#48505a;padding-top:1px}}.lb small{{display:block;font-weight:400;color:#7b838d;font-size:10.8px}}.a i{{font-style:normal;color:#1f5fae;font-weight:700}}
table{{width:100%;border-collapse:collapse;break-inside:avoid}}td,th{{border-bottom:1px solid #dfe3e8;padding:7px 8px;text-align:left;vertical-align:top}}th{{color:#5b636d;font-weight:400;font-size:11.5px}}td:first-child{{font-weight:700;white-space:nowrap}}</style>
<h1>전공 공부, 지금 여기까지</h1><p class="sub">인천대 전자공학 편입 면접(1/14) 준비 · 1월 2일 저녁 기준 · 번호는 모의면접 질문지의 전공 번호</p>
<div class="bar">{bar}</div>
<div class="row"><div class="k">말할 수 있음<small>8개 · 초록</small></div><div>{chips(okn)}</div></div>
<div class="row"><div class="k">반쯤<small>5개 · 노랑</small></div><div>{chips(hn)}</div></div>
<div class="row" style="border-bottom:1px solid #dfe3e8"><div class="k">아직<small>4개 · 회색</small></div><div>{chips(nn)}</div></div>
<div class="ask"><h3>오늘 부탁하고 싶은 것</h3><ol><li>처음 5분은 <b>인성 답 4개</b>를 말로 들어 주기.</li><li><b>맥스웰 방정식</b>: 수식 말고, 네 개가 각각 무슨 뜻인지 말로 할 수 있게. 발전기와 무슨 관계인지, 왜 중요한지도.</li><li><b>전기자기학</b>이 뭐냐고 물으면 한두 문장으로 답하기.</li><li>초록 8개 중 <b>3개를 아무거나</b> 물어봐 주기. 지금까지 거의 글로만 답해서, 말로 하는 연습이 제일 부족함.</li><li>온도가 오르면 이동도는 줄어드는데, <b>반도체는 왜 전기가 더 잘 통하는지</b>.</li><li>시간이 남으면 벡터: 속도와 속력의 차이, 내적과 외적.</li></ol></div>
<h2>17개 밖에서 해 본 것</h2><table><tr><th>질문</th><th>내 답</th><th>남은 점</th></tr>{''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in EX)}</table>
<h2 style="break-before:page;margin-top:0">말할 수 있는 것 8개<small>타자로 쓴 답. 틀린 표현도 그대로 두고, 오타만 고치고 긴 부분은 줄임</small></h2>{''.join(card(x,'ok') for x in OK)}
<h2>반쯤 아는 것 5개</h2>{''.join(card(x,'half') for x in HALF)}
</html>'''
open('progress.html','w').write(html)

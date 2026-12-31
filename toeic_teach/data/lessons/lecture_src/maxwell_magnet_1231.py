exec(open('gen.py').read().split("def still(mv)")[0]);G='#2b8a3e'
W,H=1180,960
s=f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
s+=t(40,64,'2번: 자석은 잘라도 N극과 S극이 같이 있다',42,a='start',b=700)+'<path d="M40 86H1140" stroke="#999" stroke-width="2"/>'
s+=f'<rect x="40" y="110" width="1100" height="250" rx="18" stroke="#bbb"/>'
s+=mag(230,216,0,250,70)+f'<path d="M230 152v128" stroke="{R}" stroke-width="4" stroke-dasharray="10 9"/>'+t(230,322,'가운데를 자르면',28,b=700)
s+='<path d="M400 216h70M452 200l18 16l-18 16" stroke="#555" stroke-width="5"/>'
s+=mag(600,216,0,150,70)+mag(790,216,0,150,70)+t(695,322,'작은 자석 두 개',28,G,b=700)
s+=f'<g opacity=".45"><rect x="920" y="181" width="75" height="70" fill="{BB}"/><rect x="1032" y="181" width="75" height="70" fill="{RR}"/>'+t(957,224,'S',22,b=700)+t(1069,224,'N',22,b=700)+f'</g><path d="M910 166L1118 266M1118 166L910 266" stroke="{R}" stroke-width="6"/>'+t(1014,322,'이렇게는 안 된다',28,R,b=700)
s+=f'<rect x="40" y="384" width="1100" height="118" rx="18" fill="#fffbd6" stroke="none"/>'+t(590,430,'전하: + 만 따로, − 만 따로 있을 수 있다',32,b=700)+t(590,476,'자석: N만 따로, S만 따로는 없다',32,b=700)
s+=t(40,574,'4번: 3번을 뒤집으면 된다',42,a='start',b=700)+'<path d="M40 596H1140" stroke="#999" stroke-width="2"/>'
def bx(x,y,q,c,bl=0):return f'<rect x="{x}" y="{y}" width="360" height="84" rx="16" fill="{"#fffbd6" if bl else "#fff"}" stroke="{"#e0c200" if bl else c}" {"stroke-dasharray=\'9 8\'" if bl else ""}/>'+t(x+180,y+54,q,34,c,b=700)
for y,n,a,b,ca,cb,bl in((626,'3','변하는 자기장','전기장',G,R,0),(740,'4','변하는   ?','자기장',R,G,1)):
    s+=f'<circle cx="74" cy="{y+42}" r="24" fill="{G}" stroke="none"/>'+t(74,y+53,n,32,'#fff',b=700)+bx(120,y,a,ca,bl)+f'<path d="M506 {y+42}h110M596 {y+26}l20 16l-20 16" stroke="#555" stroke-width="5"/>'+t(561,y+22,'만든다',25,'#555',b=700)+bx(642,y,b,cb)
s+=t(40,896,'?에 들어갈 말은?',36,Bl,'start',700)+t(40,938,'힌트: 3번 화살표의 왼쪽과 오른쪽을 바꿔 보기',28,'#555','start')+'</g>'
open('t.html','w').write(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="gaegu/package/400.css"><link rel="stylesheet" href="gaegu/package/700.css"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Gaegu,Noto Sans CJK KR,sans-serif">'+s+'</svg>')

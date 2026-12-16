R,B,G,P="#d0312d","#1f5fd1","#888","#8e44ad"
def zz_v(x,y1,y2,c):  # vertical zigzag
    n=6;h=(y2-y1)/n;pts=[(x,y1)]
    for i in range(n): pts.append((x+(8 if i%2==0 else -8),y1+h*(i+0.5)))
    pts.append((x,y2));return f'<polyline points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="none" stroke="{c}" stroke-width="2.2"/>'
def zz_h(y,x1,x2,c):
    n=6;w=(x2-x1)/n;pts=[(x1,y)]
    for i in range(n): pts.append((x1+w*(i+0.5),y+(-8 if i%2==0 else 8)))
    pts.append((x2,y));return f'<polyline points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="none" stroke="{c}" stroke-width="2.2"/>'
def L(x1,y1,x2,y2,c,w=4,d=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {d}/>'
def T(x,y,s,c="#222",sz=14,a="middle",wt="normal"): return f'<text x="{x}" y="{y}" fill="{c}" font-size="{sz}" text-anchor="{a}" font-weight="{wt}">{s}</text>'
def src(x,y,up,lab,c):
    a=f'<circle cx="{x}" cy="{y}" r="20" fill="#fff" stroke="#222" stroke-width="2.5"/>'
    if up: a+=L(x,y+12,x,y-10,"#1a9be0",3)+f'<polygon points="{x-6},{y-6} {x+6},{y-6} {x},{y-15}" fill="#1a9be0"/>'
    else: a+=L(x,y-12,x,y+10,"#1a9be0",3)+f'<polygon points="{x-6},{y+6} {x+6},{y+6} {x},{y+15}" fill="#1a9be0"/>'
    return a
def arrow(x1,y1,x2,y2,c):
    import math
    ang=math.atan2(y2-y1,x2-x1);s=9
    p1=(x2-s*math.cos(ang-0.45),y2-s*math.sin(ang-0.45));p2=(x2-s*math.cos(ang+0.45),y2-s*math.sin(ang+0.45))
    return L(x1,y1,x2,y2,c,2.5)+f'<polygon points="{x2},{y2} {p1[0]},{p1[1]} {p2[0]},{p2[1]}" fill="{c}"/>'
def circuit(I1=5,I2=2,color=True,extra="",merged=False,W=470,H=290,sc=1.0):
    cr,cb,cg=(R,B,G) if color else ("#222",)*3
    ox,oy=60,50
    s=f'<svg width="{W*sc:.0f}" height="{H*sc:.0f}" viewBox="0 0 {W} {H}">'
    X1,X2,X3,X4=ox,ox+110,ox+230,ox+340; top,bot=oy,oy+190
    # red V1
    s+=L(X1,top,X2+25,top,cr)+L(X1,top,X1,top+75,cr)+L(X2,top,X2,top+30,cr)
    # blue V2
    s+=L(X3-25,top,X4,top,cb)+L(X3,top,X3,top+60,cb)+L(X4,top,X4,top+75,cb)
    # ground
    s+=L(X1,bot,X4,bot,cg)+L(X1,top+115,X1,bot,cg)+L(X3,top+130,X3,bot,cg)+L(X4,top+115,X4,bot,cg)
    if merged:
        s+=zz_v(X2,top+30,top+160,P)+L(X2,top+160,X2,bot,cg)+T(X2+16,top+100,"5Ω",P,15,"start","bold")+T(X2+16,top+118,"(2+3)",P,11,"start")
    else:
        s+=zz_v(X2,top+30,top+75,P)+L(X2,top+75,X2,top+115,"#c9a",3,'stroke-dasharray="4 3"')+zz_v(X2,top+115,top+160,P)+L(X2,top+160,X2,bot,cg)
        s+=T(X2+14,top+58,"2Ω",P,14,"start")+T(X2+14,top+143,"3Ω",P,14,"start")
    s+=zz_h(top,X2+25,X3-25,P)+T((X2+X3)/2,top-14,"15Ω",P,14)
    s+=zz_v(X3,top+60,top+130,P)+T(X3+14,top+100,"4Ω",P,14,"start")
    s+=src(X1,top+95,False,"",0)+T(X1-26,top+100,f"{I1}A","#1a9be0",15,"end","bold")
    s+=src(X4,top+95,True,"",0)+T(X4+26,top+100,f"{I2}A","#1a9be0",15,"start","bold")
    # ground symbol
    gx=(X2+X3)/2
    s+=L(gx,bot,gx,bot+14,"#222",2.5)+L(gx-16,bot+14,gx+16,bot+14,"#222",2.5)+L(gx-10,bot+20,gx+10,bot+20,"#222",2.5)+L(gx-4,bot+26,gx+4,bot+26,"#222",2.5)
    for x in (X1,X2,X3,X4):
        pass
    s+=f'<circle cx="{X2}" cy="{top}" r="5" fill="{cr}"/><circle cx="{X3}" cy="{top}" r="5" fill="{cb}"/>'
    if color:
        s+=T(X2-8,top-14,"V₁",R,17,"end","bold")+T(X3+8,top-14,"V₂",B,17,"start","bold")
        s+=T(gx+24,bot+22,"높이 0",G,13,"start","bold")
    s+=extra+'</svg>'
    return s
geo=dict(X1=60,X2=170,X3=290,X4=400,top=50,bot=240)

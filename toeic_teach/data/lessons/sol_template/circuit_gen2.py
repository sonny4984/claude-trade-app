exec(open('gen.py').read())
def gsym(gx,bot): return L(gx,bot,gx,bot+12,"#222",2.5)+L(gx-14,bot+12,gx+14,bot+12,"#222",2.5)+L(gx-9,bot+18,gx+9,bot+18,"#222",2.5)+L(gx-4,bot+24,gx+4,bot+24,"#222",2.5)
def ladder(lsrc,Rl,Rm,Rr,rsrc,extra="",sc=0.84,W=470,H=290,n1="V₁",n2="V₂"):
    X1,X2,X3,X4,top,bot=60,170,290,400,50,240
    s=f'<svg width="{W*sc:.0f}" height="{H*sc:.0f}" viewBox="0 0 {W} {H}">'
    s+=L(X1,top,X2+25,top,R)+L(X1,top,X1,top+75,R)+L(X2,top,X2,top+60,R)
    s+=L(X3-25,top,X4,top,B)+L(X3,top,X3,top+60,B)+L(X4,top,X4,top+75,B)
    s+=L(X1,bot,X4,bot,G)+L(X1,top+115,X1,bot,G)+L(X2,top+130,X2,bot,G)+L(X3,top+130,X3,bot,G)+L(X4,top+115,X4,bot,G)
    s+=zz_v(X2,top+60,top+130,P)+T(X2+14,top+100,Rl,P,14,"start","bold")
    s+=zz_h(top,X2+25,X3-25,P)+T((X2+X3)/2,top-14,Rm,P,14,"middle","bold")
    s+=zz_v(X3,top+60,top+130,P)+T(X3+14,top+100,Rr,P,14,"start","bold")
    s+=src(X1,top+95,lsrc[1],"",0)+T(X1-26,top+100,lsrc[0],"#1a9be0",15,"end","bold")
    s+=src(X4,top+95,rsrc[1],"",0)+T(X4+26,top+100,rsrc[0],"#1a9be0",15,"start","bold")
    s+=gsym((X2+X3)/2,bot)+T((X2+X3)/2+22,bot+20,"0",G,13,"start","bold")
    s+=f'<circle cx="{X2}" cy="{top}" r="5" fill="{R}"/><circle cx="{X3}" cy="{top}" r="5" fill="{B}"/>'
    s+=T(X2-8,top-14,n1,R,17,"end","bold")+T(X3+8,top-14,n2,B,17,"start","bold")
    return s+extra+'</svg>'
def hayt(full=True,lab13="13Ω",sc=0.84,extra="",W=480,H=330):
    top,bot=50,290;XS,X6,X9=60,160,250
    s=f'<svg width="{W*sc:.0f}" height="{H*sc:.0f}" viewBox="0 0 {W} {H}">'
    xr = 420 if full else 360
    s+=L(XS,top,xr,top,R)+L(XS,bot,xr,bot,G)
    s+=L(XS,top,XS,top+100,R)+L(XS,top+140,XS,bot,G)+src(XS,top+120,True,"",0)+T(XS-26,top+125,"1A","#1a9be0",15,"end","bold")
    for x,l in ((X6,"6Ω"),(X9,"9Ω")):
        s+=L(x,top,x,top+85,R)+zz_v(x,top+85,top+155,P)+L(x,top+155,x,bot,G)+T(x+14,top+125,l,P,14,"start","bold")
    if full:
        a,b,c=340,420,380
        for x in (a,b): s+=L(x,top,x,top+8,R)+zz_v(x,top+8,top+48,P)+L(x,top+48,x,top+55,"#555",3)
        s+=T(a-12,top+34,"3",P,14,"end","bold")+T(b+12,top+34,"3",P,14,"start","bold")
        s+=L(a,top+55,b,top+55,"#555",3)+L(c,top+55,c,top+65,"#555",3)+zz_v(c,top+65,top+105,P)+T(c+14,top+90,"5",P,14,"start","bold")
        s+=L(c,top+105,c,top+130,"#555",3)+zz_v(c,top+130,top+170,P)+T(c+14,top+155,"5",P,14,"start","bold")
        s+=L(c,top+170,c,top+185,"#555",3)+L(a,top+185,b,top+185,"#555",3)
        for x in (a,b): s+=L(x,top+185,x,top+192,"#555",3)+zz_v(x,top+192,top+232,P)+L(x,top+232,x,bot,G)
        s+=T(a-12,top+218,"3",P,14,"end","bold")+T(b+12,top+218,"3",P,14,"start","bold")
    else:
        s+=L(360,top,360,top+85,R)+zz_v(360,top+85,top+155,P)+L(360,top+155,360,bot,G)+T(374,top+125,lab13,P,15,"start","bold")
    s+=T(XS+40,top-14,"높이 V",R,14,"start","bold")+T(XS+40,bot+20,"높이 0",G,13,"start","bold")
    return s+extra+'</svg>'

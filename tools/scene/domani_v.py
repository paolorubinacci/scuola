"""la nicchia di Domani in verticale: arco stretto, quattro lavagne su due file, quattro pentole. 100 px dell'immagine da 1768 = 1"""
import re
s=open('/home/claude/w/gr/domani2.py').read();s=s[:s.index("if __name__==")]
s=s[:s.index("def sprite(")]+"\n"
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
r("W,H=23.6,16.42;Y=lambda p:H-p*1.967/100","W,H=17.68,25.61;Y=lambda p:H-p/100")
i=s.index("    scat(11.8,.12,H-8.3");j=s.index("    CO=[")
s=s[:i]+"""    CX=8.84
    scat(CX,.12,H-13,9,.1,16,gi)
    for r in range(38):
        for c in range(-7,8):scat(CX+c*.62+(r%2)*.31,.05,Y(1840)+r*.31+.15,.597,.06,.287,random.choice(ti),.014)
    scat(CX,-.0,Y(1868),6.02,.3,.62,ne,.03);scat(CX,-1.0,Y(1915)-.1,6.03,1.9,.2,ne,.03)
    scat(CX,-.9,Y(2030),5.98,1.6,2.1,ne,.0)
    for yy in(836,1254):tubo([(5.9,-.25,Y(yy)),(11.78,-.25,Y(yy))],.032,or_)
    # l'arco: mezza luce 3.02, cornice .48, filo d'oro
    cre=mat('cre','#e9e2d6',.45,0,.3,.06,4)
    def arc(h_,y0,y1,n=48):
        zb=Y(2135);return[(-h_,zb)]+[(-h_*math.cos(math.pi*k/n),y0+(y1-y0)*math.sin(math.pi*k/n)**.92) for k in range(n+1)]+[(h_,zb)]
    def anello(e,i,ya,yb,m,bev):
        a=arc(*e);b=arc(*i);n=len(a);V=[(CX+x,y,z) for y in(ya,yb) for q in(a,b) for x,z in q];F=[]
        for k in range(n-1):F+=[(k,k+1,n+k+1,n+k),(2*n+k+1,2*n+k,3*n+k,3*n+k+1),(k+1,k,2*n+k,2*n+k+1),(n+k,n+k+1,3*n+k+1,3*n+k)]
        me=bpy.data.meshes.new('a');me.from_pydata(V,[],F);me.update();o=ob(me,m,(0,0,0),sm=False);b_=o.modifiers.new('b','BEVEL');b_.width=bev;b_.segments=3;b_.limit_method='ANGLE';return o
    E=(3.5,Y(842),Y(592));I=(3.02,Y(868),Y(642));anello(E,I,-.75,.1,cre,.03)
    anello((3.34,Y(850),Y(608)),(3.25,Y(856),Y(619)),-.775,-.7,or_,.008);anello((3.06,Y(866),Y(638)),(3.0,Y(868),Y(643)),-.72,.1,mat('sot','#8f7a5a',.7),0)
"""+s[j:]
r("w=2.92;h=3.86","w=2.72;h=3.62")
r("x=11.8+(i-1.5)*3.34;z0=Y(496);r=w/2","x=CX+(-1.47 if i%2==0 else 1.47);T_=(836,1254)[i//2];z0=Y((1238,1656)[i//2]);r=w/2")
s=s.replace("Y(285)","Y(T_)")
i=s.index("    for i in range(4):\n        x=11.8+(i-1.5)*3.34;fo=F[i]");j=s.index("    mondo('#6a5a52'")
P=s[i:j].replace("x=11.8+(i-1.5)*3.34;fo=F[i]","x=CX+(i-1.5)*1.5;fo=[(a*.66,b*.66) for a,b in F[i]]").replace("-1.25,Y(590)-.03","-.95,Y(1905)-.0").replace("-1.25,Y(590)-.04","-.95,Y(1905)-.01")
for a,b in(("(.07,hh+.31),(.04,hh+.36),(.03,hh+.41),(.075,hh+.47),(.085,hh+.53),(0,hh+.6)","(.05,hh+.2),(.027,hh+.24),(.02,hh+.27),(.05,hh+.31),(.057,hh+.35),(0,hh+.4)"),("(R*.93,hh+.1),(R*.68,hh+.22),(R*.32,hh+.31),(0,hh+.33)","(R*.93,hh+.07),(R*.68,hh+.145),(R*.32,hh+.205),(0,hh+.22)"),(".032,ot,e",".021,ot,e")):
    assert P.count(a)==1,a;P=P.replace(a,b)
P=re.sub(r"s\*\(rh([-+])\.(\d+)\),(-?)\.(\d+),q",lambda m:f"s*(rh{m[1]}{float('.'+m[2])*.66:.3f}),{m[3]}{float('.'+m[4])*.66:.3f},q",P)
s=s[:i]+P+s[j:]
i=s.index("    for x in(5.1,8.46");j=s.index("    c=bpy.data.cameras.new",i)
s=s[:i]+"""    for x in(6.6,8.09,9.59,11.1):luce((x,-.35,Y(1790)),(x,.1,Y(1760)),.4,13,'#ffbf78')
    luce((CX,-2.4,Y(760)),(CX,.2,Y(900)),1.4,170,'#ffdca8');luce((CX,-9,19),(CX,0,13),6,820,'#ffd9b0');luce((4,-10,16),(8,0,12),4,240,'#b9c6ff');luce((CX,-12,7),(CX,0,10),7,1150,'#ffc98c')
"""+s[j:]
s=re.sub(r"S\.render\.use_border=True;.*","S.render.use_border=True;S.render.use_crop_to_border=False;S.render.border_min_x=.28;S.render.border_max_x=.72;S.render.border_min_y=.17;S.render.border_max_y=.78;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'",s,1)
s+="\nrame();k=float(sys.argv[1]);rendi('/home/claude/w/gr/out/nicv.png',int(1768*k),int(2561*k),int(sys.argv[2]))\n"
import sys;exec(compile(s,'nicv','exec'))

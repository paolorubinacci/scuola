from base_gr import *
from pentole import *
# la nicchia di Domani con quattro lavagne e quattro pentole; unita' = 100 px dell'immagine da 2360
W,H=23.6,16.42;Y=lambda p:H-p*1.967/100;Xx=lambda p:p*1.967/100
def rame():
    reset();ti=[mat('q%d'%i,c,.32,0,.5,.1,3) for i,c in enumerate(['#d8b98c','#d2b184','#ddc095','#cfae80'])];gi=mat('giu','#8a6b48',.9);ne=mat('ghi','#15161b',.3,0,.5,.2,5);or_=mat('orr','#c8923e',.24,1);random.seed(7)
    scat(11.8,.12,H-8.3,16,.1,9,gi)
    for r in range(28):
        for c in range(-12,13):scat(11.8+c*.69+(r%2)*.345,.05,Y(588)+r*.345+.17,.665,.06,.32,random.choice(ti),.016)
    scat(11.8,-.0,Y(579),14,.3,.42,ne,.03);scat(11.8,-1.35,Y(590)-.13,14.6,2.7,.2,ne,.03)
    # l'asta e i ganci
    tubo([(4.6,-.25,Y(285)),(19,-.25,Y(285))],.045,or_)
    CO=['#8c2419','#e6dcc6','#5b2fa0','#1f6b48'];w=2.92;h=3.86
    for i in range(4):
        x=11.8+(i-1.5)*3.34;z0=Y(496);r=w/2
        def P(e,n=36):
            ww=w/2-e;hh=h-e;f=.36;return[(-ww,e)]+[(-ww*math.cos(math.pi*k/n),hh-ww*f+ww*f*math.sin(math.pi*k/n)) for k in range(n+1)]+[(ww,e)]
        def pia(p,y0,y1,m,bev=.02):
            n=len(p);me=bpy.data.meshes.new('p');me.from_pydata([(a,y,b) for y in(y0,y1) for a,b in p],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]);me.update();o=ob(me,m,(x,0,z0),sm=False);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE';return o
        pia(P(0),-.2,-.06,or_,.04)
        a=P(.1);pia(a,-.215,-.1,mat('gola','#7a5220',.4,1),.0);pia(P(.13),-.225,-.1,mat('lav%d'%i,CO[i],.72,0,.05,.06,2.5),.0)
        for s in(-1,1):tubo([(x+s*.95,-.22,Y(285)+.05),(x+s*.95,-.3,Y(285)-.03),(x+s*.95,-.2,z0+h-.32)],.022,or_)
    ra=mat('rame2','#b4552a',.2,1,0,.1,3);ot=mat('ottone','#d69a3c',.2,1)
    F=[[(0,0),(.7,0),(.8,.05),(.82,.2),(.82,1.12)],[(0,0),(.55,0),(.8,.1),(.93,.38),(.88,.74)],[(0,0),(.62,0),(.86,.12),(.95,.42),(.88,.8)],[(0,0),(.55,0),(.74,.08),(.84,.4),(.76,1.12)]]
    for i in range(4):
        x=11.8+(i-1.5)*3.34;fo=F[i];e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=(x,-1.25,Y(590)-.03);R,hh=fo[-1]
        giro(liscia(fo,10),ra,par=e);giro([(R-.02,hh-.02),(R+.05,hh-.0),(R+.055,hh+.035),(R,hh+.05)],ra,par=e)
        giro(liscia([(R+.03,hh+.04),(R*.93,hh+.1),(R*.68,hh+.22),(R*.32,hh+.31),(0,hh+.33)],10),ra,par=e);giro(liscia([(.07,hh+.31),(.04,hh+.36),(.03,hh+.41),(.075,hh+.47),(.085,hh+.53),(0,hh+.6)],8),ot,par=e)
        for s in(-1,1):
            q=hh*.78;rh=[a for a,b in liscia(fo,10) if b<=q][-1];tubo([(s*(rh-.02),-.17,q),(s*(rh+.17),-.14,q+.03),(s*(rh+.22),0,q+.035),(s*(rh+.17),.14,q+.03),(s*(rh-.02),.17,q)],.032,ot,e)
        giro([(0,-.0),(R+.12,0),(R+.13,.03),(0,.035)],mat('ghi2','#0e0f13',.5),(x,-1.25,Y(590)-.04))
    mondo('#6a5a52',.45)
    for x in(5.1,8.46,11.8,15.14,18.5):luce((x,-.35,Y(545)),(x,.1,Y(520)),.5,26,'#ffbf78')
    luce((11.8,-2.6,Y(215)),(11.8,.2,Y(290)),1.6,260,'#ffdca8');luce((11.8,-9,14),(11.8,0,9),7,900,'#ffd9b0');luce((5,-10,10),(11,0,8),4,240,'#b9c6ff');luce((11.8,-13,5.2),(11.8,0,5.6),8,1300,'#ffc98c')
    c=bpy.data.cameras.new('c');c.sensor_fit='HORIZONTAL';D=W*1.55;c.lens=c.sensor_width*D/W;c.clip_end=1000;o=bpy.data.objects.new('c',c);C.objects.link(o);o.location=(W/2,-D,H/2);o.rotation_euler=(math.pi/2,0,0);S.camera=o
    S.render.use_border=True;S.render.border_min_x=.19;S.render.border_max_x=.81;S.render.border_min_y=.26;S.render.border_max_y=.79
def sprite(k,sub=0):
    if k=='vasi':
        reset()
        for t,x,y in(('comp',-.27,.0),('gr',-.1,.03),('ta',.08,-.02),('f',.25,.02)):
            p=set(C.objects);sprite('vaso-'+t,1)
            for o in set(C.objects)-p:o.location.x+=x;o.location.y+=y
    elif not sub:reset()
    S.render.use_border=False;C4={'gr':'#a5402b','comp':'#e4d6b8','f':'#5b3c86','ta':'#2a7a58'}
    if k.startswith('ciot'):
        _,t,q=k.split('-');m=mat('cer'+t,{'gr':'#8c2a1c','comp':'#e4d6b8','f':'#5b3c96','ta':'#2a7a58'}[t],.18,0,1,.1,4);b=mat('cerb','#efe6d2',.25,0,.8,.05,5);o1=giro(liscia([(.0,.02),(.07,.02),(.075,0),(.085,0),(.09,.02),(.15,.06),(.185,.12),(.195,.165)],8)+[(.198,.172),(.192,.174)]+liscia([(.186,.166),(.175,.12),(.14,.07),(0,.05)],8),m);o1.data.materials.append(b)
        giro([(.1965,.158),(.2,.166),(.1975,.172)],mat('fil','#d7a044',.25,1))
        for zz in(.095,.108):giro([(.0+.1765*(1 if zz<.1 else 1.032),zz),(.0+.1785*(1 if zz<.1 else 1.032),zz+.004),(.0+.178*(1 if zz<.1 else 1.034),zz+.008)],mat('fil','#d7a044',.25,1))
        if q=='d':
            for o in list(C.objects):
                bm=o.modifiers.new('x','BOOLEAN');me=bpy.data.meshes.new('cut');me.from_pydata([(a,b_,c) for a in(-1,1) for b_ in(-.02,2) for c in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);cu=bpy.data.objects.new('cut',me);C.objects.link(cu);cu.hide_render=True;bm.object=cu;bm.operation='DIFFERENCE';bm.solver='EXACT'
        cam=(0,-6,.62);z=.17
    if k.startswith('vaso'):
        t=k[5:];G=lambda n,c,tr=1:mat(n,c,.05,0,.3,tr=tr);su=mat('sug','#b98a55',.85,0,0,.25,40);et=mat('etic','#efe3c8',.85,0,0,.08,30);ink=mat('inc','#4a2a1a',.8);ot=mat('ottone','#d69a3c',.2,1)
        if t=='gr':
            pr=[(0,0),(.062,0),(.07,.012),(.07,.2),(.06,.245),(.026,.29),(.024,.36),(.03,.365),(.03,.378),(.022,.38)];giro(liscia(pr,6),G('ol1','#4d6b1c',.75));giro(liscia([(0,.006),(.06,.006),(.064,.02),(.064,.19),(0,.2)],6),mat('olio','#9a8a12',.2,0,0,.05,3));giro([(0,.36),(.02,.36),(.022,.42),(.018,.425),(0,.425)],su);giro([(.0707,.06),(.0712,.06),(.0712,.17),(.0707,.17)],et);giro([(.0716,.14),(.0718,.146)],ink)
        if t=='comp':
            giro(liscia([(0,0),(.09,0),(.1,.012),(.1,.15),(.085,.185),(.078,.2)],6),G('vv','#dfeeea',.92));giro(liscia([(0,.008),(.085,.008),(.092,.02),(.092,.135),(0,.15)],6),mat('fag','#8a2a20',.45,0,.3,.5,45,.8));giro([(0,.2),(.086,.198),(.09,.21),(.088,.232),(0,.236)],mat('lat','#cfa257',.25,1));giro([(.1007,.045),(.1012,.045),(.1012,.115),(.1007,.115)],et);giro([(.1014,.075),(.1016,.08)],ink)
        if t=='f':
            pr=[(0,0),(.058,0),(.066,.012),(.066,.13),(.05,.17),(.03,.2),(.025,.3),(.031,.305),(.031,.318),(.022,.32)];giro(liscia(pr,6),G('vi','#5a1f3f',.7));giro(liscia([(0,.006),(.056,.006),(.06,.02),(.06,.125),(0,.14)],6),mat('ace','#4b0f22',.25));giro([(0,.3),(.021,.3),(.023,.355),(0,.36)],su);giro([(.0667,.04),(.0672,.04),(.0672,.115),(.0667,.115)],et);giro([(.0676,.08),(.0678,.085)],ink)
        if t=='ta':
            giro(liscia([(0,0),(.085,0),(.094,.012),(.094,.17),(.08,.2),(.074,.212)],6),G('vv','#dfeeea',.92));giro(liscia([(0,.008),(.08,.008),(.087,.02),(.087,.165),(0,.18)],6),mat('sot','#c2521e',.35,0,.4,.45,22,.7));te=mat('tel','#e7dcc4',.95,0,0,.1,30,.3)
            n=48;V=[];F_=[]
            for r_,z_ in((0,.236),(.05,.235),(.085,.224),(.092,.2),(.104,.176)):V+=[((r_+(.007*math.sin(a*12) if r_>.09 else 0))*math.cos(a),(r_+(.007*math.sin(a*12) if r_>.09 else 0))*math.sin(a),z_) for a in[2*math.pi*j/n for j in range(n)]]
            for r_ in range(4):F_+=[(r_*n+j,r_*n+(j+1)%n,(r_+1)*n+(j+1)%n,(r_+1)*n+j) for j in range(n)]
            me=bpy.data.meshes.new('t');me.from_pydata(V,[],F_);me.update();ob(me,te);tubo([(.0925*math.cos(a),.0925*math.sin(a),.203) for a in[math.pi*j/8 for j in range(16)]],.0035,mat('spa','#8a3a20',.8),cic=True)
        cam=(0,-6,.62);z=.2
    if k=='cesto':
        from ingredienti_scena import foglia,pomod,vu,S_
        a=mat('vim','#b07a3e',.7,0,.1,.35,30);a2=mat('vim2','#8a5a2a',.7,0,.1,.35,30);R=lambda z_:.26+.07*(z_/.2);n=36
        for i in range(11):
            z_=.012+i*.0185;P=[((R(z_)+(.008 if (j+i)%2 else -.008))*1.35*math.cos(2*math.pi*j/n),(R(z_)+(.008 if (j+i)%2 else -.008))*math.sin(2*math.pi*j/n),z_) for j in range(n)];tubo(P,.0098,a if i%3 else a2,cic=True)
        for j in range(n):q=2*math.pi*j/n;tubo([(R(0)*1.35*math.cos(q),R(0)*math.sin(q),0),(R(.21)*1.35*math.cos(q),R(.21)*math.sin(q),.215)],.0075,a2)
        for d in(0,.33,.66):tubo([((R(.21)+.012*math.sin(j*1.0+d*6))*1.35*math.cos(2*math.pi*j/40),(R(.21)+.012*math.sin(j*1.0+d*6))*math.sin(2*math.pi*j/40),.222+.01*math.cos(j*1.0+d*6)) for j in range(40)],.0105,a,cic=True)
        for d in(-1,0,1):tubo([(.42*math.cos(q)+.006*math.sin(q*14+d*2),d*.012+.007*math.cos(q*14+d*2),.2+.36*math.sin(q)) for q in[math.pi*j/36 for j in range(37)]],.0095,a)
        random.seed(6);li=S_('lim','#eabf2c',.35,.1,20,.5,.25);me_=S_('melz','#3c1b50',.14,.1,3,1);ag=S_('agl','#eee3d3',.45,.12,14,.3);ar=S_('ara','#dc7a1e',.4,.1,30,.4,.25);v=S_('bas','#3d9a3a',.34,.15,4,.5);pi=S_('pep','#c8281a',.15,.1,3,1);ba=S_('bag','#c98a43',.6,.35,7,.1,.3)
        for x,y,r in((-.27,-.12,.082),(-.13,-.2,.078),(.02,-.15,.085),(-.2,.05,.08)):pomod(None,(x,y,.235),r,(random.uniform(-.3,.3),random.uniform(-.3,.3),random.random()*6))
        for x,y,z_ in((.17,-.19,.235),(.28,-.08,.24),(.21,.0,.27)):sfera(.07,(x,y,z_),li,None,(1.32,.95,.95),28,(0,random.uniform(-.5,.5),random.uniform(-.6,.6)))
        sfera(.075,(.09,-.03,.3),ar,None,(1,1,.96),28);sfera(.072,(-.03,.0,.31),ag,None,(1,1,.85),28);tubo([(-.03,0,.36),(-.035,.0,.4),(-.03,.01,.43)],.012,ag)
        e=vu((-.12,.12,.27),(.35,-.5,0));giro(liscia([(0,-.12),(.07,-.08),(.085,.02),(.06,.14),(.03,.2),(0,.21)],8),me_,par=e);giro(liscia([(0,.24),(.02,.23),(.045,.195),(.05,.17)],6),v,par=e)
        for s_,x in((.5,.2),(.32,.27)):e=vu((x,.14,.2),(.25,s_,0));giro(liscia([(0,-.1),(.04,-.06),(.05,.15),(.045,.34),(.025,.42),(0,.44)],8),ba,par=e)
        e=vu((-.33,.06,.24),(.3,-.5,.2),.17)
        for q in range(9):foglia(1.25,.42,v,e,(0,0,.1*(q%3)),(.5+.15*(q%3),0,q*.7),arr=.35,cur=.35)
        cam=(0,-6,.62);z=.27
    if sub:return
    if k=='vasi':cam=(0,-6,.62);z=.2
    mondo('#c4cbe0',.6);luce((-1.6,-2.4,2.2),(0,0,.12),1.2,60,'#ffe2b8');luce((.6,2.2,1.6),(0,0,.12),1.2,52,'#fff0d6');luce((2.2,-1.6,.8),(0,0,.12),1,14,'#aebdff')
    S.cycles.film_transparent_glass=True;w_=1.04
    c=camera(cam,(0,0,z),50);c.data.lens=36*6/w_;S.cycles.transparent_max_bounces=12
SPR=['cesto','vasi']
if __name__=='__main__':
    for a in sys.argv[1:]:
        if a=='nic':rame();rendi('/home/claude/w/gr/out/nicchia.png',1888,1314,40)
        for k in(SPR if a=='spr' else [a] if a in SPR else []):sprite(k);rendi('/home/claude/w/gr/out/s-'+k+'.png',760,640,60)

"""La casa a tutto schermo per iPad: casa.py con due ali (vetrina di Oggi a destra, Diario a sinistra). python3 casa_larga.py OUT larghezza campioni"""
import sys,os
from lib import *
A=sys.argv[:];os.environ['REPO']=REPO;s=open(REPO+'/tools/casa.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
B_='4.42'
r("lastra([[(-6,-.02),(6,-.02),(6,5.55),(-6,5.55)]]+buchi","lastra([[(-%s,-.02),(%s,-.02),(%s,5.55),(-%s,5.55)]]+buchi"%((B_,)*4))
s=s.replace("box(-6,6,-.05,0,0,.2","box(-4.42,4.42,-.05,0,0,.2")
for a in("GY,0,3.13","GY-.02,GY+.06,3.07","GY-.05,GY+.06,3.03","GY-.06,GY+.06,3.2","GY-.03,GY+.03,zt","GY-.015,GY+.015,zb","-.16,.3,5.43","-.25,.3,5.51"):r("box(-6,6,"+a,"box(-4.5,4.5,"+a)
r("for k in range(-30,31):box(k*.2","for k in range(-22,23):box(k*.2");r("((-6,-2.2),(2.2,6))","((-4.42,-2.2),(2.2,4.42))")
r("for k in range(-6,7):box(k*1.0","for k in range(-10,11):box(k*1.0");s=s.replace("box(-6,6,-1.75","box(-10,10,-1.75").replace("box(-6,6,-1.79","box(-10,10,-1.79").replace("box(-8,8,-9","box(-11,11,-9");r("for i in range(-15,16):\n        x=i*.42","for i in range(-24,25):\n        x=i*.42")
r("c.lens=36*D/W;c.shift_y=((ZT-H/2)-CZ)/W","W=15.2;H=9.4;c.lens=36*D/W;c.shift_y=((ZT-H/2)-CZ)/W")
ALI='''
exec(MATS);exec(PIANO);exec(SGAB)
def gruppo(f,x,y,z,k=1):
    p=set(C.objects);f();e=bpy.data.objects.new('g',None);C.objects.link(e)
    for q in set(C.objects)-p-{e}:
        if q.parent is None:q.parent=e
    e.location=(x,y,z);e.scale=(k,)*3;return e
AY=.3;VX=5.92;VW=2.2;VZ=(.6,2.78);HA=4.12
def ala(v):
    a,b=sorted((v*4.42,v*9.5));cx=v*VX
    lastra([[(a,-.02),(b,-.02),(b,HA),(a,HA)],sag(cx,VW,*VZ,.34)],AY,AY+.2,M['muro'],.01)
    box(a,b,AY-.05,AY,0,.2,M['marc'],.01);box(a,b,-.02,AY+.02,-.12,-.02,M['marc'],0)
    box(a,b,AY-.1,AY+.3,HA,HA+.08,M['crema'],.018);box(a,b,AY-.18,AY+.3,HA+.08,HA+.17,M['crema'],.02)
    x=v*4.55
    while abs(x)<9.4:box(x-.045,x+.045,AY-.08,AY,HA-.1,HA,M['crema'],.008);x+=v*.2
    box(a,b,AY,AY+.18,HA+.17,HA+.5,M['muro'],.01);box(a,b,AY-.05,AY+.24,HA+.5,HA+.57,M['crema'],.014)
    for x in(4.62,7.22):
        box(v*x-.11,v*x+.11,AY-.08,AY+.26,HA+.17,HA+.72,M['crema'],.014);bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=.095,location=(v*x,AY+.08,HA+.82));o=bpy.context.object;o.data.materials.append(M['crema']);[setattr(q,'use_smooth',True) for q in o.data.polygons]
    # vetrina: cornice, traverse sottili, davanzale con zoccolo a pannelli
    cornice(sag(cx,VW+.26,VZ[0]-.02,VZ[1]+.14,.385),sag(cx,VW,*VZ,.34),AY-.07,AY+.04)
    m='blusc' if v>0 else 'petrsc'
    lastra([sag(cx,VW,*VZ,.34),sag(cx,VW-.1,VZ[0]+.05,VZ[1]-.05,.3)],AY+.06,AY+.12,M[m],.008)
    box(cx-VW/2-.2,cx+VW/2+.2,AY-.2,AY,VZ[0]-.1,VZ[0]-.02,M['crema'],.014)
    q=[(cx-VW/2+.06,.24),(cx+VW/2-.06,.24),(cx+VW/2-.06,.48),(cx-VW/2+.06,.48)];lastra([q],AY-.03,AY,M[m],.012)
    # insegna
    insegna('oggi' if v>0 else 'diario',cx-1.18,cx+1.18,3.1,3.86,AY,m)
    # stanza dietro il vetro
    fx=cx*1.115;x0,x1=sorted((cx-v*1.2,cx+v*2.1));y0,y1=AY+.2,AY+1.95;mu=M['parete'] if v>0 else M['stanzad']
    box(x0,x1,y1,y1+.05,0,3.3,mu,0);box(x0-.05,x0,y0,y1,0,3.3,mu,0);box(x1,x1+.05,y0,y1,0,3.3,mu,0);box(x0,x1,y0,y1,3.2,3.3,M['crema'],0);box(x0,x1,y0-.01,y1,.3,.36,M['pav'],0)
    l=bpy.data.lights.new('vint','AREA');l.energy=230 if v>0 else 80;l.size=1.0;l.color=(1,.66,.34);o=bpy.data.objects.new('int',l);C.objects.link(o);o.location=(fx-v*.2,AY+.8,3.1)
    if v>0:
        gruppo(piano,fx,y1-.02,.36,1.0);gruppo(lambda:sgab(0,-1.2),fx,y1-.02,.36,1.0)
        for i in range(5):
            X=fx+(i-2)*.36;z=1.98;y=y1-.13
            curva([(X,y1,z+.3),(X,y,z+.34),(X,y,z+.24)],M['ferro'],.009);cil(X,y,z+.2,.07,.06,M['ferro'],seg=4,bev=0,r2=.016);cil(X,y,z-.09,.04,.025,M['ferro'],seg=4,bev=0)
            for a_ in range(4):t=math.pi/2*a_;curva([(X+.038*math.cos(t),y+.038*math.sin(t),z-.08),(X+.064*math.cos(t),y+.064*math.sin(t),z+.17)],M['ferro'],.005)
            cil(X,y,z+.03,.018,.1,M['fiammav'],seg=12,bev=0,r2=.004)
            l=bpy.data.lights.new('vgas','POINT');l.energy=11;l.color=(1,.55,.2);l.shadow_soft_size=.04;o=bpy.data.objects.new('vgas',l);C.objects.link(o);o.location=(X,y-.02,z+.05)
    else:
        # il diario: uno scrittoio col libro aperto, una lampada e lo scaffale dei quaderni
        N=M['noce'];yb=y1-.05
        box(fx-.72,fx+.72,yb-.62,yb-.05,1.02,1.08,N,.01)
        for q in(-1,1):box(fx+q*.66-.035,fx+q*.66+.035,yb-.6,yb-.08,.36,1.02,N,.01)
        box(fx-.62,fx+.62,yb-.58,yb-.52,.86,1.02,N,.008);cil(fx,yb-.59,.94,.02,.03,M['ottone'],'y',16,.004)
        for q in(-1,1):o=box(min(0,q*.24),max(0,q*.24),-.17,.17,0,.022,M['carta'],.004);o.location=(fx,yb-.36,1.115);o.rotation_euler=(.5,-q*.12,0)
        box(fx-.27,fx+.27,yb-.54,yb-.18,1.08,1.1,M['pelle2'],.006)
        cil(fx+.52,yb-.25,1.1,.075,.03,M['ottone'],seg=32);curva([(fx+.52,yb-.25,1.1),(fx+.52,yb-.25,1.42)],M['ottone'],.011);cil(fx+.52,yb-.25,1.46,.15,.15,M['paral'],seg=40,bev=0,r2=.08)
        l=bpy.data.lights.new('vintl','POINT');l.energy=9;l.color=(1,.6,.27);l.shadow_soft_size=.05;o=bpy.data.objects.new('intl',l);C.objects.link(o);o.location=(fx+.52,yb-.3,1.36)
        random.seed(9)
        for z in(1.72,2.16):
            box(fx-.78,fx+.78,y1-.27,y1,z-.03,z,N,.006);x=fx-.72
            while x<fx+.68:
                w=random.uniform(.045,.085);h=random.uniform(.25,.34);cc=random.choice(['q1','q2','q3','q4','crema','q5']);yf=y1-.23+random.uniform(0,.025);box(x,x+w-.006,yf,y1-.03,z,z+h,M[cc],.011)
                for q_ in((.10,.17) if h>.29 else (.12,)) :   # nervi e filetti d'oro sul dorso
                    for zz in(z+h*q_,z+h*(1-q_)):box(x+.002,x+w-.008,yf-.0035,yf+.004,zz-.0035,zz+.0035,M['oro'] if cc!='crema' else M['q1'],.001)
                if w>.055 and random.random()<.7:box(x+.007,x+w-.013,yf-.003,yf+.004,z+h*.58,z+h*.76,M['q1' if cc in('crema','q3') else 'q4' if cc=='q1' else 'crema' if cc=='q5' else 'q1'],.001)
                x+=w
                if random.random()<.08:x+=.09
M['fiammav']=mat('fiammav','#ffd9a0',.3,em='#ffc26b',es=26);M['stanzad']=mat('stanzad','#1d4650',.85,noise=.12,scale=1.5);M['pelle2']=mat('pelle2','#5c2419',.6);M['paral']=mat('paral','#f0c46e',.6,em='#ffb75c',es=1.6)
for n_,c_ in(('q1','#7d2d22'),('q2','#24326a'),('q3','#c99a4a'),('q4','#3f2a5c'),('q5','#1f5a48')):M[n_]=mat(n_,c_,.7)
ala(1);ala(-1)
'''
i=s.index('# ---- luce: tramonto viola');s=s[:i]+ALI+s[i:]
# le lettere delle due insegne restano alla pagina (testo vero); qui solo la targa
sys.argv=['casa.py',A[1],A[2],A[3],'base'];exec(compile(s,'casa','exec'))

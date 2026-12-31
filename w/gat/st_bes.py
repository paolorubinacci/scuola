"""La stanza di Oggi a tutto schermo per iPad: cinque manifesti, cinque lampade, il pianoforte. python3 stanza.py OUT larghezza campioni accese nome"""
import sys,os
from lib import *
A=sys.argv[:];s=SALA
def r(a,b,n=1):
    global s
    print("MANCA",a[:70]) if s.count(a)!=n else None;s=s.replace(a,b)
s=s.replace("W=5.2;H=W*712/647","W=9.7;H=6.75")
# via le finestre e la ringhiera
i=s.index("FX=1.86;FW=.86");j=s.index("# boiserie, zoccolo");s=s[:i]+"box(-8,8,0,.3,-.2,7,M['parete'],0)\n"+s[j:]
s=s.replace("for a,b in((-5,5),)","for a,b in((-8,8),)").replace("range(-4,5):\n    x=k*.92","range(-8,9):\n    x=k*.92").replace("box(-5,5,","box(-8,8,").replace("range(-20,21):box(k*.2","range(-32,33):box(k*.2").replace("range(-22,23)","range(-40,41)")
# cornice più in alto
for a,b in(("4.0,4.08","5.02,5.1"),("4.08,4.2,","5.1,5.22,"),("4.2,4.27","5.22,5.29"),("3.9,4.0,","4.92,5.02,"),("4.27,6.4","5.29,7.2")):r(a,b)
r("testo('Oggi',0,3.32,1.42","testo('Oggi',0,4.68,1.2")
r("tappeto(-1.62,1.62,-2.75,-.95)","tappeto(-2.05,2.05,-2.45,-.95)")
r("lamp(i+1,(i-2)*.52,2.1)","lamp(i+1,(i-2)*PASSO,3.7,-.32)")
r("k=1.28\n","k=1.15\n");r("l.energy=30;","l.energy=88;")
r("def lamp(i,x,z","""PASSO=1.83;MW=1.62;MZ=(1.4,3.42)
M['targa']=mat('targa','#1b2440',.45,coat=.3);M['cornice']=mat('cornice','#2a1a12',.35,noise=.2,scale=5,coat=.6);M['manif']=mat('manif','#efe2c4',.85,noise=.05,scale=2.5)
for i in range(5):
    x=(i-2)*PASSO;q=[(x-MW/2,MZ[0]),(x+MW/2,MZ[0]),(x+MW/2,MZ[1]),(x-MW/2,MZ[1])];d=.055
    lastra([q,[(x-MW/2+d,MZ[0]+d),(x+MW/2-d,MZ[0]+d),(x+MW/2-d,MZ[1]-d),(x-MW/2+d,MZ[1]-d)]],-.06,-.0,M['cornice'],.01)
    box(x-MW/2+.02,x+MW/2-.02,-.022,-.01,MZ[0]+.02,MZ[1]-.02,mat('man%d'%i,['#a5402b','#12606c','#efe0bd','#5b3c74','#2f5a48'][i],.8,noise=.05,scale=2.5),0)
# lo scaffale dei dischi (Materiale) e una poltrona di velluto
def dischi(x,y):
    N=M['noce'];w=1.5
    box(x-w/2,x+w/2,y-.42,y,.0,.06,N,.01);box(x-w/2,x+w/2,y-.42,y,.46,.5,N,.01);box(x-w/2,x+w/2,y-.44,y,.92,.97,N,.012);box(x-w/2,x+w/2,y-.03,y,0,.95,N,0)
    for q in(-w/2,-.02,w/2-.04):box(x+q,x+q+.04,y-.42,y,0,.93,N,.008)
    random.seed(5);C_=['v1','v2','v3','v4','v5','crema']
    for z in(.06,.5):
        for q0 in(-w/2+.05,.03):
            X=x+q0
            while X<x+q0+w/2-.1:
                t=random.uniform(.012,.024);box(X,X+t-.002,y-.38,y-.06,z,z+random.uniform(.31,.335),M[random.choice(C_)],0);X+=t
    # giradischi
    box(x-.3,x+.22,y-.38,y-.02,.97,1.06,N,.012);cil(x-.08,y-.2,1.07,.15,.012,M['nero'],seg=64,bev=0);cil(x-.08,y-.2,1.078,.05,.004,M['oro'],seg=40,bev=0);curva([(x+.15,y-.08,1.1),(x+.14,y-.22,1.1),(x+.06,y-.27,1.085)],M['cromo'],.006)
def poltrona(x,y):
    V=M['feltro'];box(x-.4,x+.4,y-.72,y-.06,.2,.44,V,.05);box(x-.42,x+.42,y-.2,y,.2,1.02,V,.07);box(x-.5,x-.34,y-.74,y-.02,.18,.64,V,.06);box(x+.34,x+.5,y-.74,y-.02,.18,.64,V,.06);box(x-.32,x+.32,y-.7,y-.2,.42,.52,V,.045)
    for a in(-.42,.42):
        for b in(-.68,-.08):cil(x+a,y+b,.09,.022,.18,M['noce'],seg=20,bev=0,r2=.03)
for n_,c_ in(('v1','#7d2d22'),('v2','#24326a'),('v3','#c99a4a'),('v4','#3f2a5c'),('v5','#0f5a68')):M[n_]=mat(n_,c_,.6)
for v in(-1,1):  # due targhe smaltate, come le insegne della facciata
    X=v*1.72;box(X-.68,X+.68,-.1,-.05,.36,.74,M['targa'],.012);b=.018
    for a in((X-.66,X+.66,.375,.375+b),(X-.66,X+.66,.725-b,.725),(X-.66,X-.66+b,.375,.725),(X+.66-b,X+.66,.375,.725)):box(a[0],a[1],-.108,-.095,a[2],a[3],M['oro'],.002)
dischi(-3.35,-.1);poltrona(3.35,-.12)
def lamp(i,x,z""")
r("for x in(-FX,FX):area((x,1.6,3.0),(x*.7,-1.6,0),.9,60,(1,.7,.55))\n","")
i=s.index("area((-4.5,-6,5.5)");j=s.index("D2=11");s=s[:i]+"area((-5,-7,6),(0,0,1.8),3,150,(.72,.72,1));area((6,-7,5),(0,0,1.5),3,85,(.72,.72,1));area((0,-3.4,5.4),(0,-.3,.6),1.6,75,(1,.75,.5))\n"+s[j:]
r("cam.location=(0,-D2,1.75)","cam.location=(0,-D2,1.9)");r("c.shift_y=((4.55-H/2)-1.75)/W","c.shift_y=((5.75-H/2)-1.9)/W")
r("S.render.filepath=","""bpy.context.view_layer.update()
def qq(p):v=w2c(S,cam,Vector(p));return v.x*100,(1-v.y)*100
def rq(x0,x1,z0,z1,y):a=qq((x0,y,z1));b=qq((x1,y,z0));return[round(a[0],3),round(a[1],3),round(b[0]-a[0],3),round(b[1]-a[1],3)]
json.dump(dict({f'm{i+1}':rq((i-2)*PASSO-MW/2+.055,(i-2)*PASSO+MW/2-.055,MZ[0]+.055,MZ[1]-.055,-.022) for i in range(5)},dischi=rq(-4.1,-2.6,0,1.1,-.5),t1=rq(-2.4,-1.04,.36,.74,-.1),t2=rq(1.04,2.4,.36,.74,-.1),sot=rq(-1.4,1.4,4.22,4.42,0),piano=rq(-.8,.8,0,1.5,-.6),oggi=rq(-.8,.8,4.2,4.8,-.05)),open(OUT+'/stanza.json','w'))
S.render.filepath=""")
s=s.replace("REPO='/home/claude/paolorubinacci/scuola'","REPO=REPO")
s=s.replace("box(x-.3,x+.22,y-.38,y-.02,.97,1.06","RD=.4 if os.environ['COSA3'][:5]=='radio' else 0;x-=RD;box(x-.3,x+.22,y-.38,y-.02,.97,1.06")
_k=s.index("bpy.context.view_layer.update()\ndef qq");s=s[:_k]+open('/home/claude/w/gat/gatto_bes.py').read()+s[_k:]
sys.argv=A;exec(compile(s,'stanza','exec'))

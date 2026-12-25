"""La casa a tutto schermo per iPhone: casa.py con un piano in più (vetrine di Diario e Oggi, le stesse di casa_larga.py). python3 casa_alta.py OUT larghezza campioni [base|ferro]"""
import sys,os
from lib import *
QUI=os.path.dirname(os.path.abspath(__file__))
A=sys.argv[:];os.environ['REPO']=REPO;s=open(REPO+'/tools/casa.py').read();UP=3.5
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
r("FW=.7;FX=[-1.78,-.89,0,.89,1.78]","FW=.88;FX=[-2.16,-1.08,0,1.08,2.16]")
r("(PX-1.06,PX+1.06,2.33,3.02" if 0 else "insegna('i1',-PX-1.06,-PX+1.06,2.33,3.02,-.05,'blusc');insegna('i2',PX-1.06,PX+1.06,2.33,3.02","insegna('i1',-PX-1.12,-PX+1.1,2.33,3.1,-.05,'blusc');insegna('i2',PX-1.1,PX+1.12,2.33,3.1")
r("for i,x in enumerate(FX+LAT):","for i,x in enumerate(FX):")
r("cornice(sag(x,w+.15,FZ[0],FZ[1]+.08,.225)","cornice(sag(x,w+.15,FZ[0],FZ[1]+.08,.25)")
r("[sag(x,FW,*FZ,.2) for x in FX]+","[sag(x,FW,FZ[0]+UP,FZ[1]+UP,.2) for x in FX]+");r("[sag(x,.72,*FZ,.2) for x in LAT]","[sag(v*VX,VW,VZ[0]+DZ,VZ[1]+DZ,.3) for v in(-1,1)]")
r("(6,5.55),(-6,5.55)]]+buchi","(6,5.55+UP),(-6,5.55+UP)]]+buchi")
r("for x in COL+[-3.75,3.75]:","for x in []:")
r("for x in(-3.1,3.1):felce(x,2.6,.27)","");r("(x,y,3.15)],M['ferro'],.004)","(x,y,3.15+UP)],M['ferro'],.004)")
r("for k in range(-9,10):\n    c=k*mo","for k in range(-12,13):\n    c=k*mo")
r("range(-6,7):box(k*1.0","range(-8,9):box(k*1.0");s=s.replace("box(-6,6,-1.75","box(-8,8,-1.75").replace("box(-6,6,-1.79","box(-8,8,-1.79").replace("box(-8,8,-9,","box(-9,9,-13,")
r("for j in range(16):\n    for i in range(-15,16)","for j in range(36):\n    for i in range(-15,16)")
r("area(q[2],(0,0,2.4),q[3],q[4],q[5]);","area((q[2][0],q[2][1],q[2][2]+1.4),(0,0,4.4),q[3],q[4]*1.12,q[5]);");r("area((0,-2.6,5.0),(0,0,6.3)","area((0,-2.6,5.0+UP),(0,0,6.3+UP)")
r("c.lens=36*D/W;c.shift_y=((ZT-H/2)-CZ)/W","W=10.4;H=16.5;ZT=ZT+UP;c.lens=36*D/W;c.shift_y=((ZT-H/2)-CZ)/W")
L=open(QUI+'/casa_larga.py').read();al=L[L.index("ALI='''")+7:L.index("ala(1);ala(-1)")]
i=al.index("def ala(v):");j=al.index("    # vetrina: cornice");al=al[:i]+"def ala(v):\n    cx=v*VX\n"+al[j:]
import re
al=re.sub(r"AY=\.3;VX=.*\n","AY=0\n",al)
def q(a,b):
    global al
    assert al.count(a)==1,(al.count(a),a[:60]);al=al.replace(a,b)
q("    q=[(cx-VW/2+.06,.24)","    if 0:q=[(cx-VW/2+.06,.24)")if 0 else None
k=al.index("    q=[(cx-VW/2+.06,.24)");al=al[:k]+al[al.index('\n',k)+1:]
q("cx-1.18,cx+1.18,3.1,3.86,AY,m","cx-1.36,cx+1.36,2.62,3.42,AY-.01,m");q("fx=cx*1.115;x0,x1=sorted((cx-v*1.2,cx+v*2.1))","fx=cx*1.06;x0,x1=sorted((cx-v*1.32,cx+v*2.1))")
s=s.replace("# ---- muro con le aperture","UP=%s;DZ=2.98;VX=1.78;VW=2.62;VZ=(.6,2.42)\n# ---- muro con le aperture"%UP,1)
PIANO_="""
bpy.context.view_layer.update()
for o in list(C.objects):
    if o.parent is None and o.type in('MESH','CURVE','FONT') and min((o.matrix_world@Vector(p)).z for p in o.bound_box)>=3.0 and not(o.data.materials and o.data.materials[0]==M['oro'] and max((o.matrix_world@Vector(p)).z for p in o.bound_box)<3.2):o.location.z+=UP
for n in list(PUNTI):
    if PUNTI[n][2]>3:a=PUNTI[n];PUNTI[n]=(a[0],a[1],a[2]+UP,a[3]+UP,a[4])
prima_=set(C.objects);pp_=set(PUNTI)
"""+al+"""ala(1);ala(-1)
for o in set(C.objects)-prima_:
    if o.parent is None:o.location.z+=DZ
for n in set(PUNTI)-pp_:a=PUNTI[n];PUNTI[n]=(a[0],a[1],a[2]+DZ,a[3]+DZ,a[4])
# marcapiano e mensole sotto il balcone
box(-6,6,-.1,0,3.18,3.27,M['crema'],.015);box(-6,6,-.17,0,3.27,3.36,M['crema'],.018)
for v in(-1,1):
    a_,b_=sorted((v*2.7,v*3.12));persiana(a_,b_,FZ[0]+UP,FZ[1]+UP-.1)
for x in(-4.9,-3.42,0,3.42,4.9):
    c=[(-.02,0),(-.02,-.62),(-.1,-.6),(-.16,-.5),(-.2,-.36),(-.34,-.24),(-.62,-.16),(-.72,-.08),(-.72,0)]
    o=lastra([c],-.085,.085,M['crema'],.014);o.rotation_euler=(math.pi/2,0,math.pi/2);o.location=(x,0,3.04+UP)
"""
i=s.index("# ---- lampioni a gas");s=s[:i]+PIANO_+s[i:]
sys.argv=['casa.py',A[1],A[2],A[3],A[4] if len(A)>4 else 'base'];exec(compile(s,'casa','exec'))

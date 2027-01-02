"""gli oggetti nuovi e il baule (Paolo, 2/1/2027, 06:31). python3 premi2.py <cartella> <campioni> 7 8 … | baule"""
from premi import *
def gruppo(n0,rot=(0,0,0),loc=(0,0,0)):
    e=bpy.data.objects.new('e',None);C.objects.link(e)
    for q in list(C.objects)[n0:]:
        if q is not e and q.parent is None:q.parent=e
    e.rotation_euler=rot;e.location=loc;return e
def cilindro():
    n=len(C.objects);f=mat('feltro','#1c1830',.55,0,.15,.12,12);r=mat('nastro','#7b2fa0',.3,0,.4);o=mat('oro','#e0a340',.2,1)
    giro(liscia([(0,1.02),(.7,1.02),(.76,.98),(.74,.6),(.66,.2),(.66,-.3),(.7,-.42),(.9,-.5),(1.18,-.42),(1.24,-.32),(1.2,-.3),(1.14,-.38),(.9,-.46),(.72,-.4)],6),f);giro([(.672,-.34),(.69,-.34),(.69,-.02),(.672,-.02)],r);scat(.3,-.64,-.18,.2,.05,.26,o,.03)
    gruppo(n,(.28,.16,0),(0,0,-.2));return 1.25
def orologio():
    n=len(C.objects);o=mat('oro','#e0a340',.18,1);b=mat('quad','#f6ecd2',.35,0,.6);k=mat('nero','#1a1620',.4);R=(math.pi/2,0,0)
    giro([(0,-.1),(.72,-.1),(.84,-.02),(.84,.06),(.76,.13),(.72,.1),(.7,.09)],o,rot=R);giro([(0,.085),(.71,.085)],b,rot=R)
    for i in range(12):
        a=i*math.pi/6;scat(.58*math.sin(a),-.1,.58*math.cos(a),.05,.02,.15 if i%3==0 else .09,k,rot=(0,a,0))
    scat(.1,-.115,.16,.06,.02,.44,k,.01,(0,.5,0));scat(-.17,-.12,.12,.045,.02,.56,k,.01,(0,-.95,0));sfera(.06,(0,-.12,0),o)
    tubo([(0,0,.84),(0,0,.98)],.09,o);giro([(.13+.035*math.cos(a),.035*math.sin(a)) for a in[j*math.pi/8 for j in range(17)]],o,(0,0,1.1),rot=R)
    for j in range(13):
        x=.07+j*.085;z=1.22+.18*math.sin(j*.32)-.002*j*j*1.6;giro([(.055+.016*math.cos(a),.016*math.sin(a)) for a in[q*math.pi/6 for q in range(13)]],o,(x,0,z),rot=(math.pi/2,0,0) if j%2 else (math.pi/2,0,1.2),seg=28)
    gruppo(n,(0,-.08,.25),(-.1,0,-.2));return 1.25
def maracas():
    n=len(C.objects);l=mat('legno','#8a4a22',.3,0,.7,.2,6);V=[mat('ma1','#c8342f',.22,0,1),mat('ma2','#1f7d4f',.22,0,1)];g=mat('giallo','#f0b33a',.25,0,1)
    for d in(-1,1):
        q=len(C.objects);giro(liscia([(0,1.25),(.3,1.2),(.5,.98),(.53,.72),(.42,.42),(.2,.2),(.1,.1)],8),V[d>0]);giro([(.528,.66),(.54,.68),(.54,.8),(.525,.82)],g);giro([(.1,.12),(.075,0),(.07,-.9),(.09,-1.0),(.05,-1.08),(0,-1.09)],l)
        gruppo(q,(0,d*.52,0),(-d*.12,-.1*d,-.1))
    return 1.35
def tamburello():
    n=len(C.objects);l=mat('legno','#a85a26',.28,0,.8,.2,6);p=mat('pelle','#f3e6c6',.5,0,0,.06,4);o=mat('ott','#e6b04a',.15,1);R=(math.pi/2,0,0)
    giro([(.98,-.2),(1.08,-.2),(1.1,0),(1.08,.2),(.98,.2),(.98,-.2)],l,rot=R);giro([(0,.17),(1.0,.17),(1.02,.19)],p,rot=R)
    for i in range(8):
        a=i*math.pi/4+.2
        for z in(-.05,.05):giro([(0,0),(.17,.01),(.19,.03),(0,.045)],o,(1.1*math.cos(a),z,1.1*math.sin(a)),rot=R,seg=32)
    for s,c in((1,'#7b35b5'),(.62,'#1f7d4f')):giro([(.72*s,.172),(.8*s,.174),(.8*s,.176)],mat('d'+c,c,.4),rot=R)
    gruppo(n,(.12,0,-.42));return 1.32
def corona():
    n=len(C.objects);o=mat('oro','#e8ad3c',.17,1);v=mat('vel','#6b2f9e',.6,0,.2,.15,12);G=[mat('g1','#c8203a',.05,0,1),mat('g2','#1d8a55',.05,0,1),mat('g3','#3a55c8',.05,0,1)]
    giro([(.92,-.55),(1.0,-.55),(1.03,-.5),(1.0,-.44),(.99,-.2),(1.02,-.14),(.99,-.1),(.93,-.1)],o);giro(liscia([(.9,-.3),(.96,.1),(.8,.42),(.4,.58),(0,.6)],6),v)
    for i in range(8):
        a=i*math.pi/4+math.pi/8;x,y=.99*math.cos(a),.99*math.sin(a);tubo([(x,y,-.12),(x*1.1,y*1.1,.28),(x*.86,y*.86,.62),(0,0,.8)],.05,o);sfera(.085,(x*1.1,y*1.1,.3),o);sfera(.1,(x*1.03,y*1.03,-.33),G[i%3],k=(1,1,1.2))
    sfera(.13,(0,0,.9),G[0]);tubo([(0,0,1.0),(0,0,1.26)],.04,o);tubo([(-.1,0,1.15),(.1,0,1.15)],.04,o);gruppo(n,(.3,0,0),(0,0,-.25));return 1.25
def armonica():
    n=len(C.objects);a=mat('arg','#cfd4dc',.14,1,0,.05,4);l=mat('ros','#9c2a25',.3,0,.8);k=mat('nero','#140f12',.5)
    scat(0,0,.2,2.3,.52,.24,a,.1);scat(0,0,-.2,2.3,.52,.24,a,.1);scat(0,0,0,2.42,.6,.2,l,.03)
    for i in range(10):scat(-.95+i*.211,-.3,0,.12,.03,.12,k)
    for z in(.322,-.322):pass
    tubo([(-1.0,-.27,.2),(1.0,-.27,.2)],.018,l);gruppo(n,(.25,-.16,-.22));return 1.3
def dadi():
    n=len(C.objects);b=mat('avo','#f5ecd6',.18,0,1);p=mat('pal','#a3182c',.3,0,1)
    P={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],5:[(-1,-1),(1,1),(0,0),(-1,1),(1,-1)],6:[(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)]}
    for(x,y,z,r,f,t,s) in((-.55,.1,-.3,(.12,.1,.5),5,3,6),(.6,-.35,-.42,(.1,-.2,-.55),6,2,1)):
        q=len(C.objects);scat(0,0,0,1,1,1,b,.14)
        for u,w in P[f]:sfera(.1,(u*.27,-.49,w*.27),p,k=(1,.35,1))
        for u,w in P[t]:sfera(.1,(u*.27,w*.27,.49),p,k=(1,1,.35))
        for u,w in P[s]:sfera(.1,(.49,u*.27,w*.27),p,k=(.35,1,1))
        for u,w in P[2]:sfera(.1,(-.49,u*.27,w*.27),p,k=(.35,1,1))
        gruppo(q,r,(x,y,z))
    gruppo(n,(.35,0,0),(0,0,.3));return 1.3
def grammofono():
    n=len(C.objects);l=mat('mog','#6b2b18',.25,0,1,.25,5);o=mat('ott','#e6a93e',.16,1);d=mat('vin','#141016',.25,0,1);e=mat('eti','#b3202f',.4)
    scat(0,0,-.95,1.5,1.3,.5,l,.05);scat(0,0,-1.22,1.66,1.46,.1,l,.03);scat(0,0,-.68,1.6,1.4,.07,l,.02);giro([(0,-.6),(.6,-.6),(.62,-.62),(.6,-.64)],d);giro([(0,-.59),(.2,-.59)],e)
    tubo([(.55,.5,-.66),(.62,.55,-.2),(.45,.4,.02),(.25,.15,.08)],.07,o);k=giro([(1.02,1.12),(1.05,1.08),(.9,.95),(.55,.72),(.3,.4),(.16,.1),(.09,-.1)],o,(.22,.1,.08),rot=(.95,-.38,0));tubo([(.3,.2,.0),(.1,-.1,-.35),(.1,-.2,-.58)],.04,o);tubo([(.75,0,-.95),(1.0,0,-.95),(1.0,0,-1.12),(1.12,0,-1.12)],.035,o)
    gruppo(n,(.1,0,-.35),(.05,0,-.05));return 1.5
def banjo():
    n=len(C.objects);l=mat('mog','#7a3a1c',.25,0,1,.25,5);o=mat('ott','#e6a93e',.16,1);p=mat('pelle','#f3e6c6',.5,0,0,.06,4);k=mat('ebano','#17110f',.2,0,1);R=(math.pi/2,0,0)
    giro([(0,-.12),(.6,-.12),(.66,-.06),(.66,.1),(.62,.13),(.58,.13)],l,(0,0,-.75),rot=R);giro([(.56,.12),(.64,.12),(.65,.16),(.56,.17)],o,(0,0,-.75),rot=R);giro([(0,.15),(.57,.15)],p,(0,0,-.75),rot=R)
    scat(0,-.1,.35,.17,.12,1.5,l,.03);scat(0,-.17,.35,.15,.03,1.46,k);scat(0,-.08,1.24,.26,.1,.36,l,.04)
    for i in range(8):scat(0,-.19,-.2+i*.16,.15,.015,.015,o)
    for d in(-1,1):
        for z in(1.15,1.32):tubo([(d*.1,-.08,z),(d*.24,-.08,z)],.03,o)
    for x in(-.045,-.015,.015,.045):tubo([(x,-.2,1.1),(x,-.2,-1.05)],.006,o)
    scat(0,-.2,-.95,.24,.06,.05,l,.01);gruppo(n,(0,.34,0),(0,0,0));return 1.45
def baule(parte):
    """larghezza 3, profondità 1.5; parte = dietro | davanti"""
    L=mat('cuoio','#7a4023',.42,0,.35,.3,7,.3);B=mat('bordo','#3a1c12',.4,0,.5,.2,9);o=mat('oro','#dfa23c',.22,1);f=mat('fodera','#1f2d58',.8,0,0,.18,5);T=mat('tasca','#a62a40',.8,0,0,.15,6)
    W,D,H=3.0,1.4,1.05
    if parte=='davanti':
        scat(0,-D/2,H/2,W,.1,H,L,.03);scat(0,-D/2-.01,H-.03,W+.06,.14,.1,B,.03);scat(0,-D/2-.01,.05,W+.06,.14,.1,B,.03)
        for x in(-.95,.95):scat(x,-D/2-.06,H/2,.2,.05,H-.1,B,.02);scat(x,-D/2-.1,H*.66,.26,.05,.16,o,.02)
        for x in(-W/2,W/2):
            for z in(.08,H-.08):sfera(.13,(x,-D/2-.02,z),o,k=(1,.9,1))
        scat(0,-D/2-.08,H*.78,.42,.06,.3,o,.04);scat(0,-D/2-.12,H*.74,.06,.03,.1,B)
        for x,z,c,r in((-.45,.36,'#1f7d4f',.18),(.42,.32,'#e3aa35',-.14),(.72,.66,'#8a3a8f',.1)):scat(x,-D/2-.057,z,.46,.012,.3,mat('a'+c,c,.6),.01,(0,r,0));scat(x,-D/2-.066,z,.3,.01,.05,mat('av','#f6ecd2',.6),0,(0,r,0))
    else:
        scat(0,0,.03,W,D,.06,B);scat(0,0,.62,W-.1,D-.1,.04,f);scat(0,D/2,H/2,W,.1,H,L,.03)
        for d in(-1,1):scat(d*W/2,0,H/2,.1,D,H,L,.03);scat(d*W/2,0,H-.03,.14,D+.06,.1,B,.03);scat(d*(W/2-.06),0,H*.6,.02,D-.1,H*.8,f)
        scat(0,D/2-.06,H*.6,W-.1,.02,H*.8,f)
        # coperchio aperto, appena inclinato indietro
        n=len(C.objects);h=1.75;scat(0,0,h/2,W,.3,h,L,.05);scat(0,-.13,h/2,W-.24,.1,h-.24,f,.03)
        for z in(.02,h-.02):scat(0,-.06,z,W+.06,.36,.1,B,.03)
        for d in(-1,1):scat(d*W/2,-.06,h/2,.1,.36,h,B,.03)
        for d in(-1,1):
            for z in(.06,h-.06):sfera(.14,(d*W/2,-.1,z),o,k=(1,1.3,1))
        for z in(h*.5,):tubo([(-W/2+.14,-.2,z),(-.5,-.2,z-.03),(.5,-.2,z-.03),(W/2-.14,-.2,z)],.022,o)
        gruppo(n,(-.14,0,0),(0,D/2+.12,H))
        for d in(-1,1):tubo([(d*(W/2-.1),D/2-.05,H+.9),(d*(W/2-.06),.1,H+.35),(d*(W/2-.05),-.25,H)],.022,o)
if __name__=='__main__':
    O={7:cilindro,8:orologio,9:maracas,10:tamburello,11:corona,12:armonica,13:dadi,14:grammofono,15:banjo}
    for a in sys.argv[3:]:
        for p in(['dietro','davanti'] if a=='baule' else [None]):
            reset();MM.clear();SFE.clear();h=1.3
            if p:baule(p)
            else:h=O[int(a)]()
            mondo('#c9a27c',.95);z=1.3 if p else 0;luce((-3.2,-3.4,3.2+z),(0,0,z),2.4,420 if not p else 560,'#ffe2b8');luce((3.4,-1.6,1.2+z),(0,0,z),1.6,150,'#ffb46a');luce((0,2.8,2.6+z),(0,0,z),3,140,'#ffcf94');luce((0,-4,-1),(0,0,z),4,60,'#a9c0ff')
            if p:camera((0,-9,4.82),(0,0,1.57),1);S.camera.data.type='ORTHO';S.camera.data.ortho_scale=3.75;rendi(f'{sys.argv[1]}/baule-{p}.png',840,900,int(sys.argv[2]))
            else:camera((0,-9,1.7),(0,0,0),1);S.camera.data.type='ORTHO';S.camera.data.ortho_scale=h*2.25;rendi(f'{sys.argv[1]}/premio-{a}.png',420,420,int(sys.argv[2]))

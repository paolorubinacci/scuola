from base_gr import *
import json
U=100.
PEL=['#6d1a1c','#7b2a1d','#23402f','#1c4a4c','#1e2f5c','#3a2350','#5a3318','#8a5a24','#2d1d18','#51201f','#0f5560','#443067','#a3752f']
CRE=['#d9cba9','#cdbb94','#e3d8bd']
TIT=['Blues','Ragtime','Bayou','Congo Square','Second Line','Il pianoforte','Armonia','Creole','Gumbo','Il fiume','Mardi Gras','Notturni','Storie','Rumba','Il ritmo','Canal Street','Spirituals','Il delta','Tremé','Jazz','La banda','Quaderno','Lettere','Viaggi']
ORO=lambda:mat('oro','#e0a94a',.3,1);PAG=lambda:mat('pagine','#cdbb95',.9,0,0,.18,60)
FO=None;_t=[0]
def prossimo():
    _t[0]+=7;return TIT[_t[0]%len(TIT)]
def arco(w,b,n=14):
    """profilo del dorso: un arco che sporge di b, da -w/2 a w/2"""
    return[(-w/2+w*i/n,-b*math.sin(math.pi*i/n)**.72) for i in range(n+1)]
def estrudi(P,z0,z1,m,par,chiuso=True,bis=0):
    n=len(P);L=[(z0,1),(z1,1)]
    V=[(x,y,z) for z,_ in L for x,y in P];F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    me=bpy.data.meshes.new('e');me.from_pydata(V,[],F);me.update();o=ob(me,m,sm=False,par=par)
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    if bis:q=o.modifiers.new('b','BEVEL');q.width=bis;q.segments=2;q.limit_method='ANGLE'
    return o
def libro(x,z,w,h,d,sp,tilt=0,ry=0,par=None,y0=0,titolo=True):
    """un libro vero: dorso arrotondato, cuffie, piatti di cartone che sporgono, pagine rientrate, nervature, filetti e tassello col titolo"""
    global FO
    e=bpy.data.objects.new('L',None);C.objects.link(e);e.parent=par
    r=random.random();cre=r>.86;col=random.choice(CRE if cre else PEL);tipo='tela' if .5<r<=.86 else 'pelle'
    m=mat('c'+col+tipo,col,.52 if tipo=='pelle' else .82,0,.25 if tipo=='pelle' else 0,.34,38 if tipo=='pelle' else 90,.35)
    w=w*.965;b=min(w*.3,.075);t=min(.022,w*.12)
    A=arco(w,b);estrudi(A+[(w/2,.05),(-w/2,.05)],0,h,m,e,bis=.006)
    for s in(-1,1):scat(s*(w/2-t/2),d/2+.02,h/2,t,d,h,m,.006,par=e)
    scat(0,d/2,h/2,w-2*t,d-.05,h-.055,PAG(),0,par=e)
    def fascia(z,al,q,mm,bv=.0):
        k=[(px*(1+.02*q),py*(1+0)-.006*q) for px,py in A];estrudi(k+[(w/2*1.0,.012),(-w/2*1.0,.012)],z-al/2,z+al/2,mm,e,bis=bv)
    if tipo=='pelle':
        n=4 if h>1.05 else 3;Z=[h*(.13+.74*i/n) for i in range(n+1)]
        for z0 in Z:
            fascia(z0,.034,2.6,m,.008)
            for s in(-1,1):fascia(z0+s*.03,.007,.5,ORO())
        for z0 in(h*.03,h*.97):fascia(z0,.008,.5,ORO())
        k=n-1;za=(Z[k]+Z[k-1])/2;al=Z[k]-Z[k-1]-.09
        if w>.1:
            tc=random.choice(['#4a1012','#101820','#17352a']) if cre or random.random()<.6 else col;fascia(za,al,.8,mat('t'+tc,tc,.5,0,.2,.15,40))
            for s in(-1,1):fascia(za+s*al/2,.008,1.3,ORO())
            if w>.16:
                for i,s in enumerate((-.2,.12)):scat(0,-b-.012,za+al*s,w*(.5 if i else .62),.004,al*.12,ORO(),par=e)
        if w>.15:
            for i in range(n):
                if i in(k-1,):continue
                zz=(Z[i]+Z[i+1])/2;scat(0,-b-.003,zz,.045,.004,.045,ORO(),rot=(0,math.pi/4,0),par=e)
    else:
        for z0,a in((h*.055,.018),(h*.085,.007),(h*.945,.018),(h*.915,.007)):fascia(z0,a,.6,ORO())
        if titolo and w>.11:
            c=bpy.data.curves.new('x','FONT');c.body=prossimo().upper();c.align_x='CENTER';c.align_y='CENTER';c.size=min(w*.62,.15);c.space_character=1.08
            if FO:c.font=FO
            o=bpy.data.objects.new('x',c);C.objects.link(o);c.materials.append(mat('scuro','#2a1a14',.6) if cre else ORO());o.parent=e;o.location=(0,-b-.006,h*.54);o.rotation_euler=(math.pi/2,math.pi/2,0)
            bpy.context.view_layer.update();L=o.dimensions.x
            if L>h*.62:o.scale=(h*.62/L,)*3
    e.location=(x,y0,z);e.rotation_euler=(0,ry,0);return e
def fila(x0,x1,base,hm,H,seme,par=None,d=.8,buchi=.05,prof=None,smin=.13,smax=.34):
    """una fila di libri appoggiati: qualche gruppo della stessa collana, uno inclinato in fondo a un vuoto"""
    random.seed(seme);x=x0
    while x<x1-smin*.9:
        w=random.triangular(smin,smax,smin*1.45);h=hm*random.uniform(.74,1)
        n=random.choice([1,1,1,1,2,3]) if x1-x>w*3.4 else 1
        st=random.getstate()
        for i in range(n):
            if i:random.setstate(st)
            if x+w>x1+.02:w=x1-x
            if w<smin*.7:x=x1;break
            libro((x+w/2),H-base,w,h,d*random.uniform(.8,1),0,y0=random.uniform(0,.05) if n==1 else .02);x+=w+.004
            random.random()
        if random.random()<buchi and x1-x>1.0:
            w=random.uniform(.16,.22);h=hm*random.uniform(.78,.9);a=.2;libro(x+h*math.sin(a)*-0+w/2+.0,H-base+math.sin(a)*w/2*0,w,h,d*.9,0,ry=0);x+=w
def pila(xc,base,H,W,seme):
    random.seed(seme);z=H-base
    for i,(w,h) in enumerate(((.23,W),(.2,W*.9),(.16,W*.8))):
        e=libro(0,0,w,h,.85,0,titolo=True);e.rotation_euler=(0,math.pi/2,0);e.location=(xc-h/2+random.uniform(-.02,.03),0,z+w/2);z+=w
def dischi(x0,x1,base,hm,H,seme):
    random.seed(seme);x=x0;P=['#cfc4ae','#b9ad95','#e0d9c8','#1b1b22','#28323f','#5e1c1a','#80431f','#a87a2e','#1d4a4d','#22305c','#3b2a4f','#7a2b22','#d1b98a','#44504a','#111015']
    while x<x1-.03:
        w=random.uniform(.028,.052);c=random.choice(P);m=mat('d'+c,c,.62,0,.1,.45,55);h=hm*random.uniform(.982,1);a=random.uniform(-.006,.006)
        scat(x+w/2,.42+random.uniform(0,.03),H-base+h/2,w*.86,.84,h,m,.006,rot=(0,a,0))
        if random.random()<.5:
            q=random.choice(['#e9dfc6','#1a1713','#c79a3e']);scat(x+w/2,-.0+random.uniform(0,.002),H-base+h*random.uniform(.55,.75),w*.34,.012,h*random.uniform(.14,.34),mat('s'+q,q,.7),0,rot=(0,a,0))
        x+=w+random.choice([0,0,.002,.012])
def terra():
    import shapefile
    from PIL import Image,ImageDraw,ImageFilter
    f='./terra.png'
    if not os.path.exists(f):
        W,H=2048,1024;im=Image.new('RGB',(W,H),'#1f6a72');d=ImageDraw.Draw(im)
        for i in range(0,W,W//24):d.line([(i,0),(i,H)],fill='#39848a')
        for j in range(0,H,H//12):d.line([(0,j),(W,j)],fill='#39848a')
        R=shapefile.Reader('./geopandas/datasets/naturalearth_lowres/naturalearth_lowres.shp');T=['#d8b877','#c99b57','#b9794a','#a8a566','#dcc48f','#c7895c'];random.seed(3)
        for s in R.shapes():
            c=random.choice(T);p=list(s.parts)+[len(s.points)]
            for a,b in zip(p,p[1:]):d.polygon([((x+180)/360*W,(90-y)/180*H) for x,y in s.points[a:b]],fill=c,outline='#6b4527')
        im.save(f)
    return f
def mappamondo(x,base,H,r):
    e=bpy.data.objects.new('M',None);C.objects.link(e);e.location=(x,.45,H-base);ot=mat('ottone','#cf9440',.24,1);le=mat('legno','#4a1f14',.35,0,.5,.3,12)
    giro(liscia([(0,.0),(r*.62,0),(r*.64,.05),(r*.5,.09),(r*.2,.13),(.045,.2)],8),le,par=e);giro(liscia([(.05,.19),(.032,.23),(.055,.27),(.03,.31),(.03,.36)],8),ot,par=e)
    zc=.36+r*1.12;k=bpy.data.objects.new('K',None);C.objects.link(k);k.parent=e;k.location=(0,0,zc);k.rotation_euler=(0,.41,0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=r);g=bpy.context.object;g.parent=k;g.rotation_euler=(0,0,1.75)
    for p in g.data.polygons:p.use_smooth=True
    m=mat('terra','#ffffff',.38,0,.5);N=m.node_tree.nodes
    if not any(n.type=='TEX_IMAGE' for n in N):
        t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(terra());m.node_tree.links.new(t.outputs['Color'],N['Principled BSDF'].inputs['Base Color'])
    g.data.materials.append(m);R=r*1.1
    tubo([(R*math.sin(a),0,R*math.cos(a)) for a in[math.pi*i/12 for i in range(13)]],.022,ot,k)
    for s in(-1,1):giro([(0,-.05),(.022,-.05),(.022,.05),(.035,.07),(0,.1)],ot,(0,0,s*R),24,(0 if s>0 else math.pi,0,0),k)
    tubo([(R*math.sin(1.98),0,R*math.cos(1.98)),(R*1.0*math.sin(2.35),0,R*math.cos(2.35)*1.06)],.0,ot,k);tubo([(0,0,.33),(.0,.0,.36+.02)],.03,ot,e)
def barattolo(x,base,H,k,tp):
    """vaso da cucina con il coperchio appoggiato sopra, fermo sulla mensola"""
    c={'rame':('#b4552a',.24,1,0),'salvia':('#6f9c80',.28,0,.9),'crema':('#dccfb4',.35,0,.8)}[tp];m=mat('v'+tp,c[0],c[1],c[2],c[3],.12,8);le=mat('sugh','#6e3a20',.5,0,.3,.3,20);ot=ORO();e=bpy.data.objects.new('B',None);C.objects.link(e);e.location=(x,.42,H-base);e.scale=(k,)*3
    P={'rame':[(0,0),(.19,0),(.2,.02),(.2,.42),(.19,.44)],'salvia':liscia([(0,0),(.17,0),(.215,.06),(.225,.2),(.2,.34),(.165,.4),(.165,.45)],8),'crema':liscia([(0,0),(.19,0),(.21,.03),(.21,.3),(.19,.36),(.17,.38)],8)}[tp];giro(P,m,par=e);R,z=P[-1]
    if tp=='rame':
        for q in(.05,.37):giro([(.2,q-.012),(.208,q),(.2,q+.012)],ot,par=e)
        giro(liscia([(R+.012,z),(R+.012,z+.035),(R*.7,z+.06),(0,z+.07)],6),m,par=e)
    else:
        giro([(0,z-.01),(R+.015,z-.01),(R+.02,z+.01),(R+.02,z+.045),(R+.008,z+.055),(0,z+.058)],m if tp=='salvia' else le,par=e)
    giro(liscia([(.028,z+.05),(.022,z+.085),(.045,z+.115),(.035,z+.145),(0,z+.155)],6),ot,par=e)
    if tp!='rame':
        scat(0,-.213 if tp=='crema' else -.224,.2,.2,.012,.13,mat('eti','#efe6d0',.8,0,0,.1,30),.004,par=e);scat(0,-.221 if tp=='crema' else -.232,.215,.13,.004,.012,mat('ink','#3a2a20',.7),par=e);scat(0,-.221 if tp=='crema' else -.232,.185,.09,.004,.009,mat('ink','#3a2a20',.7),par=e)
def scena(k):
    global FO
    reset();FO=None
    for f in('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'):
        if os.path.exists(f) and not FO:FO=bpy.data.fonts.load(f)
    W,Hh={'diario4':(2360,1642),'diario4-v':(1768,2561),'locale3':(2360,1642),'larga3':(2360,1642),'verticale2':(1768,2561)}[k];H=Hh/U;F=lambda a,b,y,h,s,**q:fila(a/U,b/U,y/U,h/U,H,s,**q)
    if k=='diario4':
        F(762,1098,515,98,11);F(1256,1598,515,98,12);mappamondo(11.78,5.15,H,.33)
        for i,y in enumerate((749,905,1060,1216,1370)):F(1886,2318-(i%3)*22,y,114,20+i)
    if k=='diario4-v':
        F(428,655,830,140,31,smin=.15,smax=.38);pila(7.28,8.3,H,1.18,5);F(801,1334,830,140,32,smin=.15,smax=.38);F(428,1004,1091,140,33,smin=.15,smax=.38);mappamondo(10.75,10.91,H,.4);F(1142,1336,1091,132,34,smin=.15,smax=.38)
        for i,y in enumerate((1526,1670,1815,1959,2104)):F(1543,1800,y,112,40+i)
    if k=='locale3':
        F(-12,184,681,90,51,smin=.15,smax=.32);F(-12,252,836,92,52,smin=.15,smax=.32)
        barattolo(2.4,6.81,H,1.02,'rame');barattolo(2.98,6.81,H,1.18,'salvia');barattolo(3.58,6.81,H,1.02,'crema');barattolo(3.08,8.36,H,1.14,'salvia');barattolo(3.68,8.36,H,.98,'rame')
    if k=='larga3':
        for i,(a,b,y) in enumerate(((146,316,1293),(332,503,1293),(146,316,1405),(332,503,1405))):dischi(a/U,b/U,y/U,.885,H,60+i)
    if k=='verticale2':
        for i,(a,b,y) in enumerate(((-10,82,2037),(97,253,2037),(-10,82,2141),(97,253,2141))):dischi(a/U,b/U,y/U,.83,H,70+i)
    mondo('#9aa0b0',.42);s=bpy.data.lights.new('s','SUN');s.energy=2.5;s.angle=.35;s.color=(1,.86,.68);o=bpy.data.objects.new('s',s);C.objects.link(o);o.rotation_euler=(math.radians(52),0,math.radians(-24))
    luce((W/U/2,-14,H*.35),(W/U/2,0,H*.55),9,520,'#ffdcb0')
    c=bpy.data.cameras.new('c');c.sensor_fit='HORIZONTAL';D=W/U*1.55;c.lens=c.sensor_width*D/(W/U);c.clip_end=1000;o=bpy.data.objects.new('c',c);C.objects.link(o);o.location=(W/U/2,-D,H/2);o.rotation_euler=(math.pi/2,0,0);S.camera=o;rendi(f'./out/L-{k}.png',W,Hh,64)
if __name__=='__main__':
    for a in sys.argv[1:]:scena(a)

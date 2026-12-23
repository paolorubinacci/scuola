"""Facciata della home «Nola School» (Blender/bpy, Cycles). python3 casa.py OUTDIR [larghezza] [campioni] [base,apre,ferro]
Scrive base.png, apre1..3.png (porte che si aprono), ferro.png (ringhiera, trasparente) e punti.json (riquadri in % dell'immagine)."""
import bpy,sys,os,json,math,random
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
OUT=sys.argv[1];RW=int(sys.argv[2]) if len(sys.argv)>2 else 760;SPP=int(sys.argv[3]) if len(sys.argv)>3 else 32
COSA=(sys.argv[4] if len(sys.argv)>4 else 'base').split(',');REPO=os.environ.get('REPO','/home/claude/scuola')
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
W,H,ZT=8.2,9.02,7.42;D=16;CZ=4.0
def srgb(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in v)+(1,)
def mat(n,col,rough=.55,metal=0,em=None,es=0,noise=0,bump=0,scale=6,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=srgb(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.15
    if em:b.inputs['Emission Color'].default_value=srgb(em);b.inputs['Emission Strength'].default_value=es
    if noise or bump:
        t=nt.nodes.new('ShaderNodeTexCoord');z=nt.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=scale;z.inputs['Detail'].default_value=8;z.inputs['Roughness'].default_value=.62;nt.links.new(t.outputs['Object'],z.inputs['Vector'])
        if noise:
            r=nt.nodes.new('ShaderNodeValToRGB');c=srgb(col);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7
            r.color_ramp.elements[0].color=tuple(x*(1-noise) for x in c[:3])+(1,);r.color_ramp.elements[1].color=tuple(min(1,x*(1+noise)) for x in c[:3])+(1,)
            nt.links.new(z.outputs['Fac'],r.inputs['Fac']);nt.links.new(r.outputs['Color'],b.inputs['Base Color'])
        if bump:
            z2=nt.nodes.new('ShaderNodeTexNoise');z2.inputs['Scale'].default_value=scale*5;z2.inputs['Detail'].default_value=6;nt.links.new(t.outputs['Object'],z2.inputs['Vector'])
            u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02;nt.links.new(z2.outputs['Fac'],u.inputs['Height']);nt.links.new(u.outputs['Normal'],b.inputs['Normal'])
    return m
M=dict(muro=mat('muro','#c06a52',.85,noise=.16,bump=.35,scale=1.3),crema=mat('crema','#f1e3c8',.5,noise=.05,scale=3),ferro=mat('ferro','#1c2030',.42,.6),
 oro=mat('oro','#dba545',.3,1),avorio=mat('avorio','#fbf3e0',.35),marc=mat('marc','#8d8189',.8,noise=.2,bump=.4,scale=2.2),strada=mat('strada','#4a4456',.7,noise=.25,bump=.5,scale=3),
 blu=mat('blu','#24326a',.38,coat=.4),blusc=mat('blusc','#1b2440',.45,coat=.3),petr=mat('petr','#0f5a68',.38,coat=.4),petrsc=mat('petrsc','#0c414e',.45,coat=.3),viola=mat('viola','#46296a',.42,coat=.3),matt=mat('matt','#8a2f22',.42,coat=.3),
 persiana=mat('persiana','#2c4a45',.45,coat=.2),vetro=mat('vetro','#d08a3a',.25,em='#ff9a30',es=.95),vetro2=mat('vetro2','#a85c1e',.3,em='#ff7d1c',es=.5),fiamma=mat('fiamma','#ffd9a0',.3,em='#ffc26b',es=26),
 legno=mat('legno','#7a3b1c',.3,noise=.3,scale=5,coat=.7),nero=mat('nero','#14141a',.25,coat=.8),pelle=mat('pelle','#f3ead8',.5),cromo=mat('cromo','#d9dce2',.16,1),ottone=mat('ottone','#e0b04c',.22,1),fusto=mat('fusto','#a3321f',.25,coat=.9),
 stanza=mat('stanza','#e9a860',.8,em='#ff9a3c',es=.35),foglia=mat('foglia','#3f7a45',.55,noise=.3,scale=9))
def ob(n,me,m,par=None):
    o=bpy.data.objects.new(n,me);C.objects.link(o)
    if m:me.materials.append(m)
    if par:o.parent=par
    return o
def box(x0,x1,y0,y1,z0,z1,m,bev=.008,par=None,n='b'):
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];me=bpy.data.meshes.new(n);me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.update();me.validate()
    o=ob(n,me,m,par)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=min(bev,.45*min(x1-x0,y1-y0,z1-z0));b.segments=2;b.harden_normals=False
    return o
def curva(pts,m,r=.012,cyc=False,par=None,res=2,kind='POLY',n='c'):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=res
    for P in(pts if isinstance(pts[0][0],(tuple,list)) else [pts]):
        s=c.splines.new('POLY');s.points.add(len(P)-1)
        for i,p in enumerate(P):s.points[i].co=(*p,1)
        s.use_cyclic_u=cyc;s.use_smooth=True
    o=bpy.data.objects.new(n,c);C.objects.link(o);c.materials.append(m);o.parent=par;return o
def lastra(anelli,y0,y1,m,bev=.006,par=None,n='l'):
    """forma piatta (anelli nel piano xz) estrusa da y0 a y1; l'anello interno fa il buco"""
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=(y1-y0)/2-bev;c.bevel_depth=bev;c.bevel_resolution=2
    for P in anelli:
        s=c.splines.new('POLY');s.points.add(len(P)-1)
        for i,p in enumerate(P):s.points[i].co=(p[0],p[1],0,1)
        s.use_cyclic_u=True
    o=bpy.data.objects.new(n,c);C.objects.link(o);c.materials.append(m);o.rotation_euler=(math.pi/2,0,0);o.location=(0,(y0+y1)/2,0);o.parent=par;return o
def cil(x,y,z,r,h,m,asse='z',seg=64,bev=.004,n='cil',par=None,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z),rotation={'z':(0,0,0),'y':(math.pi/2,0,0),'x':(0,math.pi/2,0)}[asse]);o=bpy.context.object;o.data.materials.append(m);o.name=n
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE'
    o.parent=par;return o
arco=lambda cx,cz,r,a0,a1,n=40:[(cx+r*math.cos(a0+(a1-a0)*i/n),cz+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def sag(cx,w,z0,z1,ar):  # sagoma con arco (tutto sesto se ar=w/2, ribassato se meno)
    h=w/2;R=(h*h+ar*ar)/(2*ar);cz=z1-R;a=math.asin(min(1,h/R));return[(cx-h,z0),(cx+h,z0)]+[(cx+R*math.sin(a-2*a*i/40),cz+R*math.cos(a-2*a*i/40)) for i in range(41)]
PUNTI={}
def punto(n,x0,x1,z0,z1,y):PUNTI[n]=(x0,x1,z0,z1,y)
# ---- muro con le aperture
PX=1.16;PW=1.06;ANTA=1.62;PORTE=[(-PX,'blu','blusc'),(PX,'petr','petrsc')]
FW=.7;FX=[-1.78,-.89,0,.89,1.78];FZ=(3.44,4.78);LAT=[-3.12,3.12]
buchi=[sag(x,PW,0,ANTA+PW/2+.02,PW/2-.001) for x,_,_ in PORTE]+[sag(x,FW,*FZ,.2) for x in FX]+[sag(x,.72,.75,2.05,.16) for x in LAT]+[sag(x,.72,*FZ,.2) for x in LAT]
lastra([[(-6,-.02),(6,-.02),(6,5.55),(-6,5.55)]]+buchi,0,.22,M['muro'],.012)
box(-6,6,-.05,0,0,.2,M['marc'],.01)  # zoccolo
def cornice(p,q,y0=-.055,y1=.05,m='crema'):lastra([p,q],y0,y1,M[m],.012)
# ---- porte
ANTE=[]
for x,m,ms in PORTE:
    h=PW/2;cornice(sag(x,PW+.24,0,ANTA+h+.14,h+.119),sag(x,PW,-.01,ANTA+h+.02,h-.001))
    box(x-h,x+h,.02,.12,ANTA-.02,ANTA+.05,M['crema'],.01)
    # lunetta a raggi
    lastra([arco(x,ANTA+.05,h-.02,0,math.pi)],.1,.115,M['vetro'],0)
    lastra([arco(x,ANTA+.05,h,0,math.pi),arco(x,ANTA+.05,h-.05,0,math.pi)],.03,.1,M[m],.008)
    lastra([arco(x,ANTA+.05,.15,0,math.pi)],.03,.1,M[m],.008)
    for k in range(1,6):
        a=k*math.pi/6;curva([(x+.13*math.cos(a),.07,ANTA+.05+.13*math.sin(a)),(x+(h-.03)*math.cos(a),.07,ANTA+.05+(h-.03)*math.sin(a))],M[m],.014)
    # ante
    for s in(-1,1):
        e=bpy.data.objects.new('anta',None);C.objects.link(e);e.location=(x+s*(h-.005),.1,0);ANTE.append((e,s));w=h-.012
        X=lambda a,b:(min(-s*a,-s*b),max(-s*a,-s*b))
        def B(a,b,z0,z1,y0,y1,mm,bv=.008):r=X(a,b);return box(r[0],r[1],y0,y1,z0,z1,M[mm],bv,e)
        st=.075;B(0,st,.03,ANTA-.03,-.035,.03,m);B(w-st,w,.03,ANTA-.03,-.035,.03,m)
        for z0,z1 in((.03,.16),(.56,.68),(ANTA-.13,ANTA-.03)):B(st,w-st,z0,z1,-.034,.03,m)
        B(st,w-st,.16,.56,-.008,.02,ms);B(st+.05,w-st-.05,.21,.51,-.026,.0,m,.02)
        B(st,w-st,.68,ANTA-.13,.0,.012,'vetro',0)
        for i in(1,2):z=.68+i*(ANTA-.81)/3;B(st,w-st,z-.011,z+.011,-.028,.02,m,.004)
        r=(st+w-st)/2;B(r-.011,r+.011,.68,ANTA-.13,-.028,.02,m,.004)
        k=cil(-s*(w-.037),-.065,.78,.022,.05,M['oro'],'y',24,.006,par=e)
    # stanza dietro la porta: luce calda e un pianoforte verticale
    box(x-.95,x+.95,1.9,1.95,-.02,2.6,M['stanza'],0);box(x-1,x-.95,.23,1.9,-.02,2.6,M['stanza'],0);box(x+.95,x+1,.23,1.9,-.02,2.6,M['stanza'],0);box(x-1,x+1,.23,1.95,2.5,2.6,M['stanza'],0);box(x-1,x+1,.22,1.95,-.03,0,M['legno'],0)
    box(x-.5,x+.5,1.5,1.85,0,1.02,M['nero'],.02);box(x-.5,x+.5,1.2,1.5,.56,.62,M['nero'],.01);box(x-.44,x+.44,1.22,1.36,.62,.645,M['avorio'],.003)
    for k in range(18):
        if k%7 not in(2,6):box(x-.425+k*.0475,x-.4+k*.0475,1.27,1.36,.64,.665,M['nero'],0)
    box(x-.2,x+.2,1.47,1.5,.76,.97,M['avorio'],.003)
    l=bpy.data.lights.new('int','AREA');l.energy=26;l.size=.8;l.color=(1,.68,.36);o=bpy.data.objects.new('int',l);C.objects.link(o);o.location=(x,1.0,2.4)
    box(x-.78,x+.78,-.34,0,-.02,.07,M['marc'],.015)
    punto('p'+('1' if x<0 else '2'),x-h-.12,x+h+.12,0,ANTA+h+.14,0)
# ---- insegne: una per stanza
def insegna(n,x0,x1,z0,z1,y,m):
    box(x0,x1,y-.05,y,z0,z1,M[m],.012);b=.028
    for a in((x0+.03,x1-.03,z0+.03,z0+.03+b*.5),(x0+.03,x1-.03,z1-.03-b*.5,z1-.03),(x0+.03,x0+.03+b*.5,z0+.03,z1-.03),(x1-.03-b*.5,x1-.03,z0+.03,z1-.03)):box(a[0],a[1],y-.058,y-.045,a[2],a[3],M['oro'],.002)
    punto(n,x0,x1,z0,z1,y-.05)
insegna('i1',-PX-1.06,-PX+1.06,2.33,3.02,-.05,'blusc');insegna('i2',PX-1.06,PX+1.06,2.33,3.02,-.05,'petrsc')
# ---- balcone
GY=-.85;box(-6,6,GY,0,3.13,3.2,M['crema'],.01);box(-6,6,GY-.02,GY+.06,3.07,3.2,M['crema'],.012);box(-6,6,GY-.05,GY+.06,3.03,3.075,M['crema'],.01);box(-6,6,GY-.06,GY+.06,3.2,3.25,M['ferro'],.01)
FERRO=[]
def spir(cx,cz,r,g,v,a0,n=46):return[(cx+v*r*(1-.82*i/n)*math.cos(a0+g*2*math.pi*i/n),GY,cz+r*(1-.82*i/n)*math.sin(a0+g*2*math.pi*i/n)) for i in range(n+1)]
zb,zt=3.32,3.85;mo=.44;L=[]
for k in range(-9,10):
    c=k*mo
    L+=[[(c-mo/2,GY,3.25),(c-mo/2,GY,zt)]]
    zc=(zb+zt)/2
    for v in(-1,1):
        L+=[spir(c+v*.098,zc+.11,.092,1.35,v,-math.pi/2),spir(c+v*.098,zc-.11,.092,-1.35,v,math.pi/2),spir(c+v*.165,zc,.045,1.2,-v,0)]
    L+=[[(c,GY,zb),(c,GY,zc-.075)],[(c,GY,zc+.075),(c,GY,zt)],[(c+.05*math.cos(t*math.pi/12),GY,zc+.08*math.sin(t*math.pi/12)) for t in range(25)]]
FERRO.append(curva(L,M['ferro'],.0085,res=1))
FERRO+=[box(-6,6,GY-.03,GY+.03,zt,zt+.045,M['ferro'],.01),box(-6,6,GY-.015,GY+.015,zb-.012,zb+.012,M['ferro'],.004)]
COL=[-2.33,2.33]
for x in COL+[-3.75,3.75]:
    curva([(x,GY-.02,-.1),(x,GY-.02,3.1)],M['ferro'],.032);box(x-.07,x+.07,GY-.09,GY+.05,-.1,.12,M['ferro'],.015);cil(x,GY-.02,2.55,.05,.05,M['ferro'])
    for v in(-1,1):
        q=[(x+v*(.03+.42*math.sin(t*math.pi/40)),GY,3.02-.42*(1-math.cos(math.pi/2-t*math.pi/40))) for t in range(21)]
        curva([[(x+v*(.02+.4*(1-math.cos(t*math.pi/40))),GY,2.6+.42*math.sin(t*math.pi/40)) for t in range(21)],[(x+v*.15+.085*(1-.8*i/40)*math.cos(i*.22),GY,2.96+.085*(1-.8*i/40)*math.sin(i*.22)) for i in range(41)]],M['ferro'],.011)
# ---- finestre dei maestri
def persiana(x0,x1,z0,z1,y=-.035):
    f=.05;box(x0,x0+f,y-.02,y+.02,z0,z1,M['persiana'],.006);box(x1-f,x1,y-.02,y+.02,z0,z1,M['persiana'],.006)
    for z in(z0,(z0+z1)/2-f/2,z1-f):box(x0+f,x1-f,y-.02,y+.02,z,z+f,M['persiana'],.006)
    n=int((z1-z0)/.052)
    for i in range(n):
        z=z0+f+.02+i*(z1-z0-2*f-.03)/n
        if abs(z-(z0+z1)/2)<.04:continue
        o=box(-(x1-x0)/2+f,(x1-x0)/2-f,-.02,.02,-.004,.004,M['persiana'],0);o.location=((x0+x1)/2,y+.005,z);o.rotation_euler=(.75,0,0)
for i,x in enumerate(FX+LAT):
    w=FW if i<5 else .72;cornice(sag(x,w+.15,FZ[0],FZ[1]+.08,.225),sag(x,w,FZ[0]-.01,FZ[1],.2),-.045,.04)
    lastra([sag(x,w,*FZ,.2)],.14,.15,M['vetro2'],0)
    if i<5:punto('f%d'%(i+1),x-w/2,x+w/2,FZ[0],FZ[1],.1)
    else:
        curva([(x,.1,FZ[0]),(x,.1,FZ[1])],M['crema'],.016)
        for z in(3.82,4.22,4.57):curva([(x-w/2,.1,z),(x+w/2,.1,z)],M['crema'],.012)
        for v in(-1,1):a,b=sorted((x+v*(w/2+.09),x+v*(w/2+.43)));persiana(a,b,FZ[0],FZ[1]-.1)
for x in LAT:
    box(x-.5,x+.5,.2,.24,.6,2.2,M['blusc'],0)
    cornice(sag(x,.87,.69,2.13,.18),sag(x,.72,.75,2.05,.16),-.045,.04);persiana(x-.355,x-.005,.77,1.93,.03);persiana(x+.005,x+.355,.77,1.93,.03);box(x-.5,x+.5,-.1,.02,.62,.7,M['crema'],.012)
# ---- cornicione e frontone
box(-6,6,-.16,.3,5.43,5.51,M['crema'],.02);box(-6,6,-.25,.3,5.51,5.6,M['crema'],.02)
for k in range(-30,31):box(k*.2-.045,k*.2+.045,-.13,0,5.33,5.43,M['crema'],.008)
ALTO=os.environ.get('ALTO','A')  # A: frontone ad arco; B: fascia scura piena fino in cima
if ALTO=='B':box(-6,6,-.03,.2,5.6,9,mat('fascia','#1b2440',1),0)
else:
    for a,b in((-6,-2.2),(2.2,6)):box(a,b,-.03,.2,5.6,5.8,M['blusc'],.01);box(a,b,-.07,.24,5.8,5.86,M['crema'],.012)
    def prof(d=0):  # frontone: fascia col nome, spalle che salgono in curva, tondo col giglio (d = rientro)
        n=24;R=.62-d;cz=6.68;a0=.30
        x1=R*math.cos(a0);z1=cz-R*math.sin(a0);xa=1.86-d;zs=6.3-d
        sw=[(xa-(xa-x1)*math.sin(t*math.pi/2/n),zs+(z1-zs)*(1-math.cos(t*math.pi/2/n))) for t in range(n+1)]
        tondo=[(R*math.cos(a),cz+R*math.sin(a)) for a in[-a0+(math.pi/2+a0)*t/n for t in range(n+1)]]
        dx=[(2.12-d,5.6+d),(2.12-d,zs)]+sw+tondo[1:];return dx+[(-x,z) for x,z in reversed(dx[:-1])]
    P0=prof();lastra([P0],-.06,.2,M['blusc'],.01)
    lastra([prof(-.035),prof(.05)],-.13,.21,M['crema'],.016);lastra([prof(.105),prof(.122)],-.075,-.05,M['oro'],.003)
    def spv(cx,cz,r,v,n=60):return[(cx+v*r*(1-.86*i/n)*math.cos(-math.pi/2+2.9*math.pi*i/n),-.14,cz+r*(1-.86*i/n)*math.sin(-math.pi/2+2.9*math.pi*i/n)) for i in range(n+1)]
    for v in(-1,1):
        box(min(v*2.02,v*2.24),max(v*2.02,v*2.24),-.17,.22,5.6,6.36,M['crema'],.015);box(min(v*1.98,v*2.28),max(v*1.98,v*2.28),-.21,.26,6.36,6.42,M['crema'],.015)
        cil(v*2.13,.02,6.46,.05,.08,M['crema'],seg=32,r2=.035)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=.105,location=(v*2.13,.02,6.57));o=bpy.context.object;o.data.materials.append(M['crema']);[setattr(q,'use_smooth',True) for q in o.data.polygons]
import numpy as np,cv2,potrace
im=cv2.imread(REPO+'/icons/icon-512.png').astype(int);b,g,r=im[...,0],im[...,1],im[...,2]
chiaro=(r>200)&(b>190);dorato=(r>110)&(r-b>45)&~chiaro
def traccia(ma,sc,cx,cz,y0,y1,m,par=None):
    ma=cv2.resize((ma*255).astype('uint8'),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);ma=cv2.GaussianBlur(ma,(0,0),5)>127
    bm=potrace.Bitmap(ma);bm.data=ma.copy();pl=bm.trace(turdsize=400,alphamax=1.1,opttolerance=.4);an=[]
    for c in pl:
        P=[];p=c.start_point
        for s in c.segments:
            if s.is_corner:P+=[(s.c.x,s.c.y),(s.end_point.x,s.end_point.y)]
            else:
                a=[(p.x,p.y),(s.c1.x,s.c1.y),(s.c2.x,s.c2.y),(s.end_point.x,s.end_point.y)]
                for i in range(1,9):t=i/8;P.append(tuple(sum(k*q[j] for k,q in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),a)) for j in(0,1)))
            p=s.end_point
        an.append([(cx+(u/4-256)*sc,cz-(v/4-256)*sc) for u,v in P])
    return lastra(an,y0,y1,m,.006,par)
def giglio(cx,cz,h,y,d=.05,m='avorio'):
    s=h/344;traccia(chiaro,s,cx,cz,y-d,y,M[m]);traccia(dorato,s,cx,cz,y-d,y,M['oro'])
f=bpy.data.fonts.load(REPO+'/fonts/NolaMardiGras.ttf')
def testo(t,x,z,larg,y,m='oro',prof=.022,par=None):
    """scritta centrata davvero sul suo ingombro, larga `larg`"""
    c=bpy.data.curves.new('t','FONT');c.body=t;c.font=f;c.size=1;c.extrude=prof;c.bevel_depth=.004;o=bpy.data.objects.new('t',c);C.objects.link(o);c.materials.append(M[m]);bpy.context.view_layer.update()
    b=o.bound_box;x0=min(v[0] for v in b);x1=max(v[0] for v in b);z0=min(v[1] for v in b);z1=max(v[1] for v in b);k=larg/(x1-x0)
    o.rotation_euler=(math.pi/2,0,0);o.scale=(k,k,1);o.location=(x-k*(x0+x1)/2,y,z-k*(z0+z1)/2);return k*(z1-z0)
B=ALTO=='B';giglio(0,6.78 if B else 6.72,.86 if B else .8,-.045 if B else -.075);print('nome',testo('Nola School',0,6.02 if B else 5.95,3.9 if B else 2.6,-.06 if B else -.09))
print('rep',testo('Repertorio',0,5.09,2.08,-.03,'avorio',.03));punto('rep',-1.3,1.3,4.93,5.25,-.03)
# ---- lampioni a gas
def lampada(x,z,y=-.2,e=26):
    curva([(x,0,z+.34),(x,y,z+.36),(x,y,z+.26)],M['ferro'],.011);cil(x,y,z+.24,.085,.08,M['ferro'],seg=4,bev=0,r2=.02);cil(x,y,z-.11,.05,.03,M['ferro'],seg=4,bev=0)
    for a in range(4):t=math.pi/2*a;curva([(x+.05*math.cos(t),y+.05*math.sin(t),z-.1),(x+.082*math.cos(t),y+.082*math.sin(t),z+.2)],M['ferro'],.006)
    cil(x,y,z+.03,.022,.12,M['fiamma'],seg=16,bev=0,r2=.004)
    l=bpy.data.lights.new('gas','POINT');l.energy=e;l.color=(1,.62,.28);l.shadow_soft_size=.05;o=bpy.data.objects.new('gas',l);C.objects.link(o);o.location=(x,y-.02,z+.04)
lampada(0,1.72);lampada(-2.12,1.72);lampada(2.12,1.72)
# ---- marciapiede e strada
for k in range(-6,7):box(k*1.0-.495,k*1.0+.495,-1.55,0,-.12,-.02,M['marc'],.01)
box(-6,6,-1.75,-1.56,-.16,-.015,M['marc'],.025);box(-6,6,-1.79,-1.752,-.2,-.035,M['strada'],.006);box(-8,8,-9,-1.76,-.3,-.2,M['strada'],0)
# pietre della strada
random.seed(4);v=[]
for j in range(16):
    for i in range(-15,16):
        x=i*.42+(j%2)*.21;y=-1.95-j*.26;o=box(x-.195,x+.195,y-.115,y+.115,-.22,-.165+random.uniform(-.008,.008),M['strada'],.03)
# ---- groove: batteria e contrabbasso. BAND = scelta (predefinita) | niente (strada vuota) | oggi (quella di prima) | A-H, F2 (proposte del 23/12/2026)
BAND=os.environ.get('BAND','scelta')
def basso(cx,y,z0,s,rot):
    e=bpy.data.objects.new('cb',None);C.objects.link(e)
    P=[(0,0),(.16,.01),(.29,.07),(.335,.2),(.32,.36),(.25,.45),(.215,.5),(.21,.56),(.225,.62),(.26,.68),(.265,.78),(.23,.9),(.15,.985),(.06,1.03),(.035,1.08)]
    pts=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(8):
            t=k/8;pts.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in(0,1)))
    pts.append(P[-1]);an=pts+[(-a,b) for a,b in reversed(pts[1:])]
    lastra([an],-.08,.1,M['legno'],.03,e);box(-.027,.027,-.11,-.05,1.0,1.78,M['nero'],.012,e);box(-.024,.024,-.12,-.09,.62,1.05,M['nero'],.008,e)
    box(-.03,.03,-.1,-.03,1.76,1.9,M['legno'],.012,e);cil(0,-.06,1.93,.05,.07,M['legno'],'x',32,.01,par=e)
    for v in(-1,1):
        for z in(1.8,1.86):cil(v*.06,-.06,z,.012,.06,M['oro'],'x',16,.003,par=e)
        curva([(v*(.115+.03*math.sin(t/20*2*math.pi)),-.083,.46+.16*t/20) for t in range(21)],M['nero'],.009,par=e)
    box(-.09,.09,-.14,-.08,.5,.53,M['avorio'],.006,e);box(-.035,.035,-.125,-.085,.16,.4,M['nero'],.01,e)
    curva([[(k*.012-.018,-.145,.38),(k*.016-.024,-.15,.53),(k*.009-.0135,-.118,1.76)] for k in range(4)],M['cromo'],.0022,par=e,res=1)
    e.scale=(s,)*3;e.location=(cx,y,z0);e.rotation_euler=(-.1,rot,0);return e
def tamburo(K,loc,r,h,rot=(0,0,0),m='fusto',tir=8):
    e=bpy.data.objects.new('t',None);C.objects.link(e);e.parent=K;e.location=loc;e.rotation_euler=rot
    cil(0,0,0,r,h,M[m],'z',96,.002,par=e)
    for v in(-1,1):
        cil(0,0,v*(h/2-.012),r+.012,.03,M['cromo'],'z',96,.006,par=e);cil(0,0,v*(h/2+.003),r-.003,.012,M['pelle'],'z',96,0,par=e)
    for k in range(tir):
        a=k*2*math.pi/tir+.39;x,y=(r+.012)*math.cos(a),(r+.012)*math.sin(a);curva([(x,y,-h/2+.02),(x,y,h/2-.02)],M['cromo'],.005,par=e);box(x-.012,x+.012,y-.012,y+.012,-.035,.035,M['cromo'],.004,e)
    return e
def disco(K,x,y,z,r,rot,base=None,doppio=False):
    """piatto con la sua asta: la base puo' stare altrove (asta a giraffa)"""
    e=bpy.data.objects.new('p',None);C.objects.link(e);e.parent=K;e.location=(x,y,z);e.rotation_euler=rot
    cil(0,0,0,r,.028,M['ottone'],seg=128,bev=0,r2=.035,par=e);cil(0,0,.022,.036,.026,M['ottone'],seg=48,r2=.02,par=e);cil(0,0,.05,.009,.05,M['cromo'],seg=16,par=e)
    if doppio:q=cil(0,0,-.035,r,.028,M['ottone'],seg=128,bev=0,r2=.035,par=e);q.rotation_euler=(math.pi,0,0)
    bx,by=base or (x,y);zg=z-.2 if base else z
    curva([(bx,by,-.12),(bx,by,zg)],M['cromo'],.012,par=K)
    if base:curva([(bx,by,zg),(x,y,z)],M['cromo'],.009,par=K);cil(bx,by,zg,.02,.04,M['cromo'],seg=20,par=K)
    for k in range(3):a=k*2.09+.5;curva([(bx,by,.12),(bx+.17*math.cos(a),by+.17*math.sin(a),-.16)],M['cromo'],.009,par=K)
def batteria(kx,ky,giro=0,s=1):
    """compatta come una vera: tutto tocca o si sovrappone alla grancassa"""
    K=bpy.data.objects.new('kit',None);C.objects.link(K)
    tamburo(K,(0,0,.305),.46,.38,(math.pi/2,0,0),tir=10);testo('Groove',0,.305,.74,-.205,'blusc',.004);C.objects[-1].parent=K
    for v in(-1,1):curva([(v*.3,-.1,.02),(v*.47,-.2,-.16)],M['cromo'],.012,par=K)      # speroni
    tamburo(K,(-.19,.02,.885),.165,.18,(-.1,.09,0));tamburo(K,(.2,.02,.89),.182,.19,(-.1,-.09,0))
    cil(0,.04,.8,.022,.12,M['cromo'],seg=24,par=K);curva([(-.1,.04,.86),(.1,.04,.86)],M['cromo'],.014,par=K)
    tamburo(K,(.6,.14,.2),.235,.4)
    for a in(-2.3,-.75,1.2):x,y=.6+.25*math.cos(a),.14+.25*math.sin(a);curva([(x,y,.3),(x,y,-.17)],M['cromo'],.01,par=K)
    tamburo(K,(-.55,.16,.44),.19,.13,(-.06,0,0),'cromo')
    curva([(-.55,.16,.38),(-.55,.16,.08)],M['cromo'],.014,par=K)
    for k in range(3):a=k*2.09+.9;curva([(-.55,.16,.12),(-.55+.2*math.cos(a),.16+.2*math.sin(a),-.16)],M['cromo'],.009,par=K);curva([(-.55,.16,.3),(-.55+.17*math.cos(a),.16+.17*math.sin(a),.38)],M['cromo'],.008,par=K)
    disco(K,-.83,.1,.68,.19,(.03,0,0),doppio=True)
    disco(K,-.47,.2,1.17,.25,(.2,.16,0),(-.62,.42));disco(K,.53,.2,1.12,.3,(.2,-.18,0),(.72,.42))
    K.location=(kx,ky,.035);K.rotation_euler=(0,0,giro);K.scale=(s,)*3;return K
def tappeto(x0,x1,y0,y1):
    T=mat('tap','#6b1f2e',.95,noise=.18,bump=.5,scale=9);T2=mat('tap2','#243058',.95,noise=.15,bump=.5,scale=9);O=mat('tapo','#c99a4a',.9,noise=.1,scale=9)
    for d,m,h in((0,T,.03),(.07,O,.0315),(.095,T2,.033),(.2,O,.0345),(.215,T,.036)):box(x0+d,x1-d,y0+d*1.3,y1-d*1.3,-.185,-.165+h,m,.004)
    for y,v in((x0,-1),(x1,1)):curva([[(y,y0+.03+k*.03,-.145),(y+v*.06,y0+.03+k*.03,-.155)] for k in range(int((y1-y0-.04)/.03))],M['avorio'],.006,res=1)
def reggi(bx,by):
    for v in(-1,1):curva([(bx,by+.2,.42),(bx+v*.27,by+.02,.3),(bx+v*.29,by-.12,.3)],M['ferro'],.014);curva([(bx,by+.2,.45),(bx+v*.3,by+.12,-.14)],M['ferro'],.014)
    curva([(bx,by+.2,.45),(bx,by+.5,-.14)],M['ferro'],.014)
def sgabello(x,y,h=.62):
    cil(x,y,h,.17,.05,M['legno'],bev=.015);cil(x,y,h+.035,.155,.04,M['nero'],bev=.018)
    for k in range(4):a=k*math.pi/2+.6;curva([(x+.11*math.cos(a),y+.11*math.sin(a),h),(x+.2*math.cos(a),y+.2*math.sin(a),-.15)],M['legno'],.016)
    curva([(x+.165*math.cos(t*math.pi/12),y+.165*math.sin(t*math.pi/12),.18) for t in range(24)],M['cromo'],.009,cyc=True)
if BAND=='oggi':
    G=bpy.data.objects.new('kit',None);C.objects.link(G)
    def tamb(x,y,z,r,h,asse='z',m='fusto'):
        cil(x,y,z,r,h,M[m],asse,96,.002,par=G)
        for s in(-1,1):
            d=s*(h/2-.012);q=(x,y,z+d) if asse=='z' else (x,y+d,z);cil(*q,r+.012,.034,M['cromo'],asse,96,.006,par=G);q=(x,y,z+s*(h/2+.004)) if asse=='z' else (x,y+s*(h/2+.004),z);cil(*q,r-.004,.012,M['pelle'],asse,96,0,par=G)
        for k in range(8):
            a=k*math.pi/4+.39
            if asse=='z':curva([(x+(r+.02)*math.cos(a),y+(r+.02)*math.sin(a),z-h/2),(x+(r+.02)*math.cos(a),y+(r+.02)*math.sin(a),z+h/2)],M['cromo'],.006,par=G)
    def piatto(x,y,z,r,inc=.12):
        o=cil(x,y,z,r,.03,M['ottone'],seg=96,bev=0,r2=.03,par=G);o.rotation_euler=(inc,inc*.6,0);cil(x,y,z+.02,.035,.03,M['ottone'],seg=32,par=G);curva([(x,y,-.17),(x,y,z+.05)],M['cromo'],.01,par=G)
        for k in range(3):a=k*2.09+.5;curva([(x,y,.1),(x+.2*math.cos(a),y+.2*math.sin(a),-.16)],M['cromo'],.008,par=G)
    KX,KY=0,-3.35;R0=.47
    tamb(KX,KY,.31,R0,.36,'y');testo('Groove',KX,.31,.76,KY-.195,'blusc',.004)
    tamb(KX-.24,KY+.02,.93,.17,.2);tamb(KX+.24,KY+.02,.93,.18,.21);tamb(KX+.76,KY-.02,.18,.235,.4);tamb(KX-.74,KY-.08,.34,.2,.14,m='cromo')
    curva([(KX,KY+.05,.7),(KX,KY+.05,.98)],M['cromo'],.014);curva([(KX-.2,KY+.05,.93),(KX+.2,KY+.05,.93)],M['cromo'],.012)
    for a in range(3):
        t=a*2.09+.5;curva([(KX+.76+.245*math.cos(t),KY-.02+.245*math.sin(t),.22),(KX+.76+.255*math.cos(t),KY-.02+.255*math.sin(t),-.17)],M['cromo'],.009);curva([(KX-.74,KY-.08,.24),(KX-.74+.2*math.cos(t),KY-.08+.2*math.sin(t),-.16)],M['cromo'],.009)
    piatto(KX-1.06,KY+.05,.66,.2,.03);piatto(KX+.78,KY+.28,1.1,.28,-.16);piatto(KX-.72,KY+.3,1.13,.25,-.2)
    # contrabbasso
    BX,BY=1.62,-3.2
    basso(BX,BY,-.08,.92,-.1)
    curva([(BX+.02,BY-.02,-.17),(BX+.02,BY-.02,-.05)],M['cromo'],.012)  # puntale
    # reggicontrabbasso
    for v in(-1,1):curva([(BX+.03,BY+.2,.42),(BX+v*.27,BY+.02,.3),(BX+v*.29,BY-.12,.3)],M['ferro'],.014);curva([(BX+.03,BY+.2,.45),(BX+v*.3,BY+.12,-.17)],M['ferro'],.014)
    curva([(BX+.03,BY+.2,.45),(BX+.03,BY+.5,-.17)],M['ferro'],.014)
    punto('kit',KX-1.3,KX+1.1,-.2,1.2,KY);punto('cb',BX-.36,BX+.42,-.17,1.72,BY)
elif BAND=='A':   # affiancati sul tappeto
    tappeto(-1.62,1.72,-4.0,-2.72);batteria(-.36,-3.38);basso(.99,-3.5,-.05,.98,-.05);reggi(1.01,-3.5);curva([(.99,-3.5,-.14),(.99,-3.5,0)],M['cromo'],.012)
elif BAND=='B':   # contrabbasso coricato davanti, come in una pausa
    tappeto(-1.75,1.8,-4.25,-2.75);batteria(-.55,-3.3)
    e=basso(-.02,-3.98,.165,.95,0);e.rotation_euler=(0,math.radians(86),0);e.location=(.02,-3.98,.17)
elif BAND=='C':   # contrabbasso inclinato verso la batteria, appoggiato allo sgabello
    tappeto(-1.6,1.75,-4.1,-2.72);batteria(-.42,-3.35);sgabello(.93,-3.2)
    e=basso(1.17,-3.72,-.08,.98,0);e.rotation_euler=(-.16,-.2,.12)
elif BAND=='D':   # si guardano: batteria di tre quarti, contrabbasso girato verso di lei
    tappeto(-1.62,1.75,-4.1,-2.65);batteria(-.42,-3.38,.42)
    e=basso(1.02,-3.55,-.06,.98,0);e.rotation_euler=(-.08,-.04,-.5);reggi(1.04,-3.47)
# ---- seconda serie di proposte (23/12/2026): misure vere in metri per SC; cassa da 22", contrabbasso 4/4 alto circa 1,85 m
SC=1.3;FL=-.135;FONTG=os.environ.get('FONTG',REPO+'/fonts/LeckerliOne.ttf')
def lucido(n,a,b,sc=(9,9,1.2)):
    """legno con la venatura verticale"""
    m=mat(n,a,.32,coat=.6);nt=m.node_tree;p=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexCoord');k=nt.nodes.new('ShaderNodeMapping');k.inputs['Scale'].default_value=sc;z=nt.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=3;z.inputs['Detail'].default_value=6
    r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=srgb(b);r.color_ramp.elements[1].color=srgb(a)
    nt.links.new(t.outputs['Object'],k.inputs['Vector']);nt.links.new(k.outputs['Vector'],z.inputs['Vector']);nt.links.new(z.outputs['Fac'],r.inputs['Fac']);nt.links.new(r.outputs['Color'],p.inputs['Base Color']);return m
def rastremata(e,z0,z1,w0,w1,ya,yb,m,bev=.006):  # sezione che si stringe: ya/yb = (davanti, dietro) in basso e in alto
    v=[(-w0,ya[0],z0),(w0,ya[0],z0),(w0,ya[1],z0),(-w0,ya[1],z0),(-w1,yb[0],z1),(w1,yb[0],z1),(w1,yb[1],z1),(-w1,yb[1],z1)];me=bpy.data.meshes.new('r');me.from_pydata(v,[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]);me.update();me.validate();o=ob('r',me,m,e)
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;return o
def basso2(x,y,giro,lato=0,dietro=-.1):
    e=bpy.data.objects.new('cb',None);C.objects.link(e);top=lucido('tavola','#c0692a','#8a3f16');fas=lucido('fasce','#7c3716','#4f1f0d')
    P=[(0,0),(.15,.004),(.27,.05),(.328,.17),(.325,.32),(.265,.43),(.205,.485),(.19,.55),(.2,.61),(.24,.675),(.258,.76),(.235,.87),(.165,.955),(.085,1.005),(.045,1.05)];pts=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(8):t=k/8;pts.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in(0,1)))
    pts.append(P[-1]);an=pts+[(-a,b) for a,b in reversed(pts[1:])];cz=.5;rid=lambda q,s:[(a*s,cz+(b-cz)*(1-(1-s)*.62)) for a,b in q]
    lastra([rid(an,.965)],-.085,.095,fas,.004,e);lastra([an],-.102,-.082,top,.009,e);lastra([an],.09,.108,fas,.009,e)
    # tavola bombata
    v=[];f=[];N=len(an);R=[1-.012,.96,.9,.8,.65,.45,.22]
    for s_ in R:v+=[(a,-.1-.052*(1-((s_-.0)/.988)**2.2),b) for a,b in [(a*s_,cz+(b-cz)*s_) for a,b in an]]
    v.append((0,-.152,cz))
    for r in range(len(R)-1):f+=[(r*N+k,r*N+(k+1)%N,(r+1)*N+(k+1)%N,(r+1)*N+k) for k in range(N)]
    f+=[((len(R)-1)*N+k,(len(R)-1)*N+(k+1)%N,len(R)*N) for k in range(N)];me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);me.update();[setattr(q,'use_smooth',True) for q in me.polygons];ob('t',me,top,e)
    curva([(a*.95,-.104-.052*(1-(.95/.988)**2.2),cz+(b-cz)*.95) for a,b in an],M['nero'],.0028,cyc=True,par=e)
    for v_ in(-1,1):
        q=[(v_*(.135+.028*math.sin((t/20-.5)*2*math.pi*.95)),-.139,.41+.2*t/20) for t in range(21)];curva(q,M['nero'],.0075,par=e)
        for d,z in((q[0],.0),(q[-1],.0)):cil(d[0]-v_*.012*(1 if d is q[0] else -1),-.134,d[2],.014,.014,M['nero'],'y',24,.002,par=e)
    lastra([[(-.085,0),(-.055,0),(-.03,.03),(.03,.03),(.055,0),(.085,0),(.075,.05),(.05,.105),(-.05,.105),(-.075,.05)]],-.009,.009,M['avorio'],.003,e);pz=C.objects[-1];pz.rotation_euler=(math.pi,0,0);pz.location=(0,-.148,.55)
    rastremata(e,.1,.4,.024,.045,(-.165,-.15),(-.2,-.18),M['nero'])
    rastremata(e,.66,1.47,.045,.024,(-.205,-.18),(-.118,-.098),M['nero'])                          # tastiera
    rastremata(e,1.0,1.47,.036,.025,(-.16,-.03),(-.1,-.045),fas,.012);rastremata(e,1.46,1.64,.034,.024,(-.112,-.03),(-.1,-.03),fas,.01)
    cil(0,-.075,1.675,.05,.062,fas,'x',48,.012,par=e);cil(0,-.075,1.675,.026,.092,fas,'x',32,.008,par=e)
    for v_ in(-1,1):
        for z in(1.52,1.58):cil(v_*.062,-.065,z,.007,.07,M['oro'],'x',16,.002,par=e);cil(v_*.1,-.065,z,.02,.008,M['oro'],'x',24,.002,par=e)
    curva([[(k*.017-.0255,-.203,.395),(k*.026-.039,-.262,.55),(k*.0105-.0158,-.124,1.47)] for k in range(4)],M['cromo'],.0026,par=e,res=1)
    curva([(0,0,.02),(0,0,-.12)],M['cromo'],.009,par=e);cil(0,0,-.115,.014,.02,M['nero'],par=e)
    k=1.06*SC;e.scale=(k,)*3;e.rotation_euler=(dietro,lato,giro);e.location=(x,y,FL+.12*k)
    # reggi: tre piedi dietro, dalla vita a terra
    c,n=math.cos(giro),math.sin(giro);w=lambda a,b,z:(x+a*c-b*n,y+a*n+b*c,z);h=FL+.62*k
    for a,b in((-.3,.1),(.3,.1),(0,.55)):curva([w(0,.3,h),w(a*k,b*k,FL)],M['ferro'],.015)
    for a in(-1,1):curva([w(0,.3,h-.06),w(a*.24*k,.17*k,h-.1),w(a*.26*k,-.02,h-.1)],M['ferro'],.013)
    return e
def batteria2(x,y,giro):
    K=bpy.data.objects.new('kit',None);C.objects.link(K);cr=M['cromo']
    tamburo(K,(0,0,.285),.28,.37,(math.pi/2,0,0),tir=10)
    if FONTG:
        global f;f=bpy.data.fonts.load(FONTG)
    testo('Groove',0,float(os.environ.get('GZ','.285')),float(os.environ.get('GW','.48')),-.2,'blusc',.003);C.objects[-1].parent=K
    for v in(-1,1):curva([(v*.2,-.1,.12),(v*.33,-.2,.0)],cr,.008,par=K)
    tamburo(K,(-.168,.03,.7),.155,.19,(-.13,.1,0));tamburo(K,(.178,.03,.71),.168,.21,(-.13,-.1,0));curva([(0,.04,.55),(0,.04,.72)],cr,.013,par=K);curva([(-.09,.04,.69),(.09,.04,.69)],cr,.01,par=K)
    tamburo(K,(.48,.17,.38),.205,.4)
    for a in(-2.3,-.75,1.2):p,q=.48+.217*math.cos(a),.17+.217*math.sin(a);curva([(p,q,.5),(p,q,0)],cr,.007,par=K)
    tamburo(K,(-.45,.22,.6),.178,.14,(-.07,0,0),'cromo');curva([(-.45,.22,.53),(-.45,.22,.2)],cr,.011,par=K)
    for k in range(3):a=k*2.09+.9;curva([(-.45,.22,.26),(-.45+.21*math.cos(a),.22+.21*math.sin(a),0)],cr,.007,par=K);curva([(-.45,.22,.42),(-.45+.16*math.cos(a),.22+.16*math.sin(a),.53)],cr,.007,par=K)
    def asta(px,py,z,r,rot,base=None,due=False):
        e=bpy.data.objects.new('p',None);C.objects.link(e);e.parent=K;e.location=(px,py,z);e.rotation_euler=rot
        cil(0,0,0,r,.022,M['ottone'],seg=128,bev=0,r2=.03,par=e);cil(0,0,.017,.03,.02,M['ottone'],seg=48,r2=.016,par=e);cil(0,0,.04,.007,.04,cr,seg=16,par=e)
        if due:q=cil(0,0,-.03,r,.022,M['ottone'],seg=128,bev=0,r2=.03,par=e);q.rotation_euler=(math.pi,0,0)
        bx,by=base or(px,py);zg=z-.16 if base else z;curva([(bx,by,.1),(bx,by,zg)],cr,.009,par=K);cil(bx,by,.55,.014,.05,cr,seg=20,par=K)
        if base:curva([(bx,by,zg),(px,py,z)],cr,.007,par=K);cil(bx,by,zg,.016,.035,cr,seg=20,par=K)
        for k in range(3):a=k*2.09+.5;curva([(bx,by,.24),(bx+.2*math.cos(a),by+.2*math.sin(a),0)],cr,.007,par=K)
    asta(-.74,.12,.86,.18,(.03,0,0),due=True);asta(-.42,.24,1.17,.21,(.2,.14,0),(-.56,.44));asta(.46,.22,1.1,.255,(.22,-.16,0),(.64,.44))
    K.scale=(SC,)*3;K.rotation_euler=(0,0,giro);K.location=(x,y,FL);return K
if BAND=='E':tappeto(-1.75,1.8,-4.25,-2.55);batteria2(-.48,-3.35,.5);basso2(.95,-3.4,-.88)
elif BAND=='F':tappeto(-1.75,1.75,-4.35,-2.5);batteria2(-.42,-3.2,.42);basso2(.66,-3.75,-.95,-.05)
elif BAND=='scelta':   # scelta da Paolo il 23/12/2026
    tappeto(-1.75,1.75,-4.35,-2.5);batteria2(-.42,-3.2,.42);basso2(.7,-3.75,-.72,.1,-.17)
elif BAND=='F2':tappeto(-1.75,1.75,-4.35,-2.5);batteria2(-.42,-3.2,.42);basso2(.86,-3.75,-.7,-.11,-.17)
elif BAND=='G':tappeto(-1.75,1.75,-4.25,-2.55);batteria2(.52,-3.3,-.45);basso2(-.86,-3.5,.88)
elif BAND=='H':
    FL=-.165;batteria2(-.45,-3.35,.55);basso2(.88,-3.5,-.85,.05);sgabello(1.5,-3.1,.78)
if BAND!='oggi':punto('kit',-1.3,1.1,-.2,1.2,-3.35);punto('cb',1.26,2.04,-.17,1.72,-3.2)
# felci appese
def felce(x,z,r=.2,y=GY+.12):
    random.seed(int(x*100));cil(x,y,z,.09,.12,M['ferro'],r2=.11,seg=32);curva([(x,y,z),(x,y,3.15)],M['ferro'],.004)
    for k in range(46):
        a=random.uniform(0,6.28);l=random.uniform(.6,1.25)*r;up=random.uniform(.3,1.1);P=[(x+math.cos(a)*l*t,y+math.sin(a)*l*t,z+.05+r*(up*t*1.3-1.75*t*t)) for t in[i/9 for i in range(10)]]
        vs=[];fs=[]
        for i in range(1,10):
            for v in(-1,1):
                p=Vector(P[i]);d=(Vector(P[i])-Vector(P[i-1])).normalized();n=Vector((-math.sin(a),math.cos(a),0))*v;q=.055*(1-.75*i/10)*(r/.2);b=len(vs);vs+=[p-d*.006,p+n*q+d*q*.5,p+d*.009];fs.append((b,b+1,b+2))
        me=bpy.data.meshes.new('f');me.from_pydata(vs,[],fs);ob('f',me,M['foglia'])
for x in(-3.1,3.1):felce(x,2.6,.27)
# ---- luce: tramonto viola, sole basso rosato
wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;bg=wd.node_tree.nodes['Background'];bg.inputs[0].default_value=srgb('#8f83d6');bg.inputs[1].default_value=.62
def area(loc,to,size,e,col):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
# LUCE: tramonto (predefinita), mattino, pomeriggio, notte. Il cielo è trasparente: lo disegna la pagina
LUCE=os.environ.get('LUCE','tramonto')
#         cielo            forza  sole: da dove, misura, forza, colore            riempimento          lampioni vetri  esposizione
LUCI=dict(tramonto=('#8f83d6',.62,(-7,-9,9.5),2.2,1500,(1,.7,.56),240,(.62,.6,1),1,1,.35),
 mattino=('#b9cdf2',.85,(-11,-9,6.5),1.6,2500,(1,.72,.45),200,(.75,.85,1),0,.12,.25),
 pomeriggio=('#a9c8f5',1.0,(6,-9,8.4),1.0,2700,(1,.95,.86),220,(.8,.9,1),0,.04,.3),
 notte=('#33479c',.5,(6,-10,12),2.5,900,(.5,.64,1),120,(.45,.55,1),1.5,1.35,.4))
q=LUCI[LUCE];bg.inputs[0].default_value=srgb(q[0]);bg.inputs[1].default_value=q[1]
area(q[2],(0,0,2.4),q[3],q[4],q[5]);area((6,-12,4),(0,0,2),5,q[6],q[7])
if LUCE=='notte':area((0,-2.6,5.0),(0,0,6.3),1.6,42,(1,.74,.45));area((-1.5,-8,5),(0,-3.4,.3),1.2,170,(1,.72,.45))  # faretto sull'insegna, lampione sulla band
for l in bpy.data.lights:
    if l.name.startswith('gas'):l.energy*=q[8]
    if l.name.startswith('int'):l.energy*=max(q[9],.35)
for n in('vetro','vetro2','stanza'):
    b=M[n].node_tree.nodes['Principled BSDF'];b.inputs['Emission Strength'].default_value*=q[9]
    if q[9]<.5 and n!='stanza':b.inputs['Base Color'].default_value=srgb('#5d7f9c' if LUCE=='pomeriggio' else '#8c8f98');b.inputs['Roughness'].default_value=.12
if not q[8]:M['fiamma'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.6
# ---- camera
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);C.objects.link(cam);S.camera=cam;cam.location=(0,-D,CZ);cam.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/W;c.shift_y=((ZT-H/2)-CZ)/W
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.cycles.sample_clamp_indirect=4;S.render.threads_mode='AUTO'
S.render.resolution_x=RW;S.render.resolution_y=round(RW*H/W);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=q[10];S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';S.render.image_settings.file_format='PNG'
bpy.context.view_layer.update()
def qq(p):v=w2c(S,cam,Vector(p));return v.x*100,(1-v.y)*100
json.dump({k:[round(z,3) for z in(*qq((x0,y,z1)),*(lambda a,b:(b[0]-a[0],b[1]-a[1]))(qq((x0,y,z1)),qq((x1,y,z0))))] for k,(x0,x1,z0,z1,y) in PUNTI.items()},open(OUT+'/punti.json','w'))
def fai(n):S.render.filepath=f'{OUT}/{n}.png';bpy.ops.render.render(write_still=True)
if 'base' in COSA:fai('base')
if 'strada' in COSA:   # solo la zona della band (BAND=niente: la strada vuota che copre la band finché non entra)
    S.render.use_border=True;S.render.border_min_x=.16;S.render.border_max_x=.86;S.render.border_min_y=0;S.render.border_max_y=.5;fai('strada');S.render.use_border=False
if 'cassa' in COSA:   # solo il cerchio della grancassa, per provare le scritte
    a=[qq(C.objects['kit'].matrix_world@Vector((u*.3,-.2,.285+v*.3))) for u in(-1,1) for v in(-1,1)] if 'kit' in C.objects else [];S.render.use_border=True;S.render.border_min_x=min(p[0] for p in a)/100;S.render.border_max_x=max(p[0] for p in a)/100;S.render.border_min_y=1-max(p[1] for p in a)/100;S.render.border_max_y=1-min(p[1] for p in a)/100;fai('cassa');S.render.use_border=False
if 'alto' in COSA:
    S.render.use_border=True;S.render.border_min_x=0;S.render.border_max_x=1;S.render.border_max_y=1;S.render.border_min_y=.76;fai('alto');S.render.use_border=False
if 'scritta' in COSA:
    S.render.use_border=True;S.render.border_min_x=.25;S.render.border_max_x=.75;S.render.border_max_y=.775;S.render.border_min_y=.715;fai('scritta');S.render.use_border=False
if 'apre' in COSA:
    # solo la fascia delle porte
    P=json.load(open(OUT+'/punti.json'));a,b=P['p1'],P['p2'];S.render.use_border=True;S.render.use_crop_to_border=False
    S.render.border_min_x=a[0]/100-.01;S.render.border_max_x=(b[0]+b[2])/100+.01;S.render.border_min_y=1-(a[1]+a[3])/100-.03;S.render.border_max_y=1-a[1]/100+.01
    for i,g in enumerate((10,24,42,60,76,88)):
        for e,s in ANTE:e.rotation_euler=(0,0,s*math.radians(-g))
        fai(f'apre{i+1}')
    for e,s in ANTE:e.rotation_euler=(0,0,0)
    S.render.use_border=False
if 'ferro' in COSA:
    k=set(o.name for o in FERRO)
    for o in C.objects:
        if o.type in('MESH','CURVE','FONT') and o.name not in k:o.visible_camera=False
    S.render.film_transparent=True;fai('ferro')

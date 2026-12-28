# oggetti aggiunti alla stanza (COSA3 = es. gatto-jazz-1)
import os as _o
TIPO,STILE,POSA=_o.environ['COSA3'].split('-');JZ=STILE=='jazz'
FL=bpy.data.fonts.load(REPO+'/fonts/LeckerliOne.ttf')
def nm(n,*a,**k):M[n]=mat(n,*a,**k);return M[n]
nm('pelo','#33313c',.75,noise=.12,scale=9);nm('bianco','#f4ead9',.8);nm('rosa','#d98a86',.6);nm('saxo','#e8ad3e',.24,1);nm('tweed','#c0904c',.8,noise=.22,scale=60);nm('bordo','#4a2415',.45,coat=.4);nm('felpa','#1d6a78',.95);nm('chit','#d5842c',.25,coat=1,noise=.12,scale=3);nm('fianco','#6a2c14',.3,coat=1);nm('manico','#2c1710',.4);nm('scuro','#07070a',.5);nm('ado','#fff3dc',.6);nm('etR','#b23c22',.55);nm('etB','#2c4796',.55);nm('fascia','#8a2432',.7)
def vuoto(loc,rot=(0,0,0),k=1,par=None):
    e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=loc;e.rotation_euler=rot;e.scale=(k,k,k);e.parent=par;return e
def ell(c,r,m,par,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=1,location=(0,0,0));o=bpy.context.object;o.scale=r;o.location=c;o.rotation_euler=rot;o.data.materials.append(m);o.parent=par
    for p in o.data.polygons:p.use_smooth=True
    return o
def tub(P,m,par,cap=True):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=8;c.use_fill_caps=cap;c.resolution_u=14
    s=c.splines.new('BEZIER');s.bezier_points.add(len(P)-1)
    for b,p in zip(s.bezier_points,P):b.co=p[:3];b.radius=p[3];b.handle_left_type=b.handle_right_type='AUTO'
    s.use_smooth=True;o=bpy.data.objects.new('t',c);C.objects.link(o);c.materials.append(m);o.parent=par;return o

import numpy as np
nm('lacca','#f0b548',.24,.86,coat=.7);nm('chiave','#ffdf94',.22,.85);nm('fondo','#6b3f0c',.35,1);nm('ebano','#0d0c10',.18,coat=1);nm('perla','#fbf5e6',.12,coat=1);nm('sughero','#c79a63',.85);nm('tasti','#1d110c',.4,coat=.3);nm('acero','#6f3417',.28,coat=1,noise=.18,scale=5);nm('filetto','#f2e3c0',.4);nm('tarta','#3b130c',.15,coat=1,noise=.5,scale=30);nm('osso','#f5ecd6',.4);nm('corda','#e9e4d8',.25,1)
def spezza(P,n):
    P=np.array(P,float);k=len(P);R=[]
    for i in range(n+1):
        t=i/n*(k-1);j=min(int(t),k-2);u=t-j;p0=P[max(j-1,0)];p1=P[j];p2=P[j+1];p3=P[min(j+2,k-1)];R.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    return np.array(R)
def tubo(P,m,par,n=90,seg=40,tappi=False):
    """tubo conico liscio; restituisce la funzione che dà punto, direzione e raggio lungo il tubo"""
    Q=spezza(P,n);T=np.gradient(Q[:,:3],axis=0);T/=np.linalg.norm(T,axis=1)[:,None];U=np.zeros_like(T);u=np.cross(T[0],(0,1,.001));u/=np.linalg.norm(u);V=[]
    for i in range(n+1):
        u=u-T[i]*u.dot(T[i]);u/=np.linalg.norm(u);U[i]=u;w=np.cross(T[i],u)
        V+=[tuple(Q[i,:3]+Q[i,3]*(math.cos(a)*u+math.sin(a)*w)) for a in[2*math.pi*k/seg for k in range(seg)]]
    F=[(i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k) for i in range(n) for k in range(seg)]
    if tappi:F+=[tuple(range(seg))[::-1],tuple(range(n*seg,(n+1)*seg))]
    me=bpy.data.meshes.new('tubo');me.from_pydata(V,[],F);me.update()
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    ob('tubo',me,m,par)
    def at(t):i=min(int(round(t*n)),n);return Q[i,:3],T[i],Q[i,3]
    return at
def anello(c,d,R_,sp,m,par,schiaccia=1):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=sp,major_segments=48,minor_segments=12,location=(0,0,0));o=bpy.context.object;o.data.materials.append(m);o.parent=par;o.location=c;o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler();o.scale=(1,1,schiaccia)
    for p in o.data.polygons:p.use_smooth=True
    return o
def disco(c,d,R_,h,m,par,bev=.002):
    o=cil(0,0,0,R_,h,m,'z',40,bev,par=par);o.location=c;o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler();return o
def sax(par,s=1):
    L=M['lacca'];K=M['chiave'];F_=np.array((0,-1,0.))
    # bocchino, legatura, sughero, collo
    tubo([(0,.034,.458,.0075),(0,.012,.468,.0115),(0,-.018,.476,.0135),(0,-.034,.477,.0135)],M['ebano'],par,30,28,True)
    for y in(-.008,-.022):anello((0,y,.4735),(0,-1,.12),.0135,.0022,K,par)
    tubo([(0,-.032,.477,.0098),(0,-.05,.476,.0104)],M['sughero'],par,8,28)
    n=tubo([(0,-.046,.477,.0108),(0,-.075,.476,.0122),(-.002,-.1,.462,.0138),(-.006,-.114,.435,.0152),(-.009,-.118,.41,.0165)],L,par,40,32);anello((0,-.047,.477),(0,-1,0),.0112,.002,K,par);anello((-.0085,-.1175,.413),(-.1,-.1,-1),.0185,.0045,K,par,1.4)
    curva([(0,-.06,.494),(-.001,-.09,.489),(-.004,-.121,.462),(-.007,-.134,.43)],K,.0026,par=par);disco((-.001,-.083,.49),(0,-.35,1),.0065,.004,K,par)
    # corpo dritto, culatta e campana
    b=tubo([(-.009,-.118,.415,.0168),(-.022,-.12,.32,.0205),(-.037,-.122,.21,.0255),(-.05,-.124,.11,.0305),(-.061,-.126,.05,.0335),(-.088,-.13,.004,.0362),(-.135,-.137,-.014,.0385),(-.182,-.145,.008,.0405),(-.206,-.152,.06,.043),(-.214,-.16,.13,.0475),(-.22,-.17,.185,.056),(-.226,-.181,.222,.07),(-.231,-.19,.243,.0905),(-.233,-.193,.25,.104)],L,par,150,48)
    c,d,R_=b(1);anello(c,d,R_,.0042,K,par);c2,d2,r2=b(.93);disco(c2,d2,r2*.96,.002,M['fondo'],par,0)
    for t in(.365,.6):c,d,R_=b(t);anello(c,d,R_+.0005,.0042,K,par,1.6)
    c,d,R_=b(.76);anello(c,d,R_+.0003,.0022,K,par)
    # anello che tiene insieme corpo e campana
    p=b(.2)[0];q=b(.78)[0];mz=(p+q)/2;anello(tuple(mz+F_*.012),(0,-1,0),.017,.0035,K,par)
    for a,e in((p,mz+(.017,0,0)),(q,mz-(.017,0,0))):curva([tuple(a+F_*.012),tuple(e+F_*.012)],K,.0038,par=par)
    # chiavi sul davanti: coppe e madreperle
    for i,t in enumerate((.035,.075,.112,.15,.195,.24,.285)):
        c,d,R_=b(t);w=c+F_*(R_+.005);disco(tuple(w),(0,-1,.06),R_*.74,.006,K,par);disco(tuple(w+F_*.0045),(0,-1,.06),R_*.5,.003,L,par,.001)
        if i not in(3,):disco(tuple(w+F_*.007),(0,-1,.06),.0085,.004,M['perla'],par,.0015)
    # aste laterali con le colonnine
    for v,g in((1,.004),(1,.0125),(-1,.004)):
        A_=[];
        for t in(.02,.09,.16,.23,.3):
            c,d,R_=b(t);x=c+np.array((v*(R_*.86+g),-R_*.55-g*.4,0));A_.append(tuple(x))
            if g<.01:ell(tuple(x),(.0046,.0046,.0046),K,par)
        curva(A_,K,.0024,par=par)
    # chiavi laterali e tavoletta del mignolo
    for k in range(3):c,d,R_=b(.12+.035*k);e=ell((c[0]+R_+.012,c[1]-R_*.4,c[2]),(.0055,.0045,.0135),K,par)
    c,d,R_=b(.215)
    for k in range(2):box(c[0]+R_+.004,c[0]+R_+.024,c[1]-R_*.6-.004,c[1]-R_*.6,c[2]-.014+k*.016,c[2]-.001+k*.016,K,.002,par)
    # le due grandi coppe sulla campana, con la loro gabbietta
    for t in(.655,.735):
        c,d,R_=b(t);w=c+F_*(R_+.004);disco(tuple(w),(0,-1,.08),R_*.66,.006,K,par);disco(tuple(w+F_*.005),(0,-1,.08),R_*.42,.004,L,par,.001)
        for x in(-1,1):ell((c[0]+R_*x*.72,w[1]+.004,c[2]),(.005,.006,.009),K,par)
    c,d,R_=b(.44);w=c+F_*(R_+.003);disco(tuple(w),(0,-1,0),R_*.6,.006,K,par);disco(tuple(w+F_*.004),(0,-1,0),R_*.36,.003,L,par,.001)
def forma(k=0):   # chitarra da blues: profilo vero, metà destra poi specchiata
    H=[(0,0),(.075,.003),(.135,.028),(.176,.08),(.189,.135),(.178,.19),(.149,.238),(.126,.275),(.124,.312),(.137,.355),(.139,.4),(.118,.44),(.07,.463),(.028,.467)]
    Q=spezza([(x,z) for x,z in H],78);c=np.array((0,.21));T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=np.stack([T[:,1],-T[:,0]],1);Q=Q-N*k;Q[:,0]=np.maximum(Q[:,0],0 if k==0 else .0005)
    return[tuple(p) for p in Q]+[(-x,z) for x,z in Q[::-1] if x>1e-4]
def sfumata():
    """abete con la sfumatura scura verso il bordo e la venatura"""
    m=bpy.data.materials.new('sfum');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.22;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.08
    t=nt.nodes.new('ShaderNodeTexCoord');v=nt.nodes.new('ShaderNodeVectorMath');v.operation='SUBTRACT';v.inputs[1].default_value=(0,.2,0);nt.links.new(t.outputs['Object'],v.inputs[0]);w=nt.nodes.new('ShaderNodeVectorMath');w.operation='DIVIDE';w.inputs[1].default_value=(.2,.285,1000);nt.links.new(v.outputs[0],w.inputs[0]);l=nt.nodes.new('ShaderNodeVectorMath');l.operation='LENGTH';nt.links.new(w.outputs[0],l.inputs[0])
    c=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(l.outputs['Value'],c.inputs[0]);e=c.color_ramp.elements;e[0].position=.3;e[0].color=srgb('#f0a63c');e[1].position=.98;e[1].color=srgb('#2a0f08');x=e.new(.62);x.color=srgb('#d2701f');x=e.new(.82);x.color=srgb('#7a2c10')
    g=nt.nodes.new('ShaderNodeTexWave');g.bands_direction='X';g.inputs['Scale'].default_value=48;g.inputs['Distortion'].default_value=1.2;nt.links.new(t.outputs['Object'],g.inputs['Vector']);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.14;nt.links.new(c.outputs[0],mx.inputs[6]);nt.links.new(g.outputs['Color'],mx.inputs[7]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);return m
def chitarra(par):
    lastra([forma()],-.043,.043,M['acero'],.006,par);lastra([forma(-.0015),forma(.005)],-.0475,-.036,M['filetto'],.0012,par);lastra([forma(.0038)],-.047,-.04,sfumata(),.001,par)
    cil(0,-.0482,.288,.045,.003,M['scuro'],'y',56,0,par=par)
    for R_,w,m in((.0465,.0016,'filetto'),(.0515,.0024,'tarta'),(.0565,.0014,'filetto')):anello((0,-.0478,.288),(0,1,0),R_,w,M[m],par,.5)
    # battipenna, ponticello, sellino e piroli
    P=spezza([(.05,.262),(.075,.235),(.098,.196),(.092,.158),(.066,.152),(.05,.185),(.043,.225),(.041,.25)],40);lastra([[tuple(p) for p in P]],-.0495,-.047,M['tarta'],.0006,par)
    lastra([[tuple(p) for p in spezza([(-.082,.118),(-.05,.112),(0,.108),(.05,.112),(.082,.118),(.078,.13),(.045,.136),(0,.137),(-.045,.136),(-.078,.13)],50)]],-.0555,-.046,M['tasti'],.002,par);box(-.034,.034,-.0595,-.054,.1285,.1315,M['osso'],.0008,par)
    X=[-.0155+.0062*i for i in range(6)]
    for i in range(6):ell((-.0245+.0098*i,-.0565,.118),(.0032,.0032,.0032),M['osso'],par)
    # manico rastremato, tastiera, tasti, segnatasti
    def trap(z0,z1,w0,w1):return[(-w0,z0),(w0,z0),(w1,z1),(-w1,z1)]
    lastra([trap(.44,.868,.024,.0195)],-.05,-.018,M['acero'],.007,par);lastra([trap(.318,.868,.0262,.021)],-.0595,-.0495,M['tasti'],.0015,par)
    Z=.868;SC=.868-.13
    for f_ in range(1,17):
        z=Z-SC*(1-2**(-f_/12));w=.0212+.005*(Z-z)/.55;box(-w,w,-.0612,-.059,z-.0009,z+.0009,M['corda'],.0004,par)
        if f_ in(3,5,7,9,12,15):
            z0=Z-SC*(1-2**(-(f_-1)/12))
            for x in((-.009,.009) if f_==12 else(0,)):cil(x,-.0598,(z+z0)/2,.0034,.0012,M['perla'],'y',20,0,par=par)
    box(-.0215,.0215,-.0635,-.049,.866,.8715,M['osso'],.001,par)
    e=vuoto((0,-.045,.87),(-.13,0,0),1,par);lastra([[tuple(p) for p in spezza([(-.021,0),(-.026,.012),(-.0345,.03),(-.035,.08),(-.037,.118),(-.022,.127),(0,.121),(.022,.127),(.037,.118),(.035,.08),(.0345,.03),(.026,.012),(.021,0)],70)]],-.009,.009,M['acero'],.003,e);lastra([[(-.0225,.03),(.0225,.03),(.027,.108),(-.027,.108)]],-.0102,-.0085,M['tasti'],.0008,e)
    for v in(-1,1):
        for i in range(3):
            z=.036+.03*i;cil(v*.021,-.013,z,.0042,.011,M['cromo'],'y',20,.001,par=e);anello((v*.021,-.0105,z),(0,1,0),.0062,.0014,M['cromo'],e);cil(v*.041,.0,z,.0024,.014,M['cromo'],'x',12,0,par=e);ell((v*.0535,0,z),(.0085,.0045,.0068),M['osso'],e)
    for i,x in enumerate(X):curva([(x,-.057,.119),(x*1.0,-.0628,.13),(x*.96,-.0665,.5),(x*.95,-.0655,.8715)],M['corda'],.00085+.0002*(5-i)/2,par=par,res=1)
    for i,x in enumerate(X):v=-1 if i<3 else 1;q=(i if i<3 else 5-i);curva([(x*.95,-.0205,.0015),(v*.0185,-.0165,.036+.03*q)],M['corda'],.0009,par=e,res=1)
    cil(0,0,-.004,.006,.01,M['osso'],'z',20,.002,par=par)

DIS=_o.environ.get('DIS','A')
from mathutils import Euler
def sfera(n=20,m=28):
    v=[(0,0,1)]+[(math.sin(math.pi*i/n)*math.cos(2*math.pi*j/m),math.sin(math.pi*i/n)*math.sin(2*math.pi*j/m),math.cos(math.pi*i/n)) for i in range(1,n) for j in range(m)]+[(0,0,-1)]
    f=[(0,1+j,1+(j+1)%m) for j in range(m)]+[(1+(i-1)*m+j,1+i*m+j,1+i*m+(j+1)%m,1+(i-1)*m+(j+1)%m) for i in range(1,n-1) for j in range(m)]+[(1+(n-2)*m+j,len(v)-1,1+(n-2)*m+(j+1)%m) for j in range(m)]
    return np.array(v),f

def pelle_(nome,bianchi,rosa=(),base='#33323f',altri=(),chiaro='#f7eedf',piatto=0):
    """un solo manto: le macchie bianche sono ellissoidi (centro, raggi) sfumati, in coordinate dell'oggetto"""
    m=bpy.data.materials.new(nome);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.62;b.inputs['Sheen Weight'].default_value=.55;b.inputs['Sheen Roughness'].default_value=.35;b.inputs['Sheen Tint'].default_value=srgb('#8d8fc0')
    t=nt.nodes.new('ShaderNodeTexCoord');col=None
    def N(tp,op=None):
        n=nt.nodes.new(tp)
        if op:n.operation=op
        return n
    r0=N('ShaderNodeRGB');r0.outputs[0].default_value=srgb(base);col=r0.outputs[0]
    for lst,cc in tuple(altri)+((bianchi,chiaro),(rosa,'#e0938c')):
        for c,r in lst:
            s=N('ShaderNodeVectorMath','SUBTRACT');nt.links.new(t.outputs['Object'],s.inputs[0]);s.inputs[1].default_value=c
            d=N('ShaderNodeVectorMath','DIVIDE');nt.links.new(s.outputs[0],d.inputs[0]);d.inputs[1].default_value=r
            l=N('ShaderNodeVectorMath','LENGTH');nt.links.new(d.outputs[0],l.inputs[0])
            q=N('ShaderNodeMapRange');q.interpolation_type='SMOOTHSTEP';nt.links.new(l.outputs['Value'],q.inputs['Value']);q.inputs['From Min'].default_value=1.05;q.inputs['From Max'].default_value=.95
            x=N('ShaderNodeMix');x.data_type='RGBA';nt.links.new(q.outputs[0],x.inputs[0]);nt.links.new(col,x.inputs[6]);x.inputs[7].default_value=srgb(cc);col=x.outputs[2]
    nt.links.new(col,b.inputs['Base Color'])
    if piatto:nt.links.new(col,b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=piatto;b.inputs['Sheen Weight'].default_value=0;b.inputs['Roughness'].default_value=.9;b.inputs['Specular IOR Level'].default_value=.1
    return m

for o in list(bpy.data.objects):
    if o.type in('MESH','CURVE','FONT') or o.name.startswith('gas'):bpy.data.objects.remove(o)
VERT=_o.environ['VERT']=='1'
muro=box(-6,6,0,.1,-1,8,mat('mu','#17434f' if not VERT else '#1a4a58',.9),0);tavolo=box(-1.98,1.98,-1.0,-.02,.95,1.11,mat('ta','#7a3222' if VERT else '#5e2723',.35,coat=.6),.01)
gl=bpy.data.materials.new('cristallo');gl.use_nodes=True;b=gl.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=srgb('#eaf6fa');b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.03;b.inputs['IOR'].default_value=1.5
nm('bronzo','#e2ae4c',.22,1);nm('inch','#16309a',.05,coat=1);nm('legnos','#4a1f14',.3,coat=.8,noise=.2,scale=8);nm('piuma','#f8f1e2',.7);nm('piumas','#cbb99c',.7);nm('calamo','#efe0bd',.35,coat=.4);nm('scur','#1b1420',.3)
G=vuoto((1.6,-.52,1.11),(0,0,0),1.12)
def ottag(z0,z1,r0,r1,m,par,bev=.003,seg=8):o=cil(0,0,(z0+z1)/2,r0,z1-z0,m,'z',seg,bev,par=par,r2=r1);o.rotation_euler=(0,0,math.pi/8);[setattr(p,'use_smooth',False) for p in o.data.polygons];return o
# base di mogano con filetto d'ottone e piedini
cil(0,0,.024,.158,.022,M['legnos'],'z',72,.006,par=G);anello((0,0,.034),(0,0,1),.15,.0065,M['bronzo'],G);cil(0,0,.036,.103,.006,M['bronzo'],'z',72,.002,par=G)
for a in(.6,2.54,3.75,5.67):ell((.13*math.cos(a),.13*math.sin(a),.009),(.019,.019,.012),M['bronzo'],G)
# boccetta di cristallo sfaccettata, inchiostro dentro
def lathe(P,seg,m,par,liscio=False,off=0):
    V=[(r*math.cos(2*math.pi*(k+off)/seg),r*math.sin(2*math.pi*(k+off)/seg),z) for r,z in P for k in range(seg)];n=len(P);F=[(i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k) for i in range(n-1) for k in range(seg)]+[tuple(range(seg))[::-1],tuple(range((n-1)*seg,n*seg))]
    me=bpy.data.meshes.new('la');me.from_pydata(V,[],F);me.update();o=ob('la',me,m,par)
    for p in me.polygons:p.use_smooth=liscio and len(p.vertices)==4
    b=o.modifiers.new('b','BEVEL');b.width=.0025;b.segments=2;b.limit_method='ANGLE';return o
lathe([(.078,.04),(.094,.052),(.094,.108),(.082,.128),(.05,.146),(.044,.15)],8,gl,G,off=.5)
lathe([(.07,.056),(.075,.062),(.075,.1),(.07,.103)],8,M['inch'],G,off=.5)
lathe([(.046,.146),(.05,.15),(.05,.164),(.054,.168),(.054,.174),(.037,.174),(.035,.16)],48,M['bronzo'],G,True);cil(0,0,.168,.035,.004,M['inch'],'z',40,0,par=G)
# coperchio a cupola, aperto sulla cerniera
E=vuoto((-.052,.012,.176),(.12,-1.92,0),1,G);lathe([(.056,0),(.057,.006),(.052,.012),(.044,.026),(.028,.038),(.01,.043),(.008,.048)],48,M['bronzo'],E,True).location=(.05,0,0);ell((.05,0,.055),(.0105,.0105,.0105),M['bronzo'],E);cil(-.052,.012,.172,.006,.03,M['bronzo'],'y',20,.001,par=G)
# penna d'oca
random.seed(4);Q=spezza([(-.012,.0,.095),(.03,-.004,.25),(.075,-.006,.42),(.142,-.002,.585),(.235,.004,.72),(.3,.01,.775)],200);T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
tubo([(*Q[i],.0074*(1-(i/200)**1.3)+.0009) for i in range(0,201,8)],M['calamo'],G,120,16)
VV=[];FF=[];MI=[]
for lato,LM in((1,.082),(-1,.05)):
    dev=0
    for i in range(62,199):
        t=(i-62)/137;L_=LM*(min(1,t/.16)**.7)*(1-max(0,(t-.62)/.38)**2.1)**.8*(1+.035*math.sin(i*1.7)+random.uniform(-.03,.03))
        if t<.1:L_*=random.uniform(.45,1.0)
        if random.random()<.045:dev=random.uniform(.05,.16)*random.choice((-1,1))
        dev*=.82;an=math.radians(48-20*t)+dev*(1 if t>.08 else 3);n=np.array((T[i][2],0,-T[i][0]))*lato;p=Q[i];K_=7;w=.0031
        for k in range(K_+1):
            u=k/K_;a=an*(1-.38*u);c=p+(T[i]*math.cos(a)+n*math.sin(a))*L_*u+np.array((0,-.016*math.sin(u*2.2)*(1 if lato>0 else .6)+.004,0));ww=w*(1-.75*u**3);VV+=[tuple(c-T[i]*ww),tuple(c+T[i]*ww)]
        b0=len(VV)-2*(K_+1)
        for k in range(K_):FF.append((b0+2*k,b0+2*k+1,b0+2*k+3,b0+2*k+2));MI.append(1 if (.36<t<.4 or .52<t<.555 or .68<t<.71 or (t<.12 and k>3)) else 0)
me=bpy.data.meshes.new('piuma');me.from_pydata(VV,[],FF);me.update();ob('piuma',me,M['piuma'],G);me.materials.append(M['piumas'])
for p,m_ in zip(me.polygons,MI):p.material_index=m_;p.use_smooth=True
ogg=[o for o in bpy.data.objects if o not in(muro,tavolo) and o.type in('MESH','CURVE')]
if VERT:
    W_,H_=7.8,11.3;cam.location=(0,-11,3.4);c=cam.data;c.lens=36*11/W_;c.shift_y=((9.35-H_/2)-3.4)/W_;S.render.resolution_x=1768*2;S.render.resolution_y=2561*2;q=(1190,1390,1655,1960);A_=(1768,2561)
else:S.render.resolution_x=2360*2;S.render.resolution_y=1642*2;q=(1500,1740,900,1180);A_=(2360,1642)
l=bpy.data.lights.new('s','AREA');l.energy=30;l.size=.8;l.color=(1,.8,.55);o=bpy.data.objects.new('s',l);C.objects.link(o);o.location=(.7,-2.6,2.5);o.rotation_euler=(Vector((1.6,-.5,1.35))-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
S.render.use_border=True;S.render.use_crop_to_border=True;S.render.border_min_x=q[0]/A_[0];S.render.border_max_x=q[1]/A_[0];S.render.border_min_y=1-q[3]/A_[1];S.render.border_max_y=1-q[2]/A_[1];S.cycles.max_bounces=12;S.cycles.transmission_bounces=10
def fai(n):S.render.filepath=f'{OUT}/{"v" if VERT else "o"}-{n}.png';bpy.ops.render.render(write_still=True)
fai('con')
for o in ogg:o.hide_render=True
fai('senza')
for o in ogg:o.hide_render=False
muro.hide_render=tavolo.hide_render=True;S.cycles.samples=16;fai('solo');sys.exit()

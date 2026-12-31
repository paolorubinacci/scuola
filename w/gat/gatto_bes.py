# oggetti aggiunti alla stanza (COSA3 = es. gatto-jazz-1)
import os as _o
TIPO,STILE,POSA=_o.environ['COSA3'].split('-');JZ=STILE=='jazz'
FL=bpy.data.fonts.load(REPO+'/fonts/LeckerliOne.ttf')
def nm(n,*a,**k):M[n]=mat(n,*a,**k);return M[n]
nm('pelo','#33313c',.75,noise=.12,scale=9);nm('bianco','#f4ead9',.8);nm('rosa','#d98a86',.6);nm('saxo','#e8ad3e',.24,1);nm('tweed','#c0904c',.8,noise=.22,scale=60);nm('bordo','#4a2415',.45,coat=.4);nm('felpa','#1d6a78',.95);nm('chit','#d5842c',.25,coat=1,noise=.12,scale=3);nm('fianco','#6a2c14',.3,coat=1);nm('manico','#2c1710',.4);nm('scuro','#07070a',.5);nm('ado','#fff3dc',.6);nm('etR','#b23c22',.55);nm('etB','#2c4796',.55);nm('fascia','#8a2432',.7)
def vuoto(loc,rot=(0,0,0),k=1,par=None):
    e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=loc;e.rotation_euler=rot;e.scale=(k,k,k);e.parent=par;return e
ELLM={}
def ell(c,r,m,par,rot=(0,0,0)):
    if m.name not in ELLM:
        n,k=20,32;v=[(0,0,1)]+[(math.sin(math.pi*i/n)*math.cos(2*math.pi*j/k),math.sin(math.pi*i/n)*math.sin(2*math.pi*j/k),math.cos(math.pi*i/n)) for i in range(1,n) for j in range(k)]+[(0,0,-1)]
        f=[(0,1+j,1+(j+1)%k) for j in range(k)]+[(1+(i-1)*k+j,1+i*k+j,1+i*k+(j+1)%k,1+(i-1)*k+(j+1)%k) for i in range(1,n-1) for j in range(k)]+[(1+(n-2)*k+j,len(v)-1,1+(n-2)*k+(j+1)%k) for j in range(k)]
        me=bpy.data.meshes.new('ell');me.from_pydata(v,[],f);me.update();me.materials.append(m)
        for p in me.polygons:p.use_smooth=True
        ELLM[m.name]=me;me.use_fake_user=True
    o=bpy.data.objects.new('ell',ELLM[m.name]);C.objects.link(o);o.scale=r;o.location=c;o.rotation_euler=rot;o.parent=par;return o
def tub(P,m,par,cap=True):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=8;c.use_fill_caps=cap;c.resolution_u=14
    s=c.splines.new('BEZIER');s.bezier_points.add(len(P)-1)
    for b,p in zip(s.bezier_points,P):b.co=p[:3];b.radius=p[3];b.handle_left_type=b.handle_right_type='AUTO'
    s.use_smooth=True;o=bpy.data.objects.new('t',c);C.objects.link(o);c.materials.append(m);o.parent=par;return o

import numpy as np
nm('lacca','#f0b548',.24,.86,coat=.7);nm('chiave','#ffdf94',.22,.85);nm('fondo','#6b3f0c',.35,1);nm('ebano','#0d0c10',.18,coat=1);nm('perla','#fbf5e6',.12,coat=1);nm('sughero','#c79a63',.85);nm('tasti','#1d110c',.4,coat=.3);nm('acero','#6f3417',.28,coat=1,noise=.18,scale=5);nm('filetto','#f2e3c0',.4);nm('tarta','#3b130c',.15,coat=1,noise=.5,scale=30);nm('osso','#f5ecd6',.4);nm('corda','#a8a193',.3,1)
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
    par0=vuoto((-.009,-.118,0),(0,0,-.62),1,par);Q0=vuoto((.009,.118,0),(0,0,0),1,par0)   # il collo gira attorno al corpo
    # bocchino, legatura, sughero, collo
    tubo([(0,.034,.458,.0075),(0,.012,.468,.0115),(0,-.018,.476,.0135),(0,-.034,.477,.0135)],M['ebano'],Q0,30,28,True)
    for y in(-.008,-.022):anello((0,y,.4735),(0,-1,.12),.0135,.0022,K,Q0)
    tubo([(0,-.032,.477,.0098),(0,-.05,.476,.0104)],M['sughero'],Q0,8,28)
    n=tubo([(0,-.046,.477,.0108),(0,-.075,.476,.0122),(-.002,-.1,.462,.0138),(-.006,-.114,.435,.0152),(-.009,-.118,.41,.0165)],L,Q0,40,32);anello((0,-.047,.477),(0,-1,0),.0112,.002,K,Q0);anello((-.0085,-.1175,.413),(-.1,-.1,-1),.0185,.0045,K,Q0,1.4)
    curva([(0,-.06,.494),(-.001,-.09,.489),(-.004,-.121,.462),(-.007,-.134,.43)],K,.0026,par=Q0);disco((-.001,-.083,.49),(0,-.35,1),.0065,.004,K,Q0)
    # corpo dritto, culatta e campana
    b=tubo([(-.009,-.118,.415,.0168),(-.022,-.12,.32,.0205),(-.037,-.122,.21,.0255),(-.05,-.124,.11,.0305),(-.061,-.126,.05,.0335),(-.088,-.13,.004,.0362),(-.135,-.137,-.014,.0385),(-.182,-.145,.008,.0405),(-.206,-.152,.06,.043),(-.214,-.16,.13,.0475),(-.22,-.17,.185,.056),(-.226,-.181,.222,.07),(-.231,-.19,.243,.0905),(-.233,-.193,.25,.104)],L,par,150,48)
    c,d,R_=b(1);anello(c,d,R_,.0042,K,par);c2,d2,r2=b(.8);disco(c2,d2,r2*.97,.002,M['fondo'],par,0)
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
    for i,x in enumerate(X):curva([(x,-.057,.119),(x*1.0,-.0628,.13),(x*.96,-.0665,.5),(x*.95,-.0655,.8715)],M['corda'],.00062+.00016*(5-i)/2,par=par,res=1)
    for i,x in enumerate(X):v=-1 if i<3 else 1;q=(i if i<3 else 5-i);curva([(x*.95,-.0205,.0015),(v*.0185,-.0165,.036+.03*q)],M['corda'],.0009,par=e,res=1)
    cil(0,0,-.004,.006,.01,M['osso'],'z',20,.002,par=par)

DIS=_o.environ.get('DIS','A')
from mathutils import Euler
def sfera(n=20,m=28):
    v=[(0,0,1)]+[(math.sin(math.pi*i/n)*math.cos(2*math.pi*j/m),math.sin(math.pi*i/n)*math.sin(2*math.pi*j/m),math.cos(math.pi*i/n)) for i in range(1,n) for j in range(m)]+[(0,0,-1)]
    f=[(0,1+j,1+(j+1)%m) for j in range(m)]+[(1+(i-1)*m+j,1+i*m+j,1+i*m+(j+1)%m,1+(i-1)*m+(j+1)%m) for i in range(1,n-1) for j in range(m)]+[(1+(n-2)*m+j,len(v)-1,1+(n-2)*m+(j+1)%m) for j in range(m)]
    return np.array(v),f
SV,SF=sfera()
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
def corpo(L,m,par,v=.0085,it=16):
    """fonde gli ellissoidi (centro, raggi, rotazione) in una sola forma morbida"""
    V=[];F=[];o=0
    for e in L:
        c,r=e[0],e[1];p=SV*np.array(r)
        if len(e)>2:p=p@np.array(Euler(e[2]).to_matrix()).T
        V+=(p+np.array(c)).tolist();F+=[tuple(i+o for i in f) for f in SF];o+=len(SV)
    me=bpy.data.meshes.new('g');me.from_pydata(V,[],F);q=ob('g',me,m,par);a=q.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=v;a.use_smooth_shade=True;a=q.modifiers.new('s','SMOOTH');a.factor=.5;a.iterations=it;return q
def catena(P,n=26):
    """un arto: sfere lungo una curva morbida, P=[(x,y,z,raggio)...]"""
    P=np.array(P,float);k=len(P);R=[]
    for i in range(n+1):
        t=i/n*(k-1);j=min(int(t),k-2);u=t-j;p0=P[max(j-1,0)];p1=P[j];p2=P[j+1];p3=P[min(j+2,k-1)]
        q=.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3);R.append((tuple(q[:3]),(q[3],)*3))
    return R
nm('iride','#e9a42c',.18,coat=1);nm('pupilla','#08080c',.12,coat=1);nm('lucido','#ffffff',.2,em='#ffffff',es=.7);nm('riga','#15141b',.6);nm('naso','#dd8a86',.35,coat=.5);nm('baffo','#efe6d6',.6);nm('palpebra','#2a2935',.65);nm('sopr','#0f0f16',.7);nm('lente','#0b0b10',.08,coat=1)
def testa(G,loc,rot,occhi='aperti',cap=False,k=1,palp=.0,guarda=0,soffio=0):
    T=vuoto(loc,rot,k,G);L=[((0,.01,.0),(.198,.165,.158)),((0,-.0,-.045),(.205,.155,.105)),((-.095,-.06,-.06),(.082+soffio,.078,.068)),((.095,-.06,-.06),(.082+soffio,.078,.068)),((-.036,-.142,-.066),(.046,.036,.034)),((.036,-.142,-.066),(.046,.036,.034)),((0,-.13,-.098),(.036,.032,.024))]
    for v in(-1,1):
        for i in range(9):
            u=i/8;L.append(((v*(.1+.05*u),.012,.085+.112*u),(.082*(1-u)**.75+.013,.036*(1-u)+.013,.03),(0,v*.33,0)))
    HD=corpo(L,pelle_('mt',[((0,-.19,-.082),(.088,.12,.058)),((0,-.2,-.01),(.034,.14,.1)),((.05,-.19,-.045),(.05,.14,.04))]),T,.0062,16)
    for v in(-1,1):  # interno delle orecchie
        ell((v*.133,-.027,.134),(.033,.012,.044),M['rosa'],T,(-.1,v*.33,0))
        for q in(-1,0,1):curva([(v*(.07+.17*t),-.17+.1*t*t,-.062+q*.012+q*.045*t-.022*t*t) for t in[i/8 for i in range(9)]],M['baffo'],.0021,par=T)
    ell((0,-.181,-.04),(.0185,.011,.0125),M['naso'],T)
    for v in(-1,1):riga(HD,arco3((0,-.056),(v*.012,-.092),(v*.046,-.064)),.0032,M['riga'],T)
    riga(HD,[(0,-.044),(0,-.05),(0,-.058)],.0028,M['riga'],T)
    if occhi!='lenti':
        for v in(-1,1):riga(HD,arco3((v*.05,.098),(v*.08,.112),(v*.112,.092)),.0055,M['sopr'],T,.001)
    for v in(-1,1):
        X,Y,Z=v*.08,-.13,.006
        if occhi=='aperti':
            e=vuoto((X,Y,Z),(-.08,0,v*.36),1,T);ell((0,.004,0),(.057,.03,.064),M['riga'],e);ell((0,-.004,0),(.0525,.0295,.0595),M['iride'],e);ell((guarda*.006-v*.003,-.0165,.0),(.042,.021,.051),M['pupilla'],e);ell((-.014,-.0365,.02),(.0125,.004,.0145),M['lucido'],e);ell((.013,-.036,-.018),(.006,.003,.0065),M['lucido'],e)
            if palp>0:  # palpebra che scende
                z=.055-.105*palp;o=ell((0,-.003,.0),(.05,.0385,.056),M['palpebra'],e);bm=o.modifiers.new('b','BOOLEAN');tg=box(-.08,.08,-.08,.08,z,.12,M['palpebra'],0,par=e);tg.hide_render=True;bm.object=tg;bm.operation='INTERSECT';bm.solver='EXACT'
        elif occhi in('chiusi','felici'):
            s=1 if occhi=='felici' else -1
            tub([(X+v*.042*c_,Y-.031+.02*(c_*.5+.5)**2+.004,Z-.008+s*.02*(1-c_*c_)-s*.006,.0062 if abs(c_)<.9 else .0025) for c_ in(-1,-.7,-.35,0,.35,.7,1)],M['baffo'],T)
    if occhi=='lenti':
        for v in(-1,1):
            e=vuoto((v*.083,-.168,.012),(-.06,0,v*.2),1,T);cil(0,0,0,.057,.012,M['lente'],'y',56,.004,par=e);curva([(.0585*math.cos(q),-.004,.0585*math.sin(q)) for q in[2*math.pi*i/56 for i in range(57)]],M['saxo'],.0055,par=e);curva([(-.03+.016*math.cos(q),-.0105,.012+.022*math.sin(q)) for q in[1.7+1.2*i/10 for i in range(11)]],M['lucido'],.0026,par=e)
        tub([(-.027,-.18,.02,.0048),(0,-.188,.028,.0048),(.027,-.18,.02,.0048)],M['saxo'],T)
        for v in(-1,1):curva([(v*.138,-.155,.02),(v*.192,-.03,.03)],M['saxo'],.004,par=T)
    if cap:
        e=vuoto((.004,-.012,.132),(-.2,.1,0),1,T);cil(0,0,.01,.132,.012,M['tweed'],'z',80,.005,par=e);cil(0,0,.055,.088,.085,M['tweed'],'z',80,.018,par=e,r2=.078);cil(0,0,.03,.0905,.028,M['fascia'],'z',80,.002,par=e);[box(.086,.094,-.03+.0*q,.012,.022,.04,M['fascia'],.003,e) for q in(0,)]
    return T
def cuscinetti(G,c,rot):
    e=vuoto(c,rot,1,G);ell((0,-.0,-.012),(.026,.007,.02),M['naso'],e)
    for x,z in((-.03,.018),(0,.03),(.03,.018)):ell((x,.001,z),(.0105,.006,.012),M['naso'],e)
def suona(f):
    """f da 0 a 1: un giro di due battiti"""
    a=2*math.pi*f;o=math.sin(a);b=abs(math.sin(a));G=vuoto((3.35,-.54,.525),(0,0,-.22),.97);bz=.012*b
    I=vuoto((.012*o,0,bz),(0,.045*o,0),1,G)
    def giro(p):  # dalla posa dello strumento al corpo
        t=.045*o;return(p[0]*math.cos(t)+p[2]*math.sin(t)+.012*o,p[1],-p[0]*math.sin(t)+p[2]*math.cos(t)+bz)
    if JZ:HR,HL=giro((-.055,-.3,.15)),giro((-.008,-.29,.3))
    else:HR,HL=giro((-.055+.012*math.sin(2*a),-.262,.205+.022*math.sin(2*a))),giro((.262,-.225,.335))
    L=[((0,.03,.19+bz*.6),(.128,.112,.17)),((0,.0,.12),(.168,.145,.125)),((0,.03,.32+bz),(.098,.088,.075))]
    for v in(-1,1):
        w=v*.02*0;L+=[((v*.125,-.07,.075),(.085,.125,.068),(0,0,v*.35))]+catena([(v*.15,-.13,.065,.056),(v*.172,-.215,.06,.05)],6)+[((v*.176,-.245,.068),(.054,.036,.062))]
        S_=(v*.082,.015,.335+bz);H_=HR if v<0 else HL;g=((S_[0]+H_[0])/2+v*(.115 if JZ or v<0 else .05),(S_[1]+H_[1])/2+.0,(S_[2]+H_[2])/2-.055);L+=catena([(*S_,.052),(*g,.045),(*H_,.04)],18)+[(H_,(.045,.038,.041))]+[((H_[0]+(-v*.026),H_[1]-.014,H_[2]+q*.02),(.019,.018,.0145)) for q in(-1,0,1)]
    tz=.02*math.sin(a);L+=catena([(.11,.12,.06,.036),(.24,.1,.07,.036),(.35,.0,.2,.034),(.42,-.14,.24,.032),(.455,-.27,.17,.03),(.46,-.3,.04+tz*.3,.028),(.49+tz,-.31,-.06,.026),(.555+tz*2,-.31,-.085,.023)],44)
    W=[((0,-.14,.245+bz),(.082,.1,.125)),((HR[0],HR[1],HR[2]),(.062,.06,.056)),((HL[0],HL[1],HL[2]),(.062,.06,.056)),((-.178,-.265,.066),(.075,.06,.078)),((.178,-.265,.066),(.075,.06,.078)),((.575+tz*2,-.31,-.09),(.05,.05,.045))]
    corpo(L,pelle_('mc',W),G)
    for v in(-1,1):cuscinetti(G,(v*.18,-.2815,.068),(0,v*.18,v*.18))
    if JZ:
        bl=max(0,1-abs(f-.62)/.07);testa(G,(.012*o,-.035,.555+bz*1.6),(.07+.05*b,.085*o,0),'aperti' if bl<.75 else 'felici',palp=.0+.8*bl if bl>.05 else 0,guarda=o,soffio=.006*b,k=1.08)
        pp=vuoto((.004*o,-.115,.397+bz),(.1,.03*o,0),1.15,G)
        for v in(-1,1):ell((v*.036,0,0),(.034,.016,.026),M['etR'],pp,(0,v*.25,0))
        ell((0,-.01,0),(.014,.014,.015),M['etR'],pp)
        K=vuoto((.0,-.155,-.0),(0,0,0),1.0,I);sax(K)
    else:
        testa(G,(.014*o,-.03,.55+bz*1.6),(.05+.04*b,.09*o-.03,0),'lenti',True,k=1.08)
        K=vuoto((-.215,-.2,.085),(.0,1.02,0),.72,I);chitarra(K)
def dorme(s):
    """s da 0 a 1: il respiro"""
    G=vuoto((3.345,-.53,.52),(0,0,-.2),1.0);h=1+.075*s;w=1+.018*s
    L=[((.06,.05,.135*h),(.235*w,.185,.142*h)),((.17,-.03,.105*h),(.14*w,.155,.112*h)),((-.07,.02,.11*h),(.17,.16,.115*h))]
    L+=catena([(-.15,-.12,.05,.05),(-.2,-.26,.036,.041)],8)+catena([(-.02,-.14,.05,.05),(-.015,-.285,.036,.041)],8)+catena([(.27,.06,.07,.04),(.325,-.1,.055,.038),(.27,-.235,.048,.037),(.16,-.285,.045,.035),(.075,-.29,.045,.032)],36)
    corpo(L,pelle_('ms',[((-.205,-.295,.036),(.06,.062,.055)),((-.015,-.315,.036),(.06,.062,.055)),((.055,-.295,.045),(.052,.06,.055))]),G)
    testa(G,(-.115,-.165,.175+.009*s),(.17,-.13,-.06),'chiusi',k=.93)
    if JZ:K=vuoto((.235,.2,.12),(-.12,.1,.0),1.12,G);sax(K)
    else:K=vuoto((.17,.19,.02),(-.12,.14,.05),.76,G);chitarra(K)

# ---------------------------------------------------------------- B · classico
nm('sclera','#fbf6ea',.25,coat=.8);nm('verde','#4f9a5a',.15,coat=1);nm('ciglia','#24130c',.6);nm('cravB','#1f7a86',.7,noise=.1,scale=14);nm('feltB','#3d3a52',.85,noise=.08,scale=20);nm('nasoB','#8f4a48',.3,coat=.6);nm('manB','#a5673c',.62);nm('pelliB','#a5673c',.6)
BB=dict(base='#a5673c',chiaro='#f6e3c4')
def palpe(e,rx,ry,rz,q,ang,m,su=1,arco_=.62):
    """palpebra ad arco: guscio tagliato da un piano inclinato in avanti; sopra, la riga delle ciglia"""
    o=ell((0,.0,0),(rx,ry,rz),m,e);z=su*(rz-2*rz*q);f=math.tan(arco_)
    zc=z-f*ry*.6
    tg=box(-.2,.2,-.2,.2,0 if su>0 else -.25,.25 if su>0 else 0,m,0,par=e);tg.location=(0,0,zc);tg.rotation_euler=(-arco_,ang,0);tg.hide_render=True;b=o.modifiers.new('b','BOOLEAN');b.object=tg;b.operation='INTERSECT';b.solver='EXACT'
    if su>0 and q>.02:
        P=[]
        for i in range(25):
            x=-rx+2*rx*i/24;zz=z;y=0
            for _ in range(12):
                k=1-(x/rx)**2-(zz/rz)**2;y=ry*math.sqrt(max(k,0));zz=zc+f*y-math.tan(ang)*x
            if 1-(x/rx)**2-(zz/rz)**2>=0:P.append((x,-y-.001,zz,.0045*(1-.55*abs(x/rx)**3)))
        if len(P)>2:tub(P,M['ciglia'],e)
def Ry(a,p):return np.array((p[0]*math.cos(a)+p[2]*math.sin(a),p[1],-p[0]*math.sin(a)+p[2]*math.cos(a)))
def Rz(a,p):return np.array((p[0]*math.cos(a)-p[1]*math.sin(a),p[0]*math.sin(a)+p[1]*math.cos(a),p[2]))
def dito(P,r,n=9):return catena([(*p,q) for p,q in zip(P,r)],n)
SAXC=[(-.009,-.118,.415,.0168),(-.022,-.12,.32,.0205),(-.037,-.122,.21,.0255),(-.05,-.124,.11,.0305),(-.061,-.126,.05,.0335)]
BOCCA=Rz(-.62,(.009,.128,.473))+np.array((-.009,-.118,0))      # dove il bocchino entra tra le labbra
def corpoSax(z):
    for a,b in zip(SAXC,SAXC[1:]):
        if a[2]>=z>=b[2]:t=(a[2]-z)/(a[2]-b[2]);return tuple(a[k]*(1-t)+b[k]*t for k in range(4))
def manoSax(z,lato,k,F,f=0,g=1):
    """palmo di fianco al corpo, tre dita davanti sulle madreperle, pollice dietro. F porta dal sax al gatto. Restituisce (sfere, polso)"""
    x,y,_,R=corpoSax(z);L=[];r_=.0118*k;pal=(x+lato*(R+.024*k),y+.012,z);L+=[(F(pal),(.025*k,.03*k,.033*k)),(F((pal[0]+lato*.004,pal[1]+.004,pal[2]-.0)),(.026*k,.027*k,.028*k))]
    for q in(-1,0,1):
        zz=z+q*.0225*k;x,y,_,R=corpoSax(max(.052,min(.41,zz)));al=.0055*max(0,math.sin(2*math.pi*(2*f+.21*q+(.3 if lato>0 else 0))))*g
        L+=[(F(c),rr) for c,rr in dito([(x+lato*(R+.021*k),y+.002,zz),(x+lato*(R+.012*k),y-R*.75-.01,zz),(x+lato*(R*.5),y-R-.0165-al,zz),(x-lato*R*.12,y-R-.0165-al*1.4,zz-.002)],(r_*1.12,r_*1.05,r_,r_*.95),10)]
    x,y,_,R=corpoSax(z);L+=[(F(c),rr) for c,rr in dito([(x+lato*(R+.02*k),y+.022,z+.012*k),(x+lato*R*.4,y+R+.014,z+.026*k)],(r_*1.1,r_),6)]
    return L,F((x+lato*(R+.05*k),y+.03,z-.012*k))
def maniChit(k,F,f=0,colpo=0,sc=.74):
    """sinistra: palmo dietro il manico, dita che girano da sotto e premono le corde, pollice sopra. Destra: polso sul bordo della cassa, dita sulle corde"""
    r_=.0108*k/sc;L=[];z=.665;sp=.0245*k/sc
    L+=[(F((.054,-.008,z)),(.025*k,.024*k,.034*k)),(F((.064,.006,z-.008)),(.025*k,.025*k,.028*k))]
    for q in(-1,0,1):
        zz=z+q*sp;al=.016*max(0,math.sin(2*math.pi*(2*f+.33*q+.1)))
        L+=[(F(c),(rr[0],)*3) for c,rr in dito([(.05,-.026,z+q*sp*.8),(.043,-.058,zz),(.023+al*.4,-.0665-r_-al,zz+.002),(.0-q*.006,-.0665-r_*.95-al*.7,zz+.004)],(r_*sc*1.1,r_*sc*1.05,r_*sc,r_*sc*.95),14)]
    L+=[(F(c),(r_*sc,)*3) for c,rr in dito([(.045,.012,z+.012),(.0,.012,z+.022),(-.034,.0,z+.028),(-.0415,-.026,z+.03)],(1,1,1,1),12)]
    ps=F((.088,.026,z-.024))
    D=[];dx=.034*colpo;H=(-.07+dx,-.112,.2);D+=[(F(H),(.031*k,.022*k,.031*k)),(F((H[0]-.026,H[1]+.004,H[2]-.012)),(.027*k,.022*k,.026*k))]
    for q in(-1,0,1):
        w=q*sp*.95;D+=[(F(c),(r_*sc,)*3) for c,rr in dito([(H[0]+.018,H[1]-.004,H[2]+w*.9),(H[0]+.05,H[1]-.012,H[2]+w+.004),(H[0]+.074,H[1]+.004,H[2]+w*.95+.006),(H[0]+.082,H[1]+.026,H[2]+w*.9+.006)],(1,1,1,1),12)]
    D+=[(F(c),(r_*sc*1.05,)*3) for c,rr in dito([(H[0]-.004,H[1]-.002,H[2]+.034*k/sc),(H[0]+.022,H[1]-.008,H[2]+.062*k/sc),(H[0]+.05,H[1]+.006,H[2]+.066*k/sc)],(1,1,1),10)]
    return L,ps,D,F((H[0]-.062,H[1]+.002,H[2]-.024)),F((-.212,-.1,.165))
def appoggia(P,rot,k,bocca):
    """posizione della testa perché la bocca stia esattamente sul punto P"""
    return tuple(np.array(P)-k*np.array(Euler(rot).to_matrix())@np.array(bocca))
def proietta(o,X,off=.0016):
    """porta punti (x,z) sulla superficie della testa: bocche e sorrisi non affondano mai"""
    from mathutils.bvhtree import BVHTree
    if ALB.get('o')!=o.name:
        bpy.context.view_layer.update();ALB['o']=o.name;ALB['t']=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
    t=ALB['t'];R=[]
    for x,z in X:
        p,n,_,_=t.ray_cast(Vector((x,-1,z)),Vector((0,1,0)));R.append(tuple(p+n*off) if p else (x,-.12,z))
    return R
ALB={}
def riga(o,X,sp,m,par,off=.0008):
    n=len(X);return tub([(*p,sp*(.35+.65*math.sin(math.pi*(i+.35)/(n-.3)))) for i,p in enumerate(proietta(o,X,off))],m,par)
def toppa(o,su,giu,m,par,off=.0016,nx=30,ny=8):
    A=spezza([(x,z) for x,z in su],nx);B=spezza([(x,z) for x,z in giu],nx);X=[tuple(A[i]*(1-j/ny)+B[i]*(j/ny)) for j in range(ny+1) for i in range(nx+1)];V=proietta(o,X,off);F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    me=bpy.data.meshes.new('toppa');me.from_pydata(V,[],F);me.update();q=ob('toppa',me,m,par)
    for p in me.polygons:p.use_smooth=True
    return q
def arco3(a,b,c,n=9):return[tuple((1-t)**2*np.array(a)+2*t*(1-t)*np.array(b)+t*t*np.array(c)) for t in[i/(n-1) for i in range(n)]]
def testaB(G,loc,rot,palp=.32,cap=None,k=1,guarda=(0,0),soffio=0,sorriso=1,cigl=0,felice=False,baffi=(1,1),bocca=1):
    T=vuoto(loc,rot,k,G)
    L=[((0,.015,.035),(.152,.138,.13)),((-.07,-.035,-.03),(.09+soffio,.08,.07)),((.07,-.035,-.03),(.09+soffio,.08,.07)),((0,-.105,-.02),(.042,.065,.048)),((-.031,-.15,-.052),(.044,.04,.034)),((.031,-.15,-.052),(.044,.04,.034)),((0,-.112,-.108),(.052,.05,.034)) if felice else ((0,-.115,-.088),(.04,.042,.03))]
    for v in(-1,1):
        L+=catena([(v*.085,-.015,-.015,.05),(v*.15,-.005,-.04,.036),(v*.192,.005,-.036,.008)],12)+catena([(v*.08,-.01,-.055,.05),(v*.135,.0,-.082,.028),(v*.17,.005,-.092,.007)],12)
        for i in range(12):
            u=i/11;L.append(((v*(.09+.06*u+.014*u*u),.015+.01*u,.1+.135*u),(.068*(1-u)**.7+.009,.032*(1-u)+.009,.026),(0,v*.4,0)))
    if not cap:L+=catena([(0,-.06,.13,.036),(.02,-.095,.18,.024),(.06,-.1,.19,.006)],12)+catena([(-.015,-.05,.135,.034),(-.022,-.085,.195,.02),(.01,-.095,.222,.005)],12)
    HD=corpo(L,pelle_('bt',[((0,-.18,-.085 if felice else -.075),(.1,.13,.07 if felice else .056)),((0,-.18,.0),(.026,.13,.07))],altri=[([((v*.172,.02,.262),(.06,.09,.06)) for v in(-1,1)],'#432618'),([((v*.0,-.1,.17),(.0075,.1,.045)) for v in(0,)]+[((v*.034,-.1,.168),(.0075,.1,.034)) for v in(-1,1)]+[((v*.15,-.05,z_),(.045,.09,.0065)) for v in(-1,1) for z_ in(-.012,.012)],'#5a3524')],**BB),T,.0065,7)
    for v in(-1,1):
        ell((v*.121,-.019,.157),(.031,.011,.05),M['rosa'],T,(-.08,v*.42,0))
        for q in(-1,0,1):curva([(v*(.062+.16*t*baffi[(v+1)//2]),-.165+.09*t*t,-.05+q*.011+q*.05*t-.045*t*t) for t in[i/10 for i in range(11)]],M['baffo'],.0016,par=T)
        e=vuoto((v*.06,-.115,.034),(-.1,-v*.05,v*.26),1.1,T)
        ell((0,0,0),(.0415,.029 if palp<.85 else .012,.052),M['sclera'],e)
        if palp<.95:
            gx,gz=guarda;ell((gx*.012-v*.004,-.0145,gz*.01-.004),(.0275,.0175,.034),M['verde'],e);ell((gx*.014-v*.005,-.0215,gz*.013-.004),(.0195,.013,.027),M['pupilla'],e);ell((gx*.012-.012,-.0322,gz*.012+.011),(.008,.003,.0092),M['lucido'],e);ell((gx*.012+.006,-.0318,gz*.012-.016),(.0035,.0025,.004),M['lucido'],e)
        palpe(e,.0445,.0375 if palp<.85 else .021,.055,min(palp,.93),v*.07 if palp<.85 else 0,M['manB'])
        if palp<.85 and felice:palpe(e,.0438,.036,.0545,.09,-v*.03,M['manB'],-1,.5)
        if palp<.85:tub([(v*.03,-.022,.026,.0035),(v*.043,-.014,.024,.003),(v*.055,-.01,.034,.001)],M['ciglia'],e)
        else:
            q=[(.045*c_,-.0215*math.sqrt(max(0,1-c_*c_*.98-.18)),-.024*(1-c_*c_)-.004,.0045 if abs(c_)<.9 else .002) for c_ in(-.95,-.7,-.35,0,.35,.7,.95)];tub(q,M['ciglia'],e)
        tub([(v*.028,-.139,.139+cigl,.004),(v*.062,-.123,.151+cigl,.0064),(v*.102,-.085,.126+cigl*.8,.0028)],M['ciglia'],T)
        if not felice:riga(HD,arco3((0,-.062),(v*.026,-.1),(v*.07,-.062)),.003,M['ciglia'],T)
        for x,z in((.028,-.052),(.04,-.06),(.03,-.068)):ell((v*x,-.186+x*.12,z),(.0022,.002,.0022),M['ciglia'],T)
    if felice:
        q_=.022*bocca;toppa(HD,[(-.066,-.056),(-.034,-.073),(0,-.078),(.034,-.073),(.066,-.056)],[(-.064,-.06),(-.04,-.088-q_*.7),(0,-.1-q_),(.04,-.088-q_*.7),(.064,-.06)],nm('golB','#5a1a1e',.6),T);toppa(HD,[(-.026,-.094-q_*.55),(0,-.088-q_*.55),(.026,-.094-q_*.55)],[(-.026,-.095-q_*.7),(0,-.099-q_*.95),(.026,-.095-q_*.7)],nm('linB','#e08a86',.45),T,.0024)
        for v in(-1,1):riga(HD,arco3((0,-.076),(v*.04,-.074),(v*.074,-.05)),.0034,M['ciglia'],T,.002)
    riga(HD,[(0,-.044),(0,-.056),(0,-.066)],.0028,M['ciglia'],T)
    tub([(-.012,-.186,-.031,.011),(0,-.192,-.031,.0125),(.012,-.186,-.031,.011)],M['nasoB'],T);ell((0,-.189,-.041),(.0095,.008,.009),M['nasoB'],T)
    if cap:
        e=vuoto((.0,-.012,.142),(-.2,.12,0),1,T);o=cil(0,0,.01,.128,.011,M['feltB'],'z',80,.005,par=e);o.scale=(1,1.1,1);cil(0,0,.05,.086,.08,M['feltB'],'z',80,.02,par=e,r2=.07);cil(0,0,.028,.0885,.026,M['cravB'],'z',80,.002,par=e);ell((0,-.012,.09),(.036,.056,.01),M['feltB'],e)
    return T
def mano(p,d,k=1,verso=1):
    """zampa con le dita: palmo + tre dita raccolte e il pollice"""
    p=np.array(p);d=np.array(d,float);d/=np.linalg.norm(d);s=np.cross(d,(0,-1,0));s/=np.linalg.norm(s)+1e-9;f=np.array((0,-1,0));L=[(tuple(p),(.036*k,.031*k,.036*k))]
    for i in(-1,0,1):a=p+d*.026*k+s*i*.021*k+f*.008*k;b=a+d*.018*k+f*.014*k;L+=[(tuple(a),(.0165*k,)*3),(tuple(b),(.0155*k,)*3)]
    a=p-s*verso*.034*k+f*.012*k;L+=[(tuple(a),(.0145*k,)*3),(tuple(a+d*.014*k),(.013*k,)*3)];return L
def suonaB(f):
    a=2*math.pi*f;o=math.sin(a);b=.5-.5*math.cos(2*a);G=vuoto((3.35,-.53,.53),(0,0,-.2),.95);bz=.01*b;tt=.055*o
    I=vuoto((.02*o,0,bz),(0,tt,0),1,G)
    giro=lambda p:(p[0]*math.cos(tt)+p[2]*math.sin(tt)+.02*o,p[1],-p[0]*math.sin(tt)+p[2]*math.cos(tt)+bz)
    if JZ:HR,HL=giro((-.05,-.325,.19)),giro((-.005,-.32,.33));dR,dL=(.9,0,.25),(-.95,0,.2)
    else:HR,HL=giro((-.045,-.275,.235+.028*math.sin(2*a))),giro((.27,-.245,.375));dR,dL=(.8,0,-.5),(-.5,0,.8)
    sx=.028*o
    L=[((0,.03,.1),(.122,.118,.098)),((sx*.4,.03,.2),(.092,.082,.1)),((sx*.8,.015,.315+bz),(.108,.088,.092)),((sx,.0,.41+bz),(.052,.05,.06))]
    ft=.035*max(0,math.sin(2*a))
    L+=catena([(.07,-.04,.07,.072),(.12,-.32,.075,.054),(.11,-.37,-.12,.038),(.1,-.375,-.3,.034)],26)+[((.1,-.43,-.335),(.046,.078,.032)),((.1,-.47,-.335),(.05,.045,.03))]
    L+=catena([(-.07,-.04,.09,.07),(.03,-.33,.165,.055),(.15,-.4,.06,.038),(.215,-.42,-.03+ft*.3,.033)],26)+[((.25,-.46,-.045+ft),(.058,.05,.034),(0,.35,-.5)),((.283,-.485,-.045+ft*1.5),(.04,.042,.034))]
    for v,H_,d in((-1,HR,dR),(1,HL,dL)):
        S_=(v*.092+sx*.8,.01,.345+bz);g=((S_[0]+H_[0])/2+v*(.125 if JZ or v<0 else .07),(S_[1]+H_[1])/2+.02,(S_[2]+H_[2])/2-.075);L+=catena([(*S_,.046),(*g,.036),(*H_,.03)],20)+mano(H_,d,1.05,v)
    z=.03*math.sin(a+.6);L+=catena([(.09,.12,.06,.034),(.22,.12,.1,.032),(.36,.03,.24,.03),(.43,-.12,.36+z*.3,.029),(.47,-.18,.5+z*.5,.029),(.44+z,-.2,.6,.028),(.37+z*1.5,-.2,.62,.024),(.345+z*1.6,-.2,.575,.016)],56)
    W=[((sx*.7,-.12,.26),(.075,.095,.17)),((HR[0],HR[1]-.01,HR[2]),(.07,.06,.062)),((HL[0],HL[1]-.01,HL[2]),(.07,.06,.062)),((.1,-.46,-.345),(.07,.1,.055)),((.28,-.48,-.045+ft),(.075,.08,.07)),((.365+z*1.5,-.2,.6),(.05,.05,.075))]
    corpo(L,pelle_('bc',W,altri=[([((.395+z*.1,.0,.27),(.05,.06,.014)),((.432+z*.2,-.1,.35+z*.3),(.05,.06,.014)),((.462+z*.3,-.15,.43+z*.4),(.05,.06,.014)),((.47+z*.5,-.18,.51+z*.5),(.05,.06,.014))],'#5a3524')],**BB),G,.0078,9)
    bl=max(0,1-abs(f-.55)/.09)
    testaB(G,(sx*1.2,-.03,.53+bz*1.5),(.1+.06*b if JZ else .02+.05*b,.1*o,.05*o-.05),min(1,(.24 if JZ else .2)+.72*bl),not JZ,1.1,(o*.6,-.15 if JZ else .1),.007*b,cigl=.008*b,felice=not JZ)
    # cravatta allentata
    e=vuoto((sx,-.075,.395+bz),(.12,.05*o,0),1,G);tub([(-.05,.03,.02,.011),(0,-.02,0,.012),(.05,.03,.02,.011)],M['cravB'],e);ell((0,-.024,-.004),(.018,.013,.018),M['cravB'],e)
    lastra([[(-.013,-.015),(.013,-.015),(.03,-.13),(0,-.165),(-.03,-.13)]],-.034,-.022,M['cravB'],.003,e).rotation_euler=(math.pi/2+.03,0,0)
    if JZ:K=vuoto((.0,-.19,.0),(0,0,0),1.0,I);sax(K)
    else:K=vuoto((-.2,-.225,.115),(0,1.02,0),.74,I);chitarra(K)
def dormeB(s):
    """sdraiato di fianco, la testa sul bracciolo e una zampa che penzola"""
    G=vuoto((3.35,-.52,.52),(0,0,-.12),1.0);h=1+.09*s
    L=[((.03,.0,.115*h),(.17,.13,.112*h),(0,.1,0)),((.19,-.0,.115),(.13,.14,.115)),((-.13,-.03,.15*h),(.12,.115,.098*h),(0,.35,0)),((-.235,-.07,.2),(.065,.06,.06))]
    L+=catena([(.2,-.05,.12,.09),(.08,-.21,.1,.062),(.17,-.3,.03,.036),(.26,-.315,.025,.032)],22)+[((.29,-.325,.026),(.05,.036,.03))]
    L+=catena([(-.17,-.13,.16,.048),(-.27,-.28,.145,.038),(-.335,-.36,.05,.03),(-.335,-.375,-.06,.028)],22)+[((-.335,-.382,-.095),(.034,.032,.044))]+[((-.335+i*.02,-.4,-.13),(.0145,.0145,.018)) for i in(-1,0,1)]
    L+=catena([(-.2,-.1,.15,.045),(-.3,-.2,.155,.036),(-.42,-.25,.158,.033)],14)+[((-.44,-.26,.158),(.045,.038,.03))]
    L+=catena([(.27,.05,.08,.036),(.38,-.02,.17,.034),(.43,-.16,.16,.032),(.45,-.3,.08,.03),(.45,-.325,-.05,.029),(.43,-.33,-.17,.027),(.37,-.33,-.21,.022),(.345,-.33,-.175,.014)],50)
    corpo(L,pelle_('bs',[((-.335,-.39,-.105),(.06,.06,.062)),((-.455,-.27,.158),(.065,.07,.06)),((.305,-.33,.026),(.066,.06,.06)),((.355,-.33,-.195),(.05,.05,.055)),((-.03,-.14,.09),(.14,.05,.085))],**BB),G,.0078,9)
    testaB(G,(-.315,-.2,.262+.008*s),(.13,-.3,-.1),1,None,1.06)
    if JZ:K=vuoto((.24,.2,.13),(-.12,.1,.0),1.12,G);sax(K)
    else:K=vuoto((.15,.2,.02),(-.12,.14,.05),.76,G);chitarra(K)
# ---------------------------------------------------------------- C · comico
def piatto(n,c,k=.16,rough=.9):
    m=nm(n,c,rough);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=srgb(c);b.inputs['Emission Strength'].default_value=k;b.inputs['Specular IOR Level'].default_value=.1;return m
CC=dict(base='#9c7fc4',chiaro='#fbeed2',piatto=.13);SCU='#5b3f86'
for n_,c_ in(('occC','#ffffff'),('nerC','#0c0a10'),('nasC','#e2574c'),('denC','#fffdf4'),('linC','#e98a86'),('golC','#4a1220'),('manC','#9c7fc4'),('basC','#25233a'),('scaC','#c9a24a'),('gilC','#d9573b'),('ripC','#f4c64a')):piatto(n_,c_)
INK='#0b0910'
def contorno():
    m=bpy.data.materials.new('contorno');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();g=nt.nodes.new('ShaderNodeNewGeometry');lp=nt.nodes.new('ShaderNodeLightPath');mx=nt.nodes.new('ShaderNodeMath');mx.operation='SUBTRACT';mx.use_clamp=True;nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);nt.links.new(g.outputs['Backfacing'],mx.inputs[1])
    t=nt.nodes.new('ShaderNodeBsdfTransparent');e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=srgb(INK);x=nt.nodes.new('ShaderNodeMixShader');nt.links.new(mx.outputs[0],x.inputs[0]);nt.links.new(t.outputs[0],x.inputs[1]);nt.links.new(e.outputs[0],x.inputs[2]);o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(x.outputs[0],o.inputs[0]);return m
def inchiostro(prima,sp=.0062):
    K=contorno();bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();NU=[]
    for o in list(set(bpy.data.objects)-prima):
        if o.type not in('MESH','CURVE') or o.hide_render or o.name.startswith('baffo'):continue
        ev=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(ev);me.transform(o.matrix_world)
        if len(me.polygons)==0:continue
        P=np.array([v.co for v in me.vertices]);d=P.max(0)-P.min(0)
        if sorted(d)[1]<.02:continue
        me.materials.clear();me.materials.append(K);n=bpy.data.objects.new('k',me);C.objects.link(n)
        # saldare i vertici, poi gonfiare lungo le normali e rovesciare le facce
        import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.normal_update()
        q=sp*(1 if max(d)>.12 else .6)
        for v in bm.verts:v.co+=v.normal*q
        bmesh.ops.reverse_faces(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
        for p in me.polygons:p.material_index=0
def testaC(G,loc,rot,occhi='aperti',cap=None,k=1,sguardo=(0,0),bocca=0,gonfio=0,stira=0):
    T=vuoto(loc,rot,k,G);T.scale=(k*(1-stira*.5),k*(1-stira*.5),k*(1+stira))
    L=[((0,.02,.055),(.112,.1,.12)),((-.068,-.075,-.052),(.092+gonfio,.08+gonfio*.6,.064+gonfio*.4)),((.068,-.075,-.052),(.092+gonfio,.08+gonfio*.6,.064+gonfio*.4)),((0,-.095,-.03),(.06,.07,.05))]
    if bocca<=0:L+=[((0,-.06,-.105),(.07,.065,.04))]
    for v in(-1,1):
        L+=catena([(v*.065,.02,.13,.05),(v*.115,.025,.21,.034),(v*.16,.03,.285,.011)],14)
        for z_ in(-.02,-.06):L+=catena([(v*.12,-.03,z_,.036),(v*.175,-.02,z_-.012,.018),(v*.208,-.015,z_-.0,.005)],10)
    if not cap:L+=catena([(0,.0,.16,.03),(-.02,-.01,.215,.018),(.02,-.015,.25,.005)],10)+catena([(.01,.0,.16,.03),(.04,-.0,.2,.017),(.085,-.005,.2,.005)],10)
    corpo(L,pelle_('ct',[((0,-.16,-.075),(.175,.16,.082))],altri=[([((v*.16,.03,.29),(.05,.08,.06)) for v in(-1,1)],SCU)],**CC),T,.0068,6)
    ell((0,-.182,.002),(.044,.034,.032),M['nasC'],T);ell((-.014,-.212,.014),(.011,.004,.007),M['occC'],T)
    for v in(-1,1):
        ell((v*.108,-.008,.2),(.02,.01,.05),M['linC'],T,(0,v*.55,0))
        for q in(-1,0,1):tub([(v*(.075+.2*t),-.14+.09*t*t,-.055+q*.014+q*.055*t-.06*t*t*(1 if q<1 else .2),.003*(1-t)+.0012) for t in(0,.33,.66,1)],M['nerC'],T).name='baffo'
        if occhi=='aperti':
            ell((v*.044,-.07,.092),(.05,.04,.075),M['occC'],T,(0,v*.08,0));ell((v*.026+sguardo[0]*.016,-.106,.083+sguardo[1]*.03),(.0145,.0085,.0235),M['nerC'],T);ell((v*.026+sguardo[0]*.016-.004,-.1135,.092+sguardo[1]*.03),(.004,.002,.006),M['occC'],T)
            if cap!='pag':tub([(v*.018,-.095,.178,.0075),(v*.052,-.085,.202,.0095),(v*.092,-.05,.185,.0045)],M['nerC'],T).name='baffo'
        elif occhi=='chiusi':
            e=vuoto((v*.044,-.07,.085),(0,v*.08,0),1,T);ell((0,0,0),(.05,.04,.066),M['manC'],e);tub([(-.046,-.012,-.012,.003),(-.02,-.036,-.03,.0055),(.02,-.036,-.03,.0055),(.046,-.012,-.012,.003)],M['nerC'],e)
        elif occhi=='strizzati':
            e=vuoto((v*.044,-.07,.085),(0,v*.08,0),1,T);ell((0,0,0),(.05,.04,.066),M['manC'],e);tub([(-.044,-.016,-.012,.003),(-.018,-.038,.012,.006),(.018,-.038,.012,.006),(.044,-.016,-.012,.003)],M['nerC'],e)
    if bocca>0:  # bocca spalancata di chi russa
        ell((0,-.095,-.102),(.062,.06,.03+.03*bocca),M['golC'],T);ell((0,-.12,-.118-.03*bocca),(.036,.04,.014),M['linC'],T);corpo([((0,-.085,-.13-.045*bocca),(.066,.062,.024))],pelle_('cg',[((0,-.1,-.15),(.3,.3,.3))],**CC),T,.006,5)
    elif not JZ:  # sorriso a tutti denti
        ell((0,-.112,-.088),(.098,.062,.036),M['golC'],T).name='bocca';o=ell((0,-.115,-.082),(.09,.063,.028),M['denC'],T);o.name='baffo';tg=box(-.2,.2,-.3,.1,-.088,.1,M['denC'],0,par=T);tg.hide_render=True;q=o.modifiers.new('b','BOOLEAN');q.object=tg;q.operation='INTERSECT';q.solver='EXACT'
        for x in(-.05,-.025,0,.025,.05):curva([(x,-.115-.0645*math.sqrt(max(0,1-(x/.09)**2)),z) for z in(-.066,-.088)],M['nerC'],.0016,par=T).name='baffo'
        ell((0,-.128,-.109),(.04,.045,.014),M['linC'],T).name='baffo'
    if cap=='basco':
        e=vuoto((.015,.01,.165),(-.1,.22,0),1,T);ell((.02,0,.02),(.135,.125,.036),M['basC'],e);cil(0,0,-.002,.098,.022,M['basC'],'z',64,.006,par=e);tub([(.02,0,.05,.008),(.028,0,.085,.006)],M['basC'],e)
    if cap=='pag':
        e=vuoto((.0,.01,.15),(-.12,.14,0),1,T);cil(0,0,.01,.17,.014,M['scaC'],'z',72,.005,par=e);cil(0,0,.055,.1,.085,M['scaC'],'z',72,.014,par=e,r2=.092);cil(0,0,.032,.103,.032,M['gilC'],'z',72,.002,par=e)
    return T
def suonaC(f):
    a=2*math.pi*f;o=math.sin(a);c2=math.cos(2*a);b=.5-.5*c2;G=vuoto((3.35,-.53,.53),(0,0,-.2),.94);st=.05*c2;bz=.028*b;tt=.13*o
    I=vuoto((.035*o,0,bz),(0,tt,0),1,G)
    giro=lambda p:(p[0]*math.cos(tt)+p[2]*math.sin(tt)+.035*o,p[1],-p[0]*math.sin(tt)+p[2]*math.cos(tt)+bz)
    if JZ:HR,HL=giro((-.05,-.33,.2)),giro((-.005,-.325,.345));dR,dL=(.9,0,.25),(-.95,0,.2)
    else:HR,HL=giro((-.04,-.28,.23+.045*math.sin(2*a))),giro((.27,-.25,.375));dR,dL=(.8,0,-.5),(-.5,0,.8)
    sx=.04*o
    L=[((0,.02,.105),(.14+.012*b,.12,.1)),((sx*.3,-.0,.185),(.118,.105,.105*(1+st))),((sx*.8,.02,.31+bz),(.082,.07,.08))]+catena([(sx*.8,.01,.36+bz,.04),(sx,-.0,.44+bz,.033),(sx*1.3,-.01,.52+bz,.036)],10)
    F=[]
    for v in(-1,1):
        tap=max(0,math.sin(a*2+(0 if v>0 else math.pi)))*.05
        L+=catena([(v*.07,-.03,.075,.05),(v*.2,-.28,.14+tap*.5,.032),(v*.2,-.39,-.05+tap*.5,.026),(v*.19,-.4,-.24+tap*.3,.026)],60)
        F+=[((v*.2,-.46,-.28+tap*.7),(.062,.105,.044),(-tap*6,0,v*.25)),((v*.215,-.52,-.275+tap*1.3),(.066,.06,.05),(-tap*6,0,v*.25))]
    for v,H_,d in((-1,HR,dR),(1,HL,dL)):
        S_=(v*.07+sx*.8,.015,.35+bz);g=((S_[0]+H_[0])/2+v*(.17 if JZ or v<0 else .1),(S_[1]+H_[1])/2+.03,(S_[2]+H_[2])/2-.05+.02*o*v);L+=catena([(*S_,.032),(*g,.025),(*H_,.024)],40);F+=mano(H_,d,1.35,v)
    z=.05*math.sin(a+.7);TL=[(.09,.1,.06,.03),(.24,.1,.08,.027),(.36,.0,.2,.026),(.45+z*.4,-.12,.3,.025),(.42+z,-.18,.43,.025),(.5+z*1.4,-.2,.54,.024),(.46+z*2,-.2,.64,.026),(.4+z*2,-.2,.655,.012)]
    L+=catena(TL,60)
    R=[((c[0],c[1],c[2]),(.052,.06,.021)) for c in((.4+z*.3,-.06,.245),(.43+z*.7,-.16,.37),(.47+z*1.2,-.19,.49))]
    corpo(L,pelle_('cc',[((sx*.5,-.13,.2),(.098,.1,.155)),((.44+z*2,-.2,.655),(.075,.06,.045))],altri=[(R,SCU)],**CC),G,.0072,6)
    corpo(F,pelle_('cm',[((0,0,0),(5,5,5))],**CC),G,.0068,4)
    oc='strizzati' if .3<f<.55 else 'aperti'
    testaC(G,(sx*1.5,-.035,.55+bz*1.7),(.1+.07*b if JZ else .02,.17*o,.06*o),oc,'basco' if JZ else 'pag',.95,(o,-.25+.3*b),0,.016*b if JZ else 0,st*.9)
    if JZ:K=vuoto((.0,-.19,.03),(0,0,0),1.0,I);sax(K)
    else:K=vuoto((-.2,-.225,.12),(0,1.02,0),.74,I);chitarra(K)
def dormeC(s):
    """a pancia in su, gambe oltre il bracciolo, un braccio che penzola"""
    G=vuoto((3.35,-.52,.52),(0,0,-.1),1.0);h=1+.2*s
    L=[((.0,-.06,.115*h),(.175,.14,.125*h)),((.13,-.05,.1),(.12,.12,.1)),((-.15,-.05,.115),(.1,.1,.08))]+catena([(-.2,-.06,.13,.04),(-.27,-.09,.17,.036)],8)
    F=[]
    for q,(kx,kz,ex,ez) in enumerate(((.32,.35,.5,.2),(.3,.27,.5,.07))):
        y=-.03-.17*q;L+=catena([(.15,y+.0,.12,.05),(kx,y-.02,kz,.032),(ex,y-.03,ez,.026)],60);F+=[((ex+.05,y-.04,ez+.02),(.045,.058,.105),(0,.25,0)),((ex+.085,y-.045,ez+.095),(.052,.062,.06),(0,.25,0))]
    L+=catena([(-.15,-.13,.13,.034),(-.17,-.33,.1,.026),(-.16,-.39,-.08,.024),(-.15+.006*s,-.4,-.25,.024)],50);F+=mano((-.15+.006*s,-.405,-.285),(0,-.1,-1),1.35,1)
    L+=catena([(-.13,-.1,.17,.034),(-.09,-.2,.2*h,.026),(.02,-.19,.215*h,.024)],16);F+=mano((.045,-.195,.222*h),(1,0,-.25),1.3,-1)
    L+=catena([(.18,-.1,.06,.03),(.24,-.3,.04,.027),(.25,-.38,-.06,.025),(.22,-.39,-.2,.025),(.28,-.39,-.31,.024),(.36,-.39,-.32,.022),(.38,-.39,-.27,.01)],50)
    corpo(L,pelle_('cs',[((-.0,-.16,.15),(.165,.12,.13)),((.37,-.39,-.3),(.05,.06,.05))],altri=[([((.247,-.38,-.06),(.06,.06,.022)),((.222,-.39,-.17),(.06,.06,.022))],SCU)],**CC),G,.0072,6)
    corpo(F,pelle_('cm',[((0,0,0),(5,5,5))],**CC),G,.0068,4)
    testaC(G,(-.36,-.16,.235+.01*s),(-.12,-.62,-.12),'chiusi',None,.95,bocca=.35+.65*s)
    if JZ:K=vuoto((.1,.22,.16),(-.12,.06,.0),1.1,G);sax(K)
    else:K=vuoto((.07,.15,.1),(-.12,.1,.05),.76,G);chitarra(K)

# ================================================================ versione finale (dopo la revisione)
nm('ottan','#1f8a94',.6,noise=.08,scale=20)
def tempi(f):
    a=2*math.pi*f;S_=lambda d=0:math.sin(a-2*math.pi*d);B_=lambda d=0:.35*(.5-.5*math.cos(4*(a-2*math.pi*d)))+.65*(.5-.5*math.cos(2*(a-2*math.pi*d)));return a,S_,B_,math.exp(-((f-.56)/.085)**2)
def perno(tt,dx,bz):return lambda p:(p[0]*math.cos(tt)+p[2]*math.sin(tt)+dx,p[1],-p[0]*math.sin(tt)+p[2]*math.cos(tt)+bz)
def braccio(L,S_,g,w,r0,r1,r2):L+=catena([(*S_,r0),(*g,r1),(*w,r2)],46)
BIA='#f7eedf'
def mani_bianche(L,G,col,nome,v=.0048,it=4,piatto=0):return corpo(L,pelle_(nome,[((0,0,0),(9,9,9))],chiaro=col,piatto=piatto),G,v,it)
def strumento(G,I,giro,KL,sc,f,k,colpo):
    """mette lo strumento e restituisce le mani: (sfere, polso destro, appoggio, polso sinistro, F)"""
    if JZ:
        F=lambda p:giro(tuple(np.array(KL)+sc*np.array(p)));K=vuoto(KL,(0,0,0),sc,I);sax(K)
        kk=k/sc
        R_,pr=manoSax(.145,-1,k*1.0,F,f);L_,pl=manoSax(.3,1,k*1.0,F,f+.13);return R_+L_,pr,None,pl,F
    F=lambda p:giro(tuple(np.array(KL)+sc*Ry(1.02,p)));K=vuoto(KL,(0,1.02,0),sc,I);chitarra(K)
    L_,pl,D,pr,bordo=maniChit(k,F,f,colpo,sc);return L_+D,pr,bordo,pl,F
def suona(f):
    a,o,b,g=tempi(f);G=vuoto((3.35,-.53,.525),(0,0,-.2),.98);bz=.011*b(.04);tt=.05*o(.04);dx=.014*o(.02)
    I=vuoto((dx,0,bz),(0,tt,0),1,G);giro=perno(tt,dx,bz)
    KL,sc=((-.068,-.21,.03),.92) if JZ else((-.205,-.215,.155),.7)
    H,pr,bordo,pl,F=strumento(G,I,giro,KL,sc,f,1.12,math.sin(4*a))
    L=[((dx*.3,.03,.19+bz*.5),(.128,.112,.17)),((0,.0,.12),(.168,.14,.125)),((dx*.8,.03,.32+bz),(.1,.088,.078))]
    zl=.0 if JZ else -.012
    for v in(-1,1):
        px=v*(.225 if v<0 and JZ else .19);fy=-.255 if JZ else(-.3 if v<0 else -.255)
        L+=[((v*.12,-.06,.07+zl),(.08,.115,.062),(0,0,v*.4))]+catena([(v*.145,-.1,.062+zl,.055),(px*.97,fy+.03,.056,.049)],9)+[((px,fy,.066),(.055,.036,.063))]
    S1,S2=(-.09+dx*.8,.02,.335+bz),(.09+dx*.8,.02,.335+bz)
    if JZ:braccio(L,S1,(-.225,-.075,.215+.01*b(.06)),pr,.052,.044,.036);braccio(L,S2,(.2,-.12,.215+.008*b(.06)),pl,.052,.044,.036)
    else:
        L+=catena([(*S1,.052),(-.225,-.13,.33+.008*b(.06),.046),(*bordo,.037),(*pr,.03)],26);braccio(L,S2,(.215,-.05,.235),pl,.052,.044,.035)
    tz=.024*o(.17);L+=catena([(.11,.12,.06,.036),(.24,.1,.07,.036),(.35,.0,.2,.034),(.42,-.14,.24,.032),(.455,-.27,.17,.03),(.46,-.3,.04+tz*.3,.028),(.49+tz,-.31,-.06,.026),(.555+tz*2,-.31,-.085,.023)],44)
    W=[((dx*.4,-.14,.245+bz),(.082,.1,.125)),((-.225 if JZ else -.19,-.275 if JZ else -.32,.064),(.078,.055,.08)),((.19,-.275,.064),(.078,.055,.08)),((.575+tz*2,-.31,-.09),(.05,.05,.045))]
    corpo(L,pelle_('mc',W),G,.0066,16);mani_bianche(H,G,BIA,'mb')
    for v in(-1,1):cuscinetti(G,(v*(.227 if v<0 and JZ else .192),(-.293 if JZ or v>0 else -.338),.066),(0,v*.15,v*.18))
    if JZ:
        rot=(.05+.05*b(.08)-.09*g,.11*o(.1),0);testa(G,appoggia(F(BOCCA),rot,1.08,(0,-.168,-.078)),rot,'aperti' if g<.6 else 'felici',palp=.1+.75*min(1,g/.6) if g<.6 else 0,guarda=.5*o(.1),soffio=.008*b(.02)+.006*g,k=1.08)
        pp=vuoto((dx*.9,-.108,.4+bz),(.1,.03*o(.1),0),1.45,G)
        for v in(-1,1):ell((v*.036,0,0),(.034,.016,.026),M['ottan'],pp,(0,v*.25,0));ell((v*.02,-.012,0),(.012,.006,.015),M['ottan'],pp)
        ell((0,-.01,0),(.014,.014,.015),M['ottan'],pp)
    else:testa(G,(dx*1.3,-.03,.56+bz*1.6),(.03+.05*b(.08)-.1*g,.1*o(.1),.05*o(.1)-.04),'lenti',True,k=1.08)
def respiro(f):
    """inspira 40%, espira 50%, pausa 10%"""
    if f<.4:return .5-.5*math.cos(math.pi*f/.4)
    if f<.9:return .5+.5*math.cos(math.pi*(f-.4)/.5)
    return 0
def dorme(f):
    s=respiro(f%1);s2=respiro((f-.05)%1);G=vuoto((3.345,-.53,.52),(0,0,-.2),1.02);h=1+.06*s;w=1+.015*s
    L=[((.06,.05,.135*h),(.235*w,.185,.142*h)),((.17,-.03,.105*(1+.05*s2)),(.14*w,.155,.112*(1+.05*s2))),((-.07,.02,.11*h),(.17,.16,.115*h))]
    L+=catena([(-.15,-.12,.05,.05),(-.2,-.25,.036,.041)],8)+catena([(-.02,-.14,.05,.05),(-.01,-.275,.036,.041)],8)
    L+=catena([(.27,.06,.07,.04),(.325,-.1,.055,.038),(.27,-.235,.048,.037),(.17,-.285,.045,.035),(.095,-.292,.045,.032)],36)
    for x0,y0 in((-.205,-.285),(-.01,-.312)):L+=[((x0,y0,.034),(.044,.03,.032))]+[((x0+q*.022,y0-.021,.03),(.0155,.017,.022)) for q in(-1,0,1)]
    corpo(L,pelle_('ms',[((-.205,-.31,.036),(.07,.068,.06)),((-.01,-.335,.036),(.07,.068,.06)),((.075,-.3,.045),(.052,.06,.055))]),G,.006,12)
    testa(G,(-.115,-.165,.175+.008*s2),(.17+.02*s2,-.13,-.06),'chiusi',k=.96)
    if JZ:K=vuoto((.235,.2,.12),(-.12,.1,.0),1.1,G);sax(K)
    else:K=vuoto((.17,.19,.02),(-.12,.14,.05),.74,G);chitarra(K)
def foulard(G,p,rot,k=1):
    e=vuoto(p,rot,k,G);P=[(.074*math.cos(q),.066*math.sin(q),.012*math.sin(q),.017) for q in[2*math.pi*i/14 for i in range(15)]];tubo(P,M['ottan'],e,70,16)
    corpo([((0,-.072,-.012),(.021,.017,.019))]+catena([(-.006,-.076,-.024,.014),(-.03,-.08,-.06,.024),(-.045,-.078,-.095,.012)],10)+catena([(.006,-.076,-.024,.014),(.03,-.082,-.052,.022),(.05,-.08,-.08,.011)],10),M['ottan'],e,.004,4)
def suonaB(f):
    a,o,b,g=tempi(f);G=vuoto((3.35,-.52,.53),(0,0,-.2),.95);bz=.01*b(.04);tt=.058*o(.04);dx=.02*o(.02)
    I=vuoto((dx,0,bz),(0,tt,0),1,G);giro=perno(tt,dx,bz)
    KL,sc=((-.07,-.215,.03),.93) if JZ else((-.2,-.24,.188),.7)
    H,pr,bordo,pl,F=strumento(G,I,giro,KL,sc,f,1.0,math.sin(4*a));ft=.04*max(0,math.sin(4*a))
    L=[((0,.03,.1),(.122,.118,.098)),((dx*.4,.03,.2),(.094,.084,.1)),((dx*.8,.012,.315+bz),(.118,.094,.094)),((dx,.0,.41+bz),(.052,.05,.06))]
    L+=catena([(.07,-.04,.06,.066),(.13,-.3,.045,.05),(.12,-.365,-.13,.037),(.11,-.37,-.3,.033)],34)+[((.11,-.425,-.335),(.046,.078,.032)),((.11,-.465,-.335),(.05,.045,.03))]
    L+=catena([(-.07,-.04,.08,.066),(.03,-.29,.1,.05),(.16,-.375,.0,.037),(.225,-.4,-.085+ft*.3,.032)],34)+[((.262,-.44,-.1+ft),(.058,.05,.034),(0,.35,-.5)),((.295,-.465,-.1+ft*1.5),(.04,.042,.034))]
    S1,S2=(-.1+dx*.8,.01,.345+bz),(.1+dx*.8,.01,.345+bz)
    if JZ:braccio(L,S1,(-.235,-.075,.21+.01*b(.06)),pr,.046,.036,.027);braccio(L,S2,(.215,-.11,.215),pl,.046,.036,.027)
    else:L+=catena([(*S1,.046),(-.23,-.13,.36+.008*b(.06),.039),(*bordo,.03),(*pr,.024)],28);braccio(L,S2,(.225,-.05,.25),pl,.046,.036,.026)
    z=.034*o(.17);L+=catena([(.09,.12,.06,.034),(.22,.12,.1,.032),(.36,.03,.24,.03),(.43,-.12,.36+z*.3,.029),(.47,-.18,.5+z*.5,.029),(.44+z,-.2,.6,.028),(.37+z*1.5,-.2,.62,.024),(.345+z*1.6,-.2,.575,.016)],60)
    W=[((dx*.7,-.12,.26),(.075,.095,.17)),((.11,-.455,-.345),(.07,.1,.055)),((.292,-.46,-.1+ft),(.075,.08,.07)),((.365+z*1.5,-.2,.6),(.05,.05,.075))]
    corpo(L,pelle_('bc',W,altri=[([((.395+z*.1,.0,.27),(.05,.06,.014)),((.432+z*.2,-.1,.35+z*.3),(.05,.06,.014)),((.462+z*.3,-.15,.43+z*.4),(.05,.06,.014)),((.47+z*.5,-.18,.51+z*.5),(.05,.06,.014))],'#6b3d22')],**BB),G,.0062,11);mani_bianche(H,G,BB['chiaro'],'bb')
    if JZ:rot=(.09+.05*b(.08)-.08*g,.12*o(.1),.05*o(.1)-.03);P=appoggia(F(BOCCA),rot,1.1,(0,-.178,-.07))
    else:rot=(.0+.04*b(.08)-.12*g,.12*o(.1),.07*o(.1)-.06);P=(dx*1.5,-.03,.535+bz*1.5)
    testaB(G,P,rot,min(1,.12+.88*g),not JZ,1.1,(o(.1)*.5,-.1),.008*b(.02) if JZ else 0,cigl=.007*b(.1)+.01*g,felice=not JZ,bocca=b(.05)*.7+.5)
    foulard(G,(dx,-.004,.425+bz),(.12,.05*o(.06),0))
def dormeB(f):
    s=respiro(f%1);s2=respiro((f-.08)%1);G=vuoto((3.35,-.52,.52),(0,0,-.12),1.0);pz=.03*math.sin(2*math.pi*(f-.2))
    L=[((.03,.0,.115*(1+.07*s)),(.17,.13,.112*(1+.07*s)),(0,.1,0)),((.19,-.0,.115),(.13,.14,.115)),((-.13,-.03,.15*(1+.06*s2)),(.12,.115,.098*(1+.07*s2)),(0,.35,0)),((-.235,-.07,.2),(.065,.06,.06))]
    L+=catena([(.2,-.05,.12,.09),(.08,-.21,.1,.062),(.17,-.3,.03,.036),(.26,-.315,.025,.032)],24)+[((.29,-.325,.026),(.05,.036,.03))]+[((.322,-.325+q*.0,.026+q*.019),(.018,.02,.0125)) for q in(-1,0,1)]
    L+=catena([(-.17,-.13,.16+.006*s2,.048),(-.27,-.28,.145,.038),(-.335,-.36,.05,.03),(-.335+pz*.6,-.375,-.06,.028)],26)+[((-.335+pz,-.382,-.095),(.034,.032,.044))]+[((-.335+pz*1.2+i*.02,-.4,-.13),(.0135,.0145,.02)) for i in(-1,0,1)]
    L+=catena([(-.2,-.1,.15,.045),(-.3,-.2,.155,.036),(-.42,-.25,.158,.033)],14)+[((-.44,-.26,.158),(.045,.038,.03))]
    L+=catena([(.27,.05,.08,.036),(.38,-.02,.17,.034),(.43,-.16,.16,.032),(.45,-.3,.08,.03),(.45,-.325,-.05,.029),(.43,-.33,-.17,.027),(.37,-.33,-.21,.022),(.345,-.33,-.175,.014)],54)
    corpo(L,pelle_('bs',[((-.335+pz,-.39,-.105),(.06,.06,.062)),((-.455,-.27,.158),(.065,.07,.06)),((.31,-.33,.026),(.066,.06,.06)),((.355,-.33,-.195),(.05,.05,.055)),((-.03,-.14,.09),(.14,.05,.085))],altri=[([((.452,-.31,.0),(.06,.06,.013)),((.447,-.32,-.07),(.06,.06,.013)),((.43,-.23,.125),(.06,.013,.06))],'#6b3d22')],**BB),G,.0062,10)
    testaB(G,(-.315,-.2,.262+.007*s2),(.13+.02*s2,-.3,-.1),1,None,1.06,baffi=(.42,.8));foulard(G,(-.25,-.1,.215+.004*s2),(.1,-.9,.0),.95)
    if JZ:K=vuoto((.24,.2,.13),(-.12,.1,.0),1.1,G);sax(K)
    else:K=vuoto((.15,.2,.02),(-.12,.14,.05),.74,G);chitarra(K)
# ---------------------------------------------------------------- C · comico, ridisegnato
VC=dict(base='#8b69c2',chiaro='#fdf0d8',piatto=.13);VS='#513583'
for n_,c_ in(('nasP','#e4506b'),('manC','#8b69c2'),('basP','#e2a72c'),('occC','#fffdf2')):piatto(n_,c_,.14)
def palpC(e,rx,ry,rz,q):
    if q<=.02:return
    o=ell((0,0,0),(rx,ry,rz),M['manC'],e);z=rz-2*rz*min(q,.999);tg=box(-.2,.2,-.2,.2,0,.3,M['manC'],0,par=e);tg.location=(0,0,z);tg.rotation_euler=(-.3,0,0);tg.hide_render=True;b=o.modifiers.new('b','BOOLEAN');b.object=tg;b.operation='INTERSECT';b.solver='EXACT'
def testaC(G,loc,rot,chiusi=0,cap=None,k=1,sguardo=(0,0),bocca=0,gonfio=0,stira=0,sorr=0,baffi=(1,1)):
    T=vuoto(loc,rot,k,G);T.scale=(k*(1-stira*.5),k*(1-stira*.5),k*(1+stira));gn=gonfio
    # testa stretta, musone largo con le basette, occhioni che si toccano
    L=[((0,.02,.06),(.108,.098,.122)),((-.066,-.076,-.052),(.088+gn,.08+gn*.6,.064+gn*.5)),((.066,-.076,-.052),(.088+gn,.08+gn*.6,.064+gn*.5)),((0,-.096,-.034),(.06,.07,.052)),((0,-.068,-.108-.03*bocca),(.074,.066,.042))]
    for v in(-1,1):
        L+=catena([(v*.062,.02,.135,.05),(v*.108,.024,.215,.037),(v*.148,.03,.292,.012)],18)
        for zz,lu in((-.012,.2),(-.052,.212),(-.088,.182)):L+=catena([(v*.115,-.03,zz,.036),(v*.165,-.02,zz-.008,.02),(v*lu,-.012,zz-.002,.0055)],11)
    if not cap:L+=catena([(0,.0,.165,.032),(-.018,-.01,.222,.02),(.022,-.016,.258,.005)],12)+catena([(.01,.0,.165,.03),(.045,-.0,.21,.018),(.09,-.006,.212,.005)],12)+catena([(-.01,.0,.16,.028),(-.05,-.0,.2,.016),(-.082,-.006,.226,.005)],10)
    HD=corpo(L,pelle_('ct',[((0,-.16,-.08-.015*bocca),(.178,.16,.082+.03*bocca))],altri=[([((v*.15,.03,.298),(.05,.08,.06)) for v in(-1,1)],VS)],**VC),T,.006,6)
    for v in(-1,1):ell((v*.104,-.008,.2),(.0205,.01,.05),M['linC'],T,(0,v*.52,0))
    ell((0,-.172,-.004),(.036,.027,.026),M['nasP'],T).name='naso';ell((-.012,-.1955,.007),(.0095,.0035,.006),M['occC'],T).name='baffo'
    for v in(-1,1):
        for q in(-1,0,1):tub([(v*(.078+.17*t*baffi[(v+1)//2]),-.15+.08*t*t,-.055+q*.014+q*.05*t-.05*t*t,.003*(1-t)+.0012) for t in(0,.33,.66,1)],M['nerC'],T).name='baffo'
        big=v<0;rx,ry,rz=(.052,.041,.078) if big else(.0485,.039,.071);e=vuoto((v*(.047 if big else .045),-.071,.095 if big else .092),(0,v*.07,v*.06),1,T)
        if chiusi<.98:
            ell((0,0,0),(rx,ry,rz),M['occC'],e);px,pz=-v*.019+sguardo[0]*.014,sguardo[1]*.026-.012;py=-ry*math.sqrt(max(.1,1-(px/rx)**2-(pz/rz)**2));ell((px,py+.004,pz),(.0145,.0085,.0235),M['nerC'],e).name='baffo';ell((px-.005,py-.004,pz+.0105),(.0045,.0024,.006),M['occC'],e).name='baffo'
            palpC(e,rx*1.045,ry*1.06,rz*1.04,.05+.95*chiusi if chiusi>0 else .07)
        else:
            ell((0,0,0),(rx*.97,ry*.8,rz*.84),M['manC'],e);q=1 if sorr else -1
            tub([(c_*rx*.88,-ry*.82*math.sqrt(max(.03,1-c_*c_*.9)),q*.018*(1-c_*c_)-.008,.0056 if abs(c_)<.8 else .003) for c_ in(-1,-.6,0,.6,1)],M['nerC'],e).name='baffo'
        if not cap:riga(HD,arco3((v*.026,.182),(v*.06,.205),(v*.092,.176)),.0085,M['nerC'],T,.002).name='baffo'
    if bocca>0:
        q_=bocca;toppa(HD,[(-.05,-.075),(-.025,-.068),(0,-.066),(.025,-.068),(.05,-.075)],[(-.05,-.08),(-.036,-.105-.03*q_),(0,-.115-.04*q_),(.036,-.105-.03*q_),(.05,-.08)],M['golC'],T,.002).name='baffo';toppa(HD,[(-.026,-.1-.024*q_),(0,-.092-.02*q_),(.026,-.1-.024*q_)],[(-.026,-.102-.026*q_),(0,-.111-.037*q_),(.026,-.102-.026*q_)],M['linC'],T,.0032).name='baffo'
        riga(HD,[(-.054,-.079),(-.025,-.066),(0,-.064),(.025,-.066),(.054,-.079)],.0042,M['nerC'],T,.003).name='baffo'
    elif sorr:   # sorriso largo, angoli in su, un dentone
        giu=.02*sorr;toppa(HD,[(-.122,-.03),(-.06,-.064),(0,-.074),(.06,-.064),(.122,-.03)],[(-.12,-.034),(-.072,-.1-giu),(0,-.12-giu),(.072,-.1-giu),(.12,-.034)],M['golC'],T,.002).name='baffo'
        toppa(HD,[(-.11,-.037),(-.06,-.064),(0,-.074),(.06,-.064),(.11,-.037)],[(-.104,-.047),(-.06,-.083),(0,-.095),(.06,-.083),(.104,-.047)],M['denC'],T,.003).name='baffo'
        toppa(HD,[(-.034,-.1-giu*.5),(0,-.103-giu*.5),(.034,-.1-giu*.5)],[(-.03,-.105-giu),(0,-.113-giu),(.03,-.105-giu)],M['linC'],T,.003).name='baffo'
        for x in(-.066,-.033,.0,.033,.066):riga(HD,[(x,-.074+x*x*2.6),(x,-.083+x*x*2.8),(x,-.094+x*x*3.2)],.0026,M['nerC'],T,.004).name='baffo'
        riga(HD,[(-.13,-.022),(-.06,-.063),(0,-.073),(.06,-.063),(.13,-.022)],.0045,M['nerC'],T,.0035).name='baffo';riga(HD,[(-.124,-.03),(-.072,-.101-giu),(0,-.121-giu),(.072,-.101-giu),(.124,-.03)],.0036,M['nerC'],T,.003).name='baffo'
    if not JZ or bocca>0:riga(HD,[(0,-.032),(0,-.05),(0,-.068)],.0034,M['nerC'],T,.001).name='baffo'
    if cap=='basco':
        e=vuoto((.012,.0,.172),(-.14,.2,0),1.12,T);corpo([((-.012,0,.014),(.112,.104,.03)),((0,0,-.006),(.082,.078,.018)),((-.012,0,.042),(.012,.012,.014)),((-.01,0,.054),(.007,.007,.014))],M['basP'],e,.0055,8)
    if cap=='pag':
        e=vuoto((.0,-.006,.168),(-.18,.1,0),.98,T);cil(0,0,.008,.13,.013,M['scaC'],'z',72,.005,par=e);cil(0,0,.046,.082,.075,M['scaC'],'z',72,.014,par=e,r2=.076);cil(0,0,.026,.085,.026,M['gilC'],'z',72,.002,par=e)
    return T
MACC=[((.0,0,0),(1e-4,1e-4,1e-4))]
def scarpaC(L,p,d,ap):   # piedone con tre dita segnate
    x,y,z=p;L+=[((x,y,z),(.05,.085,.04),(-ap,0,d)),((x+math.sin(d)*.05,y-.055,z-.002+ap*.04),(.058,.045,.044),(-ap,0,d))]+[((x+math.sin(d)*.075+q*.034,y-.088+abs(q)*.008,z-.006+ap*.075),(.023,.025,.031)) for q in(-1,0,1)]
def suonaC(f):
    a,o,b,g=tempi(f);G=vuoto((3.35,-.52,.53),(0,0,-.2),.95);st=.045*math.cos(4*a);bz=.028*b(.04);tt=.12*o(.04);dx=.036*o(.02)
    I=vuoto((dx,0,bz),(0,tt,0),1,G);giro=perno(tt,dx,bz)
    KL,sc=((-.07,-.215,.035),.93) if JZ else((-.2,-.225,.205),.71)
    H,pr,bordo,pl,F=strumento(G,I,giro,KL,sc,f,1.3 if JZ else 1.25,1.2*math.sin(4*a))
    L=[((0,.02,.105),(.148+.012*b(),.125,.1)),((dx*.3,-.0,.19),(.128,.112,.11*(1+st))),((dx*.8,.02,.31+bz),(.09,.075,.08))]+catena([(dx*.8,.01,.36+bz,.044),(dx,-.0,.42+bz,.038),(dx*1.2,-.0,.47+bz,.042)],10)
    P=[]
    for v in(-1,1):
        if JZ and v<0:
            L+=catena([(-.065,-.03,.072,.055),(-.225,-.115,.062,.04),(-.18,-.2,.05,.034),(-.09,-.222,.045,.031)],54)
            P+=[((-.03,-.226,.048),(.066,.037,.037)),((.016,-.23,.05),(.042,.038,.045))]+[((.052,-.236,.05+u*.027),(.024,.023,.0185)) for u in(-1,0,1)];continue
        tap=max(0,math.sin(4*a+(0 if v>0 else math.pi)))*.055;kx,ky,kz=(.215,-.27,.11) if v>0 else(-.185,-.255,.075);fx,fy=(.235,-.43) if v>0 else(-.2,-.385)
        L+=catena([(v*.07,-.03,.07,.055),(kx,ky,kz+tap*.4,.038),(fx*.95,fy+.03,-.08+tap*.5,.031),(fx,fy+.02,-.235+tap*.3,.031)],60);scarpaC(P,(fx,fy-.03,-.275+tap*.7),v*.3,tap*5)
    S1,S2=(-.078+dx*.8,.015,.35+bz),(.078+dx*.8,.015,.35+bz)
    if JZ:braccio(L,S1,(-.24,-.08,.2+.02*b(.06)),pr,.036,.029,.026);braccio(L,S2,(.24,-.1,.21+.02*b(.1)),pl,.036,.029,.026)
    else:L+=catena([(*S1,.036),(-.235,-.13,.37+.014*b(.06),.03),(*bordo,.027),(*pr,.024)],44);braccio(L,S2,(.245,-.04,.25-.014*o(.06)),pl,.036,.029,.025)
    z=.055*o(.17);TL=[(.09,.1,.06,.036),(.24,.1,.08,.034),(.36,.0,.2,.034),(.45+z*.4,-.12,.3,.036),(.43+z,-.18,.43,.04),(.49+z*1.4,-.2,.54,.044),(.46+z*2,-.2,.63,.034),(.42+z*2,-.2,.66,.012)]
    L+=catena(TL,70)
    corpo(L,pelle_('cc',[((dx*.5,-.13,.2),(.1,.1,.155))],altri=[([((.46+z*1.8,-.2,.63),(.1,.09,.1))],VS)],**VC),G,.0064,7)
    corpo(P,pelle_('cm',[((0,0,0),(9,9,9))],**VC),G,.0056,3);mani_bianche(H,G,VC['chiaro'],'ch',.0046,3,.12)
    if JZ:rot=(.08+.06*b(.08)-.1*g,.17*o(.1),.05*o(.1));P_=appoggia(F(BOCCA),rot,.94,(0,-.153,-.078))
    else:rot=(-.02+.06*b(.08)-.14*g,.17*o(.1),.09*o(.1)-.03);P_=(dx*1.4,-.03,.575+bz*1.6)
    ch=min(1,g*1.25);testaC(G,P_,rot,ch if ch>.04 else 0,'basco' if JZ else 'pag',.94,(o(.1),-.1+.3*b(.1)),0,(.016*b(.02)+.01*g) if JZ else 0,st*.8,0 if JZ else .4+.6*b(.05))
def dormeC(f):
    s=respiro(f%1);s2=respiro((f-.06)%1);lab=.05*math.sin(2*math.pi*f*9)*(1 if .42<f%1<.88 else 0);G=vuoto((3.35,-.52,.52),(0,0,-.1),1.0);h=1+.2*s
    L=[((.0,-.06,.115*h),(.18,.145,.125*h)),((.13,-.05,.1),(.12,.12,.1)),((-.15,-.05,.115),(.105,.1,.085))]+catena([(-.2,-.06,.13,.045),(-.27,-.09,.17,.042)],8);P=[]
    for q,(kx,kz,ex,ez) in enumerate(((.32,.35,.5,.2),(.3,.27,.5,.07))):
        y=-.03-.17*q;L+=catena([(.15,y+.0,.12,.055),(kx,y-.02,kz,.037),(ex,y-.03,ez,.03)],60);P+=[((ex+.045,y-.04,ez+.02),(.042,.05,.085),(0,.25,0)),((ex+.07,y-.045,ez+.085),(.044,.058,.055),(0,.25,0))]+[((ex+.062+(.0),y-.045+u*.034,ez+.118),(.026,.022,.026)) for u in(-1,0,1)]
    L+=catena([(.18,-.1,.06,.034),(.24,-.3,.04,.032),(.25,-.38,-.06,.034),(.22,-.39,-.2,.04),(.27,-.39,-.31,.042),(.36,-.39,-.32,.03),(.385,-.39,-.27,.011)],60)
    corpo(L,pelle_('cs',[((-.0,-.16,.15),(.155,.12,.12))],altri=[([((.32,-.39,-.31),(.1,.09,.075))],VS)],**VC),G,.0064,7)
    # braccia a parte: così il verde resta verde anche sulla pancia
    pn=.02*math.sin(2*math.pi*(f-.2));A1=catena([(-.15,-.13,.13,.036),(-.17,-.33,.1,.03),(-.165+pn*.3,-.39,-.08,.028),(-.155+pn,-.4,-.24,.028)],50);A2=catena([(-.13,-.12,.18,.036),(-.09,-.19,.215*h,.03),(.0,-.185,.245*h,.027)],40)
    corpo(A1+A2,pelle_('ca',[MACC[0]],**VC),G,.0058,5)
    def zampa(c,d,k):
        d=np.array(d,float);d/=np.linalg.norm(d);n=np.cross(d,(0,1,0));c=np.array(c);R=[(tuple(c),(.036*k,.03*k,.036*k))]
        for q in(-1,0,1):R+=dito([tuple(c+d*.02*k+n*q*.022*k),tuple(c+d*.05*k+n*q*.026*k),tuple(c+d*.066*k+n*q*.025*k+np.array((0,.008,0)))],(.0145*k,.014*k,.013*k),8)
        return R+dito([tuple(c+n*.028*k),tuple(c+n*.05*k+d*.018*k)],(.0135*k,.0125*k),5)
    mani_bianche(zampa((-.153+pn*1.2,-.402,-.285),(.0+pn*3,0,-1),1.15)+zampa((.045,-.19,.25*h),(1,0,-.35),1.1),G,VC['chiaro'],'ch',.0048,3,.12);corpo(P,pelle_('cm',[((0,0,0),(9,9,9))],**VC),G,.0056,3)
    testaC(G,(-.36,-.16,.235+.008*s2),(-.12,-.62,-.12),1,None,.98,bocca=.3+.7*s+lab,baffi=(.45,.7))
    if JZ:K=vuoto((.1,.22,.16),(-.12,.06,.0),1.08,G);sax(K)
    else:K=vuoto((.07,.15,.1),(-.12,.1,.05),.74,G);chitarra(K)

# ================================================================ B (disegno classico) e D (via di mezzo): occhi disegnati sul muso, non palline
for n_,c_,e_ in(('biaF','#fffdf3',.3),('pupF','#120c12',.05),('lucF','#ffffff',.7),('verF','#4fae62',.22),('azzF','#4a9fd8',.25),('lineB','#3b1c10',.03),('lineD','#2b1512',.03),('golF','#6b1c26',.12),('linF','#ef8f8a',.2),('denF','#fffdf4',.25),('naB','#c9645e',.15),('naD','#e58a80',.18),('rosF','#f0a79c',.15),('senF','#e0a92f',.1),('ottF','#1f94a0',.12),('feltD','#7c2f3b',.1),('fasD','#e8c05a',.12)):piatto(n_,c_,e_,.75)
SB=dict(n='B',base='#c9793f',chiaro='#fdf0d6',piatto=.09,scuro='#6f3a1c',iride='verF',linea='lineB',naso='naB',mano='#fdf0d6',k=1.0)
SD=dict(n='D',base='#f1dfc0',chiaro='#fff6e4',piatto=.09,scuro='#5a3426',iride='azzF',linea='lineD',naso='naD',mano='#5a3426',k=1.14)
for n_,c_,e_ in(('teaF','#3aa39a',.22),('lineE','#0d0b12',.03),('naE','#e08a80',.16),('copp','#efe0bf',.14),('coppS','#23616e',.12),('papR','#c8202c',.16),('oroF','#f0c050',.15),('bottE','#4a2a18',.1)):piatto(n_,c_,e_,.75)
SE=dict(n='E',base='#34323f',chiaro='#fdf7ea',piatto=.12,scuro='#34323f',arancio='#34323f',iride='pupF',linea='lineE',naso='naE',mano='#fdf7ea',gile='#34323f',camicia='#fdf7ea',k=1.25,punto=1)
def occhio2D(HD,T,v,su,giu,q,S,sg=(0,0),r_=(.021,.03),sp=1,ciglia=True):
    """occhio disegnato: bianco, iride, pupilla e luce seguono la superficie del muso; q abbassa la palpebra. x cresce verso l'esterno"""
    A=spezza([(x,z) for x,z in su],28);B=spezza([(x,z) for x,z in giu],28);A=A*(1-q)+B*q;ln=M[S['linea']];X=lambda P:[(v*x,z) for x,z in P]
    if q<.9:
        toppa(HD,X(A),X(B),M['biaF'],T,.0016,28,7).name='baffo';xt=lambda x:np.interp(x,A[:,0],A[:,1]);xb=lambda x:np.interp(x,B[:,0],B[:,1]);cx=(A[0,0]*.52+A[-1,0]*.48)+v*sg[0]*.012;c0=spezza([(x,z) for x,z in su],28);cz=(np.interp(cx,c0[:,0],c0[:,1])*.47+xb(cx)*.53)+sg[1]*.012
        def disco2(cx,cz,rx,rz,m,off,clip=True,name='baffo'):
            P=[]
            for a in[2*math.pi*i/44 for i in range(44)]:
                t=1.
                if clip:
                    while t>.04:
                        x,z=cx+rx*t*math.cos(a),cz+rz*t*math.sin(a)
                        if A[0,0]<=x<=A[-1,0] and xb(x)<=z<=xt(x):break
                        t-=.03
                P.append((cx+rx*t*math.cos(a),cz+rz*t*math.sin(a)))
            cc=(cx,min(max(cz,xb(cx)+.002),xt(cx)-.002));R=[];n=len(P)
            for j in range(1,6):R+=[(v*(cc[0]+(p[0]-cc[0])*j/5),cc[1]+(p[1]-cc[1])*j/5) for p in P]
            V=proietta(HD,[(v*cc[0],cc[1])]+R,off);F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+j*n+i,1+(j+1)*n+i,1+(j+1)*n+(i+1)%n,1+j*n+(i+1)%n) for j in range(4) for i in range(n)]
            me=bpy.data.meshes.new('d2');me.from_pydata(V,[],F);me.update();o=ob(name,me,m,T)
            for p in me.polygons:p.use_smooth=True
        l_=v*-.007;hz=cz+r_[1]*.38
        if S.get('punto'):disco2(cx,cz,*r_,M['pupF'],.0027);disco2(cx-.0032,cz+r_[1]*.36,r_[0]*.3,r_[1]*.26,M['lucF'],.0036);hz=9
        else:disco2(cx,cz,r_[0]*1.13,r_[1]*1.1,ln,.0022);disco2(cx,cz,*r_,M[S['iride']],.0027);disco2(cx,cz,r_[0]*.6,r_[1]*.66,M['pupF'],.0033)
        if xt(cx+l_)>hz+.004:disco2(cx+l_,hz,r_[0]*.33,r_[1]*.27,M['lucF'],.004)
        if not S.get('punto'):disco2(cx-l_*.9,cz-r_[1]*.45,r_[0]*.15,r_[1]*.12,M['lucF'],.004)
        tub([(*p,.0013*sp) for p in proietta(HD,X(B[2:-1:4]),.0012)],ln,T).name='baffo'
    L=[tuple(p) for p in A[::4]];
    if ciglia:L+=[(A[-1,0]+.006,A[-1,1]+.0025*(1-q)-.001*q)]
    n=len(L);tub([(*p,sp*(.0022+.0046*math.sin(math.pi*min(1,(i+.6)/(n-.6)))**.8)*(1 if i<n-1 else .35)) for i,p in enumerate(proietta(HD,X(L),.0022))],ln,T).name='baffo'
    if .02<=q<.9 or q<.9:
        C0=spezza([(x,z) for x,z in su],28);tub([(v*p[0],p[1],p[2],.0012*sp) for p in [ (abs(q_[0]),q_[1],q_[2]) for q_ in proietta(HD,X([(x+.002,z+.0125) for x,z in C0[5:-3:4]]),.001)]],ln,T).name='baffo'
def boccaF(HD,T,S,w,z0,aperta,sp=1,zt=-.052):
    ln=M[S['linea']]
    if aperta<=0:
        for v in(-1,1):riga(HD,arco3((0,z0),(v*w*.36,z0-.03),(v*w*.78,z0+.004)),.0034*sp,ln,T,.0012).name='baffo'
        for v in(-1,1):riga(HD,arco3((v*w*.74,z0+.009),(v*w*.84,z0+.006),(v*w*.86,z0-.002),5),.0026*sp,ln,T,.0012).name='baffo'
    else:
        g=.02+.024*aperta;U=[(-w,z0+.022),(-w*.52,z0-.002),(0,z0-.008),(w*.52,z0-.002),(w,z0+.022)];D=[(-w*.98,z0+.018),(-w*.62,z0-.014-g*.72),(0,z0-.018-g),(w*.62,z0-.014-g*.72),(w*.98,z0+.018)]
        toppa(HD,U,D,M['golF'],T,.0018).name='baffo';toppa(HD,[(x*.86,z-.001) for x,z in U],[(x*.82,z-.012) for x,z in U],M['denF'],T,.0028).name='baffo'
        toppa(HD,[(-w*.4,z0-.012-g*.62),(0,z0-.006-g*.52),(w*.4,z0-.012-g*.62)],[(-w*.4,z0-.013-g*.74),(0,z0-.017-g*.94),(w*.4,z0-.013-g*.74)],M['linF'],T,.0028).name='baffo'
        riga(HD,[(-w*1.07,z0+.03)]+U+[(w*1.07,z0+.03)],.0038*sp,ln,T,.003).name='baffo';riga(HD,D,.003*sp,ln,T,.0026).name='baffo'
    riga(HD,[(0,zt),(0,(zt+z0)/2),(0,z0-(0 if aperta<=0 else .006))],.003*sp,ln,T,.0012).name='baffo'
def nasoF(HD,T,S,z,r_):
    y=proietta(HD,[(0,z)],0)[0][1];corpo([((-r_*.55,y-.004,z+r_*.2),(r_*.62,r_*.62,r_*.46)),((r_*.55,y-.004,z+r_*.2),(r_*.62,r_*.62,r_*.46)),((0,y-.005,z-r_*.18),(r_*.5,r_*.58,r_*.5))],M[S['naso']],T,.0032,5).name='naso';ell((-r_*.42,y-.004-r_*.62,z+r_*.36),(r_*.24,r_*.1,r_*.14),M['lucF'],T).name='baffo'
def testaF(G,loc,rot,S,q=0,k=1,sg=(0,0),aperta=0,gonfio=0,cap=None,cigl=0,baffi=(1,1),dolce=False):
    T=vuoto(loc,rot,k,G);b_=S['n']=='B';gn=gonfio;ln=M[S['linea']]
    if b_:   # viso a cuore, muso piccolo, basette morbide
        L=[((0,.012,.036),(.15,.132,.126)),((-.076,-.034,-.032),(.084+gn,.08,.066+gn*.4)),((.076,-.034,-.032),(.084+gn,.08,.066+gn*.4)),((0,-.088,-.005),(.05,.056,.056)),((-.03,-.12,-.052),(.044,.042,.034)),((.03,-.12,-.052),(.044,.042,.034)),((0,-.092,-.088-.018*aperta),(.05,.046,.034))]
        for v in(-1,1):
            L+=catena([(v*.09,-.012,-.012,.05),(v*.156,-.004,-.03,.032),(v*.202,.006,-.022,.006)],14)+catena([(v*.085,-.012,-.05,.05),(v*.146,.0,-.076,.028),(v*.18,.006,-.082,.006)],14)
            for i in range(12):u=i/11;L.append(((v*(.088+.062*u+.016*u*u),.015+.01*u,.1+.145*u),(.07*(1-u)**.72+.008,.032*(1-u)+.008,.026),(0,v*.42,0)))
        if not cap:L+=catena([(0,-.05,.13,.036),(.022,-.085,.18,.024),(.064,-.09,.186,.006)],12)+catena([(-.018,-.045,.132,.034),(-.028,-.078,.194,.02),(.006,-.09,.226,.005)],12)
        ch=[((0,-.18,-.07-.01*aperta),(.092,.13,.056+.02*aperta)),((0,-.18,.01),(.03,.13,.075))]
        sc=[((v*.172,.02,.262),(.06,.09,.055)) for v in(-1,1)]+[((0,-.1,.17),(.008,.1,.04)),((.036,-.1,.165),(.0075,.1,.032)),((-.036,-.1,.165),(.0075,.1,.032))]+[((v*.165,-.05,z_),(.045,.09,.007)) for v in(-1,1) for z_ in(-.004,-.036)]
        su,giu,ri=[(.021,.003),(.036,.056),(.066,.077),(.099,.036)],[(.021,.003),(.043,-.016),(.074,-.009),(.099,.036)],(.0245,.0385);bo=(.066,-.072);na=(-.03,.017);nz=.0
        so=[(.024,.106),(.058,.13),(.106,.103)];ore=((.124,-.02,.165),(.033,.011,.056),.42)
    elif S['n']=='E':    # faccione largo, guance piene, doppio mento, orecchie corte
        L=[((0,.012,.035),(.165,.14,.115)),((-.108,-.028,-.058),(.11+gn,.1,.08+gn*.5)),((.108,-.028,-.058),(.11+gn,.1,.08+gn*.5)),((0,-.05,-.118-.012*aperta),(.135,.1,.056)),((0,-.095,-.005),(.056,.056,.052)),((-.032,-.13,-.05),(.046,.042,.034)),((.032,-.13,-.05),(.046,.042,.034)),((0,-.108,-.09-.016*aperta),(.046,.046,.03))]
        for v in(-1,1):
            L+=catena([(v*.098,.01,.08,.064),(v*.136,.012,.165,.046),(v*.168,.015,.258,.011)],20)
            for zz,lu,za in((-.026,.262,-.02),(-.07,.27,-.078),(-.108,.243,-.132)):L+=catena([(v*.165,-.015,zz,.045),(v*.22,-.004,(zz+za)/2,.024),(v*lu,.002,za,.006)],12)
        ch=[((0,-.18,-.078-.01*aperta),(.098,.13,.056+.02*aperta)),((0,-.18,.0),(.017,.13,.07)),((0,-.12,-.16),(.12,.12,.055))];sc=[((9,9,9),(.01,.01,.01))]
        su,giu,ri=[(.0075,.045),(.0165,.0745),(.045,.0875),(.0735,.0745),(.0825,.045)],[(.0075,.045),(.0165,.0165),(.045,.0045),(.0735,.0165),(.0825,.045)],(.0115,.0155);bo=(.074,-.072);na=(-.02,.021)
        so=[(.016,.108),(.048,.128),(.09,.106)];ore=((.133,-.03,.158),(.026,.011,.056),.36)
    else:    # più caricatura: musone, occhi alti e vicini, orecchie grandi
        L=[((0,.018,.056),(.13,.112,.124)),((-.056,-.078,-.052),(.078+gn,.07+gn*.6,.056+gn*.4)),((.056,-.078,-.052),(.078+gn,.07+gn*.6,.056+gn*.4)),((0,-.092,-.03),(.056,.064,.05)),((0,-.066,-.1-.024*aperta),(.07,.062,.042))]
        for v in(-1,1):
            L+=catena([(v*.066,.02,.135,.054),(v*.108,.024,.212,.041),(v*.146,.03,.284,.013)],18)
            for zz,lu,za in((-.02,.196,-.012),(-.066,.186,-.078)):L+=catena([(v*.11,-.025,zz,.04),(v*.16,-.012,(zz+za)/2,.022),(v*lu,-.004,za,.0055)],12)
        if not cap:L+=catena([(0,.0,.165,.034),(.024,-.02,.216,.021),(.07,-.028,.222,.005)],12)+catena([(-.012,.0,.165,.032),(-.02,-.015,.228,.018),(.02,-.024,.256,.005)],12)
        ch=[((0,-.17,-.08-.012*aperta),(.142,.15,.068+.025*aperta))];sc=[((v*.146,.03,.262),(.062,.09,.082)) for v in(-1,1)]
        su,giu,ri=[(.005,.05),(.018,.132),(.056,.15),(.088,.078)],[(.005,.05),(.03,.014),(.066,.018),(.088,.078)],(.0205,.034);bo=(.096,-.074);na=(-.006,.0255)
        so=[(.022,.176),(.056,.198),(.096,.168)];ore=((.106,-.008,.198),(.0215,.01,.05),.5)
    HD=corpo(L,pelle_('tF',ch,altri=[(sc,S['scuro'])]+([([((0,-.14,.05-.034*q),(.108-.006*q,.14,.108-.05*q))],'#8d5b43')] if S['n']=='D' else []),base=S['base'],chiaro=S['chiaro'],piatto=S['piatto']),T,.006,9 if b_ else 7)
    for v in(-1,1):
        ell((v*ore[0][0],*ore[0][1:]),ore[1],M['rosF'],T,(-.06,v*ore[2],0)).name='baffo'
        occhio2D(HD,T,v,su,giu,q,S,sg,ri,1 if b_ else 1.25,b_)
        if (not cap or b_) and S['n']!='E':riga(HD,[(v*x,z+cigl) for x,z in arco3(*so)],.0066 if b_ else .0085,ln,T,.002).name='baffo'
        for j in(-1,0,1):tub([(v*(.066+.165*t*baffi[(v+1)//2]),(-.168+.035*t*t) if S['n']=='E' else -.14+.08*t*t,-.052+j*.012+j*.05*t-.045*t*t,.0021*(1-t)+.0009) for t in(0,.33,.66,1)],M['denF'] if b_ or S['n']=='E' else ln,T).name='baffo'
        if b_ or True:
            for x,z in((.032,-.05),(.044,-.058),(.034,-.066)) if b_ else():riga(HD,[(v*x,z),(v*x+.0008,z),(v*x+.0016,z)],.0022,ln,T,.0008).name='baffo'
    nasoF(HD,T,S,na[0],na[1]);boccaF(HD,T,S,*bo,aperta,1 if b_ else 1.25,na[0]-na[1]*.6)
    if cap:
        if b_:
            e=vuoto((.0,-.01,.142),(-.2,.12,0),1,T);o=cil(0,0,.01,.13,.011,M['feltB'],'z',80,.005,par=e);o.scale=(1,1.1,1);cil(0,0,.05,.088,.08,M['feltB'],'z',80,.02,par=e,r2=.071);cil(0,0,.028,.0905,.026,M['ottF'],'z',80,.002,par=e);ell((0,-.012,.09),(.036,.056,.01),M['feltB'],e).name='baffo'
        elif S['n']=='E':   # coppola: calata sugli occhi quando dorme
            giu_=cap==2;e=vuoto((.0,-.045 if giu_ else -.004,.1 if giu_ else .124),(.3 if giu_ else -.12,.13,0),1,T);o=cil(0,0,.006,.158,.011,M['copp'],'z',84,.005,par=e);cil(0,.004,.05,.106,.084,M['copp'],'z',84,.014,par=e,r2=.1);cil(0,.004,.028,.1085,.03,M['coppS'],'z',84,.002,par=e);anello((0,.004,.093),(0,0,1),.082,.0085,M['copp'],e);ell((.098,-.05,.03),(.012,.008,.016),M['coppS'],e)
        else:
            e=vuoto((.0,-.004,.166),(-.18,.12,0),1,T);cil(0,0,.008,.132,.013,M['feltD'],'z',72,.005,par=e);cil(0,0,.048,.086,.08,M['feltD'],'z',72,.016,par=e,r2=.074);cil(0,0,.027,.0885,.027,M['fasD'],'z',72,.002,par=e)
    return T
def piedeF(L,p,d,ap,k):
    x,y,z=p;L+=[((x,y,z),(.044*k,.062*k,.036*k),(-ap,0,d)),((x+math.sin(d)*.04,y-.038*k,z+ap*.03),(.05*k,.038*k,.038*k),(-ap,0,d))]+[((x+math.sin(d)*.055+u*.028*k,y-.064*k+abs(u)*.006,z-.004+ap*.055),(.019*k,.02*k,.026*k)) for u in(-1,0,1)]
def fazzoletto(G,p,rot,m,k=1):
    e=vuoto(p,rot,k,G);P=[(.072*math.cos(q),.064*math.sin(q),.012*math.sin(q),.0165) for q in[2*math.pi*i/14 for i in range(15)]];tubo(P,m,e,70,16)
    corpo([((0,-.07,-.012),(.02,.016,.018))]+catena([(-.006,-.074,-.024,.013),(-.03,-.078,-.056,.022),(-.044,-.076,-.09,.011)],10)+catena([(.006,-.074,-.024,.013),(.03,-.08,-.05,.021),(.048,-.078,-.076,.01)],10),m,e,.0042,4)
def suonaF(f,S):
    b_=S['n']=='B';a,o,b,g=tempi(f);G=vuoto((3.35,-.52,.53),(0,0,-.2),.97 if b_ else .95);A_=1 if b_ else 1.65;bz=.011*A_*b(.04);tt=.055*A_*o(.04);dx=.018*A_*o(.02);st=0 if b_ else .025*math.cos(4*a)
    I=vuoto((dx,0,bz),(0,tt,0),1,G);giro=perno(tt,dx,bz);KL,sc=((-.069,-.213,.032),.925) if JZ else((-.2,-.235,.175 if b_ else .19),.7)
    H,pr,bordo,pl,F=strumento(G,I,giro,KL,sc,f,S['k'],math.sin(4*a));ra=(.044,.035,.027) if b_ else(.04,.032,.027)
    L=[((0,.03,.105),(.142,.128,.105)),((dx*.4,.022,.2),(.108,.096,.105*(1+st))),((dx*.8,.012,.31+bz),(.106,.088,.088)),((dx,.0,.41+bz),(.05,.048,.06))]
    if b_:L+=catena([(dx*.8,-.07,.33+bz,.035),(dx*.7,-.105,.27+bz,.026),(dx*.7+.012,-.112,.225+bz,.007)],10)+catena([(dx*.8-.03,-.068,.32+bz,.03),(dx*.7-.034,-.098,.27+bz,.02),(dx*.7-.03,-.104,.24+bz,.006)],8)
    P=[];sh=.075 if b_ else .16
    for v in(-1,1):
        if JZ and v<0:
            rg=.056 if b_ else .046;L+=catena([(-.06,-.03,.072,.066 if b_ else .06),(-.21,-.115,.062,rg),(-.17,-.2,.05,rg*.86),(-.085,-.222,.045,rg*.7)],44);kk=1 if b_ else 1.12
            P+=[((-.035,-.226,.046),(.052*kk,.036,.034)),((.0,-.23,.048),(.034*kk,.036,.038))]+[((.028*kk,-.236,.048+u*.022),(.02,.021,.0155)) for u in(-1,0,1)];continue
        tap=max(0,math.sin(4*a+(0 if v>0 else math.pi)))*(.022 if b_ else .045);tap*=1 if(v>0 or not b_) else .3;kx,fx=(.128,.142) if b_ else(.155,.165);kx+=.02*(v>0);fx+=.025*(v>0)
        L+=catena([(v*.065,-.03,.07,.068 if b_ else .06),(v*kx,-.315,.066+tap*.3,.052 if b_ else .043),(v*fx,-.392,-sh+.02+tap*.6,.037 if b_ else .032)],40);piedeF(P,(v*fx,-.42,-sh-.02+tap),v*.28,tap*6,1 if b_ else 1.18)
    S1,S2=(-.09+dx*.8,.012,.345+bz),(.09+dx*.8,.012,.345+bz)
    if JZ:braccio(L,S1,(-.232,-.075,.212+.012*b(.06)),pr,*ra);braccio(L,S2,(.215,-.11,.215+.01*b(.09)),pl,*ra)
    else:L+=catena([(*S1,ra[0]),(-.23,-.13,.355+.01*b(.06),ra[1]+.003),(*bordo,ra[2]+.002),(*pr,ra[2]-.002)],34);braccio(L,S2,(.228,-.045,.25),pl,*ra)
    z=(.034 if b_ else .046)*o(.17);TL=[(.1,.12,.06,.034),(.23,.12,.1,.033),(.36,.03,.23,.032),(.44+z*.2,-.12,.35+z*.3,.032),(.475+z*.4,-.18,.48+z*.4,.034),(.45+z,-.2,.59,.036 if b_ else .04),(.38+z*1.5,-.2,.62,.027),(.345+z*1.6,-.2,.585,.01)];L+=catena(TL,66)
    sc_=[([((.39+z*1.4,-.2,.61),(.08,.09,.06))],S['scuro'] if not b_ else S['chiaro'])]+([([((.40+z*.1,.0,.27),(.05,.06,.012)),((.437+z*.25,-.1,.345+z*.3),(.05,.06,.012)),((.462+z*.35,-.15,.42+z*.4),(.05,.06,.012)),((.473+z*.5,-.18,.5+z*.4),(.05,.06,.012))],S['scuro'])] if b_ else [])
    corpo(L,pelle_('cF',[((dx*.6,-.13,.262),(.078 if b_ else .092,.1,.135))],altri=sc_,base=S['base'],chiaro=S['chiaro'],piatto=S['piatto']),G,.0062,9)
    corpo(P,pelle_('pF',[((0,0,0),(9,9,9))],chiaro=S['mano'],piatto=S['piatto']),G,.0052,3);mani_bianche(H,G,S['mano'],'hF',.0047,4,S['piatto'])
    hk,ml=(1.06,(0,-.158,-.064)) if b_ else(.97,(0,-.152,-.072));ra_=.12 if b_ else .16
    if JZ:rot=(.07+.05*b(.08)-.09*g,ra_*o(.1),.05*o(.1)-.02);P_=appoggia(F(BOCCA),rot,hk,ml)
    else:rot=(.0+.045*b(.08)-.12*g,ra_*o(.1),.07*o(.1)-.05);P_=(dx*1.4,-.03,(.55 if b_ else .565)+bz*1.6)
    q=min(1,g*1.3);testaF(G,P_,rot,S,q if q>.05 else(.1 if JZ else .04),hk,(o(.1)*.8,-.15),0 if JZ else .45+.5*b(.05),(.009*b(.02)+.006*g) if JZ else 0,None if JZ else 1,.006*b(.1)+.01*g)
    fazzoletto(G,(dx,-.002,.425+bz),(.12,tt,0),M['ottF'] if b_ else M['senF'],1 if b_ else .95)
def gileE(o,G,dx=0,bz=0):
    """bottoni e bordo del gilet, appoggiati sulla pancia"""
    return
def netta(m,quanti):
    """bordi netti (stoffa) per gli ultimi `quanti` colori scelti"""
    for n in [n for n in m.node_tree.nodes if n.type=='MAP_RANGE'][quanti]:n.inputs['From Min'].default_value=1.008;n.inputs['From Max'].default_value=.992
    return m
def fiocco(o,G,dx=0,bz=0):
    p=proietta(o,[(dx*.8,.343+bz)],.012)[0];e=vuoto(p,(.12,0,0),1.12,G)
    for v in(-1,1):corpo(catena([(v*.008,0,0,.011),(v*.03,-.002,.0,.02),(v*.052,.004,0,.027)],8)+[((v*.058,.006,.012),(.018,.014,.017)),((v*.058,.006,-.012),(.018,.014,.017))],M['papR'],e,.0042,5)
    ell((0,-.008,0),(.0135,.0125,.0155),M['papR'],e)
def corpoE(L,dx,bz,G,sp=0,cz=0):
    m=pelle_('cE',[((dx*.8,-.22,.29+bz*.8+cz),(.118+sp,.2,.185)),((.35,-.3,.585),(.075,.16,.06)),((.355,-.35,-.165),(.06,.08,.07))],altri=[([((.2,.02,.05),(.12,.2,.07))],S_E['arancio']),([((dx*.5,.0,.262+bz*.6+cz),(.245+sp,.31+sp,.178))],S_E['gile']),([((.42,-.2,.52),(.14,.14,.12)),((.44,-.33,-.1),(.12,.1,.12))],S_E['scuro'])],base=S_E['base'],chiaro=S_E['camicia'],piatto=S_E['piatto'])
    [setattr(n.inputs['From Min'],'default_value',1.008) or setattr(n.inputs['From Max'],'default_value',.992) for n in [n for n in m.node_tree.nodes if n.type=='MAP_RANGE'][:0]]
    q_=corpo(L,netta(m,slice(1,2)),G,.0062,10);fiocco(q_,G,dx,bz);return q_
def bracciaE(A,G):return corpo(A,pelle_('aE',[((9,9,9),(.01,.01,.01))],altri=[([((-.3,-.06,.34),(.1,.2,.085)),((.27,-.1,.22),(.07,.12,.06))],S_E['arancio'])],base=S_E['base'],piatto=S_E['piatto']),G,.006,7)
S_E=SE
def suonaE(f):
    S=SE;a,o,b,g=tempi(f);G=vuoto((3.35,-.5,.53),(0,0,-.2),.93);bz=.014*b(.04);tt=.07*o(.04);dx=.026*o(.02);st=.02*math.cos(4*a)
    I=vuoto((dx,0,bz),(0,tt,0),1,G);giro=perno(tt,dx,bz);KL,sc=((-.069,-.325,.03),.94) if JZ else((-.2,-.32,.2),.72)
    H,pr,bordo,pl,F=strumento(G,I,giro,KL,sc,f,S['k'],math.sin(4*a))
    L=[((0,.01,.12),(.228,.18,.128)),((dx*.4,-.025,.205+bz*.4),(.23,.195,.158*(1+st))),((dx*.8,.01,.33+bz),(.16,.125,.1)),((dx,-.02,.42+bz),(.095,.085,.07))];P=[]
    for v in(-1,1):
        tap=.02*max(0,math.sin(4*a+(0 if v>0 else math.pi)))*(1 if v>0 or not JZ else .4);x=v*.225;L+=[((v*.15,-.06,.07),(.095,.13,.07),(0,0,v*.4))]+catena([(v*.18,-.12,.064,.062),(x*.98,-.225,.06+tap*.4,.054)],12)
        P+=[((x,-.26,.07+tap),(.058,.036,.066)),((x,-.265,.125+tap),(.046,.03,.03))]+[((x+u*.034,-.268,.132+tap-abs(u)*.008),(.021,.027,.0225)) for u in(-1,0,1)];
        e_=vuoto((x,-.2965,.068+tap),(0,0,v*.12),1.12,G);ell((0,.002,-.014),(.027,.0065,.021),M['rosF'],e_).name='baffo'
        for q_,z_ in((-.032,.02),(0,.034),(.032,.02)):ell((q_,.003,z_),(.0112,.006,.0125),M['rosF'],e_).name='baffo'
    S1,S2=(-.13+dx*.8,.0,.36+bz),(.13+dx*.8,.0,.36+bz);ra=(.06,.047,.034);A=[]
    if JZ:braccio(A,S1,(-.27,-.13,.235+.012*b(.06)),pr,*ra);braccio(A,S2,(.255,-.17,.235+.01*b(.09)),pl,*ra)
    else:A+=catena([(*S1,.06),(-.25,-.19,.375+.01*b(.06),.047),(*bordo,.034),(*pr,.029)],44);braccio(A,S2,(.27,-.1,.27),pl,*ra)
    z=.04*o(.17);L+=catena([(.14,.12,.07,.042),(.27,.1,.12,.04),(.37,.02,.26,.039),(.43+z*.3,-.1,.38+z*.3,.04),(.455+z*.6,-.17,.49+z*.4,.044),(.42+z,-.2,.585,.042),(.36+z*1.4,-.2,.6,.026),(.33+z*1.5,-.2,.575,.011)],66)
    bracciaE(A,G);q=corpoE(L,dx,bz,G);gileE(q,G,dx,bz*.5);corpo(P,pelle_('pF',[((0,0,0),(9,9,9))],chiaro=S['mano'],piatto=S['piatto']),G,.0052,4);mani_bianche(H,G,S['mano'],'hF',.0048,4,S['piatto'])
    if JZ:rot=(.05+.05*b(.08)-.08*g,.11*o(.1),.04*o(.1)-.02);P_=appoggia(F(BOCCA),rot,1.0,(0,-.162,-.07))
    else:rot=(-.02+.05*b(.08)-.12*g,.13*o(.1),.06*o(.1)-.04);P_=(dx*1.4,-.055,.565+bz*1.6)
    qq=min(1,g*1.3);testaF(G,P_,rot,S,qq if qq>.2 else .1,1.0,(o(.1)*.7,-.1),0 if JZ else .5+.5*b(.05),(.014*b(.02)+.008*g) if JZ else 0,1,.006*b(.1)+.01*g)
def dormeE(f):
    S=SE;s=respiro(f%1);s2=respiro((f-.07)%1);G=vuoto((3.35,-.48,.525),(0,0,-.16),.96);k_=1+.07*s;by=-.02-.012*s
    L=[((0,.01,.12),(.228,.18,.128)),((0,by-.005,.205+.006*s),(.23*(1+.035*s),.195*k_,.15*(1+.04*s))),((0,.025,.33+.01*s2),(.16,.125,.1)),((0,.0,.41+.01*s2),(.095,.085,.07))];P=[];A=[]
    for v in(-1,1):
        x=v*.23;L+=[((v*.15,-.06,.07),(.095,.13,.07),(0,0,v*.4))]+catena([(v*.18,-.12,.064,.062),(x*.98,-.225,.06,.054)],12)
        e_=vuoto((x,-.262,.07),(0,v*.35,0),1);e_.parent=G;P+=[];corpo([((0,0,0),(.058,.036,.066)),((0,-.004,.055),(.046,.03,.03))]+[((u*.034,-.006,.062-abs(u)*.008),(.021,.027,.0225)) for u in(-1,0,1)],pelle_('pF',[((0,0,0),(9,9,9))],chiaro=S['mano'],piatto=S['piatto']),e_,.0052,4)
        ell((0,-.0345,-.016),(.03,.0065,.023),M['rosF'],e_).name='baffo'
        for q_,z_ in((-.036,.022),(0,.038),(.036,.022)):ell((q_,-.0335,z_),(.0122,.006,.0135),M['rosF'],e_).name='baffo'
        yh=by-.2*k_-.018;A+=catena([(v*.13,.02,.355+.01*s2,.058),(v*.262,-.08,.25,.047),(v*.18,yh+.025,.2,.037),(v*.115,yh,.205+.004*s,.033)],46);P+=[((v*.07,yh-.004,.207+.004*s),(.044,.03,.04))]+[((v*(.036),yh-.01,.207+.004*s+u*.0235),(.026,.021,.0145)) for u in(-1,0,1)]
    L+=catena([(.14,.1,.06,.042),(.28,.04,.08,.04),(.38,-.1,.15,.039),(.44,-.27,.14,.039),(.455,-.345,.02,.041),(.44,-.35,-.11,.044),(.38,-.35,-.18,.038),(.335,-.35,-.14,.012)],64)
    bracciaE(A,G);q=corpoE(L,0,.01*s2,G,.01*s);gileE(q,G,0,.006*s);corpo(P,pelle_('pG',[((0,0,0),(9,9,9))],chiaro=S['mano'],piatto=S['piatto']),G,.0052,4)
    testaF(G,(.0,-.055,.535+.011*s2),(.2+.03*s2,.12,.04),S,1,1.0,0 and 0 or (0,0),0,.006*s,2)
    if JZ:K=vuoto((4.24,-.42,.075),(0,-.1,-.1),1.22);sax(K)
    else:K=vuoto((4.18,-.38,.0),(-.06,-.13,-.12),.9);chitarra(K)
# ---------------------------------------------------------------- nel Diario: leggere e mangiare
nm('copert','#a8402f',.5,noise=.1,scale=12);nm('copert2','#1f6a78',.5,noise=.1,scale=12);nm('pagine','#f6ecd4',.8);nm('cotto','#e9dcc3',.25,coat=.8);nm('cottob','#2f7183',.3,coat=.8);nm('zuppa','#9a4a1c',.25,coat=.6);nm('verdura','#5c9a3c',.5);nm('gambero','#ee8a5c',.4);nm('pane','#d89a4a',.65,noise=.22,scale=14);nm('insal','#7fbf4d',.5);nm('pomo','#d8402f',.35,coat=.4);nm('argento','#dfe3ea',.18,1)
def libro(par,m,w=.15,h=.2):
    for v in(-1,1):
        e=vuoto((0,0,0),(0,0,v*.3),1,par);x0,x1=sorted((0,v*w));box(x0,x1,-.006,.002,-h/2,h/2,m,.003,e);a,b=sorted((v*.003,v*(w-.007)));box(a,b,.003,.022,-h/2+.007,h/2-.007,M['pagine'],.004,e)
        a,b=sorted((v*.014,v*(w-.014)))
        for z in(-h/2+.014,h/2-.014):box(a,b,-.0078,-.0055,z-.0013,z+.0013,M['oroF'],0,e)
        for x in(a,b):box(x-.0013,x+.0013,-.0078,-.0055,-h/2+.014,h/2-.014,M['oroF'],0,e)
    tubo([(0,-.002,-h/2,.0105),(0,-.002,h/2,.0105)],m,par,4,16,True)
    for z in(-.06,-.03,.06):anello((0,-.002,z),(0,0,1),.011,.0016,M['oroF'],par)
def maniLibro(F,k,w=.15,z0=-.045,f=0):
    H=[];W=[]
    for v in(-1,1):
        ex,ey=v*w*math.cos(.3),-v*0+w*math.sin(.3);H+=[(F((ex+v*.022*k,ey+.012,z0)),(.026*k,.028*k,.034*k))]
        for q in(-1,0,1):
            z=z0+q*.0235*k;H+=dito([F((ex+v*.022*k,ey+.0,z)),F((ex+v*.013*k,ey-.022,z)),F((ex-v*.016*k,ey-.028,z)),F((ex-v*.038*k,ey-.033,z+.002))],(.0125*k,.012*k,.0115*k,.011*k),11)
        H+=dito([F((ex+v*.015*k,ey+.022,z0+.034*k)),F((ex-v*.02*k,ey+.03,z0+.05*k))],(.0125*k,.0115*k),6);W.append(F((ex+v*.05*k,ey+.03,z0-.014)))
    return H,W
def Rx(a,p):return np.array((p[0],p[1]*math.cos(a)-p[2]*math.sin(a),p[1]*math.sin(a)+p[2]*math.cos(a)))
def seduto(S,f,pancia=1,tap=0):
    """corpo del gattone seduto; restituisce le liste da riempire"""
    s_=respiro((f*1)%1);G=vuoto((3.35,-.48,.525),(0,0,-.16),.96)
    L=[((0,.01,.12),(.228,.18,.128)),((0,-.025-.008*s_,.205+.004*s_),(.23*(1+.02*s_),.195*(1+.04*s_),.15*(1+.025*s_))),((0,.02,.33+.006*s_),(.16,.125,.1)),((0,-.01,.41+.007*s_),(.095,.085,.07))]
    for v in(-1,1):
        x=v*.23;w=v*.35+.12*math.sin(2*math.pi*f)*(1 if v>0 else 0)*tap;L+=[((v*.15,-.06,.07),(.095,.13,.07),(0,0,v*.4))]+catena([(v*.18,-.12,.064,.062),(x*.98,-.225,.06,.054)],12)
        e_=vuoto((x,-.262,.07),(0,w,0),1,G);corpo([((0,0,0),(.058,.036,.066)),((0,-.004,.055),(.046,.03,.03))]+[((u*.034,-.006,.062-abs(u)*.008),(.021,.027,.0225)) for u in(-1,0,1)],pelle_('pF',[((0,0,0),(9,9,9))],chiaro=S['mano'],piatto=S['piatto']),e_,.0052,4)
        ell((0,-.0345,-.016),(.03,.0065,.023),M['rosF'],e_).name='baffo'
        for q_,z_ in((-.036,.022),(0,.038),(.036,.022)):ell((q_,-.0335,z_),(.0122,.006,.0135),M['rosF'],e_).name='baffo'
    z=.03*math.sin(2*math.pi*f);L+=catena([(.14,.1,.06,.042),(.28,.04,.08,.04),(.38,-.1,.15,.039),(.44,-.27,.14,.039),(.455+z*.3,-.345,.02,.041),(.44+z,-.35,-.11,.044),(.38+z*1.5,-.35,-.18,.038),(.335+z*1.7,-.35,-.14,.012)],64)
    return G,L,s_
def leggeE(f):
    S=SE;G,L,s_=seduto(S,f,1,1);A=[];lx=math.sin(2*math.pi*f);p=np.array((0,-.335,.262+.004*s_));rot=.38;F=lambda q:tuple(p+Rx(rot,q));K=vuoto(tuple(p),(rot,0,0),1,G);libro(K,M['copert'])
    H,W=maniLibro(F,1.2)
    for v,w in zip((-1,1),W):A+=catena([(v*.13,.02,.35,.058),(v*.268,-.1,.23,.046),(*w,.034)],44)
    bracciaE(A,G);q=corpoE(L,0,.004*s_,G);mani_bianche(H,G,S['mano'],'hF',.0048,4,S['piatto'])
    bl=1 if .46<f<.52 else 0;T=testaF(G,(0,-.06,.555+.006*s_),(.2,.05*lx,.09*lx),S,1 if bl else .22,1.0,(lx*.8,-.75),0,0,1)
    for v in(-1,1):   # occhialini da lettura
        curva([(v*.047+.04*math.cos(a),-.182+.014*abs(math.cos(a)),.03+.036*math.sin(a)) for a in[2*math.pi*i/44 for i in range(45)]],M['oroF'],.0034,par=T).name='baffo'
    curva([(-.008,-.184,.036),(0,-.186,.038),(.008,-.184,.036)],M['oroF'],.0032,par=T).name='baffo'
def boccone(f):
    """0 nella scodella, 1 in bocca"""
    if f<.3:return .5-.5*math.cos(math.pi*f/.3)
    if f<.42:return 1
    if f<.68:return .5+.5*math.cos(math.pi*(f-.42)/.26)
    return 0
def mangiaE(f):
    S=SE;G,L,s_=seduto(S,f,1,.6);A=[];t=boccone(f);ch=math.sin(2*math.pi*f*7)*(1 if .5<f<.96 else 0)
    c=np.array((.055,-.335,.2));B=vuoto(tuple(c),(0,0,0),1,G);tubo([(0,0,0,.034),(0,0,.006,.044),(0,0,.022,.066),(0,0,.045,.084),(0,0,.072,.092)],M['cotto'],B,30,56,True);anello((0,0,.0725),(0,0,1),.0915,.0045,M['cottob'],B);anello((0,0,.05),(0,0,1),.0868,.0028,M['cottob'],B);cil(0,0,.0725,.088,.004,M['zuppa'],'z',56,0,par=B)
    for x,y,m,q in((-.045,-.03,'gambero',.017),(.03,-.045,'verdura',.012),(.05,.01,'gambero',.016),(-.01,-.062,'pagine',.01),(-.06,.012,'verdura',.011),(.012,-.02,'pagine',.0095)):ell((x,y,.0765),(q,q*.8,q*.5),M[m],B).name='baffo'
    # cucchiaio: dalla scodella alla bocca
    p0,p1=np.array((.02,-.35,.285)),np.array((-.004,-.27,.478));pm=(p0+p1)/2+np.array((-.03,-.07,0));p=(1-t)**2*p0+2*t*(1-t)*pm+t*t*p1;hx=p+np.array((-.105,-.018,-.012+.03*(1-t)))
    ell(tuple(p),(.021,.015,.008),M['argento'],G);(setattr(ell(tuple(p+np.array((0,0,.004))),(.0165,.011,.006),M['zuppa'],G),'name','baffo') if .02<t and f<.42 else None);tub([(*(p+np.array((-.016,-.002,.002))),.0042),(*((p+hx)/2+np.array((0,-.002,.012))),.0038),(*(hx+np.array((-.02,.0,-.004))),.0052)],M['argento'],G)
    k=1.2;H=[(tuple(hx+np.array((-.022,.012,-.012))),(.03*k,.028*k,.03*k))]
    for q in(-1,0,1):H+=dito([tuple(hx+np.array((-.02,-.006,-.014+q*.02))),tuple(hx+np.array((.004,-.02,-.012+q*.019))),tuple(hx+np.array((.018,-.008,-.012+q*.017)))],(.0145,.014,.0125),9)
    H+=dito([tuple(hx+np.array((-.018,.0,.014))),tuple(hx+np.array((.012,-.004,.02)))],(.014,.013),6)
    hb=c+np.array((.078,.0,.022));H+=[(tuple(hb+np.array((.012,.018,-.012))),(.03*k,.032*k,.03*k))]
    for q in(-1,0,1):
        a=-.5+q*.34;H+=dito([tuple(c+np.array((.105*math.cos(a),.105*math.sin(a),.02))),tuple(c+np.array((.098*math.cos(a-.05),.098*math.sin(a-.05),.045)))],(.0155,.0135),6)
    A+=catena([(-.13,.02,.35,.058),(-.275,-.1,.27+.05*t,.046),(*(hx+np.array((-.05,.03,-.02))),.034)],44)+catena([(.13,.02,.35,.058),(.275,-.1,.22,.046),(*(hb+np.array((.035,.035,-.012))),.034)],44)
    bracciaE(A,G);corpoE(L,0,.004*s_,G);mani_bianche(H,G,S['mano'],'hF',.0048,4,S['piatto'])
    ap=max(0,min(1,(t-.55)/.35)) if f<.36 else 0;testaF(G,(0,-.062,.56+.006*s_+.004*ch),(.1+.05*t,.03*math.sin(2*math.pi*f),0),S,1 if .4<f<.66 else .08,1.0,(0,-.7+.4*t),ap*.8,.007+.007*ch if .44<f<.96 else 0,1)
def corpoC(G,f,P,libero=1):
    """corpo del viola: una gamba oltre il bracciolo, l'altra che dondola"""
    s_=respiro(f%1);w=.05*math.sin(2*math.pi*f)
    L=[((0,.02,.105),(.148,.125,.1)),((0,.005,.19),(.128*(1+.03*s_),.112*(1+.06*s_),.112)),((0,.02,.31+.006*s_),(.09,.075,.08))]+catena([(0,.01,.36+.006*s_,.044),(0,.0,.42+.006*s_,.038),(0,-.0,.47+.006*s_,.042)],10)
    L+=catena([(-.07,-.03,.07,.055),(-.18,-.27,.09,.038),(-.19,-.385,-.08,.031),(-.19+w,-.37-abs(w)*.4,-.235,.031)],60);scarpaC(P,(-.19+w*1.3,-.405,-.275),-.25,.1)
    L+=catena([(.08,-.02,.08,.055),(.25,-.13,.235,.039),(.44,-.2,.19,.032),(.53+w*.3,-.215,.03,.031),(.535+w,-.22,-.05,.031)],64);x=.535+w*1.3;P+=[((x+.004,-.23,-.095),(.043,.05,.06)),((x+.012,-.262,-.135),(.05,.05,.046))]+[((x+.012+u*.03,-.3,-.14),(.022,.024,.026)) for u in(-1,0,1)]
    z=.045*math.sin(2*math.pi*(f-.2));L+=catena([(.09,.1,.06,.036),(.22,.13,.14,.034),(.32,.1,.3,.034),(.39+z*.4,.04,.42,.037),(.36+z,-.0,.54,.042),(.42+z*1.5,-.02,.64,.036),(.39+z*2,-.02,.675,.012)],68)
    return L,s_,z
def finC(G,L,A,H,P,z):
    corpo(L,pelle_('cc',[((0,-.13,.2),(.1,.1,.155))],altri=[([((.39+z*1.7,-.02,.645),(.1,.09,.085))],VS)],**VC),G,.0064,7);corpo(A,pelle_('ca',[MACC[0]],**VC),G,.0058,6);corpo(P,pelle_('cm',[((0,0,0),(9,9,9))],**VC),G,.0056,3);mani_bianche(H,G,VC['chiaro'],'ch',.0046,3,.12)
def leggeC(f):
    G=vuoto((3.35,-.5,.53),(0,0,-.16),.95);P=[];L,s_,z=corpoC(G,f,P);A=[];lx=math.sin(2*math.pi*f);p=np.array((-.01,-.3,.285+.004*s_));rot=.3;F=lambda q:tuple(p+Rx(rot,q));K=vuoto(tuple(p),(rot,0,0),1,G);libro(K,M['copert2'],.155,.2)
    H,W=maniLibro(F,1.25,.155)
    for v,w in zip((-1,1),W):A+=catena([(v*.078,.015,.35,.036),(v*.25,-.09,.21,.029),(*w,.025)],50)
    finC(G,L,A,H,P,z);bl=1 if .44<f<.5 else(.34 if f<.7 else .2);testaC(G,(0,-.055,.585+.007*s_),(.17,.07*lx,.11*lx),bl,None,.94,(lx*.9,-1.0),0,0,0,0)
def mangiaC(f):
    G=vuoto((3.35,-.5,.53),(0,0,-.16),.95);P=[];L,s_,z=corpoC(G,f,P);A=[];t=boccone(f);ch=math.sin(2*math.pi*f*7)*(1 if .5<f<.96 else 0)
    p=np.array((0,-.3,.335))*(1-t)+np.array((0,-.262,.462))*t;K=vuoto(tuple(p),(.12,.0,0),1,G)
    corpo([((x,0,.02),(.045,.04,.03)) for x in(-.1,-.05,0,.05,.1)],M['pane'],K,.005,8);corpo([((x,0,-.022),(.045,.038,.024)) for x in(-.1,-.05,0,.05,.1)],M['pane'],K,.005,8)
    corpo([((-.125+.0125*i,-.026-.007*math.sin(i*1.9),.001+.004*math.sin(i*2.6)),(.0125,.02,.0055)) for i in range(21)],M['insal'],K,.0035,3)
    for x in(-.09,-.03,.035,.095):cil(x,-.012,-.0065,.03,.007,M['pomo'],'z',28,.002,par=K)
    for x in(-.085,-.03,.025,.08):o=ell((x,-.036,.037),(.013,.004,.0045),M['osso'],K,(0,.5,0));o.name='baffo'
    F=lambda q:tuple(p+np.array(q));H=[];k=1.25
    for v in(-1,1):
        H+=[(F((v*.135,.016,-.004)),(.028*k,.028*k,.034*k))]
        for q in(-1,0,1):H+=dito([F((v*.135,-.014,.0+q*.022)),F((v*.118,-.04,.0+q*.022)),F((v*.082,-.05,.0+q*.021))],(.0145,.014,.013),10)
        A+=catena([(v*.078,.015,.35,.036),(v*.27,-.07,.24+.06*t,.029),(*F((v*.168,.032,-.014)),.025)],50)
    finC(G,L,A,H,P,z);ap=max(0,min(1,(t-.5)/.4)) if f<.36 else 0;q=1 if .4<f<.66 else 0
    testaC(G,(0,-.03,.59+.007*s_+.006*ch),(.06+.05*t,.05*math.sin(2*math.pi*f),0),q,None,.94,(0,-.8+.4*t),ap*.8,(.012+.012*ch) if .44<f<.96 else 0,.02*ch,0)
def dormeF(f,S):
    b_=S['n']=='B';s=respiro(f%1);s2=respiro((f-.08)%1);pn=math.sin(2*math.pi*(f-.2))
    if b_:
        G=vuoto((3.35,-.52,.52),(0,0,-.12),1.0);pz=.026*pn
        L=[((.03,.0,.118*(1+.07*s)),(.18,.138,.116*(1+.07*s)),(0,.1,0)),((.18,-.0,.118),(.135,.145,.12)),((-.13,-.03,.152*(1+.06*s2)),(.125,.118,.1*(1+.07*s2)),(0,.35,0)),((-.235,-.07,.2),(.065,.06,.06))]
        L+=catena([(.18,-.05,.12,.095),(.1,-.2,.1,.07),(.155,-.285,.04,.042),(.215,-.3,.03,.036)],24)
        P=[((.25,-.312,.032),(.05,.036,.032))]+[((.284,-.314,.032+u*.019),(.019,.021,.0135)) for u in(-1,0,1)]
        L+=catena([(-.17,-.13,.16+.006*s2,.048),(-.27,-.28,.145,.039),(-.335,-.36,.05,.032),(-.335+pz*.6,-.375,-.05,.029)],26);P+=[((-.335+pz,-.38,-.088),(.036,.034,.044))]+[((-.335+pz*1.2+i*.021,-.4,-.122),(.0145,.0155,.021)) for i in(-1,0,1)]
        L+=catena([(-.2,-.1,.15,.045),(-.3,-.2,.155,.036),(-.42,-.25,.158,.033)],14);P+=[((-.445,-.26,.158),(.045,.038,.03))]
        L+=catena([(.27,.05,.08,.036),(.38,-.02,.17,.034),(.43,-.16,.16,.032),(.45,-.3,.08,.031),(.45,-.325,-.05,.031),(.43,-.33,-.17,.032),(.37,-.33,-.21,.026),(.345,-.33,-.175,.01)],56)
        corpo(L,pelle_('sF',[((-.03,-.14,.09),(.14,.05,.085))],altri=[([((.452,-.31,.0),(.06,.06,.011)),((.447,-.32,-.06),(.06,.06,.011)),((.445,-.26,.12),(.06,.011,.06))],S['scuro']),([((.355,-.33,-.195),(.055,.05,.055))],S['chiaro'])],base=S['base'],chiaro=S['chiaro'],piatto=S['piatto']),G,.0062,10)
        corpo(P,pelle_('pF',[((0,0,0),(9,9,9))],chiaro=S['mano'],piatto=S['piatto']),G,.005,3)
        testaF(G,(-.315,-.19,.262+.007*s2),(.13+.02*s2,-.3,-.1),S,1,1.03,baffi=(.4,.75));fazzoletto(G,(-.25,-.09,.215+.004*s2),(.1,-.9,.0),M['ottF'],.95)
    else:   # seduto, crollato all'indietro, testa sulla spalla
        G=vuoto((3.35,-.5,.525),(0,0,-.16),.98)
        L=[((0,.0,.105),(.148,.135,.105)),((.0,.02,.2+.006*s),(.128*(1+.05*s),.118*(1+.12*s),.112*(1+.05*s))),((-.012,.055,.31+.008*s2),(.108,.09,.085)),((-.03,.045,.39+.009*s2),(.05,.048,.055))];P=[]
        for v in(-1,1):
            kx,fx=(.17,.2) if v>0 else(.15,.165);L+=catena([(v*.065,-.03,.068,.06),(v*kx,-.32,.062,.043),(v*fx,-.392,-.13,.032)],40);x,y,z=v*fx,-.425,-.178;piedeF(P,(x+v*.004,y,z+.01),v*.34,-.35,1.1)
        L+=catena([(.088,.045,.345+.008*s2,.041),(.2,-.02,.2,.034),(.1,-.135-.012*s,.175+.006*s,.03)],30);P+=[((.06,-.15-.014*s,.172+.006*s),(.04,.028,.036))]+[((.022,-.152-.014*s,.172+.006*s+u*.021),(.02,.018,.0135)) for u in(-1,0,1)]
        L+=catena([(-.092,.045,.345+.008*s2,.041),(-.27,-.05,.215,.034),(-.45,-.13,.17,.031),(-.565+.003*pn,-.16,.07,.029),(-.58+.014*pn,-.17,-.06,.027)],56);xh=-.58+.022*pn;P+=[((xh,-.175,-.1),(.036,.034,.042))]+[((xh+u*.022,-.19,-.138),(.0155,.0165,.023)) for u in(-1,0,1)]
        L+=catena([(.12,.1,.06,.036),(.26,.04,.07,.034),(.36,-.1,.15,.033),(.43,-.26,.15,.033),(.45,-.335,.03,.034),(.44,-.34,-.1,.037),(.38,-.34,-.17,.036),(.33,-.34,-.13,.012)],60)
        corpo(L,pelle_('sF',[((-.0,-.13,.2),(.1,.13,.13))],altri=[([((.39,-.34,-.15),(.095,.08,.075))],S['scuro'])],base=S['base'],chiaro=S['chiaro'],piatto=S['piatto']),G,.0062,9)
        corpo(P,pelle_('pF',[((0,0,0),(9,9,9))],chiaro=S['mano'],piatto=S['piatto']),G,.0052,3)
        testaF(G,(-.085,.0,.5+.01*s2),(.02-.03*s2,-.46,.1),S,1,.97,baffi=(.8,.8));fazzoletto(G,(-.03,.04,.4+.009*s2),(.05,-.3,0),M['senF'],.95)
    if b_:
        if JZ:K=vuoto((.24,.2,.13),(-.12,.1,.0),1.1,G);sax(K)
        else:K=vuoto((.15,.2,.02),(-.12,.14,.05),.74,G);chitarra(K)
    elif JZ:K=vuoto((4.24,-.42,.075),(0,-.1,-.1),1.22);sax(K)
    else:K=vuoto((4.18,-.38,.0),(-.06,-.13,-.12),.9);chitarra(K)
l=bpy.data.lights.new('s','AREA');l.energy=15;l.size=.8;l.color=(1,.8,.58);o=bpy.data.objects.new('s',l);C.objects.link(o);o.location=(2.6,-2.8,2.2);o.rotation_euler=(Vector((3.35,-.5,.85))-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
LG=bpy.data.collections.new('gatto');C.children.link(LG)
for nome,en,siz,col,pos,ver in(('chiave2',13,.7,(1,.86,.68),(2.2,-3.0,2.1),(3.35,-.6,.85)),('filo',9,.5,(.62,.72,1),(4.7,-.25,2.0),(3.4,-.55,.9))):
    l=bpy.data.lights.new(nome,'AREA');l.energy=en*(0 if _o.environ.get("VUOTO") else 1);l.size=siz;l.color=col;o=bpy.data.objects.new(nome,l);C.objects.link(o);o.location=pos;o.rotation_euler=(Vector(ver)-Vector(pos)).to_track_quat('-Z','Y').to_euler();o.light_linking.receiver_collection=LG
q=(1770,2340,1000,1510) if DIS in"FHI" else(1800,2300,1060,1500);S.render.use_border=True;S.render.use_crop_to_border=True;S.render.border_min_x=q[0]/2360;S.render.border_max_x=q[1]/2360;S.render.border_min_y=1-q[3]/1642;S.render.border_max_y=1-q[2]/1642;S.cycles.seed=3
S.render.use_persistent_data=True
# ================================================================ F: il coccodrillo (jazz, tromba)   G: la rana (blues, chitarra)
for n_,c_,e_ in(('cocS','#1d5560',.1),('uovo','#fffdf3',.35),('uovoG','#ffe9a8',.3),('notte','#0d0b12',.03),('dente','#fff6df',.3),('cravF','#e9b949',.16),('cravP','#8c2f2a',.12),('capF','#7a2f3c',.12),('capN','#e6c26a',.12),('bretF','#e9b949',.16),('bott','#f6e2ae',.2),('bombN','#17161d',.05),('bombF','#3d6cc6',.13),('narF','#3a2410',.04),('boccG','#7a2230',.12),('linG','#ee8d86',.2),('blu3','#2f56ab',.12),('uomb','#cfa35c',.2)):piatto(n_,c_,e_,.75)
from mathutils import Matrix
def Rm(rot):return np.array(Euler(rot).to_matrix())
def calotta(c,r,asse,ang,m,par,sq=(1,1,1),nome='calotta'):
    """spicchio di sfera attorno a un asse: palpebre"""
    a=Vector(asse).normalized();Q=np.array(a.to_track_quat('Z','Y').to_matrix());n,k=14,40;V=[(0,0,1)]+[(math.sin(ang*i/n)*math.cos(2*math.pi*j/k),math.sin(ang*i/n)*math.sin(2*math.pi*j/k),math.cos(ang*i/n)) for i in range(1,n+1) for j in range(k)]
    V+=[tuple(np.array(v)*.86) for v in V[-k:]]
    F=[(0,1+j,1+(j+1)%k) for j in range(k)]+[(1+(i-1)*k+j,1+i*k+j,1+i*k+(j+1)%k,1+(i-1)*k+(j+1)%k) for i in range(1,n+1) for j in range(k)]
    V=[tuple((Q@np.array(v))*r*np.array(sq)+np.array(c)) for v in V];me=bpy.data.meshes.new('cal');me.from_pydata(V,[],F);me.update();o=ob(nome,me,m,par)
    for p in me.polygons:p.use_smooth=True
    return o
def occhione(T,c,r,d,palp,m,bianco='uovo',pup=.4,alto=1.0,inc=.25,sotto=None):
    """palla dell'occhio, pupilla rivolta verso d, palpebra pesante (palp 0..1)"""
    d=np.array(d,float);d/=np.linalg.norm(d);ell(c,(r,r,r*alto),M[bianco],T);up=np.array((0,0,1.));q=Vector(d).to_track_quat('Z','Y').to_euler();s=np.cross(d,up);s/=np.linalg.norm(s);u=np.cross(s,d)
    P=lambda dx,dz,k:tuple(np.array(c)+(lambda w:w/np.linalg.norm(w))(d+dx*s+dz*u)*np.array((r,r,r*alto))*k)
    if palp<1.2:ell(P(0,0,.955),(r*pup,r*pup,r*.12),M['notte'],T,q).name='baffo'
    if palp<1.2:ell(P(-.17,.2,1.045),(r*.13,r*.13,r*.06),M['lucido'],T,q).name='baffo'
    if palp>0:
        asse=u*math.cos(inc)-d*math.sin(inc);calotta(c,r*1.075,asse,math.pi*(.22+.33*palp),m,T,(1,1,alto))
        # il bordo della palpebra, una linea scura
        A=math.pi*(.22+.33*palp);Q=np.array(Vector(asse).to_track_quat('Z','Y').to_matrix());X=[Q@np.array((math.sin(A)*math.cos(t),math.sin(A)*math.sin(t),math.cos(A))) for t in[2*math.pi*i/60 for i in range(61)]];X=[x for x in X];
        X.sort(key=lambda x:0);k=int(np.argmin([x@d for x in X[:-1]]));X=X[k:-1]+X[:k+1];X=X[10:-10]
        tub([(*(np.array(c)+x*r*1.085*np.array((1,1,alto))),r*.06) for x in X[::3]],M['notte'],T).name='baffo'
def tromba(par):
    """tromba in si bemolle: bocchino nell'origine, campana verso -y"""
    L=M['lacca'];K=M['chiave']
    tubo([(0,.004,0,.0125),(0,-.004,0,.0122),(0,-.018,0,.0072),(0,-.045,0,.0062),(0,-.06,0,.0072)],K,par,40,28);anello((0,.003,0),(0,1,0),.0108,.0024,K,par)
    tubo([(0,-.05,0,.0082)]+[(0,-.05-.045*i,0,.0085) for i in range(1,6)]+[(0,-.30,-.006,.0085),(0,-.318,-.03,.0085),(0,-.30,-.054,.0085),(0,-.26,-.06,.0085),(0,-.215,-.06,.0085)],L,par,110,28)
    for y in(-.262,-.285):
        for z in(0,-.06):anello((0,y,z),(0,1,0),.0095,.002,K,par)
    # dalla prima valvola indietro, curva e campana
    x=.026;B=[(.012,-.15,-.052,.0088),(x*.8,-.12,-.055,.0088),(x,-.085,-.054,.0088),(x,-.062,-.04,.009),(x,-.056,-.02,.009),(x,-.07,-.001,.0092),(x,-.10,.004,.0095),(x,-.16,.004,.0102),(x,-.22,.004,.0112),(x,-.28,.004,.0128),(x,-.33,.004,.0155),(x,-.37,.004,.0205),(x,-.40,.004,.03),(x,-.42,.004,.045),(x,-.43,.004,.066)]
    tubo(B,L,par,190,56);anello((x,-.43,.004),(0,1,0),.066,.0032,K,par);tubo([(x,-.427,.004,.062),(x,-.415,.004,.04),(x,-.395,.004,.025),(x,-.36,.004,.015),(x,-.33,.004,.004)],M['fondo'],par,40,48)
    for i,y in enumerate((-.142,-.171,-.2)):
        cil(.008,y,-.03,.0135,.1,L,'z',36,.002,par=par);cil(.008,y,.022,.0148,.012,K,'z',36,.002,par=par);cil(.008,y,-.083,.0148,.012,K,'z',36,.002,par=par);ell((.008,y,-.091),(.008,.008,.006),K,par);cil(.008,y,.042,.0036,.032,M['cromo'],'z',16,0,par=par);cil(.008,y,.06,.0115,.006,K,'z',28,.0015,par=par);cil(.008,y,.0635,.0092,.004,M['perla'],'z',28,.001,par=par)
    for y in(-.156,-.186):tubo([(.008,y+.012,-.045,.007),(.008,y-.012,-.045,.007)],L,par,8,20)
    # traverse e pompa della terza
    for y in(-.1,-.25):cil(.013,y,.003,.0032,.026,K,'x',14,0,par=par)
    tubo([(.01,-.2,-.03,.0068),(.012,-.235,-.03,.0068),(.012,-.255,-.036,.0068),(.012,-.255,-.052,.0068),(.012,-.235,-.058,.0068)],L,par,40,20)
TRB=(.0,-.43)
def cappellino(T,loc,rot,k=1):      # pork pie bordeaux
    e=vuoto(loc,rot,k,T);cil(0,0,.005,.104,.011,M['capF'],'z',72,.005,par=e).scale=(1,1.08,1);cil(0,0,.042,.071,.07,M['capF'],'z',72,.014,par=e,r2=.066);cil(0,0,.022,.0735,.022,M['capN'],'z',72,.002,par=e);anello((0,0,.077),(0,0,1),.055,.0075,M['capF'],e);return e
def coccoF(f,so=0):
    a,o,b,g=tempi(f);SC=1.15;RZ=-.16;G=vuoto((3.35,-.52,.512),(0,0,RZ),SC)
    if so:s0=respiro(f);bz=0;dx=0;st=.15*s0;g=0
    else:s0=0;bz=.024*b(.04);dx=.026*o(.02);st=.025*math.cos(4*a)
    PF=dict(base='#2f7f86',piatto=.1);CH='#f3dfa6';TR='#33304a'
    rot=(.38-.13*s0,.1-.02*s0,-.42) if so else(-.08+.06*b(.06)-.12*g,.07*o(.1),-.66+.07*o(.1));kT=1.0
    P_=np.array((.03,-.1,.545+.045*s0)) if so else np.array((.05+dx*1.3,-.04,.58+bz*1.6))
    T=vuoto(tuple(P_),rot,kT,G);RT=Rm(rot);RG=Rm((0,0,RZ));cam=np.linalg.inv(RG@RT)@np.array((0,-1,0.));gn=.012+(.014*b(.02)+.014*g if not so else .016*s0)
    HL=[((0,.035,.02),(.125,.115,.1)),((0,-.03,.02),(.108,.1,.075))]+[((v*.075,-.02,-.03),(.066+gn,.074+gn,.062+gn*.6)) for v in(-1,1)]
    for i in range(11):
        t=i/10;HL+=[((0,-.07-.2*t,.026-.018*t),(.086-.036*t,.045,.042-.009*t))]
    HL+=[((v*.022,-.283,.03),(.021,.024,.02)) for v in(-1,1)]+[((0,-.285,.008),(.044,.028,.024))]
    for i in range(11):
        t=i/10;HL+=[((0,-.05-.212*t,-.032+.012*t),(.078-.038*t,.045,.028-.009*t))]
    HL+=[((v*.058,-.03,.105),(.056,.056,.05)) for v in(-1,1)]+[((0,.03,-.09),(.12,.1,.07)),((0,.0,-.075),(.1,.09,.05))]
    HD=corpo(HL,pelle_('fT',[((0,-.1,-.085),(.2,.34,.052))],chiaro=CH,**PF),T,.0056,6)
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update();BV=BVHTree.FromObject(HD,bpy.context.evaluated_depsgraph_get())
    for v in(-1,1):
        if so:occhione(T,(v*.058,-.052,.12),.05,(v*.12,-1,.02),1.5,M['cocP'],'uovo',.36,1.0,.05)
        else:occhione(T,(v*.058,-.052,.128),.05,cam*.75+np.array((0,-1,0))*.35+np.array((0,0,-.12)),.38+.45*g,M['cocP'],'uovo',.36,1.12,.2)
        ell((v*.021,-.3,.044),(.0065,.0045,.0055),M['notte'],T).name='baffo'
        X=[(v*(.092-.046*t),-.03-.225*t,.0-.004*t-.012*math.sin(t*math.pi*2.0)*.55) for t in[i/12 for i in range(13)]];Y=[]
        for p in X:
            h,n,_,_=BV.ray_cast(Vector((v*.5,p[1],p[2])),Vector((-v,0,0)));Y.append(tuple(h+n*.0008) if h else p)
        tub([(*p,.0034) for p in(Y[3:] if so and v<0 else Y)],M['notte'],T).name='baffo'
        for i in((4,7,10) if so and v<0 else(1,4,7,10)):
            p=Y[i];s=.0105 if i%2 else .0088;tub([(p[0]*1.0,p[1],p[2]+.004,s),(p[0]*1.03,p[1],p[2]-.012,s*.72),(p[0]*1.03,p[1],p[2]-.026,.0012)],M['dente'],T).name='dente'
        if not(so and v<0):tub([(*Y[0],.0034),(Y[0][0]*1.03,Y[0][1]+.016,Y[0][2]+.018,.0022)],M['notte'],T).name='baffo'
    for i in range(3):
        for v in(-1,1):ell((v*.024,-.105-.045*i,.066-.006*i),(.0125,.015,.007),M['cocS'],T)
    if so:cappellino(T,(.02,-.03,.158),(.22,.16,.2),1.12)
    else:cappellino(T,(.03,.045,.138),(-.16,.2,.3),1.12)
    r_=.0138;H=[];H2=[];A=[]
    S1,S2=(-.16+dx*.8,-.02,.41+bz+.03*s0),(.17+dx*.8,-.02,.41+bz+.03*s0)
    if not so:
        sc=1.14;ORI=np.array((0,-.312,-.0));K=vuoto(tuple(ORI),(.05,0,0),sc,T);tromba(K);RK=Rm((.05,0,0));F=lambda p:tuple(P_+RT@(kT*(ORI+RK@(sc*np.array(p)))))
    else:
        KL=np.array((.205,-.385,.222+.022*s0));rk=(.0,.05,-1.2);sc=1.14;K=vuoto(tuple(KL),rk,sc,G);tromba(K);RK=Rm(rk);F=lambda p:tuple(KL+RK@(sc*np.array(p)))
    if not so:
        H+=[(F((.044,-.163,-.03)),(.038,.038,.044)),(F((.05,-.148,-.036)),(.036,.036,.038))]
        for q in(-1,0,1):
            z=-.032+q*.0245;W=[((.041,-.172,z),1.12),((.043,-.2,z),1.1),((.034,-.224,z),1.05),((.014,-.232,z),1.0),((-.006,-.228,z),.95)]
            for (p,w),(p2,w2) in zip(W,W[1:]):
                for t in(0,.33,.66):H+=[(F(tuple(np.array(p)*(1-t)+np.array(p2)*t)),(r_*(w*(1-t)+w2*t),)*3)]
        H+=[(F(c),rr) for c,rr in dito([(.05,-.135,-.008),(.036,-.122,.012),(.012,-.12,.02)],(r_*1.1,r_*1.05,r_),10)];pl=F((.066,-.132,-.052))
        H2=[(F((-.05,-.165,.05)),(.036,.042,.032)),(F((-.056,-.15,.044)),(.034,.036,.032))]
        for q,y in enumerate((-.142,-.171,-.2)):
            gi=.008*max(0,math.sin(2*math.pi*(2*f+.3*q)));H2+=[(F(c),rr) for c,rr in dito([(-.045,y,.06),(-.026,y,.087-gi*.4),(-.004,y,.088-gi),(.008,y,.0775-gi)],(r_*.98,r_*.98,r_*.93,r_*.9),14)]
        pr=F((-.075,-.14,.03))
        A+=catena([(*S2,.066),(.27,-.17,.3+.01*b(.06),.057),(.13,-.38,.31+.01*b(.06),.049),(*pl,.039)],110)+catena([(*S1,.064),(-.3,-.12,.3+.012*b(.08),.052),(*pr,.038)],70)
    else:
        # una mano sulla tromba in grembo, l'altra penzola dal bracciolo
        c=np.array(F((0,-.17,.07)));H+=[(tuple(c+(.012,.0,.012)),(.045,.04,.03))]
        for q in(-1,0,1):H+=dito([tuple(c+(.0,-.012,.014)+np.array((q*.026,0,0))),tuple(c+(-.004,-.05,.012)+np.array((q*.029,0,0))),tuple(c+(-.006,-.073,-.018)+np.array((q*.029,0,0)))],(r_*1.15,r_*1.1,r_),10)
        A+=catena([(*S2,.066),(.325,-.15,.275,.057),(.235,-.33,.285,.048),(*tuple(c+(.035,.012,.012)),.038)],90)
        pn=.014*math.sin(2*math.pi*(f-.2));A+=catena([(*S1,.064),(-.31,-.1,.27,.053),(-.44,-.18,.175,.047),(-.485+pn,-.2,.03,.042),(-.483+pn*2,-.205,-.07,.035)],90);h=np.array((-.481+pn*2,-.21,-.112));H2+=[(tuple(h),(.04,.034,.042))]
        for q in(-1,0,1):H2+=dito([tuple(h+(q*.025,-.006,-.028)),tuple(h+(q*.029,-.012,-.062)),tuple(h+(q*.028,-.004,-.09))],(r_*1.1,r_*1.05,r_*.95),8)
        H2+=dito([tuple(h+(.032,-.01,.005)),tuple(h+(.052,-.022,-.026))],(r_*1.05,r_),6)
    L=[((0,.0,.13),(.275,.2,.135)),((dx*.4,-.045,.215+bz*.4),(.29,.24,.178*(1+st))),((dx*.8,-.01*s0,.375+bz+.024*s0),(.205,.15,.115)),((dx*1.1,.0,.475+bz+.03*s0),(.145,.115,.09))]
    tc=.03*math.sin(2*math.pi*(f-.2)) if so else .04*o(.17)
    TL=[(.14,.08,.12,.12),(.3,.05,.2,.1),(.42,-.03,.222,.083),(.53,-.17,.13,.072),(.563,-.29,-.05,.061),(.58,-.33,-.215,.051),(.625,-.34,-.34,.041),(.7+tc*.4,-.35,-.4,.029),(.77+tc*.8,-.36,-.385+abs(tc)*.3,.017),(.795+tc,-.36,-.325+tc*.4,.006)];L+=catena(TL,90)
    for v in(-1,1):L+=[((v*.16,-.08,.075),(.105,.14,.075),(0,0,v*.35))]+catena([(v*.19,-.14,.068,.068),(v*.238,-.26,.062,.06)],10)
    BO=corpo(L,netta(pelle_('fB',[((dx*.6,-.24,.31+bz*.6),(.19,.22,.21))],altri=[([((0,-.05,.0),(.42,.44,.185))],TR)],chiaro=CH,**PF),slice(0,1)),G,.0062,8)
    corpo(A,pelle_('fA',[],**PF),G,.006,7);mk=pelle_('fH',[],base='#3c929a',piatto=.12);corpo(H,mk,G,.0046,3);corpo(H2,mk,G,.0046,3)
    P=[];U=[]
    for v in(-1,1):
        tap=0 if so else .045*max(0,math.sin(4*a+(0 if v>0 else math.pi)));x=v*.245;ap=v*.1 if so else 0;P+=[((x,-.3,.062+tap),(.06,.036,.066))]
        for q in(-1,0,1):
            u=q*.4+v*.12;P+=catena([(x+q*.031,-.3,.1+tap,.027),(x+q*.045+v*.006,-.3,.145+tap-abs(q)*.01,.023)],5);U+=[((x+q*.045+v*.006,-.3,.158+tap-abs(q)*.01),(x+q*.054+v*.008,-.304,.192+tap-abs(q)*.014))]
        e=vuoto((x,-.3365,.06+tap),(0,0,0),1,G);ell((0,.002,0),(.034,.006,.036),M['uomb'],e).name='baffo'
    corpo(P,pelle_('fP',[],**PF),G,.0052,4)
    for p,q in U:tub([(*p,.0135),(*((np.array(p)+np.array(q))/2),.0095),(*q,.0015)],M['dente'],G)
    for z in(.225,.275,.325):riga(BO,arco3((-.13+dx*.6,z+.012+bz*.5),(dx*.6,z-.014+bz*.5),(.13+dx*.6,z+.012+bz*.5),11),.0028,M['uomb'],G,.0006).name='baffo'
    n=proietta(BO,[(dx,.418+bz)],.012)[0];corpo([(n,(.021,.013,.017))],M['cravP'],G,.004,3);R=[]
    for i in range(17):
        t=i/16;z=.412-.19*t;w=.013+.022*t if t<.82 else (.013+.022*.82)*(1-(t-.82)/.18);R.append([(dx*(1-t*.4)+w*q,z+bz*(1-t*.6)) for q in(-1,-.5,0,.5,1)])
    V_=proietta(BO,[p for r in R for p in r],.007);me=bpy.data.meshes.new('cr');me.from_pydata(V_,[],[(5*i+j,5*i+j+1,5*i+j+6,5*i+j+5) for i in range(16) for j in range(4)]);me.update();ob('cr',me,M['cravP'],G)
    for p in me.polygons:p.use_smooth=True
    Q4=spezza(TL[1:],60)
    for i in range(16):
        k=3+int(i*3.4);p=Q4[k,:3];t=Q4[min(k+1,60),:3]-Q4[max(k-1,0),:3];t/=np.linalg.norm(t);nn=np.array((-t[2],0,t[0]));nn/=np.linalg.norm(nn);nn=nn if nn@np.array((1,0,.6))>0 else -nn;p=p+nn*Q4[k,3]*.93;s=.028*(1-i/21);tub([(*(p-nn*.012),s),(*(p+nn*s*.6),s*.6),(*(p+nn*s*1.5),.002)],M['cocS'],G)
def dormeG(f):
    """la rana dorme: bombetta sugli occhi, mani sulla pancia, chitarra appoggiata accanto"""
    s0=respiro(f);G=vuoto((3.35,-.5,.53),(0,0,-.14),1.0);GI=dict(base='#efb52f',piatto=.12);BL=dict(base='#3d6cc6',piatto=.13);NE='#1c1a26';CR='#fdeebd'
    L=[((0,.0,.12),(.2,.165,.125)),((0,-.03,.205),(.215+.018*s0,.18+.03*s0,.15*(1+.17*s0))),((.0,.01,.315+.026*s0),(.155,.125,.1)),((-.015,.0,.39+.034*s0),(.12,.1,.07))]
    corpo(L,pelle_('gB',[((0,-.2,.2),(.145,.17,.185))],altri=[([((v*x,y,z),(r,r,r*1.15)) for v,x,y,z,r in((-1,.18,-.06,.27,.04),(1,.19,-.04,.24,.045),(1,.165,-.08,.14,.03),(-1,.2,-.02,.14,.035))],NE)],chiaro=CR,**GI),G,.006,8)
    P=[];Lg=[]
    for v in(-1,1):
        kx,ky,kz=v*.27,-.27,.1;fx,fy,fz=v*(.27 if v<0 else .3),-.42,-.29
        Lg+=catena([(v*.1,-.03,.08,.078),(v*.2,-.14,.095,.066),(kx,ky,kz,.046)],22)+catena([(kx,ky,kz,.046),(v*.28,-.36,.02,.043),(v*.275,-.395,-.13,.034),(fx,fy+.01,fz+.03,.027)],34);P+=[((fx,fy-.015,fz),(.034,.045,.026))]
        for q in(-1,0,1):
            an=v*.3+q*.5;ex,ey,ez=fx+math.sin(an)*.125,fy-.02-math.cos(an)*.07,fz-.065;P+=catena([(fx,fy-.02,fz,.024),((fx+ex)/2,(fy+ey)/2-.01,(fz+ez)/2+.004,.0175),(ex,ey,ez,.0165)],16)+[((ex,ey,ez),(.03,.026,.026))]
    corpo(Lg,pelle_('gG',[],altri=[([((v*x,y,z),(r,r,r)) for v,x,y,z,r in((-1,.24,-.21,.16,.026),(1,.24,-.22,.155,.028),(1,.3,-.4,-.06,.022),(-1,.29,-.4,-.03,.021))],NE)],**BL),G,.0058,7);corpo(P,pelle_('gP',[],**BL),G,.005,3)
    A=[];H=[]
    for v in(-1,1):
        A+=catena([(v*.12,-.01,.355+.028*s0,.046),(v*.265,-.1,.215,.036),(v*.15,-.215-.035*s0,.185+.014*s0,.028)],50);hx=v*.088;hy=-.232-.042*s0;hz=.19+.016*s0+(.006 if v>0 else -.006);H+=[((hx,hy,hz),(.034,.024,.032))]+[c for q in(-1,0,1) for c in dito([(hx-v*.02,hy-.004,hz+q*.022),(hx-v*.055,hy-.006+.004*abs(q),hz+q*.026)],(.0135,.0145),6)]
    corpo(A,pelle_('gA',[],altri=[([((-.23,-.09,.26),(.03,.04,.03)),((.235,-.09,.25),(.028,.04,.028))],NE)],**BL),G,.0056,6);mani_bianche(H,G,'#6f9ae6','gH',.0046,3,.13)
    rot=(.17-.13*s0,-.2+.03*s0,.0);T=vuoto((-.05,-.06,.505+.042*s0),rot,1.0,G)
    HL=[((0,.0,.02),(.178,.135,.082)),((0,-.05,.012),(.15,.11,.07)),((0,-.02,-.045),(.17,.13,.062)),((0,-.055,-.05),(.135,.105,.05)),((0,-.065-.012*s0,-.09-.006*s0),(.112+.02*s0,.085+.035*s0,.05+.022*s0))]+[((v*.1,-.03,.085),(.066,.066,.055)) for v in(-1,1)]
    HD=corpo(HL,pelle_('gT',[((0,-.09,-.105),(.24,.2,.07))],altri=[([((v*x,y,z),(r,r,r)) for v,x,y,z,r in((-1,.165,-.03,.03,.03),(1,.165,-.045,.025,.026),(-1,.035,-.12,.065,.016))],NE)],chiaro=CR,**GI),T,.0056,7)
    for v in(-1,1):
        occhione(T,(v*.1,-.055,.1),.056,(v*.1,-1,.02),1.5,M['palG'],'uovo',.37,1.0,.05);ell((v*.02,proietta(HD,[(v*.02,.036)],0)[0][1],.036),(.0055,.004,.0048),M['narF'],T).name='baffo'
    riga(HD,[(-.142,-.0),(-.1,-.026),(-.05,-.036),(0,-.038),(.05,-.036),(.1,-.026),(.142,-.0)],.0046,M['notte'],T,.002).name='baffo'
    if s0>.12:   # ronfa: la bocca si apre mentre prende aria
        k=min(1,(s0-.12)/.6);w=.03+.022*k;z=-.036;g_=.012+.03*k;U_=[(-w,z+.001),(-w*.5,z+.003),(0,z+.003),(w*.5,z+.003),(w,z+.001)];D=[(-w,z),(-w*.72,z-g_*.75),(0,z-g_),(w*.72,z-g_*.75),(w,z)]
        toppa(HD,U_,D,M['boccG'],T,.0024).name='baffo';riga(HD,U_+D[::-1],.0036,M['notte'],T,.0032).name='baffo'
    bombetta(T,(.03,-.05,.15),(.27,.22,0),1.32);K=vuoto((4.13,-.4,.0),(-.06,-.13,-.12),.9);chitarra(K)
piatto('cocP','#246a72',.1,.75)
def bombetta(T,loc,rot,k=1):
    e=vuoto(loc,rot,k,T);cil(0,0,.004,.1,.008,M['bombN'],'z',72,.003,par=e).scale=(.92,1.1,1);t=anello((0,0,.0085),(0,0,1),.098,.0068,M['bombN'],e);t.scale=(.92,1.1,1)
    corpo([((0,0,.03),(.068,.076,.052)),((0,0,.05),(.066,.074,.05))],M['bombN'],e,.005,4);cil(0,0,.02,.0705,.022,M['bombF'],'z',72,.002,par=e).scale=(.985,1.095,1);ell((.07,-.01,.022),(.006,.014,.012),M['bombF'],e);return e
def ranaG(f):
    a,o,b,g=tempi(f);G=vuoto((3.35,-.52,.53),(0,0,-.18),1.0);st=.03*math.cos(4*a);bz=.02*b(.04);tt=.09*o(.04);dx=.03*o(.02)
    I=vuoto((dx,0,bz),(0,tt,0),1,G);giro=perno(tt,dx,bz);KL,sc=(-.205,-.3,.175),.72
    GI=dict(base='#efb52f',piatto=.12);BL=dict(base='#3d6cc6',piatto=.13);NE='#1c1a26';CR='#fdeebd'
    H,pr,bordo,pl,F=strumento(G,I,giro,KL,sc,f,1.32,1.1*math.sin(4*a))
    # corpo tondo
    L=[((0,.0,.125),(.2,.165,.13)),((dx*.4,-.025,.215+bz*.5),(.212,.178,.152*(1+st))),((dx*.9,.0,.33+bz),(.15,.12,.1)),((dx*1.1,-.01,.41+bz),(.12,.1,.07))]
    corpo(L,pelle_('gB',[((dx*.6,-.2,.21),(.14,.16,.19))],altri=[([((v*x,y,z),(r,r,r*1.15)) for v,x,y,z,r in((-1,.18,-.06,.27,.04),(1,.19,-.04,.24,.045),(1,.165,-.08,.14,.03),(-1,.2,-.02,.14,.035),(1,.15,-.02,.36,.03))],NE)],chiaro=CR,**GI),G,.006,8)
    # cosce, ginocchia in fuori, piedi palmati
    P=[];Lg=[]
    for v in(-1,1):
        tap=max(0,math.sin(4*a+(0 if v>0 else math.pi)))*.05;kx,ky,kz=v*.29,-.2,.2+tap*.3;fx,fy,fz=v*.235,-.4,-.235+tap*.6
        Lg+=catena([(v*.1,-.03,.08,.078),(v*.2,-.1,.125,.068),(kx,ky,kz,.044)],22)+catena([(kx,ky,kz,.044),(v*.29,-.31,.09+tap*.3,.044),(v*.26,-.375,-.06+tap*.5,.034),(fx,fy+.01,fz+.03,.027)],34)
        P+=[((fx,fy-.015,fz),(.034,.045,.026))]
        for q in(-1,0,1):
            an=v*.22+q*.5;ex,ey,ez=fx+math.sin(an)*.135,fy-.03-math.cos(an)*.1,fz-.04-tap*.2;P+=catena([(fx,fy-.02,fz,.024),((fx+ex)/2,(fy+ey)/2-.01,(fz+ez)/2+.004,.0175),(ex,ey,ez,.0165)],16)+[((ex,ey,ez),(.03,.026,.026))]
        for q in(-.5,.5):
            an=v*.22+q*.5;P+=[((fx+math.sin(an)*.066,fy-.03-math.cos(an)*.05,fz-.02),(.036,.04,.009),(-.3,0,an))]
    corpo(Lg,pelle_('gG',[],altri=[([((v*x,y,z),(r,r,r)) for v,x,y,z,r in((-1,.24,-.17,.215,.026),(1,.25,-.19,.21,.028),(1,.3,-.33,.06,.022),(-1,.29,-.34,.04,.021),(-1,.16,-.17,.16,.024),(1,.15,-.17,.15,.02))],NE)],**BL),G,.0058,7)
    corpo(P,pelle_('gP',[],**BL),G,.005,3)
    S1,S2=(-.115+dx*.8,-.01,.37+bz),(.115+dx*.8,-.01,.37+bz);A=catena([(*S1,.046),(-.255,-.17,.375+.012*b(.06),.034),(*bordo,.029),(*pr,.026)],44);braccio(A,S2,(.27,-.11,.255-.012*o(.06)),pl,.046,.033,.027)
    corpo(A,pelle_('gA',[((9,9,9),(.01,)*3)],altri=[([((-.2,-.12,.39+bz),(.03,.05,.03)),((.215,-.08,.31),(.028,.05,.028))],NE)],**BL),G,.0056,6);mani_bianche(H,G,'#6f9ae6','gH',.0046,3,.13)
    # testa larga
    rot=(-.02+.05*b(.08)-.13*g,.12*o(.1),.07*o(.1)-.03);T=vuoto((dx*1.4,-.05,.535+bz*1.6),rot,1.0,G);cam=np.linalg.inv(Rm((0,0,-.18))@Rm(rot))@np.array((0,-1,0.));ap=.45+.55*b(.05)
    HL=[((0,.0,.02),(.178,.135,.082)),((0,-.05,.012),(.15,.11,.07)),((0,.0,.085),(.085,.085,.06)),((0,-.02,-.045-.012*ap),(.17,.13,.062)),((0,-.055,-.05-.014*ap),(.135,.105,.05)),((0,-.06,-.1),(.105,.085,.055+.008*b(.02)))]+[((v*.1,-.03,.085),(.066,.066,.055)) for v in(-1,1)]
    HD=corpo(HL,pelle_('gT',[((0,-.09,-.115),(.24,.2,.07))],altri=[([((v*x,y,z),(r,r,r)) for v,x,y,z,r in((-1,.165,-.03,.03,.03),(1,.165,-.045,.025,.026),(1,.13,.0,-.005,.018),(-1,.035,-.12,.075,.018),(1,.05,-.1,.085,.014))],NE)],chiaro=CR,**GI),T,.0056,7)
    for v in(-1,1):
        occhione(T,(v*.1,-.055,.108),.058,cam*.8+np.array((-v*.12+.12*o(.1),-.3,-.02)),.12+.75*min(1,g*1.2),M['palG'],'uovo',.37,1.08,.12)
        ell((v*.02,proietta(HD,[(v*.02,.036)],0)[0][1],.036),(.0055,.004,.0048),M['narF'],T).name='baffo'
    z0=-.022;w=.13;gi=.026+.04*ap
    U_=[(-w,z0+.022),(-w*.55,z0-.004),(0,z0-.01),(w*.55,z0-.004),(w,z0+.022)];D=[(-w*.985,z0+.017),(-w*.62,z0-.012-gi*.78),(0,z0-.016-gi),(w*.62,z0-.012-gi*.78),(w*.985,z0+.017)]
    toppa(HD,U_,D,M['boccG'],T,.0018).name='baffo';toppa(HD,[(-w*.5,z0-.012-gi*.66),(0,z0-.008-gi*.5),(w*.5,z0-.012-gi*.66)],[(-w*.5,z0-.013-gi*.78),(0,z0-.0155-gi*.96),(w*.5,z0-.013-gi*.78)],M['linG'],T,.0028).name='baffo'
    riga(HD,[(-w*1.07,z0+.034)]+U_+[(w*1.07,z0+.034)],.0046,M['notte'],T,.003).name='baffo';riga(HD,D,.0036,M['notte'],T,.0026).name='baffo'
    bombetta(T,(.012,.012,.158),(-.09,.2,0),1.2)
piatto('palG','#d99a22',.12,.75)
bpy.context.view_layer.update()
for o_ in list(bpy.data.objects):   # fuori campo: via, si va molto più veloci
    if o_.type in('MESH','CURVE','FONT'):
        X_=[(o_.matrix_world@Vector(c_)).x for c_ in o_.bound_box];Z_=[(o_.matrix_world@Vector(c_)).z for c_ in o_.bound_box]
        if max(X_)<1.6 or min(X_)>5.6 or min(Z_)>4.2:bpy.data.objects.remove(o_)
S.cycles.max_bounces=4;S.cycles.diffuse_bounces=2
if _o.environ.get('DIARIO'):
    for o_ in list(bpy.data.objects):
        if o_.type in('MESH','CURVE','FONT'):
            c_=[o_.matrix_world@Vector(q_) for q_ in o_.bound_box];x_=[q_.x for q_ in c_];z_=[q_.z for q_ in c_];y_=[q_.y for q_ in c_]
            if not(min(x_)>2.8 and max(x_)<3.9 and max(z_)<1.1 and min(y_)>-.92 and max(y_)<-.1 and max(z_)-min(z_)>.05):bpy.data.objects.remove(o_)
fisso=set(bpy.data.objects)
FR=[float(x) for x in _o.environ['FR'].split(',')]
exec(compile(open('/home/claude/w/gat/pasto.py').read(),'pasto','exec'))
def panino(K):
    corpo([((x,0,.02),(.045,.04,.03)) for x in(-.1,-.05,0,.05,.1)],M['pane'],K,.005,8);corpo([((x,0,-.022),(.045,.038,.024)) for x in(-.1,-.05,0,.05,.1)],M['pane'],K,.005,8)
    corpo([((-.125+.0125*i,-.026-.007*math.sin(i*1.9),.001+.004*math.sin(i*2.6)),(.0125,.02,.0055)) for i in range(21)],M['insal'],K,.0035,3)
    for x in(-.09,-.03,.035,.095):cil(x,-.012,-.0065,.03,.007,M['pomo'],'z',28,.002,par=K)
    for x in(-.085,-.03,.025,.08):o=ell((x,-.036,.037),(.013,.004,.0045),M['osso'],K,(0,.5,0));o.name='baffo'
def leggeG(f):
    """la rana dorme: bombetta sugli occhi, mani sulla pancia, chitarra appoggiata accanto"""
    s0=.55*respiro(f);lx=math.sin(2*math.pi*f);G=vuoto((3.35,-.5,.53),(0,0,-.14),1.0);GI=dict(base='#efb52f',piatto=.12);BL=dict(base='#3d6cc6',piatto=.13);NE='#1c1a26';CR='#fdeebd'
    L=[((0,.0,.12),(.2,.165,.125)),((0,-.03,.205),(.215+.018*s0,.18+.03*s0,.15*(1+.17*s0))),((.0,.01,.315+.026*s0),(.155,.125,.1)),((-.015,.0,.39+.034*s0),(.12,.1,.07))]
    corpo(L,pelle_('gB',[((0,-.2,.2),(.145,.17,.185))],altri=[([((v*x,y,z),(r,r,r*1.15)) for v,x,y,z,r in((-1,.18,-.06,.27,.04),(1,.19,-.04,.24,.045),(1,.165,-.08,.14,.03),(-1,.2,-.02,.14,.035))],NE)],chiaro=CR,**GI),G,.006,8)
    P=[];Lg=[]
    for v in(-1,1):
        kx,ky,kz=v*.27,-.27,.1;fx,fy,fz=v*(.27 if v<0 else .3),-.42,-.29
        Lg+=catena([(v*.1,-.03,.08,.078),(v*.2,-.14,.095,.066),(kx,ky,kz,.046)],22)+catena([(kx,ky,kz,.046),(v*.28,-.36,.02,.043),(v*.275,-.395,-.13,.034),(fx,fy+.01,fz+.03,.027)],34);P+=[((fx,fy-.015,fz),(.034,.045,.026))]
        for q in(-1,0,1):
            an=v*.3+q*.5;ex,ey,ez=fx+math.sin(an)*.125,fy-.02-math.cos(an)*.07,fz-.065;P+=catena([(fx,fy-.02,fz,.024),((fx+ex)/2,(fy+ey)/2-.01,(fz+ez)/2+.004,.0175),(ex,ey,ez,.0165)],16)+[((ex,ey,ez),(.03,.026,.026))]
    corpo(Lg,pelle_('gG',[],altri=[([((v*x,y,z),(r,r,r)) for v,x,y,z,r in((-1,.24,-.21,.16,.026),(1,.24,-.22,.155,.028),(1,.3,-.4,-.06,.022),(-1,.29,-.4,-.03,.021))],NE)],**BL),G,.0058,7);corpo(P,pelle_('gP',[],**BL),G,.005,3)
    A=[];p=np.array((0,-.375,.262+.006*s0));F=lambda q:tuple(p+Rx(.34,q));K=vuoto(tuple(p),(.34,0,0),1,G);libro(K,M['copert'],.15,.2);H,W=maniLibro(F,1.12,.15)
    for v,w in zip((-1,1),W):A+=catena([(v*.12,-.01,.355+.012*s0,.046),(v*.285,-.13,.215,.036),(*w,.028)],50)
    corpo(A,pelle_('gA',[],altri=[([((-.23,-.09,.26),(.03,.04,.03)),((.235,-.09,.25),(.028,.04,.028))],NE)],**BL),G,.0056,6);mani_bianche(H,G,'#6f9ae6','gH',.0046,3,.13)
    rot=(.2,.05*lx,.1*lx);T=vuoto((0,-.06,.515+.012*s0),rot,1.0,G)
    HL=[((0,.0,.02),(.178,.135,.082)),((0,-.05,.012),(.15,.11,.07)),((0,-.02,-.045),(.17,.13,.062)),((0,-.055,-.05),(.135,.105,.05)),((0,-.065-.012*s0,-.09-.006*s0),(.112+.02*s0,.085+.035*s0,.05+.022*s0))]+[((v*.1,-.03,.085),(.066,.066,.055)) for v in(-1,1)]
    HD=corpo(HL,pelle_('gT',[((0,-.09,-.105),(.24,.2,.07))],altri=[([((v*x,y,z),(r,r,r)) for v,x,y,z,r in((-1,.165,-.03,.03,.03),(1,.165,-.045,.025,.026),(-1,.035,-.12,.065,.016))],NE)],chiaro=CR,**GI),T,.0056,7)
    for v in(-1,1):
        occhione(T,(v*.1,-.055,.108),.058,(lx*.45+v*-.06,-1,-.95),1.0 if .46<f<.52 else .32,M['palG'],'uovo',.37,1.08,.12);ell((v*.02,proietta(HD,[(v*.02,.036)],0)[0][1],.036),(.0055,.004,.0048),M['narF'],T).name='baffo'
    riga(HD,[(-.142,.012),(-.1,-.018),(-.05,-.034),(0,-.038),(.05,-.034),(.1,-.018),(.142,.012)],.0046,M['notte'],T,.002).name='baffo'
    bombetta(T,(.03,-.02,.165),(.1,.18,0),1.32)

def mangiaG(f):
    """la rana dorme: bombetta sugli occhi, mani sulla pancia, chitarra appoggiata accanto"""
    s0=.55*respiro(f);t=boccone(f);ch=math.sin(2*math.pi*f*7)*(1 if .5<f<.96 else 0);ap=max(0,min(1,(t-.45)/.4)) if f<.38 else 0;G=vuoto((3.35,-.5,.53),(0,0,-.14),1.0);GI=dict(base='#efb52f',piatto=.12);BL=dict(base='#3d6cc6',piatto=.13);NE='#1c1a26';CR='#fdeebd'
    L=[((0,.0,.12),(.2,.165,.125)),((0,-.03,.205),(.215+.018*s0,.18+.03*s0,.15*(1+.17*s0))),((.0,.01,.315+.026*s0),(.155,.125,.1)),((-.015,.0,.39+.034*s0),(.12,.1,.07))]
    corpo(L,pelle_('gB',[((0,-.2,.2),(.145,.17,.185))],altri=[([((v*x,y,z),(r,r,r*1.15)) for v,x,y,z,r in((-1,.18,-.06,.27,.04),(1,.19,-.04,.24,.045),(1,.165,-.08,.14,.03),(-1,.2,-.02,.14,.035))],NE)],chiaro=CR,**GI),G,.006,8)
    P=[];Lg=[]
    for v in(-1,1):
        kx,ky,kz=v*.27,-.27,.1;fx,fy,fz=v*(.27 if v<0 else .3),-.42,-.29
        Lg+=catena([(v*.1,-.03,.08,.078),(v*.2,-.14,.095,.066),(kx,ky,kz,.046)],22)+catena([(kx,ky,kz,.046),(v*.28,-.36,.02,.043),(v*.275,-.395,-.13,.034),(fx,fy+.01,fz+.03,.027)],34);P+=[((fx,fy-.015,fz),(.034,.045,.026))]
        for q in(-1,0,1):
            an=v*.3+q*.5;ex,ey,ez=fx+math.sin(an)*.125,fy-.02-math.cos(an)*.07,fz-.065;P+=catena([(fx,fy-.02,fz,.024),((fx+ex)/2,(fy+ey)/2-.01,(fz+ez)/2+.004,.0175),(ex,ey,ez,.0165)],16)+[((ex,ey,ez),(.03,.026,.026))]
    corpo(Lg,pelle_('gG',[],altri=[([((v*x,y,z),(r,r,r)) for v,x,y,z,r in((-1,.24,-.21,.16,.026),(1,.24,-.22,.155,.028),(1,.3,-.4,-.06,.022),(-1,.29,-.4,-.03,.021))],NE)],**BL),G,.0058,7);corpo(P,pelle_('gP',[],**BL),G,.005,3)
    A=[];H,wx,wb=pasto(G,(.045,-.335,.185),(.015,-.35,.29),(-.002,-.262,.49),t,f,1.1,.0145)
    A+=catena([(-.12,-.01,.355+.012*s0,.046),(-.285,-.11,.26+.05*t,.036),(*wx,.028)],50)+catena([(.12,-.01,.355+.012*s0,.046),(.285,-.11,.22,.036),(*wb,.028)],50)
    corpo(A,pelle_('gA',[],altri=[([((-.23,-.09,.26),(.03,.04,.03)),((.235,-.09,.25),(.028,.04,.028))],NE)],**BL),G,.0056,6);mani_bianche(H,G,'#6f9ae6','gH',.0046,3,.13)
    rot=(.06+.08*t,.03*ch,0);T=vuoto((0,-.06,.515+.01*s0+.005*ch),rot,1.0,G)
    HL=[((0,.0,.02),(.178,.135,.082)),((0,-.05,.012),(.15,.11,.07)),((0,-.02,-.045),(.17,.13,.062)),((0,-.055,-.05),(.135,.105,.05)),((0,-.065-.012*s0,-.09-.006*s0),(.112+.02*s0,.085+.035*s0,.05+.022*s0))]+[((v*.1,-.03,.085),(.066,.066,.055)) for v in(-1,1)]
    HD=corpo(HL,pelle_('gT',[((0,-.09,-.105),(.24,.2,.07))],altri=[([((v*x,y,z),(r,r,r)) for v,x,y,z,r in((-1,.165,-.03,.03,.03),(1,.165,-.045,.025,.026),(-1,.035,-.12,.065,.016))],NE)],chiaro=CR,**GI),T,.0056,7)
    for v in(-1,1):
        occhione(T,(v*.1,-.055,.108),.058,(0+v*-.06,-1,-.75+.35*t),1.0 if .72<f<.77 else .1+.2*(f>.42 and f<.6),M['palG'],'uovo',.37,1.08,.12);ell((v*.02,proietta(HD,[(v*.02,.036)],0)[0][1],.036),(.0055,.004,.0048),M['narF'],T).name='baffo'
    z0=-.03+.01*ch
    if ap>.05:
        w=.1;g_=.012+.075*ap;U_=[(-w,z0+.006),(-w*.5,z0+.004),(0,z0+.003),(w*.5,z0+.004),(w,z0+.006)];D=[(-w,z0),(-w*.72,z0-g_*.75),(0,z0-g_),(w*.72,z0-g_*.75),(w,z0)];toppa(HD,U_,D,M['boccG'],T,.0024).name='baffo';riga(HD,U_+D[::-1],.0036,M['notte'],T,.0032).name='baffo'
    else:riga(HD,[(-.142,.012+.006*ch),(-.1,-.018),(-.05,-.034-.006*ch),(0,-.038+.008*ch),(.05,-.034-.006*ch),(.1,-.018),(.142,.012+.006*ch)],.0046,M['notte'],T,.002).name='baffo'
    bombetta(T,(.03,-.02,.165),(.1,.18,0),1.32)

def leggeF(f,so=0):
    a=0;g=0;b=lambda q:0;o=lambda q:.45*math.sin(2*math.pi*(f-q));s1=respiro(f);lx=math.sin(2*math.pi*f);SC=1.15;RZ=-.16;G=vuoto((3.35,-.52,.512),(0,0,RZ),SC)
    if so:s0=respiro(f);bz=0;dx=0;st=.15*s0;g=0
    else:s0=0;bz=.006*s1;dx=0;st=.05*s1
    PF=dict(base='#2f7f86',piatto=.1);CH='#f3dfa6';TR='#33304a'
    rot=(.2,.03*lx,.12*lx);kT=1.0
    P_=np.array((.0,-.06,.585+.012*s1))
    T=vuoto(tuple(P_),rot,kT,G);RT=Rm(rot);RG=Rm((0,0,RZ));cam=np.linalg.inv(RG@RT)@np.array((0,-1,0.));gn=.012+(.014*b(.02)+.014*g if not so else .016*s0)
    HL=[((0,.035,.02),(.125,.115,.1)),((0,-.03,.02),(.108,.1,.075))]+[((v*.075,-.02,-.03),(.066+gn,.074+gn,.062+gn*.6)) for v in(-1,1)]
    for i in range(11):
        t=i/10;HL+=[((0,-.07-.2*t,.026-.018*t),(.086-.036*t,.045,.042-.009*t))]
    HL+=[((v*.022,-.283,.03),(.021,.024,.02)) for v in(-1,1)]+[((0,-.285,.008),(.044,.028,.024))]
    for i in range(11):
        t=i/10;HL+=[((0,-.05-.212*t,-.032+.012*t),(.078-.038*t,.045,.028-.009*t))]
    HL+=[((v*.058,-.03,.105),(.056,.056,.05)) for v in(-1,1)]+[((0,.03,-.09),(.12,.1,.07)),((0,.0,-.075),(.1,.09,.05))]
    HD=corpo(HL,pelle_('fT',[((0,-.1,-.085),(.2,.34,.052))],chiaro=CH,**PF),T,.0056,6)
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update();BV=BVHTree.FromObject(HD,bpy.context.evaluated_depsgraph_get())
    for v in(-1,1):
        if so:occhione(T,(v*.058,-.052,.12),.05,(v*.12,-1,.02),1.5,M['cocP'],'uovo',.36,1.0,.05)
        else:occhione(T,(v*.058,-.052,.128),.05,(lx*.4,-1,-.9),1.0 if .46<f<.52 else .36,M['cocP'],'uovo',.36,1.12,.2)
        ell((v*.021,-.3,.044),(.0065,.0045,.0055),M['notte'],T).name='baffo'
        X=[(v*(.092-.046*t),-.03-.225*t,.0-.004*t-.012*math.sin(t*math.pi*2.0)*.55) for t in[i/12 for i in range(13)]];Y=[]
        for p in X:
            h,n,_,_=BV.ray_cast(Vector((v*.5,p[1],p[2])),Vector((-v,0,0)));Y.append(tuple(h+n*.0008) if h else p)
        tub([(*p,.0034) for p in(Y[3:] if so and v<0 else Y)],M['notte'],T).name='baffo'
        for i in((4,7,10) if so and v<0 else(1,4,7,10)):
            p=Y[i];s=.0105 if i%2 else .0088;tub([(p[0]*1.0,p[1],p[2]+.004,s),(p[0]*1.03,p[1],p[2]-.012,s*.72),(p[0]*1.03,p[1],p[2]-.026,.0012)],M['dente'],T).name='dente'
        if not(so and v<0):tub([(*Y[0],.0034),(Y[0][0]*1.03,Y[0][1]+.016,Y[0][2]+.018,.0022)],M['notte'],T).name='baffo'
    for i in range(3):
        for v in(-1,1):ell((v*.024,-.105-.045*i,.066-.006*i),(.0125,.015,.007),M['cocS'],T)
    if so:cappellino(T,(.02,-.03,.158),(.22,.16,.2),1.12)
    else:cappellino(T,(.03,.045,.138),(-.16,.2,.3),1.12)
    r_=.0138;H=[];H2=[];A=[]
    S1,S2=(-.16+dx*.8,-.02,.41+bz+.03*s0),(.17+dx*.8,-.02,.41+bz+.03*s0)
    A=[];p=np.array((.0,-.47,.235+.006*s1));F=lambda q:tuple(p+Rx(.42,q));K=vuoto(tuple(p),(.42,0,0),1.0,G);libro(K,M['copert2'],.165,.215);H,W=maniLibro(F,1.3,.165)
    for (v,S_),w in zip(((-1,S1),(1,S2)),W):A+=catena([(*S_,.066),(v*.34,-.17,.24,.054),(*w,.04)],90)
    L=[((0,.0,.13),(.275,.2,.135)),((dx*.4,-.045,.215+bz*.4),(.29,.24,.178*(1+st))),((dx*.8,-.01*s0,.375+bz+.024*s0),(.205,.15,.115)),((dx*1.1,.0,.475+bz+.03*s0),(.145,.115,.09))]
    tc=.03*math.sin(2*math.pi*(f-.2)) if so else .04*o(.17)
    TL=[(.14,.08,.12,.12),(.3,.05,.2,.1),(.42,-.03,.222,.083),(.53,-.17,.13,.072),(.563,-.29,-.05,.061),(.58,-.33,-.215,.051),(.625,-.34,-.34,.041),(.7+tc*.4,-.35,-.4,.029),(.77+tc*.8,-.36,-.385+abs(tc)*.3,.017),(.795+tc,-.36,-.325+tc*.4,.006)];L+=catena(TL,90)
    for v in(-1,1):L+=[((v*.16,-.08,.075),(.105,.14,.075),(0,0,v*.35))]+catena([(v*.19,-.14,.068,.068),(v*.238,-.26,.062,.06)],10)
    BO=corpo(L,netta(pelle_('fB',[((dx*.6,-.24,.31+bz*.6),(.19,.22,.21))],altri=[([((0,-.05,.0),(.42,.44,.185))],TR)],chiaro=CH,**PF),slice(0,1)),G,.0062,8)
    corpo(A,pelle_('fA',[],**PF),G,.006,7);mk=pelle_('fH',[],base='#3c929a',piatto=.12);corpo(H,mk,G,.0046,3);corpo(H2,mk,G,.0046,3)
    P=[];U=[]
    for v in(-1,1):
        tap=0 if so else .045*max(0,math.sin(4*a+(0 if v>0 else math.pi)));x=v*.245;ap=v*.1 if so else 0;P+=[((x,-.3,.062+tap),(.06,.036,.066))]
        for q in(-1,0,1):
            u=q*.4+v*.12;P+=catena([(x+q*.031,-.3,.1+tap,.027),(x+q*.045+v*.006,-.3,.145+tap-abs(q)*.01,.023)],5);U+=[((x+q*.045+v*.006,-.3,.158+tap-abs(q)*.01),(x+q*.054+v*.008,-.304,.192+tap-abs(q)*.014))]
        e=vuoto((x,-.3365,.06+tap),(0,0,0),1,G);ell((0,.002,0),(.034,.006,.036),M['uomb'],e).name='baffo'
    corpo(P,pelle_('fP',[],**PF),G,.0052,4)
    for p,q in U:tub([(*p,.0135),(*((np.array(p)+np.array(q))/2),.0095),(*q,.0015)],M['dente'],G)
    for z in(.225,.275,.325):riga(BO,arco3((-.13+dx*.6,z+.012+bz*.5),(dx*.6,z-.014+bz*.5),(.13+dx*.6,z+.012+bz*.5),11),.0028,M['uomb'],G,.0006).name='baffo'
    n=proietta(BO,[(dx,.418+bz)],.012)[0];corpo([(n,(.021,.013,.017))],M['cravP'],G,.004,3);R=[]
    for i in range(17):
        t=i/16;z=.412-.19*t;w=.013+.022*t if t<.82 else (.013+.022*.82)*(1-(t-.82)/.18);R.append([(dx*(1-t*.4)+w*q,z+bz*(1-t*.6)) for q in(-1,-.5,0,.5,1)])
    V_=proietta(BO,[p for r in R for p in r],.007);me=bpy.data.meshes.new('cr');me.from_pydata(V_,[],[(5*i+j,5*i+j+1,5*i+j+6,5*i+j+5) for i in range(16) for j in range(4)]);me.update();ob('cr',me,M['cravP'],G)
    for p in me.polygons:p.use_smooth=True
    Q4=spezza(TL[1:],60)
    for i in range(16):
        k=3+int(i*3.4);p=Q4[k,:3];t=Q4[min(k+1,60),:3]-Q4[max(k-1,0),:3];t/=np.linalg.norm(t);nn=np.array((-t[2],0,t[0]));nn/=np.linalg.norm(nn);nn=nn if nn@np.array((1,0,.6))>0 else -nn;p=p+nn*Q4[k,3]*.93;s=.028*(1-i/21);tub([(*(p-nn*.012),s),(*(p+nn*s*.6),s*.6),(*(p+nn*s*1.5),.002)],M['cocS'],G)
def mangiaF(f,so=0):
    a=0;g=0;b=lambda q:0;o=lambda q:.45*math.sin(2*math.pi*(f-q));s1=respiro(f);tb=boccone(f);ja=max(0,min(1,(tb-.45)/.4)) if f<.38 else 0;ch=math.sin(2*math.pi*f*7)*(1 if .5<f<.96 else 0);SC=1.15;RZ=-.16;G=vuoto((3.35,-.52,.512),(0,0,RZ),SC)
    if so:s0=respiro(f);bz=0;dx=0;st=.15*s0;g=0
    else:s0=0;bz=.006*s1;dx=0;st=.05*s1
    PF=dict(base='#2f7f86',piatto=.1);CH='#f3dfa6';TR='#33304a'
    rot=(.1+.1*tb+.035*ch,.0,.03*ch);kT=1.0
    P_=np.array((.0,-.06,.6+.01*s1-.02*tb))
    T=vuoto(tuple(P_),rot,kT,G);RT=Rm(rot);RG=Rm((0,0,RZ));cam=np.linalg.inv(RG@RT)@np.array((0,-1,0.));gn=.012+(.014*b(.02)+.014*g if not so else .016*s0)
    HL=[((0,.035,.02),(.125,.115,.1)),((0,-.03,.02),(.108,.1,.075))]+[((v*.075,-.02,-.03),(.066+gn,.074+gn,.062+gn*.6)) for v in(-1,1)]
    for i in range(11):
        t=i/10;HL+=[((0,-.07-.2*t,.026-.018*t),(.086-.036*t,.045,.042-.009*t))]
    HL+=[((v*.022,-.283,.03),(.021,.024,.02)) for v in(-1,1)]+[((0,-.285,.008),(.044,.028,.024))]
    for i in range(11):
        t=i/10;HL+=[((0,-.05-.212*t,-.032+.012*t-.05*ja*t),(.078-.038*t,.045,.028-.009*t))]
    HL+=[((v*.058,-.03,.105),(.056,.056,.05)) for v in(-1,1)]+[((0,.03,-.09),(.12,.1,.07)),((0,.0,-.075),(.1,.09,.05))]
    HD=corpo(HL,pelle_('fT',[((0,-.1,-.085),(.2,.34,.052))],chiaro=CH,**PF),T,.0056,6)
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update();BV=BVHTree.FromObject(HD,bpy.context.evaluated_depsgraph_get())
    for v in(-1,1):
        if so:occhione(T,(v*.058,-.052,.12),.05,(v*.12,-1,.02),1.5,M['cocP'],'uovo',.36,1.0,.05)
        else:occhione(T,(v*.058,-.052,.128),.05,(0,-1,-.7+.3*t),1.0 if .72<f<.77 else .2,M['cocP'],'uovo',.36,1.12,.2)
        ell((v*.021,-.3,.044),(.0065,.0045,.0055),M['notte'],T).name='baffo'
        X=[(v*(.092-.046*t),-.03-.225*t,.0-.004*t-.012*math.sin(t*math.pi*2.0)*.55) for t in[i/12 for i in range(13)]];Y=[]
        for p in X:
            h,n,_,_=BV.ray_cast(Vector((v*.5,p[1],p[2])),Vector((-v,0,0)));Y.append(tuple(h+n*.0008) if h else p)
        tub([(*p,.0034) for p in(Y[3:] if so and v<0 else Y)],M['notte'],T).name='baffo'
        for i in((4,7,10) if so and v<0 else(1,4,7,10)):
            p=Y[i];s=.0105 if i%2 else .0088;tub([(p[0]*1.0,p[1],p[2]+.004,s),(p[0]*1.03,p[1],p[2]-.012,s*.72),(p[0]*1.03,p[1],p[2]-.026,.0012)],M['dente'],T).name='dente'
        if not(so and v<0):tub([(*Y[0],.0034),(Y[0][0]*1.03,Y[0][1]+.016,Y[0][2]+.018,.0022)],M['notte'],T).name='baffo'
    for i in range(3):
        for v in(-1,1):ell((v*.024,-.105-.045*i,.066-.006*i),(.0125,.015,.007),M['cocS'],T)
    if so:cappellino(T,(.02,-.03,.158),(.22,.16,.2),1.12)
    else:cappellino(T,(.03,.045,.138),(-.16,.2,.3),1.12)
    r_=.0138;H=[];H2=[];A=[]
    S1,S2=(-.16+dx*.8,-.02,.41+bz+.03*s0),(.17+dx*.8,-.02,.41+bz+.03*s0)
    A=[];H,wx,wb=pasto(G,(.06,-.44,.17),(.02,-.46,.32),(-.004,-.395,.545),tb,f,1.35,.0186,1,1.25)
    A+=catena([(*S1,.066),(-.35,-.18,.27+.05*tb,.054),(*wx,.04)],90)+catena([(*S2,.066),(.35,-.18,.23,.054),(*wb,.04)],90)
    L=[((0,.0,.13),(.275,.2,.135)),((dx*.4,-.045,.215+bz*.4),(.29,.24,.178*(1+st))),((dx*.8,-.01*s0,.375+bz+.024*s0),(.205,.15,.115)),((dx*1.1,.0,.475+bz+.03*s0),(.145,.115,.09))]
    tc=.03*math.sin(2*math.pi*(f-.2)) if so else .04*o(.17)
    TL=[(.14,.08,.12,.12),(.3,.05,.2,.1),(.42,-.03,.222,.083),(.53,-.17,.13,.072),(.563,-.29,-.05,.061),(.58,-.33,-.215,.051),(.625,-.34,-.34,.041),(.7+tc*.4,-.35,-.4,.029),(.77+tc*.8,-.36,-.385+abs(tc)*.3,.017),(.795+tc,-.36,-.325+tc*.4,.006)];L+=catena(TL,90)
    for v in(-1,1):L+=[((v*.16,-.08,.075),(.105,.14,.075),(0,0,v*.35))]+catena([(v*.19,-.14,.068,.068),(v*.238,-.26,.062,.06)],10)
    BO=corpo(L,netta(pelle_('fB',[((dx*.6,-.24,.31+bz*.6),(.19,.22,.21))],altri=[([((0,-.05,.0),(.42,.44,.185))],TR)],chiaro=CH,**PF),slice(0,1)),G,.0062,8)
    corpo(A,pelle_('fA',[],**PF),G,.006,7);mk=pelle_('fH',[],base='#3c929a',piatto=.12);corpo(H,mk,G,.0046,3);corpo(H2,mk,G,.0046,3)
    P=[];U=[]
    for v in(-1,1):
        tap=0 if so else .045*max(0,math.sin(4*a+(0 if v>0 else math.pi)));x=v*.245;ap=v*.1 if so else 0;P+=[((x,-.3,.062+tap),(.06,.036,.066))]
        for q in(-1,0,1):
            u=q*.4+v*.12;P+=catena([(x+q*.031,-.3,.1+tap,.027),(x+q*.045+v*.006,-.3,.145+tap-abs(q)*.01,.023)],5);U+=[((x+q*.045+v*.006,-.3,.158+tap-abs(q)*.01),(x+q*.054+v*.008,-.304,.192+tap-abs(q)*.014))]
        e=vuoto((x,-.3365,.06+tap),(0,0,0),1,G);ell((0,.002,0),(.034,.006,.036),M['uomb'],e).name='baffo'
    corpo(P,pelle_('fP',[],**PF),G,.0052,4)
    for p,q in U:tub([(*p,.0135),(*((np.array(p)+np.array(q))/2),.0095),(*q,.0015)],M['dente'],G)
    for z in(.225,.275,.325):riga(BO,arco3((-.13+dx*.6,z+.012+bz*.5),(dx*.6,z-.014+bz*.5),(.13+dx*.6,z+.012+bz*.5),11),.0028,M['uomb'],G,.0006).name='baffo'
    n=proietta(BO,[(dx,.418+bz)],.012)[0];corpo([(n,(.021,.013,.017))],M['cravP'],G,.004,3);R=[]
    for i in range(17):
        t=i/16;z=.412-.19*t;w=.013+.022*t if t<.82 else (.013+.022*.82)*(1-(t-.82)/.18);R.append([(dx*(1-t*.4)+w*q,z+bz*(1-t*.6)) for q in(-1,-.5,0,.5,1)])
    V_=proietta(BO,[p for r in R for p in r],.007);me=bpy.data.meshes.new('cr');me.from_pydata(V_,[],[(5*i+j,5*i+j+1,5*i+j+6,5*i+j+5) for i in range(16) for j in range(4)]);me.update();ob('cr',me,M['cravP'],G)
    for p in me.polygons:p.use_smooth=True
    Q4=spezza(TL[1:],60)
    for i in range(16):
        k=3+int(i*3.4);p=Q4[k,:3];t=Q4[min(k+1,60),:3]-Q4[max(k-1,0),:3];t/=np.linalg.norm(t);nn=np.array((-t[2],0,t[0]));nn/=np.linalg.norm(nn);nn=nn if nn@np.array((1,0,.6))>0 else -nn;p=p+nn*Q4[k,3]*.93;s=.028*(1-i/21);tub([(*(p-nn*.012),s),(*(p+nn*s*.6),s*.6),(*(p+nn*s*1.5),.002)],M['cocS'],G)
exec(compile(open('/home/claude/w/gat/nuovi.py').read(),'nuovi','exec'))
if POSA=='dorme' and _o.environ.get('DIARIO'):sax=lambda *a_,**k_:None;chitarra=sax   # nel Diario lo strumento resta nell'altra stanza
import time as _t
for i,x in enumerate(FR):
    if _o.path.exists(f'{OUT}/{DIS}-{STILE}-{POSA}-{round(x*1000):04d}.png') and _o.environ.get('SALTA'):continue
    ALB.clear();T0=_t.time()
    for me in list(bpy.data.meshes)+list(bpy.data.curves):
        if me.users==0:(bpy.data.meshes if isinstance(me,bpy.types.Mesh) else bpy.data.materials if isinstance(me,bpy.types.Material) else bpy.data.curves).remove(me)
    for z in set(bpy.data.objects)-fisso:bpy.data.objects.remove(z)
    if not _o.environ.get('VUOTO'):{'E':leggeE,'F':leggeF,'G':leggeG}.get(DIS,leggeC)(x) if POSA=='legge' else {'E':mangiaE,'F':mangiaF,'G':mangiaG}.get(DIS,mangiaC)(x) if POSA=='mangia' else {'A':(dorme,suona),'B':(lambda f:dormeF(f,SB),lambda f:suonaF(f,SB)),'C':(dormeC,suonaC),'D':(lambda f:dormeF(f,SD),lambda f:suonaF(f,SD)),'E':(dormeE,suonaE),'F':(lambda f:coccoF(f,1),coccoF),'G':(dormeG,ranaG),'H':(procioneH,procioneH),'I':(maialeI,maialeI)}[DIS][POSA=='suona'](x)
    if DIS!='A':INK={'B':'#3a1a0e','C':'#0b0910','D':'#24110d','E':'#08070c','F':'#081a20','G':'#17131a','H':'#15131c','I':'#1d0c14'}[DIS];inchiostro(fisso,{'B':.003,'C':.0062,'D':.0044,'E':.0044,'F':.0042,'G':.0042,'H':.0042,'I':.0042}[DIS])
    for z in set(bpy.data.objects)-fisso:
        if z.type in('MESH','CURVE'):LG.objects.link(z)
    S.render.filepath=f'{OUT}/{DIS}-{STILE}-{POSA}-{round(x*1000):04d}.png';T1=_t.time();bpy.ops.render.render(write_still=True);print('TEMPO',round(T1-T0,1),round(_t.time()-T1,1))
sys.exit()

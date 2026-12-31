from base_gr import *
# gli oggetti che la rana e il coccodrillo guadagnano con Esplora (nell'ordine di OGT)
def curva2(profili,m,esp=.05,bev=.02):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=esp;c.bevel_depth=bev;c.bevel_resolution=3;c.resolution_u=20
    for P in profili:
        s=c.splines.new('BEZIER');s.bezier_points.add(len(P)-1);s.use_cyclic_u=True
        for b,p in zip(s.bezier_points,P):b.co=(p[0],p[1],0);b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new('c',c);C.objects.link(o);c.materials.append(m);o.rotation_euler=(math.pi/2,0,0);return o
def rete(f,nu,nv,m,loc=(0,0,0),cic=True):
    V=[f(i/(nu-1),j/nv if cic else j/(nv-1)) for i in range(nu) for j in range(nv)];w=nv if cic else nv-1
    me=bpy.data.meshes.new('r');me.from_pydata(V,[],[(i*nv+j,i*nv+(j+1)%nv,(i+1)*nv+(j+1)%nv,(i+1)*nv+j) for i in range(nu-1) for j in range(w)]);me.update();return ob(me,m,loc)
def papillon():
    r=mat('raso','#a11f33',.34,0,.25,.1,9);s=mat('raso2','#7f1526',.36,0,.25,.1,9)
    for d in(-1,1):
        def f(u,v,d=d):
            a=v*2*math.pi;x=.1+1.02*u;cap=1 if u<.93 else math.sqrt(max(0,1-((u-.93)/.07)**2));h=(.2+.42*math.sin(min(u,.95)*math.pi/2)**1.2)*cap;t=(.12+.1*math.sin(u*math.pi*.8))*cap
            p=1+.13*math.cos(7*a)*(1-u)**1.1;return(d*x,-t*math.cos(a)*p,h*math.sin(a)*p*(1+.05*math.cos(a)))
        rete(f,40,84,r)
    o=scat(0,-.05,0,.34,.36,.46,s,.1);o.modifiers['b'].segments=8
    return 1.3
def occhiali():
    n=mat('tart','#2a1710',.16,0,1,.5,3);v=mat('lente','#cfe4ea',.03,0,1,tr=.92);g=mat('oro','#e0a340',.2,1)
    for d in(-1,1):
        giro([(.44+.065*math.cos(a),.065*math.sin(a)) for a in[k*math.pi/12 for k in range(25)]],n,(d*.57,0,0),rot=(math.pi/2,0,0))
        giro([(0,.012),(.4,.004),(.4,-.004),(0,-.012)],v,(d*.57,0,0),rot=(math.pi/2,0,0))
        tubo([(d*1.05,.0,.16),(d*1.16,.12,.17),(d*1.13,.9,.15),(d*1.06,1.5,-.12)],.045,n);sfera(.05,(d*1.06,-.05,.16),g)
    tubo([(-.16,0,.1),(0,-.05,.2),(.16,0,.1)],.052,n)
    return 1.3
def ombrellino():
    e=bpy.data.objects.new('e',None);C.objects.link(e);n0=len(C.objects)
    M=[mat('seta1','#6b2f9e',.4,0,.2),mat('seta2','#e3aa35',.4,0,.2),mat('seta3','#1f7d4f',.4,0,.2)];o=mat('oro','#e0a340',.2,1);l=mat('legno','#5a2a16',.3,0,.6,.2,6)
    for k in range(9):
        def f(u,v,k=k):
            a=(k+v)*2*math.pi/9;w=math.sin(v*math.pi);r=1.12*u*(1-.035*w*u);z=.62*(1-u**2.1)-.05*u*u*w*-1.6;return(r*math.cos(a),r*math.sin(a),z+.35)
        q=rete(f,20,17,M[k%3],cic=False);b=q.modifiers.new('s','SOLIDIFY');b.thickness=.018
        P=[];
        for i in range(17):
            x,y,z=f(1,i/16);P.append((x,y,z))
        tubo(P,.022,o)
    tubo([(0,0,.98),(0,0,-.2),(0,0,-1.0)],.03,l);tubo([(0,0,-.95),(0,0,-1.22),(.13,0,-1.36),(.26,0,-1.24),(.26,0,-1.14)],.045,l);sfera(.055,(0,0,1.02),o)
    for q in list(C.objects)[n0:]:
        if q is not e and q.parent is None:q.parent=e
    e.rotation_euler=(.5,.42,0);e.location=(.02,0,-.1);return 1.22
def bastone():
    e=bpy.data.objects.new('e',None);C.objects.link(e);n0=len(C.objects);n=mat('ebano','#17110f',.14,0,1);o=mat('oro','#e0a340',.18,1)
    giro([(0,-1.3),(.045,-1.3),(.052,-1.12),(.055,-1.1)],o);giro([(.05,-1.1),(.06,0),(.07,.95)],n);giro([(.07,.95),(.095,.96),(.095,1.02),(.075,1.05),(.075,1.1),(.1,1.13),(.1,1.17),(.07,1.2)],o);giro([(.17*math.sin(k*math.pi/20)*(1 if k else 0),1.34-.17*math.cos(k*math.pi/20)) for k in range(21)],o)
    for q in list(C.objects)[n0:]:q.parent=e
    e.rotation_euler=(0,.5,0);return 1.32
def collana():
    M=[mat('p1','#7b35b5',.12,.55,1),mat('p2','#e7b03a',.14,.8,1),mat('p3','#23915a',.12,.55,1)];N=46
    for i in range(N):
        a=-math.pi/2+2*math.pi*(i+.5)/N;x=.86*math.cos(a)*(1-.16*math.sin(a)*-1);z=1.0*math.sin(a);z=z*1.02+(.08*math.cos(2*a));sfera(.068,(x,-.05*math.sin(3*a),z),M[i%3],n=28)
    o=mat('oro','#e0a340',.2,1);giro([(0,-.05),(.24,-.05),(.27,-.02),(.27,.02),(.24,.05),(0,.05)],o,(0,-.06,-1.12),rot=(math.pi/2,0,0));giro([(0,-.02),(.19,-.02),(.19,.02),(0,.03)],M[0],(0,-.12,-1.12),rot=(math.pi/2,0,0))
    return 1.32
def maschera():
    F=[(0,.2),(.42,.42),(1.0,.62),(1.12,.3),(.92,-.12),(.55,-.42),(.2,-.34),(0,-.08),(-.2,-.34),(-.55,-.42),(-.92,-.12),(-1.12,.3),(-1.0,.62),(-.42,.42)];O=[(.2,.02),(.42,.16),(.7,.16),(.74,.03),(.5,-.1),(.28,-.08)]
    v=mat('vel','#5a2a94',.42,0,.3,.12,14);g=mat('oro','#e0a340',.2,1);y=lambda x:.34*x*x
    c=curva2([F,O,[(-a,b) for a,b in reversed(O)]],v,.03,.02);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(c.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(c)
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.triangulate(b,faces=b.faces[:]);bmesh.ops.subdivide_edges(b,edges=[e for e in b.edges if e.calc_length()>.12],cuts=3,use_grid_fill=False);bmesh.ops.triangulate(b,faces=b.faces[:])
    for q in b.verts:x,yy,z=q.co;q.co=(x,-z+y(x),yy)
    b.to_mesh(me);b.free();ob(me,v,sm=True)
    for P in(F,O,[(-a,b) for a,b in O]):tubo([(a,y(a)-.05,b) for a,b in P],.03,g,cic=True)
    for i,(x,an,L,cc) in enumerate(((0,0,1.0,'#e3aa35'),(-.16,-.3,.86,'#1f7d4f'),(.16,.3,.86,'#1f7d4f'),(-.3,-.62,.68,'#7b35b5'),(.3,.62,.68,'#7b35b5'))):
        m=mat('piu'+cc,cc,.55,0,.1,.25,9)
        def f(u,t,x=x,an=an,L=L):
            w=.15*math.sin(math.pi*min(1,u*1.02))**.7*(t*2-1)*(1+.12*math.sin(u*46));l=u*L;ca,sa=math.cos(an),math.sin(an);cx=l*sa*1.0+w*ca;cz=l*ca-w*sa;return(x+cx,.05+.06*i-.12*u*u+.05*abs(t*2-1),.18+cz)
        rete(f,60,9,m,cic=False).modifiers.new('s','SOLIDIFY').thickness=.012
    sfera(.09,(0,-.05,.2),g);return 1.2
def tromba():
    e=bpy.data.objects.new('e',None);C.objects.link(e);n0=len(C.objects);o=mat('ott','#e6a93e',.16,1);p=mat('perla','#f4ead6',.2,0,1)
    R=(0,math.pi/2,0);giro([(.48,1.45),(.5,1.43),(.38,1.3),(.24,1.08),(.15,.8),(.095,.4),(.07,0),(.062,-.5)],o,rot=R,loc=(0,0,.12));giro([(.47,1.45),(.36,1.3),(.2,1.02),(.1,.6)],mat('int','#9a6420',.3,1),rot=R,loc=(0,0,.12))
    tubo([(-.5,0,.12),(-.78,0,.1),(-.86,0,-.06),(-.78,0,-.22),(-.4,0,-.24),(.5,0,-.24)],.058,o);tubo([(-1.35,0,.02),(-.6,.06,.02),(.5,.06,.02),(.74,.04,0),(.8,.02,-.11),(.72,0,-.22),(.45,0,-.24)],.05,o);giro([(.045,0),(.05,-.08),(.12,-.16),(.12,-.2),(.09,-.21)],o,(-1.35,0,.02),rot=R)
    for i in(-1,0,1):
        x=i*.235-.08;giro([(0,-.42),(.1,-.42),(.115,-.39),(.1,-.36),(.1,.24),(.115,.26),(.115,.3),(0,.31)],o,(x,-.02,0));giro([(.03,.3),(.03,.44),(.085,.45),(.085,.49),(0,.495)],o,(x,-.02,0));giro([(0,.5),(.07,.498),(0,.512)],p,(x,-.02,0))
    for q in list(C.objects)[n0:]:q.parent=e
    e.rotation_euler=(0,-.3,-.28);e.location=(-.02,0,0);return 1.5
if __name__=='__main__':
    O=[papillon,occhiali,ombrellino,bastone,collana,maschera,tromba]
    for a in sys.argv[3:]:
        reset();MM.clear();SFE.clear();h=O[int(a)]();mondo('#c9a27c',.95);luce((-3.2,-3.4,3.2),(0,0,0),2.4,420,'#ffe2b8');luce((3.4,-1.6,1.2),(0,0,0),1.6,150,'#ffb46a');luce((0,2.8,2.6),(0,0,0),3,140,'#ffcf94');luce((0,-4,-1),(0,0,0),4,60,'#a9c0ff')
        camera((0,-9,1.7),(0,0,0),1);S.camera.data.type='ORTHO';S.camera.data.ortho_scale=h*2.25;rendi(f'{sys.argv[1]}/premio-{a}.png',420,420,int(sys.argv[2]))

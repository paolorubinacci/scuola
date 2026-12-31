from base_gr import *
def S_(n,c,ro=.38,noise=0,sc=5,coat=.35,bump=0):
    m=mat(n,c,ro,0,coat,noise,sc,bump);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.25,.15,.1);return m
def vu(loc=(0,0,0),rot=(0,0,0),k=1,par=None):
    e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=loc;e.rotation_euler=rot;e.scale=(k,)*3 if not isinstance(k,tuple) else k;e.parent=par;return e
def foglia(L,W,m,par,loc,rot,arr=.35,ond=0,cur=.25,sp=.016):
    nu,nv=26,14;V=[];F=[]
    for i in range(nu+1):
        t=i/nu;w=W*math.sin(math.pi*min(1,t**.8))**.8*(1-.25*t)
        for j in range(nv+1):
            s=j/nv*2-1;x=s*w+(.0);o=ond*math.sin(t*22+abs(s)*2)*abs(s)
            V.append((x*(1+o*.35),L*t,-arr*t*t*L+cur*abs(s)*w+ .05*W*(-math.exp(-(s*7)**2))+o*.12*W+.035*W*math.sin(t*30-abs(s)*9)*(1-abs(s))))
    for i in range(nu):
        for j in range(nv):a=i*(nv+1)+j;F.append((a,a+1,a+nv+2,a+nv+1))
    me=bpy.data.meshes.new('f');me.from_pydata(V,[],F);me.update();o=ob(me,m,loc,rot,par=par);q=o.modifiers.new('s','SOLIDIFY');q.thickness=sp;s=o.modifiers.new('u','SUBSURF');s.levels=s.render_levels=1;return o
def tubov(P,m,par=None):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=10;c.use_fill_caps=True;c.resolution_u=20;s=c.splines.new('BEZIER');s.bezier_points.add(len(P)-1)
    for b,p in zip(s.bezier_points,P):b.co=p[:3];b.radius=p[3];b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new('t',c);C.objects.link(o);c.materials.append(m);o.parent=par;return o
def pomod(par,loc,r,rot=(0,0,0)):
    e=vu(loc,rot,1,par);giro(liscia([(0,r*1.0),(r*.3,r*1.03),(r*.8,r*.8),(r*1.02,r*.1),(r*.8,-r*.75),(r*.3,-r*1.16),(0,-r*1.34)],10),S_('pom','#e2281c',.2,.12,3,.8),par=e)
    v=S_('verde','#3f8f35',.5)
    for i in range(5):a=i*1.257;foglia(r*.75,r*.17,v,e,(0,0,r*1.02),(0,0,a),arr=.5,cur=.2)
    return e
def fatti(k):
    if k=='piennolo':
        v=S_('ramo','#4f8a34',.5);tubov([(-.05,.1,1.25,.05),(0,.05,.8,.045),(.03,0,.2,.04),(0,0,-.5,.03)],v)
        for x,y,z,r,ry in((-.48,0,.42,.42,.3),(.5,.05,.36,.42,-.3),(-.36,-.3,-.34,.42,.2),(.42,-.28,-.42,.42,-.25),(.02,-.45,.02,.44,0),(0,-.2,-1.0,.4,0)):tubov([(0,.02,z+.55,.028),(x*.6,y*.6,z+.56,.026),(x,y,z+.42,.026)],v);pomod(None,(x,y,z),r,(.15,ry,0))
    if k=='mozzarella':
        w=S_('mozz','#fbf6ea',.22,.03,3,.9);giro(liscia([(0,.62),(.4,.6),(.86,.32),(.98,-.05),(.82,-.42),(.4,-.56),(0,-.57)],12),w,(-.22,.1,.02));giro(liscia([(0,.16),(.05,.2),(.16,.12),(.2,0)],8),w,(-.1,.0,.6),rot=(.1,.3,0))
        e=vu((.72,-.62,-.3),(1.12,-.25,.35));giro([(0,-.09),(.5,-.09),(.56,-.05),(.57,0),(.56,.05),(.5,.09),(0,.09)],w,par=e);giro([(0,.092),(.49,.092)],S_('mozz2','#fffdf6',.12,.06,9,1,.2),par=e)
        g=S_('bas','#3d9a3a',.34,.15,4,.5);foglia(.75,.3,g,None,(-.3,-.25,.55),(.2,0,.9),arr=.3);foglia(.6,.24,g,None,(-.32,-.28,.55),(.3,0,2.3),arr=.3)
    if k=='provola':
        w=S_('prov','#d99a3f',.32,.22,3,.7);giro(liscia([(0,.98),(.2,.96),(.3,.82),(.22,.66),(.3,.5),(.72,.18),(.86,-.25),(.7,-.68),(.3,-.88),(0,-.9)],12),w,rot=(0,.12,0));co=S_('corda','#e8d6ac',.8)
        tubov([(.24*math.cos(a)+.08,.24*math.sin(a),.66,.035) for a in[i*math.pi/4 for i in range(9)]],co);tubov([(.1,-.24,.68,.03),(.3,-.3,.95,.03),(.12,-.1,1.38,.03),(-.05,.05,.95,.03)],co)
    if k=='basilico':
        g=S_('bas','#3d9a3a',.34,.15,4,.5);h=S_('bas2','#57b548',.34,.12,4,.5);tubov([(0,.1,-1.15,.05),(.03,.05,-.4,.05),(0,0,.35,.04)],h)
        for z,L,W,a,q,m in((-.35,1.15,.46,0,.15,g),(.12,1.0,.42,1.57,.25,g),(.42,.62,.27,.3,.75,h)):
            for s in(0,1):foglia(L,W,m,None,(0,0,z),(q+.1,0,a+s*math.pi+(math.pi/2)),arr=.32,cur=.4)
    if k=='friarielli':
        v=S_('fst','#6fae45',.45);g=S_('ffo','#2f7d36',.42,.2,5,.4);f=S_('ffi','#4f9a3a',.6);gi=S_('fgi','#f4cf3a',.5)
        tubov([(0,.1,-1.2,.09),(.03,.05,-.4,.08),(0,0,.45,.06)],v);random.seed(2)
        for z,L,a,q in((-.6,1.05,.2,.35),(-.45,1.1,3.0,.35),(-.15,.95,-1.0,.5),(.0,.9,4.1,.55),(.1,.7,1.5,.7)):foglia(L,.33,g,None,(0,0,z),(q,0,a+math.pi/2),arr=.3,ond=.9,cur=.2)
        for i in range(70):
            a=random.random()*6.28;u=random.random()**.5;r=.36*u;bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=random.uniform(.055,.08),location=(r*math.cos(a),r*math.sin(a),.62+.3*(1-u*u)));o=bpy.context.object;o.data.materials.append(gi if random.random()<.16 else f)
            for p in o.data.polygons:p.use_smooth=True
    if k=='alici':
        a=S_('ali','#b9c7d2',.2,.1,6,.9);b=S_('alb','#2f5a78',.25,.15,6,.8);oc=S_('oc','#16161a',.1,0,1,1);bi=S_('ocb','#f2ead0',.2,0,1,1)
        for i,(z,x,r) in enumerate(((.5,-.05,.12),(0,.08,.02),(-.5,-.05,-.08))):
            e=vu((x,-i*.12,z),(0,r,0));o=tubov([(-1.15,0,0,.03),(-.95,0,0,.13),(-.4,0,0,.235),(.2,0,0,.2),(.75,0,0,.1),(1.0,0,0,.05)],a,e);o.scale=(1,.6,1);o=tubov([(-1.05,0,.09,.03),(-.4,0,.12,.14),(.2,0,.1,.12),(.95,0,.02,.05)],b,e);o.scale=(1,.62,1)
            for s in(1,-1):scat(1.17,0,s*.13,.34,.04,.13,b,.03,rot=(0,-s*.75,0),par=e)
            for rr,mm,y in((.062,bi,-.085),(.036,oc,-.125)):bpy.ops.mesh.primitive_uv_sphere_add(radius=rr,location=(-.9,y,.02));o=bpy.context.object;o.data.materials.append(mm);o.parent=e;[setattr(p,'use_smooth',True) for p in o.data.polygons]
            tubov([(-.7,-.1,.14,.012),(-.64,-.135,0,.012),(-.7,-.1,-.13,.012)],b,e)
    if k=='vongole':
        def guscio(par,rot,m):
            nu,nv=40,30;V=[];F=[]
            for i in range(nu+1):
                t=i/nu
                for j in range(nv+1):
                    a=math.pi*(j/nv)*1.0;R=t*(1+.06*math.cos(a*2));rg=.018*math.sin(t*46);x=R*math.cos(a)*1.0;y=R*math.sin(a)*.92-.12*t;z=(.46*(1-t**2.2)+rg*(t>.15))*math.sin(a)**.35;V.append((x*.9,y,z))
            for i in range(nu):
                for j in range(nv):a=i*(nv+1)+j;F.append((a,a+1,a+nv+2,a+nv+1))
            me=bpy.data.meshes.new('g');me.from_pydata(V,[],F);me.update();o=ob(me,m,rot=rot,par=par);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.04
        m=S_('von','#cdb48d',.35,.3,7,.5);d=S_('vod','#f3e6d6',.18,.05,3,1);c=S_('voc','#eba65e',.3,.15,5,.8)
        for x,z,ry,kk in((-.45,.1,.35,.95),(.62,-.45,-.4,.78)):
            e=vu((x,0,z),(0,ry,0),kk);
            guscio(e,(math.pi/2+.15,0,0),m);o=giro(liscia([(0,.05),(.5,.03),(.8,0),(.86,-.04)],8),d,par=e,loc=(0,-.32,-.1),rot=(.35,0,0));o.scale=(1,.75,1);o=giro(liscia([(0,.24),(.3,.2),(.45,.04),(.4,0)],8),c,par=e,loc=(0,-.42,-.08),rot=(.3,0,0));o.scale=(1,.62,.8)
    if k=='paccheri':
        m=S_('pac','#edbd5c',.42,.08,5,.3)
        def pac(loc,rot,L=.62,r=.4):
            n=72;P=[(r*(1+.018*(i%2)),r*(1+.018*(i%2))) for i in range(n)];V=[];F=[]
            for z,q in((-L,1),(L,1),(L,.86),(-L,.86)):V+=[((r*(1+.02*(i%2)) if q==1 else r*q)*math.cos(2*math.pi*i/n),(r*(1+.02*(i%2)) if q==1 else r*q)*math.sin(2*math.pi*i/n)*.86,z) for i in range(n)]
            for s in range(4):F+=[(s*n+i,s*n+(i+1)%n,((s+1)%4)*n+(i+1)%n,((s+1)%4)*n+i) for i in range(n)]
            me=bpy.data.meshes.new('p');me.from_pydata(V,[],F);me.update();ob(me,m,loc,rot,sm=False)
        pac((-.5,.1,-.4),(1.1,.3,.5));pac((.55,.0,-.42),(1.15,-.35,-.55));pac((.02,.1,.42),(1.0,.2,.1))
    if k=='capperi':
        g=S_('cap','#5f8a3a',.35,.25,4,.6);h=S_('cap2','#7da34d',.35,.2,4,.6);random.seed(5)
        for x,z,y,r,a in((-.62,-.42,0,.42,.4),(.1,-.5,-.25,.45,-.2),(.75,-.35,.05,.4,-.6),(-.3,.22,.05,.43,.2),(.42,.28,0,.42,-.3),(.05,.85,.1,.38,.1)):
            e=vu((x,y,z),(.3,a,0));giro(liscia([(0,r*1.1),(r*.35,r*.98),(r*.88,r*.35),(r*.95,-r*.25),(r*.6,-r*.85),(r*.12,-r*1.02)],10),g if random.random()<.6 else h,par=e);tubov([(0,0,-r*.95,.045),(.04,0,-r*1.5,.035)],h,e)
            for s in range(3):b=s*2.09+.6;tubov([(.02,.0,r*1.1,.01),(r*.62*math.cos(b),r*.62*math.sin(b),r*.77,.014),(r*.96*math.cos(b),r*.96*math.sin(b),-r*.1,.01)],S_('cap3','#49702b',.5),e)
    if k=='okra':
        g=S_('okr','#5d9e3c',.42,.15,4,.4);d=S_('okd','#3f7a2c',.5);bi=S_('oki','#d9e6b0',.4);se=S_('oks','#f6f0d8',.3)
        def ok(par,L):
            n=60;Q=[(0,.0),(.12,.05),(.22,.2),(.25,.45),(.21,.9),(.13,1.4),(.04,1.75),(0,1.85)];Q=[(r,z*L) for r,z in liscia(Q,8)];V=[];F=[]
            for r,z in Q:V+=[(r*(1+.09*abs(math.cos(2.5*a))**3)*math.cos(a),r*(1+.09*abs(math.cos(2.5*a))**3)*math.sin(a),z) for a in[2*math.pi*i/n for i in range(n)]]
            for i in range(len(Q)-1):F+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
            me=bpy.data.meshes.new('o');me.from_pydata(V,[],F);me.update();ob(me,g,par=par);giro(liscia([(.07,-.28),(.08,-.1),(.2,-.04),(.24,.06),(.2,.1)],6),d,par=par)
        ok(vu((-.75,.1,-.95),(0,.42,0)),1.15);ok(vu((.0,-.1,-1.0),(0,.75,0)),1.0)
        for x,z in((.62,-.72),):
            e=vu((x,-.5,z),(1.25,0,.15));giro([(0,-.1),(.3,-.1),(.31,0),(.3,.08)],g,par=e,seg=5);giro([(0,.082),(.29,.082)],bi,par=e,seg=5)
            for i in range(5):a=i*1.257+.63;bpy.ops.mesh.primitive_uv_sphere_add(radius=.05,location=(.15*math.cos(a),.15*math.sin(a),.09));o=bpy.context.object;o.data.materials.append(se);o.parent=e;[setattr(p,'use_smooth',True) for p in o.data.polygons]
    if k=='andouille':
        m=S_('and','#8e2f1f',.3,.35,7,.8,.2);t=S_('ant','#c9614a',.4,.4,16,.4);s=S_('ans','#e8d6ac',.8)
        tubov([(-1.0,.0,.55,.05),(-.85,0,.5,.27),(-.4,0,.05,.33),(.2,0,-.12,.33),(.8,0,.2,.31),(1.0,0,.5,.25),(1.08,0,.62,.05)],m)
        tubov([(-.98,0,.56,.06),(-1.12,0,.72,.03),(-1.02,0,.95,.025)],s);tubov([(1.07,0,.62,.06),(1.15,0,.8,.03)],s)
        for x,z in((-.5,-.62),(.08,-.75),(.66,-.6)):e=vu((x,-.55,z),(1.2,0,.12));giro([(0,-.07),(.3,-.07),(.325,-.03),(.325,.03),(.3,.07)],m,par=e);giro([(0,.072),(.295,.072)],t,par=e)
    if k=='pecan':
        m=S_('pec','#a8622b',.4,.3,6,.45,.25);g=S_('peg','#8b4a22',.3,.3,2.5,.8);so=S_('pes','#5f3014',.6)
        e=vu((-.42,.15,.25),(0,.5,0));o=giro(liscia([(0,1.02),(.12,.9),(.42,.4),(.48,0),(.4,-.5),(.12,-.86),(0,-.95)],10),g,par=e)
        for i in range(4):a=i*1.57+.5;tubov([(.1*math.cos(a),.1*math.sin(a),.9,.012),(.485*math.cos(a),.485*math.sin(a),.05,.016),(.14*math.cos(a),.14*math.sin(a),-.84,.012)],so,e)
        def ghe(loc,ry,kk):
            e=vu(loc,(0,ry,0),kk);nu,nv=44,40;V=[];F=[]
            for i in range(nu+1):
                t=i/nu*2-1;w=.46*(1-abs(t)**2.4)**.6
                for j in range(nv+1):
                    s=j/nv*2-1;V.append((s*w,-.34*(1-abs(t)**2.2)**.6*(1-s*s)**.5*(1-.55*math.exp(-(s*6)**2)+.0)*(1-.12*(math.sin(t*20+abs(s)*3)>.55))-.0,t*.85))
            for i in range(nu):
                for j in range(nv):a=i*(nv+1)+j;F.append((a,a+1,a+nv+2,a+nv+1))
            me=bpy.data.meshes.new('n');me.from_pydata(V,[],F);me.update();o=ob(me,m,par=e);q=o.modifiers.new('u','SUBSURF');q.render_levels=1;q=o.modifiers.new('s','SOLIDIFY');q.thickness=.12
        ghe((.52,-.4,-.12),-.35,.95)
INS=['piennolo','mozzarella','provola','basilico','friarielli','alici','vongole','paccheri','capperi','okra','andouille','pecan']
if __name__=='__main__':
    for k in(sys.argv[1:] or INS):
        reset();fatti(k);mondo('#cfd6e6',.75);luce((-3,-4,5),(0,0,0),3,420,'#fff2dc');luce((4,-3,1),(0,0,0),3,110,'#ffd9c0');luce((0,4,4),(0,0,0),3,200,'#ffffff')
        camera((0,-9,2.6),(0,0,0),50);bpy.context.view_layer.update()
        # inquadra tutto
        from bpy_extras.object_utils import world_to_camera_view as wc
        dg=bpy.context.evaluated_depsgraph_get();P=[]
        for o in C.objects:
            if o.type in('MESH','CURVE'):
                w=o.evaluated_get(dg);me=w.to_mesh();P+=[wc(S,S.camera,o.matrix_world@v.co) for v in me.vertices];w.to_mesh_clear()
        S.render.resolution_x=S.render.resolution_y=320;xs=[p.x for p in P];ys=[p.y for p in P];q=max(max(xs)-min(xs),max(ys)-min(ys))/.84;c=S.camera.data;cx=(max(xs)+min(xs))/2-.5;cy=(max(ys)+min(ys))/2-.5;c.lens=c.lens/q;c.shift_x=cx/q;c.shift_y=cy/q
        S.view_settings.look='None';bpy.context.scene.render.film_transparent=True;rendi('./out/i-'+k+'.png',320,320,64)

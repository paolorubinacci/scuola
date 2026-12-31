"""La sala della pratica: l'interno della stessa casa (materiali, lampioni e lettere di casa.py). python3 sala.py OUT larghezza campioni accese(es. '' o '1' o '12345') nome"""
import sys,os
A=sys.argv[:];REPO='/home/claude/paolorubinacci/scuola';os.environ['REPO']=REPO
src=open(REPO+'/tools/casa.py').read();testa=src[:src.index('# ---- muro con le aperture')]
sys.argv=['x',A[1],A[2],A[3]];exec(testa)
ACC=A[4];NOME=A[5];W=5.2;H=W*712/647
def pezzo(a,b):i=src.index(a);return src[i:src.index(b,i)]
FERRO=[];GY=.95
exec(pezzo('def spir(','zb,zt=3.32'))
exec(pezzo('f=bpy.data.fonts.load','B=ALTO'));exec(pezzo('def tappeto','def reggi'))
M['pers']=mat('pers','#2c4a45',.45,coat=.2);M['parete']=mat('parete','#38426a',.85,noise=.13,bump=.3,scale=1.4);M['bois']=mat('bois','#2a3358',.5,noise=.06,scale=3,coat=.25)
M['pav']=mat('pav','#5b3220',.42,noise=.28,bump=.12,scale=4,coat=.35);M['noce']=mat('noce','#6b2f17',.32,noise=.28,scale=4,coat=.8);M['feltro']=mat('feltro','#7a1f2b',.9);M['carta']=mat('carta','#f6efdc',.8);M['vet0']=mat('vet0','#40507c',.15,coat=.6)
# parete con due finestre ad arco: dietro c'è il cielo vero della pagina
FX=1.86;FW=.86;Z0,Z1=.98,3.0
lastra([[(-5,-.2),(5,-.2),(5,6.4),(-5,6.4)],sag(-FX,FW,Z0,Z1,FW/2-.001),sag(FX,FW,Z0,Z1,FW/2-.001)],0,.3,M['parete'],.004)
for x in(-FX,FX):
    lastra([sag(x,FW+.26,Z0-.02,Z1+.13,FW/2+.129),sag(x,FW,Z0,Z1,FW/2-.001)],-.06,.02,M['crema'],.014)
    box(x-FW/2-.1,x+FW/2+.1,.2,.24,Z0-.1,Z1+.1,M['bois'],0)
    for v in(-1,1):  # due ante intere: l'arco del muro le taglia da solo
        a,b=sorted((x+v*.004,x+v*FW/2));f_=.05
        for p in((a,a+f_,Z0,Z1),(b-f_,b,Z0,Z1),(a+f_,b-f_,Z0,Z0+f_),(a+f_,b-f_,1.72,1.78),(a+f_,b-f_,Z1-f_,Z1)):box(p[0],p[1],.1,.14,p[2],p[3],M['pers'],.006)
        z=Z0+f_+.03
        while z<Z1-f_:
            if abs(z-1.75)>.045:o=box(-(b-a)/2+f_,(b-a)/2-f_,-.021,.021,-.004,.004,M['pers'],0);o.location=((a+b)/2,.12,z);o.rotation_euler=(.75,0,0)
            z+=.052
    box(x-FW/2-.2,x+FW/2+.2,-.17,.02,Z0-.09,Z0-.02,M['crema'],.014);box(x-FW/2-.13,x+FW/2+.13,-.09,.02,Z0-.15,Z0-.09,M['crema'],.01)
# ringhiera del balcone, fuori
zb,zt=1.03,1.6;L=[]
for k in range(-8,9):
    c=k*.44;L+=[[(c-.22,GY,.8),(c-.22,GY,zt)]];zc=(zb+zt)/2
    for v in(-1,1):L+=[spir(c+v*.098,zc+.11,.092,1.35,v,-math.pi/2),spir(c+v*.098,zc-.11,.092,-1.35,v,math.pi/2)]
curva(L,M['ferro'],.0085,res=1);box(-5,5,GY-.03,GY+.03,zt,zt+.045,M['ferro'],.01);box(-5,5,GY-.015,GY+.015,1.03,1.055,M['ferro'],.004)
# boiserie, zoccolo, cornice
for a,b in((-5,5),):box(a,b,-.045,0,.0,.92,M['bois'],0);box(a,b,-.085,0,.9,.96,M['crema'],.014);box(a,b,-.08,0,0,.17,M['crema'],.014)
for k in range(-4,5):
    x=k*.92;q=[(x-.38,.27),(x+.38,.27),(x+.38,.8),(x-.38,.8)];p=[(x-.35,.3),(x+.35,.3),(x+.35,.77),(x-.35,.77)];lastra([q,p],-.068,-.04,M['bois'],.007)
box(-5,5,-.12,0,4.0,4.08,M['crema'],.018);box(-5,5,-.22,0,4.08,4.2,M['crema'],.02);box(-5,5,-.32,0,4.2,4.27,M['crema'],.016)
for k in range(-20,21):box(k*.2-.045,k*.2+.045,-.19,0,3.9,4.0,M['crema'],.008)
box(-5,5,-.03,0,4.27,6.4,M['bois'],0)
# pavimento
random.seed(2)
for i in range(-22,23):
    y=-6
    while y<0:
        l=random.uniform(1.2,2.4);box(i*.17-.0845,i*.17+.0845,y,min(0,y+l-.005),-.05,random.uniform(-.0015,.0015),M['pav'],.003);y+=l
o=len(C.objects);tappeto(-1.62,1.62,-2.75,-.95)
for q in list(C.objects)[o:]:q.location.z+=.17
# pianoforte verticale, misure vere: 1,50 x 1,28
def piano():
    N=M['noce'];y1=-.12;y0=-.5;h=1.27
    box(-.75,-.7,y0-.02,y1,0,h-.03,N,.012);box(.7,.75,y0-.02,y1,0,h-.03,N,.012);box(-.7,.7,y0+.05,y1,.08,h-.04,N,.006)
    box(-.78,.78,y0-.05,y1+.02,h-.035,h,N,.012);box(-.75,.75,y0,y1,0,.09,N,.008)
    for a,b in((-.68,-.27),(-.25,.25),(.27,.68)):
        q=[(a,.82),(b,.82),(b,1.2),(a,1.2)];d=.03;lastra([q,[(a+d,.82+d),(b-d,.82+d),(b-d,1.2-d),(a+d,1.2-d)]],y0+.028,y0+.05,N,.006)
    q=[(-.68,.13),(.68,.13),(.68,.55),(-.68,.55)];lastra([q,[(-.64,.17),(.64,.17),(.64,.51),(-.64,.51)]],y0+.028,y0+.05,N,.006)
    yk=y0-.27;box(-.75,.75,yk,y0+.06,.6,.655,N,.012);box(-.75,-.655,yk,y0+.05,.655,.735,N,.018);box(.655,.75,yk,y0+.05,.655,.735,N,.018);box(-.655,.655,yk,yk+.03,.655,.672,N,.005)
    w=1.306/52
    for i in range(52):box(-.653+i*w+.0007,-.653+(i+1)*w-.0007,yk+.032,y0+.03,.655,.689,M['avorio'],.0025)
    for i in range(51):
        if (i%7) not in(1,4):x=-.653+(i+1)*w;box(x-.0065,x+.0065,yk+.085,y0+.03,.689,.7,M['nero'],.003)
    box(-.655,.655,y0+.018,y0+.024,.69,.7,M['feltro'],0)
    for s in(-1,1):
        x=s*.7;box(x-.032,x+.032,yk+.03,yk+.095,.1,.6,N,.012);box(x-.045,x+.045,yk+.0,y0+.02,0,.09,N,.015);cil(x,yk+.062,.6,.043,.03,N,bev=.008)
    for v in(-.09,0,.09):box(v-.022,v+.022,y0-.09,y0+.02,.045,.06,M['ottone'],.006)
    box(-.3,.3,y0-.035,y0+.03,.86,.875,N,.005)
    for s in(-1,1):o=box(min(0,s*.215),max(0,s*.215),-.004,0,0,.29,M['carta'],0);o.rotation_euler=(-.14,0,s*.05);o.location=(0,y0-.036,.875)
    for s in(-1,1):
        for r in range(5):
            for k in range(5):
                z=.915+r*.05+k*.0055;curva([(s*.022,y0-.0425+(z-.875)*.141,z),(s*.195,y0-.0335+(z-.875)*.141,z)],M['nero'],.0011,res=0)
    # metronomo
    e=bpy.data.objects.new('m',None);C.objects.link(e);e.location=(.52,-.31,h);v=[(-.06,-.055,0),(.06,-.055,0),(.06,.055,0),(-.06,.055,0),(-.026,-.024,.22),(.026,-.024,.22),(.026,.024,.22),(-.026,.024,.22)]
    me=bpy.data.meshes.new('m');me.from_pydata(v,[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]);q=ob('m',me,N,e);b=q.modifiers.new('b','BEVEL');b.width=.006;b.segments=2
    curva([(0,-.062,.03),(.03,-.036,.2)],M['ottone'],.0025,par=e);box(.018,.034,-.052,-.04,.12,.14,M['ottone'],.003,par=e)
piano()
def sgab(x,y,h=.5):
    cil(x,y,h,.18,.035,M['noce'],bev=.012);cil(x,y,h+.035,.172,.05,M['feltro'],bev=.022);cil(x,y,h-.13,.022,.26,M['ottone'],bev=0);cil(x,y,h-.27,.05,.05,M['noce'],bev=.012)
    for k in range(4):a=k*math.pi/2+math.pi/4;curva([(x+(.03+.17*t)*math.cos(a),y+(.03+.17*t)*math.sin(a),h-.26-(h-.26-.03)*t**1.6) for t in[i/10 for i in range(11)]],M['noce'],.017)
sgab(0,-1.32)
# lettere d'oro in rilievo e cinque lampioni a gas, gli stessi della facciata
testo('Oggi',0,3.32,1.42,-.045,'oro',.03)
def lamp(i,x,z,y=-.17):
    on=str(i) in ACC;k=1.28
    F=mat('fi%d'%i,'#ffd9a0',.3,em='#ffc26b',es=26) if on else mat('fi%d'%i,'#c9b894',.5)
    X0=x;Z0_=z;prima=set(C.objects);x=0;z=0
    curva([(x,.13*0,z+.30),(x,y*.55,z+.40),(x,y,z+.36),(x,y,z+.26)],M['ferro'],.011);cil(x,-.01,z+.30,.035,.02,M['ferro'],'y',24,.004)
    cil(x,y,z+.235,.098,.08,M['ferro'],seg=4,bev=0,r2=.022);cil(x,y,z-.115,.052,.03,M['ferro'],seg=4,bev=0)
    for a in range(4):t=math.pi/2*a;curva([(x+.05*math.cos(t),y+.05*math.sin(t),z-.1),(x+.088*math.cos(t),y+.088*math.sin(t),z+.2)],M['ferro'],.006)
    cil(x,y,z+(.03 if on else .0),.024 if on else .013,.13 if on else .1,F,seg=16,bev=0,r2=.004 if on else .01)
    if on:
        for q in(1,):pass
    E_=bpy.data.objects.new('L%d'%i,None);C.objects.link(E_)
    for q in set(C.objects)-prima-{E_}:q.parent=E_
    E_.scale=(k,k,k);E_.location=(X0,0,Z0_);x=X0;z=Z0_;y*=k
    if on:
        l=bpy.data.lights.new('gas','POINT');l.energy=60;l.color=(1,.47,.14);l.shadow_soft_size=.05;o=bpy.data.objects.new('gas',l);C.objects.link(o);o.location=(x,y-.02,z+.05)
for i in range(5):lamp(i+1,(i-2)*.52,2.1)
# luce: quella delle finestre e un riempimento freddo; il resto lo fanno le lampade
wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;bg=wd.node_tree.nodes['Background'];bg.inputs[0].default_value=srgb('#6f79c8');bg.inputs[1].default_value=.2
def area(loc,to,size,e,col):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-4.5,-6,5.5),(0,0,1.3),2.4,150,(.75,.75,1));area((4,-7,3),(0,0,1.5),4,60,(.7,.7,1));area((0,-3.2,4.6),(0,-.3,1),1.2,38,(1,.8,.6))
D2=11;c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);C.objects.link(cam);S.camera=cam;cam.location=(0,-D2,1.75);cam.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D2/W;c.shift_y=((4.55-H/2)-1.75)/W
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.cycles.sample_clamp_indirect=4
S.render.resolution_x=RW;S.render.resolution_y=round(RW*H/W);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.45;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
S.render.filepath=f'{OUT}/{NOME}.png';bpy.ops.render.render(write_still=True)

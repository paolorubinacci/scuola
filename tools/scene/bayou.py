"""Il bayou: il mondo «La principessa e il ranocchio». Stessi materiali e luci della casa; niente personaggi. python3 bayou.py OUT larghezza campioni v|o nome"""
import sys,os
from lib import *
A=sys.argv[:];os.environ['REPO']=REPO;src=open(REPO+'/tools/casa.py').read();testa=src[:src.index('# ---- muro con le aperture')]
sys.argv=['x',A[1],A[2],A[3]];exec(testa);V=A[4]=='v'
D=22;CZ=4.5
if V:W,H,TOP=10.9,14.3,6.5
else:W,H,TOP=19.4,11.6,6.4
proj=lambda z:CZ*D/(CZ-z)-D           # riga sullo schermo -> profondità sull'acqua
sca=lambda y:D/(D+y)
SLOT=[(-1.72,-6.0),(1.72,-5.1),(-1.72,-3.95),(1.72,-3.1),(-1.72,-2.05),(1.72,-1.3),(-1.62,-.35),(1.62,.3)][::-1] if V else [(-5.9,-3.55),(-1.9,-4.0),(2.1,-3.55),(6.1,-4.0),(-4.1,-1.15),(-.5,-1.5),(3.2,-1.1),(6.9,-1.4)]
SLOT=SLOT[:]  # (x sullo schermo, altezza sullo schermo)
random.seed(11)
def liscio(me):
    for p in me.polygons:p.use_smooth=True
def mesh(v,f,m,par=None,s=True):
    me=bpy.data.meshes.new('m');me.from_pydata(v,[],f);me.update()
    if s:liscio(me)
    return ob('m',me,m,par)
M['foglia1']=mat('foglia1','#2f7a4a',.38,noise=.22,scale=1.6,coat=.35);M['vena']=mat('vena','#6fae5e',.5);M['petalo']=mat('petalo','#f4d3cf',.5,em='#ffb58e',es=.22);M['petalo2']=mat('petalo2','#f6e4d2',.5,em='#ffc78a',es=.5);M['cuore']=mat('cuore','#ffd27a',.4,em='#ffbe55',es=7)
M['tronco']=mat('tronco','#4a3b46',.85,noise=.35,bump=.7,scale=1.1);M['muschio']=mat('muschio','#6d7f74',.9,noise=.25,scale=2);M['chioma']=mat('chioma','#28503f',.85,noise=.3,scale=2.2);M['canna']=mat('canna','#3f6b46',.7)
M['chioma']=mat('chioma','#2f5f4a',.9,noise=.35,scale=2.2,em='#23465a',es=.12);M['asse']=mat('asse','#6b4632',.7,noise=.3,bump=.5,scale=2.5);M['tetto']=mat('tetto','#3a2d45',.6,noise=.15);M['casetta']=mat('casetta','#7d4a45',.8,noise=.15);M['finlume']=mat('finlume','#ffc26b',.3,em='#ffad4a',es=4.5)
for i,(c,e_) in enumerate((('#3f4583',.3),('#26376b',.2),('#142647',.1))):M['lont%d'%i]=mat('lont%d'%i,c,1,em=c,es=e_)
# acqua
a=bpy.data.materials.new('acqua');a.use_nodes=True;nt=a.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=srgb('#0d2a3a');b.inputs['Roughness'].default_value=.07;b.inputs['Specular IOR Level'].default_value=.75
t=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.55,1.5,1);z=nt.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1.3;z.inputs['Detail'].default_value=4;u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.1;u.inputs['Distance'].default_value=.12
nt.links.new(t.outputs['Object'],mp.inputs['Vector']);nt.links.new(mp.outputs['Vector'],z.inputs['Vector']);nt.links.new(z.outputs['Fac'],u.inputs['Height']);nt.links.new(u.outputs['Normal'],b.inputs['Normal'])
mesh([(-90,-20,0),(90,-20,0),(90,140,0),(-90,140,0)],[(0,1,2,3)],a,s=False)
# ninfee: foglia col taglio, nervature, fiore sul bordo dietro
def ninfea(x,y,r,rot=0,fiore=0,par=None):
    n=64;tg=.17;v=[(0,0,.03)];f=[]
    R=(.35,.7,.93,1.0);q_=min(1,r);Z=(.03,.032,.03+.014*q_,.03+.055*q_);n=96
    for k,(q,zz) in enumerate(zip(R,Z)):
        for i in range(n+1):
            t_=rot+tg+(2*math.pi-2*tg)*i/n;w=1+.01*math.sin(t_*5+x);v.append((r*q*w*math.cos(t_),r*q*w*math.sin(t_),zz+(.014*q_*math.sin(t_*4+y) if k==3 else 0)))
    for i in range(n):f.append((0,1+i,2+i))
    for k in range(3):
        for i in range(n):a0=1+k*(n+1)+i;f.append((a0,a0+n+1,a0+n+2,a0+1))
    o=mesh(v,f,M['foglia1']);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.02;o.location=(x,y,0)
    L=[]
    for k in range(13):t_=rot+tg+(2*math.pi-2*tg)*(k+.5)/13;L.append([(r*q*math.cos(t_),r*q*math.sin(t_),zz+.008) for q,zz in((.05,.03),(.35,.032),(.7,.036),(.92,.047))])
    c=curva(L,M['vena'],.006*max(1,r),res=1);c.location=(x,y,0)
    if fiore:loto(x+r*.62*math.cos(fiore),y+r*.62*math.sin(fiore),.06,r*.4)
def loto(x,y,z0,s):
    e=bpy.data.objects.new('loto',None);C.objects.link(e);e.location=(x,y,z0);e.scale=(s,)*3
    for an,(n,inc,l,w,m) in enumerate(((11,1.12,1.0,.33,'petalo'),(9,.72,.92,.3,'petalo'),(7,.36,.78,.25,'petalo2'))):
        for k in range(n):
            t_=2*math.pi*(k+.5*an)/n;v=[];f=[]
            for i in range(9):
                p=i/8;ww=w*math.sin(math.pi*min(1,p*.92+.08))**.7*(1-p*.25);cu=.22*p*p
                for j,qx in enumerate((-1,0,1)):v.append((qx*ww*.5,p*l*math.sin(inc)-cu*.5*math.cos(inc),p*l*math.cos(inc)+cu*math.sin(inc)+.05*qx*qx))
            for i in range(8):
                for j in(0,1):a0=i*3+j;f.append((a0,a0+1,a0+4,a0+3))
            o=mesh(v,f,M[m],e);o.rotation_euler=(0,0,t_)
    cil(0,0,.14,.13,.16,M['cuore'],seg=24,bev=0,r2=.17,par=e)
    l=bpy.data.lights.new('lume','POINT');l.energy=5;l.color=(1,.62,.3);l.shadow_soft_size=.1;o=bpy.data.objects.new('lume',l);C.objects.link(o);o.location=(x,y,z0+s*.75)
PAD=[]
for k,(sx,sz) in enumerate(SLOT):
    y=proj(sz);s_=sca(y);R=(1.32 if V else 1.5)*(1 if V else 1)*(.86+.14*min(1,s_/1.9));r=R/s_;x=sx/s_;PAD.append((x,y,r));ninfea(x,y,r,random.uniform(3.6,5.6),random.uniform(1.0,2.1) if k%2 else random.uniform(1.6,2.6))
# foglie piccole senza canzone, lontane dalle altre
for k in range(120):
    sz=random.uniform(TOP-H+.2,1.7);y=proj(sz);s_=sca(y);sx=random.uniform(-W/2,W/2);r=random.uniform(.16,.42)/s_*(.6+.4*s_/2)
    if all(math.hypot((sx-a)/1.0,(sz-b_)/.52)>1.95 for a,b_ in SLOT):ninfea(sx/s_,y,r,random.uniform(0,6.2),random.uniform(0,6) if random.random()<.12 else 0)
    if len(C.objects)>900:break
# cipressi del bayou: base a contrafforti, ginocchia, muschio che pende
def cipresso(x,y,h=11,r=.42,chi=1,seme=0,rami=None):
    random.seed(seme);n=40;m=26;ph=random.uniform(0,6);v=[];f=[];bx=random.uniform(-.25,.25)
    for i in range(m+1):
        z=h*(i/m)**1.35
        for j in range(n):
            t_=2*math.pi*j/n;q=(r*(1-.35*z/h)+r*2.1*math.exp(-z/.85))*(1+.2*math.cos(7*t_+ph+z*.12)*math.exp(-z/1.6)+.05*math.cos(3*t_+z));v.append((x+bx*(z/h)**2*2+q*math.cos(t_),y+q*math.sin(t_),z-.05))
    for i in range(m):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    mesh(v,f,M['tronco'])
    for k in range(6):
        t_=random.uniform(0,6.28);d=random.uniform(1.4,2.4)*r*2.2;cil(x+d*math.cos(t_),y+d*math.sin(t_),.16,.13*r*2.4,random.uniform(.35,.8),M['tronco'],seg=20,bev=0,r2=.045)
    for k in range(rami or 9):
        z=random.uniform(.42,.95)*h;t_=random.choice((0,math.pi))+random.uniform(-.75,.75);l=random.uniform(1.6,3.4)*(1.25-z/h);P=[(x+math.cos(t_)*l*p,y+math.sin(t_)*l*p*.6,z+.55*l*p-.62*l*p*p) for p in[i/10 for i in range(11)]]
        curva(P,M['tronco'],.055*r*2.4)
        L=[]
        for q in range(26):
            p=random.uniform(.12,1);i=min(9,int(p*10));b0=Vector(P[i]).lerp(Vector(P[i+1]),p*10-i);g=random.uniform(.5,1.9)*chi;sx=random.uniform(-.06,.06);L.append([(b0.x+sx+.05*math.sin(w*5+q),b0.y+random.uniform(-.1,.1)*w,b0.z-g*w) for w in[i/7 for i in range(8)]])
        curva(L,M['muschio'],.017,res=0)
        for q in range(8):
            p=random.uniform(.3,1.08);i=min(9,int(p*10));b0=Vector(P[i]);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=random.uniform(.22,.55),location=b0+Vector((random.uniform(-.3,.3),random.uniform(-.4,.4),random.uniform(0,.45))));o=bpy.context.object;o.scale=(1.35,1,.72);o.data.materials.append(M['chioma']);d=o.modifiers.new('d','DISPLACE');tx=bpy.data.textures.new('t','CLOUDS');tx.noise_scale=.13;d.texture=tx;d.strength=.62
AL=[(-5.6,5,.62,1),(5.9,7,.6,2),(-3.0,22,.5,3),(8.6,3,.7,4),(-9.2,2,.72,5),(3.6,27,.5,6),(-8,17,.5,7),(9,18,.5,8)] if V else [(-12.6,4,.78,1),(13.0,5,.78,2),(-9.6,14,.62,3),(10.4,16,.6,4),(-5.5,27,.5,6),(17,12,.7,7),(-17.5,12,.7,8),(5.2,30,.5,9)]
for x,y,r,s_ in AL:cipresso(x,y,h=12+(s_%3),r=r,seme=s_)
# lontano: tre quinte di bosco sfumate
for k,(y,hh) in enumerate(((44,4.6),(56,6.0),(74,8.4))):
    random.seed(30+k);m_=M['lont%d'%(2-k)];box(-95,95,y,y+.2,-.2,hh*.6,m_,0);x=-95
    while x<95:  # chiome tonde, una accanto all'altra
        w=random.uniform(2.4,5.6);h=hh*random.uniform(.55,.98);an=[]
        for q in range(41):a_=2*math.pi*q/40;g=1+.07*math.sin(a_*7+x)+.05*math.sin(a_*13+2*x);an.append((x+w/2+w*.62*g*math.cos(a_),h-w*.2+w*.42*g*math.sin(a_)))
        lastra([an[:-1]],y-.02*random.random(),y+.19,m_,.005);x+=w*.72
# la palafitta col lume, in mezzo, lontana
def palafitta(x,y,k=1):
    p=set(C.objects);e=bpy.data.objects.new('pal',None);C.objects.link(e)
    for a_ in(-1.5,-.5,.5,1.5):
        for b_ in(0,1.7):cil(a_,b_,.5,.06,1.3,M['tronco'],seg=12,bev=0)
    box(-2.1,2.1,-1.0,2.0,1.05,1.15,M['asse'],.01);box(-1.5,1.5,.3,1.9,1.15,2.75,M['casetta'],.01)
    for q in(-1,1):o=box(-1.95,1.95,-1.25,0,0,.07,M['tetto'],.01);o.location=(0,.95,3.55);o.rotation_euler=(.62 if q<0 else math.pi-.62,0,0)
    box(-1.5,1.5,.95,1.0,2.6,3.5,M['casetta'],0)
    for a_ in(-.85,.85):box(a_-.27,a_+.27,.26,.31,1.62,2.3,M['finlume'],0);box(a_-.33,a_+.33,.25,.29,1.56,1.62,M['crema'],0);box(a_-.015,a_+.015,.24,.27,1.62,2.3,M['crema'],0);box(a_-.27,a_+.27,.24,.27,1.94,1.97,M['crema'],0)
    box(-.24,.24,.25,.31,1.15,2.25,M['blu'],0)
    for a_ in(-2.0,-1,1,2.0):box(a_-.03,a_+.03,-.98,-.92,1.15,1.75,M['asse'],0)
    box(-2.05,-.6,-.98,-.92,1.7,1.76,M['asse'],0);box(.6,2.05,-.98,-.92,1.7,1.76,M['asse'],0);cil(1.2,-.9,2.25,.06,.16,M['finlume'],seg=8,bev=0);cil(-1.2,-.9,2.25,.06,.16,M['finlume'],seg=8,bev=0);box(-2.0,2.0,-1.0,-.95,2.42,2.48,M['asse'],0)
    for a_ in(-1.95,1.95):box(a_-.035,a_+.035,-1.0,-.94,1.1,2.5,M['asse'],0)
    for a_ in(-1.2,1.2):l=bpy.data.lights.new('lume','POINT');l.energy=60*k*k;l.color=(1,.58,.24);l.shadow_soft_size=.1;o=bpy.data.objects.new('l',l);C.objects.link(o);o.location=(a_,-1.1,2.2)
    for q in set(C.objects)-p-{e}:
        if q.parent is None:q.parent=e
    e.location=(x,y,0);e.scale=(k,)*3
palafitta(*((-.6,21,1.25) if V else (.4,20,1.5)))
# canne sulle rive
random.seed(5);L=[]
for k in range(260):
    s=random.choice((-1,1));y=random.uniform(-6,14);x=s*(random.uniform(4.2,6.2) if V else random.uniform(8.6,12.5))/sca(y);h=random.uniform(.6,1.9)/(1 if y>0 else 1.5);q=random.uniform(-.35,.35);L.append([(x+q*p*p,y,h*p) for p in(0,.35,.7,1)])
curva(L,M['canna'],.014,res=0)
# luce: luna fredda da dietro a destra, riempimento viola, riflesso della luna solo nell'acqua
wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;nt=wd.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');rp=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Generated'],sp.inputs['Vector']);nt.links.new(sp.outputs['Z'],rp.inputs['Fac']);nt.links.new(rp.outputs['Color'],bg.inputs['Color'])
e=rp.color_ramp.elements;e[0].position=0;e[0].color=srgb('#6a5a9c');e[1].position=.5;e[1].color=srgb('#141d4e');x=e.new(.16);x.color=srgb('#33428a');bg.inputs['Strength'].default_value=.75
def area(loc,to,size,en,col):
    l=bpy.data.lights.new('a','AREA');l.energy=en;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
area((9,16,16),(0,-3,0),4,5200,(.55,.68,1));area((-9,-20,12),(0,-2,0),7,2100,(.62,.6,1));area((3,-19,8),(0,-6,0),4,520,(1,.78,.55))
lu=mat('lunar','#ffffff',.5,em='#fff0cf',es=9);bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=3.4,location=((13 if V else 24),95,24));o=bpy.context.object;o.data.materials.append(lu);o.visible_camera=False;o.visible_shadow=False;o.visible_diffuse=False
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);C.objects.link(cam);S.camera=cam;cam.location=(0,-D,CZ);cam.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/W;c.shift_y=((TOP-H/2)-CZ)/W;c.clip_end=400
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.sample_clamp_indirect=4
S.render.resolution_x=RW;S.render.resolution_y=round(RW*H/W);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.45;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
json.dump(dict(W=W,H=H,pad=[[round((sx+W/2)/W*100,2),round((TOP-sz)/H*100,2),round(R_*sca(y)*2/W*100,2)] for (sx,sz),(x,y,R_) in zip(SLOT,PAD)]),open(f'{OUT}/{A[5]}.json','w'))
S.render.filepath=f'{OUT}/{A[5]}.png';bpy.ops.render.render(write_still=True)

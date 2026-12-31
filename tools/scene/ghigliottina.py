"""Finestra a ghigliottina vista di fronte, con le persiane verdi della facciata aperte fuori. Sfondo trasparente (il muro è un buco): si monta sulle stanze.
python3 ghigliottina.py OUT larghezza campioni nome  (env VISTA=mercato|strada|notte, ALZ=0..1 quanto è alzata)"""
import sys,os
A=sys.argv[:];REPO='/home/claude/w/r3';os.environ['REPO']=REPO
src=open(REPO+'/tools/casa.py').read();testa=src[:src.index('# ---- muro con le aperture')]
sys.argv=['x',A[1],A[2],A[3]];exec(testa)
V=os.environ.get('VISTA','strada');ALZ=float(os.environ.get('ALZ','.9'));NT=V[:5]=='notte' or V[-1]=='n'
BI=mat('biacca','#ece6da',.42,noise=.05,scale=5,coat=.35);STR=mat('intr','#d9d1c2',.7,noise=.05,scale=4);VE=mat('persv','#237052',.42,coat=.3,noise=.08,scale=5);OT=mat('ott','#c9973f',.25,metal=1) if 'metal' in mat.__code__.co_varnames else M['ottone']
W_,HH,AR=.94,2.0,.17;h=W_/2;SP=.3
g=lambda w,z0,z1,r=AR:sag(0,w,z0,z1,r)
BU=bpy.data.materials.new('buco');BU.use_nodes=True;n=BU.node_tree.nodes;l=BU.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');q=n.new('ShaderNodeHoldout');l.new(q.outputs[0],o.inputs[0])
lastra([[(-3,-1.5),(3,-1.5),(3,4),(-3,4)],g(W_+.04,-.02,HH+.02)],0,SP,BU,0)
lastra([g(W_+.05,-.03,HH+.03,AR+.005),g(W_-.03,.015,HH-.015,AR-.005)],-.004,SP+.004,STR,.002)
for e,y in((.22,-.035),(.155,-.06),(.07,-.08)):lastra([g(W_+e,0,HH+e/2,AR+e/9),g(W_,-.01,HH)],y,.01,BI,.012)
box(-h-.21,h+.21,-.24,.12,-.075,0,BI,.02);box(-h-.15,h+.15,-.16,0,-.13,-.075,BI,.018)
for v in(-1,1):box(v*(h+.06)-.055,v*(h+.06)+.055,-.13,0,-.26,-.12,BI,.028)
# binari
for v in(-1,1):
    for y in(.055,.125):box(min(v*(h-.028),v*(h-.012)),max(v*(h-.028),v*(h-.012)),y-.006,y+.006,.0,HH-.12,BI,.002)
VT=bpy.data.materials.new('vetro_');VT.use_nodes=True;n=VT.node_tree.nodes;l=VT.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');m=n.new('ShaderNodeMixShader');t=n.new('ShaderNodeBsdfTransparent');gl=n.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.05;m.inputs[0].default_value=.022;t.inputs[0].default_value=(.96,.985,.985,1);l.new(t.outputs[0],m.inputs[1]);l.new(gl.outputs[0],m.inputs[2]);l.new(m.outputs[0],o.inputs[0])
ZM=1.0;w2=W_-.05;f=.055
# telaio alto, fisso, con l'arco: tre vetri sopra e tre sotto
def su():
    y0,y1=.13,.17;lastra([sag(0,w2,ZM-.02,HH-.012,AR-.005),sag(0,w2-2*f,ZM+.045,HH-.012-f,AR-.02)],y0,y1,BI,.006)
    x=w2/2-f
    box(-.013,.013,y0+.006,y1-.006,ZM+.04,HH-.05,BI,.004)
    pass;lastra([sag(0,w2-2*f+.02,ZM+.03,HH-.012-f+.01,AR-.02)],.148,.152,VT,0)
su()
# telaio basso, alzato: davanti a quello alto
def giu(d):
    y0,y1=.06,.1;z0,z1=.0+d,ZM+.04+d;x=w2/2
    for v in(-1,1):box(min(v*x,v*(x-f)),max(v*x,v*(x-f)),y0,y1,z0,z1,BI,.006)
    box(-x+f,x-f,y0,y1,z0,z0+.085,BI,.007);box(-x+f,x-f,y0,y1,z1-.05,z1,BI,.006);x-=f
    box(-.013,.013,y0+.006,y1-.006,z0+.08,z1-.045,BI,.004);box(-x-.01,x+.01,.078,.082,z0+.07,z1-.04,VT,0)
    for v in(-1,1):  # le due maniglie d'ottone
        X=v*.2;box(X-.045,X+.045,y0-.006,y0,z0+.022,z0+.062,OT,.004);curva([(X-.03,y0-.004,z0+.03),(X-.026,y0-.03,z0+.036),(X+.026,y0-.03,z0+.036),(X+.03,y0-.004,z0+.03)],OT,.007)
    box(-.035,.035,y0+.004,y1+.01,z1,z1+.018,OT,.005)
MAX=HH-AR-ZM-.05;giu(ALZ*MAX)
# persiane fuori, incernierate allo spigolo esterno del muro
def pers(v,ang):
    e=bpy.data.objects.new('pers',None);C.objects.link(e);p0=set(C.objects);L=h-.01;sg=-v;h0,h1=.02,HH-AR+.02;T=.018
    def b(u0,u1,z0,z1):a,c=sorted((sg*u0,sg*u1));box(a,c,-T,T,z0,z1,VE,.005)
    b(0,.055,h0,h1);b(L-.055,L,h0,h1);c=(h0+h1)/2
    for z,k in((h0,.09),(c-.035,.07),(h1-.07,.07)):b(.055,L-.055,z,z+k)
    z=h0+.115
    while z<h1-.08:
        if abs(z-c)>.055:o=box(-(L-.11)/2,(L-.11)/2,-.021,.021,-.0035,.0035,VE,0);o.location=(sg*L/2,0,z);o.rotation_euler=(.7,0,0)
        z+=.041
    for z in(h0+.18,h1-.2):b(-.03,.12,z-.012,z+.012)
    for q in set(C.objects)-p0:
        if q.parent is None:q.parent=e
    e.location=(v*h,SP+.03,0);e.rotation_euler=(0,0,-v*math.radians(ang))
_s=1 if float(os.environ.get('XC','2.85'))>0 else -1;pers(-_s,float(os.environ.get('ANG','86')));pers(_s,96)
def fuori(fi,w,cx,z0,forza,y=2.6):
    im=bpy.data.images.load(fi);hh=w*im.size[1]/im.size[0];me=bpy.data.meshes.new('fu');me.from_pydata([(cx-w/2,y,z0),(cx+w/2,y,z0),(cx+w/2,y,z0+hh),(cx-w/2,y,z0+hh)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=q
    m=bpy.data.materials.new('fu');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');t=n.new('ShaderNodeTexImage');t.image=im;l.new(t.outputs[0],e.inputs[0]);l.new(e.outputs[0],o.inputs[0]);e.inputs[1].default_value=forza;q=ob('fu',me,m);q.visible_shadow=False;q.visible_diffuse=False
wv=float(os.environ.get('WV','2.2'));_D=float(os.environ.get('DC','8'));_X=float(os.environ.get('XC','2.85'));fuori(REPO+('/o2/f-' if len(V)==3 else '/o2/w-')+V+'.png',wv,-_X*(2.6-.0)/_D+wv*float(os.environ.get('CX','.02'))+.1*(1 if _X>0 else -1),float(os.environ.get('ZV','-.36')),1.5 if not NT else 1.5)
wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;bg=wd.node_tree.nodes['Background'];bg.inputs[0].default_value=srgb('#8f97cf');bg.inputs[1].default_value=.3
def area(loc,to,size,e,col):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-1.6,-3,3.6),(0,0,1),1.6,112,(1,.94,.87));area((1.8,-3,.6),(0,0,1),2,14,(.8,.85,1))
area((0,1.7,1.6),(0,.3,1),1.2,(26 if not NT else 7),((1,.95,.85) if not NT else (.7,.75,1)))
area((-.9,1.9,3.2),(0,.4,.9),1.1,(95 if not NT else 14),((1,.86,.64) if not NT else (.6,.7,1)))
W=1.6;H=2.5;D=float(os.environ.get('DC','8'));XC=float(os.environ.get('XC','2.85'));c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);C.objects.link(cam);S.camera=cam;zc=float(os.environ.get('ZC','.5'));cam.location=(XC,-D,zc);c.shift_x=-XC/H;cam.rotation_euler=(math.pi/2,0,0);c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=36*D/H;c.shift_y=((2.2-H/2)-zc)/H
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=7;S.cycles.sample_clamp_indirect=4
S.render.resolution_x=RW;S.render.resolution_y=round(RW*H/W);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.45;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
S.render.filepath=f'{A[1]}/{A[4]}.png';bpy.ops.render.render(write_still=True)

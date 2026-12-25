"""Il cartello di legno che porta al bayou, sul selciato della casa (stessa camera di casa_larga.py e casa_alta.py). LUCE=notte python3 cartello.py OUT larghezza campioni"""
import sys,os
from lib import *
A=sys.argv[:];os.environ['REPO']=REPO;s=open(REPO+'/tools/casa.py').read();a=s[:s.index('# ---- muro con le aperture')]
b=s[s.index("f=bpy.data.fonts.load(REPO"):s.index("B=ALTO=='B'")];l=s[s.index('# LUCE: tramonto'):s.index('# ---- camera')];ar=s[s.index("wd=bpy.data.worlds.new('w')"):s.index('# LUCE: tramonto')]
sys.argv=['x',A[1],A[2],A[3]];exec(a);exec(b)
M['asse']=mat('asse','#8a5a36',.62,noise=.34,bump=.6,scale=3.5,coat=.15);M['palo']=mat('palo','#5d3b27',.7,noise=.35,bump=.7,scale=4);X,Y=2.62,-3.35;G=-.165
cil(X,Y,G+.86,.062,1.72,M['palo'],seg=14,r2=.05);cil(X,Y,G+1.74,.075,.05,M['palo'],seg=14,r2=.02);cil(X,Y,G+.03,.17,.07,M['marc'],seg=24,bev=.02)
def freccia(z,w,h,t,larg,rot,verso=1):
    p=set(C.objects);q=[(-w*.42,-h/2),(w*.36,-h/2),(w*.58,0),(w*.36,h/2),(-w*.42,h/2),(-w*.37,.02)];lastra([[(x*verso,zz) for x,zz in q]],-.1,-.055,M['asse'],.012)
    lastra([[(x*verso*.955+.004,zz*.84) for x,zz in q],[(x*verso*.94+.004,zz*.79) for x,zz in q]],-.108,-.098,M['oro'],.002);testo(t,-.005*verso+.03,0,larg,-.115,'avorio',.006)
    for v in(-.3,.42):cil(v*w*.8,-.112,h*.33,.012,.01,M['ferro'],'y',12,.002)
    e=bpy.data.objects.new('f',None);C.objects.link(e)
    for o in set(C.objects)-p-{e}:o.parent=e
    e.location=(X,Y,z);e.rotation_euler=(0,math.radians(rot),0)
freccia(G+1.4,1.22,.36,'Bayou',.72,-3)
# lanternina appesa e una ninfea ai piedi
curva([(X,Y-.02,G+1.02),(X-.16,Y-.1,G+1.06),(X-.27,Y-.12,G+1.0),(X-.28,Y-.12,G+.9)],M['ferro'],.01)
k=.75;x,y,z=X-.28,Y-.12,G+.74
cil(x,y,z+.14*k,.085*k,.08*k,M['ferro'],seg=4,bev=0,r2=.02*k);cil(x,y,z-.11*k,.05*k,.03*k,M['ferro'],seg=4,bev=0)
for q in range(4):t=math.pi/2*q;curva([(x+.05*k*math.cos(t),y+.05*k*math.sin(t),z-.1*k),(x+.082*k*math.cos(t),y+.082*k*math.sin(t),z+.11*k)],M['ferro'],.005)
cil(x,y,z,.02*k,.1*k,M['fiamma'],seg=16,bev=0,r2=.004)
g=bpy.data.lights.new('gas','POINT');g.energy=16;g.color=(1,.62,.28);g.shadow_soft_size=.04;o=bpy.data.objects.new('gas',g);C.objects.link(o);o.location=(x,y-.04,z)
f_=box(-6,8,-9,-1.9,-.3,G,M['strada'],0);f_.is_shadow_catcher=True
exec(ar.replace("LUCE=","LUCE=") if 0 else ar);exec(l)
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);C.objects.link(cam);S.camera=cam;W,H=2.3,2.9;CX,CT=3.18,1.62
cam.location=(0,-D,4.0);cam.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/W;c.shift_x=CX/W;c.shift_y=((CT-H/2)-4.0)/W
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.resolution_x=RW;S.render.resolution_y=round(RW*H/W);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=q_ if 0 else LUCI[LUCE][10];S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
S.render.filepath=f'{OUT}/cartello-{LUCE}.png';bpy.ops.render.render(write_still=True)

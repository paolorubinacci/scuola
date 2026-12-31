import bpy,math,random,sys,os
from mathutils import Vector
S=bpy.context.scene;C=S.collection
def reset():
    for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
def lin(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v]+[1]
MM={}
def mat(n,col,ro=.5,me=0,coat=0,noise=0,scale=20,bump=0,wear=None,em=0,tr=0):
    if n in MM:return MM[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];c=lin(col)
    b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12;b.inputs['Transmission Weight'].default_value=tr
    if em:b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=em
    if noise or bump:
        t=N.new('ShaderNodeTexCoord');x=N.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=scale;x.inputs['Detail'].default_value=8;L.new(t.outputs['Object'],x.inputs['Vector'])
        if noise:
            r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.72
            r.color_ramp.elements[0].color=[v*(1-noise) for v in c[:3]]+[1];r.color_ramp.elements[1].color=[min(1,v*(1+noise)+noise*.03) for v in c[:3]]+[1];L.new(x.outputs['Fac'],r.inputs['Fac']);L.new(r.outputs['Color'],b.inputs['Base Color'])
        if bump:
            u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.01;L.new(x.outputs['Fac'],u.inputs['Height']);L.new(u.outputs['Normal'],b.inputs['Normal'])
    MM[n]=m;return m
def ob(me,m,loc=(0,0,0),rot=(0,0,0),sm=True,par=None):
    o=bpy.data.objects.new('o',me);C.objects.link(o);o.location=loc;o.rotation_euler=rot;o.parent=par
    for q in(m if isinstance(m,list)else[m]):me.materials.append(q)
    if sm:
        for p in me.polygons:p.use_smooth=True
    return o
def giro(P,m,loc=(0,0,0),seg=96,rot=(0,0,0),par=None,sx=1):
    """solido di rotazione da un profilo (r,z)"""
    V=[(r*math.cos(2*math.pi*k/seg)*sx,r*math.sin(2*math.pi*k/seg),z) for r,z in P for k in range(seg)];n=len(P)
    F=[(i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k) for i in range(n-1) for k in range(seg)]
    me=bpy.data.meshes.new('g');me.from_pydata(V,[],F);me.update();return ob(me,m,loc,rot,par=par)
def liscia(P,n=8):
    R=[];k=len(P)
    for j in range(k-1):
        p0=P[max(j-1,0)];p1=P[j];p2=P[j+1];p3=P[min(j+2,k-1)]
        for i in range(n):
            u=i/n;R.append(tuple(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3) for a,b,c,d in zip(p0,p1,p2,p3)))
    return R+[P[-1]]
def tubo(P,r,m,par=None,cic=False):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.use_fill_caps=True;c.resolution_u=16;s=c.splines.new('BEZIER');s.bezier_points.add(len(P)-1);s.use_cyclic_u=cic
    for b,p in zip(s.bezier_points,P):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new('t',c);C.objects.link(o);c.materials.append(m);o.parent=par;return o
def scat(x,y,z,sx,sy,sz,m,bev=.0,rot=(0,0,0),par=None):
    a,b,c=sx/2,sy/2,sz/2;me=bpy.data.meshes.new('s');me.from_pydata([(p*a,q*b,r*c) for p in(-1,1) for q in(-1,1) for r in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.update();o=ob(me,m,(x,y,z),rot,sm=bool(bev),par=par)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3 if bev>.008 else 2
    return o
SFE={}
def sfera(r,loc,m,par=None,k=(1,1,1),n=20,rot=(0,0,0)):
    key=(n,m.name)
    if key not in SFE or SFE[key] is None:
        P=[(math.sin(math.pi*i/(n//2)),-math.cos(math.pi*i/(n//2))) for i in range(n//2+1)];V=[(p*math.cos(2*math.pi*q/n),p*math.sin(2*math.pi*q/n),z) for p,z in P for q in range(n)];F=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for i in range(n//2) for q in range(n)]
        me=bpy.data.meshes.new('sf');me.from_pydata(V,[],F);me.update();me.materials.append(m);me.use_fake_user=True
        for p in me.polygons:p.use_smooth=True
        SFE[key]=me
    o=bpy.data.objects.new('sf',SFE[key]);C.objects.link(o);o.location=loc;o.scale=tuple(r*q for q in k);o.rotation_euler=rot;o.parent=par;return o
def luce(loc,verso,size,e,col='#ffd9a8',sy=None):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.color=lin(col)[:3];l.size=size
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('l',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(verso)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def mondo(col,s=1):
    w=S.world or bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=lin(col);b.inputs[1].default_value=s
import os
def rendi(f,W,H,sp=96):
    S.render.engine='CYCLES';S.cycles.samples=sp;S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.render.film_transparent=(not os.environ.get("PIENO"));S.render.resolution_x=W;S.render.resolution_y=H;S.render.resolution_percentage=100
    S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.view_settings.view_transform=os.environ.get('VT','AgX');S.view_settings.look=os.environ.get('LOOK','AgX - Punchy');S.render.filepath=f;S.view_settings.exposure=float(os.environ.get('ESP','.35'));S.render.threads_mode='AUTO';bpy.ops.render.render(write_still=True)
def camera(loc,verso,lens=50,orto=0):
    c=bpy.data.cameras.new('c');c.lens=lens
    if orto:c.type='ORTHO';c.ortho_scale=orto
    o=bpy.data.objects.new('c',c);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(verso)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.camera=o;return o

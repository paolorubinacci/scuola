"""La stanza di Oggi a tutto schermo per iPad: cinque manifesti, cinque lampade, il pianoforte. python3 stanza.py OUT larghezza campioni accese nome"""
import sys,os
from lib import *
VISTA=os.environ.get('VISTA','mercato')
FIN="""
FX=-3.36;FW=1.62;Z0,Z1=1.24,3.72;ZR=2.92
def arcq(w,z0,z1,r):return sag(FX,w,z0,z1,r)
R_=.44
lastra([[(-8,-.2),(8,-.2),(8,7),(-8,7)],arcq(FW,Z0,Z1,R_)],0,.42,M['parete'],.004)
BI=mat('biacca','#ece6da',.42,noise=.05,scale=5,coat=.35);STR=mat('intradosso','#d9d1c2',.7,noise=.05,scale=4);VEP=mat('persv','#1f5a44',.42,coat=.3,noise=.08,scale=5)
# imbotte dentro lo spessore del muro
lastra([arcq(FW+.02,Z0-.01,Z1+.01,R_+.01),arcq(FW-.05,Z0+.0,Z1-.03,R_-.015)],.0,.42,STR,.004)
# cornice sagomata, tre gole, come quelle della facciata
for k,(e,y) in enumerate(((.36,-.035),(.27,-.06),(.12,-.08))):lastra([arcq(FW+e,Z0-.0,Z1+e/2,R_+e/2),arcq(FW,Z0,Z1,R_)],y,.01,BI,.014)
box(FX-.1,FX+.1,-.11,0,Z1-.02,Z1+.22,BI,.02);box(FX-.06,FX+.06,-.125,0,Z1+.02,Z1+.18,BI,.016)
# davanzale di legno chiaro, profondo, con la mensola sotto
box(FX-FW/2-.32,FX+FW/2+.32,-.36,.4,Z0-.075,Z0-.005,BI,.022);box(FX-FW/2-.24,FX+FW/2+.24,-.24,0,Z0-.13,Z0-.075,BI,.02)
for v in(-1,1):box(FX+v*(FW/2+.1)-.06,FX+v*(FW/2+.1)+.06,-.17,0,Z0-.3,Z0-.12,BI,.03)
# telaio fisso e sopraluce a ventaglio
y0,y1=.16,.23;t=.05
lastra([arcq(FW-.04,Z0,Z1-.02,R_-.01),arcq(FW-.14,Z0+.0,Z1-.07,R_-.05)],y0,y1,BI,.006)
box(FX-FW/2+.03,FX+FW/2-.03,y0-.02,y1,ZR,ZR+.075,BI,.01)
VT=bpy.data.materials.new('lastra');VT.use_nodes=True;_n=VT.node_tree.nodes;_l=VT.node_tree.links;_n.clear();_o=_n.new('ShaderNodeOutputMaterial');_m=_n.new('ShaderNodeMixShader');_t=_n.new('ShaderNodeBsdfTransparent');_g=_n.new('ShaderNodeBsdfGlossy');_g.inputs['Roughness'].default_value=.04;_m.inputs[0].default_value=.1;_t.inputs[0].default_value=(.93,.97,.96,1);_l.new(_t.outputs[0],_m.inputs[1]);_l.new(_g.outputs[0],_m.inputs[2]);_l.new(_m.outputs[0],_o.inputs[0])
for a in(-46,0,46):
    q=math.radians(a);curva([(FX+.10*math.sin(q),y0+.03,ZR+.07+.10*math.cos(q)),(FX+.86*math.sin(q)*(1 if a==0 else .92),y0+.03,min(ZR+.07+.9*math.cos(q),Z1-.05))],BI,.017)
curva([(FX+.3*math.sin(math.pi*i/24-math.pi/2),y0+.03,ZR+.07+.3*math.cos(math.pi*i/24-math.pi/2)) for i in range(25)],BI,.015)
# due ante a vetri, aperte verso la stanza
def anta(v,ang):
    e=bpy.data.objects.new('anta',None);C.objects.link(e);L=FW/2-.05;h0,h1=Z0+.02,ZR-.005
    p0=set(C.objects);sg=-v;X=lambda u:sg*u
    def b(u0,u1,z0,z1,ya=-.022,yb=.022,m=BI,bev=.006):a,c=sorted((X(u0),X(u1)));return box(a,c,ya,yb,z0,z1,m,bev)
    f=.075
    b(0,f,h0,h1);b(L-f,L,h0,h1);b(f,L-f,h0,h0+.15);b(f,L-f,h1-f,h1)
    for k in(1,2):z=h0+.15+(h1-f-h0-.15)*k/3;b(f,L-f,z-.014,z+.014,-.016,.016)
    b((L)/2-.012,(L)/2+.012,h0+.15,h1-f,-.016,.016)
    b(f-.01,L-f+.01,h0+.14,h1-f+.01,-.002,.002,VT,0)
    b(f+.05,L-f-.05,h0+.035,h0+.115,-.028,.028)
    for z in(h0+.2,(h0+h1)/2,h1-.2):o=cil(0,-.0,z,.013,.09,M['ottone'],seg=20)
    o=box(*sorted((X(L-.05),X(L-.025))),-.05,-.02,(h0+h1)/2-.09,(h0+h1)/2+.05,M['ottone'],.006);curva([(X(L-.037),-.045,(h0+h1)/2),(X(L-.037),-.09,(h0+h1)/2),(X(L-.12),-.095,(h0+h1)/2-.005)],M['ottone'],.011)
    for q in set(C.objects)-p0:
        if q.parent is None:q.parent=e
    e.location=(FX+v*(FW/2-.04),y0-.02,0);e.rotation_euler=(0,0,v*math.radians(ang))
    return e
anta(-1,118);anta(1,104)
# persiane verdi, aperte fuori
def pers(v,ang):
    e=bpy.data.objects.new('pers',None);C.objects.link(e);p0=set(C.objects);L=FW/2-.03;sg=-v;h0,h1=Z0+.02,Z1-.3
    def b(u0,u1,z0,z1,ya=-.02,yb=.02):a,c=sorted((sg*u0,sg*u1));return box(a,c,ya,yb,z0,z1,VEP,.006)
    b(0,.07,h0,h1);b(L-.07,L,h0,h1)
    for z in(h0,(h0+h1)/2-.04,h1-.08):b(.07,L-.07,z,z+.08)
    z=h0+.12
    while z<h1-.1:
        if abs(z-(h0+h1)/2)>.06:o=box(-(L-.14)/2,(L-.14)/2,-.024,.024,-.004,.004,VEP,0);o.location=(sg*L/2,0,z);o.rotation_euler=(.7,0,0)
        z+=.05
    for q in set(C.objects)-p0:
        if q.parent is None:q.parent=e
    e.location=(FX+v*(FW/2),.45,0);e.rotation_euler=(0,0,-v*math.radians(ang))
pers(-1,84);pers(1,105)
# quello che si vede fuori: la stessa strada, col mercato o senza
def fuori(f,w,cx,z0,forza,y=4.2):
    im=bpy.data.images.load(f);h=w*im.size[1]/im.size[0];me=bpy.data.meshes.new('fu');me.from_pydata([(cx-w/2,y,z0),(cx+w/2,y,z0),(cx+w/2,y,z0+h),(cx-w/2,y,z0+h)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=q
    m=bpy.data.materials.new('fu');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');t=n.new('ShaderNodeTexImage');t.image=im;l.new(t.outputs[0],e.inputs[0]);l.new(e.outputs[0],o.inputs[0]);e.inputs[1].default_value=forza;q=ob('fu',me,m);q.visible_shadow=False;q.visible_diffuse=False;return q
fuori(*VISTE[VISTA])
"""
SOLE='''
if VISTA!='notte':
    l=bpy.data.lights.new('sole','SUN');l.energy=9;l.angle=.012;l.color=(1,.8,.55);o=bpy.data.objects.new('sole',l);C.objects.link(o);o.rotation_euler=Vector((.62,-.8,-.72)).to_track_quat('-Z','Y').to_euler()
    area((FX+.1,-.5,2.6),(FX+2.4,-4,.6),1.5,170,(1,.93,.82));area((1.5,-7,3.4),(.8,0,2),4,120,(1,.93,.86))
else:area((FX,-.5,2.6),(FX+2,-4,.6),1.5,40,(.6,.7,1))
'''
VISTE={k:('/home/claude/w/r3/o2/v-'+k+'.png',3.0,-4.62,.62,f) for k,f in(('mercato',1.5),('strada',1.4),('notte',1.6))}
A=sys.argv[:];s=SALA
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
s=s.replace("W=5.2;H=W*712/647","W=9.7;H=6.75;PX=1.2;XS=[-1.215,.395,2.005,3.615]")
# via le finestre e la ringhiera
i=s.index("FX=1.86;FW=.86");j=s.index("# boiserie, zoccolo");s=s[:i]+FIN+s[j:]
s=s.replace("for a,b in((-5,5),)","for a,b in((-8,8),)").replace("range(-4,5):\n    x=k*.92","range(-8,9):\n    x=k*.92").replace("box(-5,5,","box(-8,8,").replace("range(-20,21):box(k*.2","range(-32,33):box(k*.2").replace("range(-22,23)","range(-40,41)")
# cornice più in alto
for a,b in(("4.0,4.08","5.02,5.1"),("4.08,4.2,","5.1,5.22,"),("4.2,4.27","5.22,5.29"),("3.9,4.0,","4.92,5.02,"),("4.27,6.4","5.29,7.2")):r(a,b)
r("testo('Oggi',0,3.32,1.42,-.045,'oro',.03)","")
r("tappeto(-1.62,1.62,-2.75,-.95)","tappeto(-.75,3.23,-2.45,-.95)");r("\npiano()\n","\n_p=set(C.objects);piano();_e=bpy.data.objects.new('pp',None);C.objects.link(_e)\nfor q in set(C.objects)-_p-{_e}:\n    if q.parent is None:q.parent=_e\n_e.location=(PX,0,0)\n");r("sgab(0,-1.32)","sgab(PX,-1.32)")
r("for i in range(5):lamp(i+1,(i-2)*.52,2.1)","for i in range(4):lamp(i+1,XS[i],3.7,-.32)")
r("k=1.28\n","k=1.15\n");r("l.energy=60;","l.energy=88;")
r("def lamp(i,x,z","""MW=1.46;MZ=(1.48,3.4)
M['targa']=mat('targa','#1b2440',.45,coat=.3);M['cornice']=mat('cornice','#2a1a12',.35,noise=.2,scale=5,coat=.6);M['manif']=mat('manif','#efe2c4',.85,noise=.05,scale=2.5)
for i in range(4):
    x=XS[i];q=[(x-MW/2,MZ[0]),(x+MW/2,MZ[0]),(x+MW/2,MZ[1]),(x-MW/2,MZ[1])];d=.055
    lastra([q,[(x-MW/2+d,MZ[0]+d),(x+MW/2-d,MZ[0]+d),(x+MW/2-d,MZ[1]-d),(x-MW/2+d,MZ[1]-d)]],-.06,-.0,M['cornice'],.01)
    box(x-MW/2+.02,x+MW/2-.02,-.022,-.01,MZ[0]+.02,MZ[1]-.02,mat('man%d'%i,['#8a2a20','#efe0bd','#5b3c84','#2f6a50'][i],.8,noise=.05,scale=2.5),0)
# lo scaffale dei dischi (Materiale) e una poltrona di velluto
def dischi(x,y):
    N=M['noce'];w=1.5
    box(x-w/2,x+w/2,y-.42,y,.0,.06,N,.01);box(x-w/2,x+w/2,y-.42,y,.46,.5,N,.01);box(x-w/2,x+w/2,y-.44,y,.92,.97,N,.012);box(x-w/2,x+w/2,y-.03,y,0,.95,N,0)
    for q in(-w/2,-.02,w/2-.04):box(x+q,x+q+.04,y-.42,y,0,.93,N,.008)
    random.seed(5);C_=['v1','v2','v3','v4','v5','crema']
    for z in(.06,.5):
        for q0 in(-w/2+.05,.03):
            X=x+q0
            while X<x+q0+w/2-.1:
                t=random.uniform(.012,.024);box(X,X+t-.002,y-.38,y-.06,z,z+random.uniform(.31,.335),M[random.choice(C_)],0);X+=t
def poltrona(x,y):
    V=M['feltro'];box(x-.4,x+.4,y-.72,y-.06,.2,.44,V,.05);box(x-.42,x+.42,y-.2,y,.2,1.02,V,.07);box(x-.5,x-.34,y-.74,y-.02,.18,.64,V,.06);box(x+.34,x+.5,y-.74,y-.02,.18,.64,V,.06);box(x-.32,x+.32,y-.7,y-.2,.42,.52,V,.045)
    for a in(-.42,.42):
        for b in(-.68,-.08):cil(x+a,y+b,.09,.022,.18,M['noce'],seg=20,bev=0,r2=.03)
for n_,c_ in(('v1','#7d2d22'),('v2','#24326a'),('v3','#c99a4a'),('v4','#3f2a5c'),('v5','#0f5a68')):M[n_]=mat(n_,c_,.6)
for v in(-1,1):  # due targhe smaltate, come le insegne della facciata
    X=PX+v*1.52;box(X-.6,X+.6,-.1,-.05,.36,.74,M['targa'],.012);b=.018
    for a in((X-.58,X+.58,.375,.375+b),(X-.58,X+.58,.725-b,.725),(X-.58,X-.58+b,.375,.725),(X+.58-b,X+.58,.375,.725)):box(a[0],a[1],-.108,-.095,a[2],a[3],M['oro'],.002)
dischi(FX,-.1);poltrona(4.12,-.12)
def lamp(i,x,z""")
i=s.index("area((-4.5,-6,5.5)");j=s.index("D2=11");s=s[:i]+"area((-5,-7,6),(0,0,1.8),3,150,(.72,.72,1));area((6,-7,5),(0,0,1.5),3,85,(.72,.72,1));area((0,-3.4,5.4),(0,-.3,.6),1.6,75,(1,.75,.5))\n"+SOLE+s[j:]
r("cam.location=(0,-D2,1.75)","cam.location=(0,-D2,1.9)");r("c.shift_y=((4.55-H/2)-1.75)/W","c.shift_y=((5.75-H/2)-1.9)/W")
r("S.render.filepath=","""bpy.context.view_layer.update()
def qq(p):v=w2c(S,cam,Vector(p));return v.x*100,(1-v.y)*100
def rq(x0,x1,z0,z1,y):a=qq((x0,y,z1));b=qq((x1,y,z0));return[round(a[0],3),round(a[1],3),round(b[0]-a[0],3),round(b[1]-a[1],3)]
json.dump(dict({f'm{i+1}':rq(XS[i]-MW/2+.055,XS[i]+MW/2-.055,MZ[0]+.055,MZ[1]-.055,-.022) for i in range(4)},fin=rq(FX-FW/2-.2,FX+FW/2+.2,Z0-.12,Z1+.2,-.05),dav=rq(FX-FW/2,FX+FW/2,Z0-.01,Z0+.5,-.12),piano=rq(PX-.8,PX+.8,0,1.5,-.6),sed=rq(3.6,4.64,0,1.05,-.4)),open(OUT+'/stanza.json','w'))
S.render.filepath=""")
s=s.replace("REPO='/home/claude/paolorubinacci/scuola'","REPO=REPO")
if os.environ.get('SOLOFIN'):
    s=s.replace("dischi(FX,-.1);","").replace("M['targa']=","M['parete'].node_tree.nodes['Principled BSDF'].inputs['Base Color'];M['targa']=")
    s=s.replace("M['parete']=mat('parete','#38426a',.85,noise=.13","M['parete']=mat('parete','#123f50',.85,noise=.06");i=s.index("S.render.filepath=f")
    s=s[:i]+"S.render.use_border=True;S.render.use_crop_to_border=True;_a=rq(FX-1.75,FX+1.5,Z0-.42,Z1+.32,0);S.render.border_min_x=max(0,_a[0]/100);S.render.border_max_x=(_a[0]+_a[2])/100;S.render.border_max_y=1-_a[1]/100;S.render.border_min_y=1-(_a[1]+_a[3])/100;"+s[i:]
if os.environ.get('SOLOVISTA'):
    i=s.index("S.render.filepath=f");s=s[:i]+"S.render.use_border=True;S.render.use_crop_to_border=True;S.render.border_min_x=0;S.render.border_max_x=.29;S.render.border_max_y=.78;S.render.border_min_y=.3;"+s[i:]
sys.argv=A;exec(compile(s,'stanza','exec'))

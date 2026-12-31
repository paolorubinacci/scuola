from base_gr import *
# quattro pentole smaltate con le finiture di quelle della cucina di Domani; n = quanti pezzi dentro
COL={'gr':'#7d1f16','comp':'#d9c9a6','f':'#5b2c96','ta':'#1f6e4b'}
def nota(par,x,y,z,ry,k,due):
    m=mat('notad','#ffc24a',.22,.9)
    e=bpy.data.objects.new('e',None);C.objects.link(e);e.parent=par;e.location=(x,y,z);e.rotation_euler=(-.12,ry,0);e.scale=(k,)*3
    def testa(dx):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16);o=bpy.context.object;o.scale=(.135,.07,.1);o.rotation_euler=(0,-.35,0);o.location=(dx,0,0);o.data.materials.append(m);o.parent=e
        for p in o.data.polygons:p.use_smooth=True
        scat(dx+.112,0,.29,.048,.048,.58,m,.012,par=e)
    testa(0)
    if due:testa(.42);scat(.322,0,.535,.468,.05,.12,m,.014,par=e)
    else:pass
def scena(t,n):
    reset();E=mat('sm'+t,COL[t],.2,0,1,.1,6);ot=mat('ottone','#d69a3c',.2,1);ra=mat('rame','#b4552a',.24,1,0,.12,5);dn=mat('dentro','#b9a27c',.35,0,.5)
    fo={'gr':[(0,0),(.8,0),(.93,.04),(.97,.14),(.985,.5),(1,.98)],'comp':[(0,0),(.68,0),(.9,.06),(1.05,.3),(1.04,.6),(.97,.92)],'f':[(0,0),(.86,0),(1.0,.05),(1.04,.16),(1.05,.45),(1.05,.8)],'ta':[(0,0),(.66,0),(.84,.05),(.99,.32),(1.0,.68),(.9,1.12)]}[t]
    H=fo[-1][1];R=fo[-1][0];giro(liscia(fo,10),E);giro([(R-.035,H),(R-.05,.12),(0,.1)],dn)
    giro([(R-.04,H-.01),(R-.03,H+.03),(R+.03,H+.035),(R+.05,H+.01),(R+.03,H-.03),(R-.0,H-.035)],ot)
    giro([(fo[1][0],.0),(fo[2][0]+.012,.035),(fo[2][0]+.02,.075),(fo[2][0]+.005,.085)],ra)
    zh=H*.74;rh=[r for r,z in liscia(fo,10) if z<=zh][-1]
    for s in(-1,1):
        tubo([(s*(rh-.02),-.2,zh),(s*(rh+.2),-.17,zh+.03),(s*(rh+.25),0,zh+.035),(s*(rh+.2),.17,zh+.03),(s*(rh-.02),.2,zh)],.036,ot)
        for y in(-.2,.2):giro([(0,-.07),(.07,-.07),(.07,.0),(.045,.03),(0,.035)],ot,(s*(rh*.985),y,zh),32,(0,s*math.pi/2,0))
    if not n:
        giro(liscia([(R+.03,H+.03),(R*.93,H+.09),(R*.7,H+.2),(R*.35,H+.29),(0,H+.31)],10),E);giro([(R+.0,H+.03),(R+.045,H+.035),(R+.045,H+.06),(R*.98,H+.08)],ot)
        giro(liscia([(.09,H+.3),(.05,H+.33),(.035,H+.38),(.08,H+.43),(.1,H+.49),(.07,H+.55),(0,H+.57)],8),ot)
    else:
        z=H-[.25,.2,.14,.08][n-1];br=mat('brodo','#f08a00',.14,0,1,.3,3,.3,em=.32)
        seg=giro([(0,z),(R*.5,z+.004),(R-.05,z+.01),(R-.04,z-.03)],br)
        b=mat('bolla','#ffb020',.1,0,1,em=.3);random.seed(n*7+ord(t[0]))
        for i in range(9+n*3):
            a=random.random()*6.28;q=random.uniform(.2,R-.14);r=random.uniform(.02,.055);giro([(r*math.cos(v),r*math.sin(v)*.7) for v in[k*math.pi/16 for k in range(9)]],b,(q*math.cos(a),q*math.sin(a),z+.004),24)
        P=[[(-.12,-.1,.06,.12,1.25,1)],[(-.5,-.05,.05,-.22,1.1,0),(.12,-.12,.08,.16,1.15,1)],[(-.62,-.02,.04,-.3,1,0),(-.17,-.18,.08,.02,1.12,1),(.52,-.02,.05,.3,1,0)],[(-.66,.05,.03,-.32,.95,0),(-.33,-.2,.08,-.04,1.05,1),(.36,-.16,.09,.2,1,0),(.55,.2,.12,.34,1,0)]][n-1]
        e=bpy.data.objects.new('E',None);C.objects.link(e)
        for x,y,dz,ry,k,d in P:nota(e,x*.92,y+.22,z+dz,ry,k*1.08,d)
        luce((0,.1,H+1.3),(0,0,H),.9,9,'#ffb648')
    # luce calda dietro e di lato, come sul piano di cottura
    mondo('#6b4a34',.55);luce((-3.4,-2.6,3.4),(0,0,.6),2.2,330,'#ffd6a0');luce((3.2,-1.2,1.6),(0,0,.5),1.4,120,'#ffb46a',2.6);luce((0,2.6,2.4),(0,0,.8),3,95,'#ffcf94');luce((0,-4,.3),(0,0,.4),4,40,'#8fb0ff')
    camera((0,-7.2,3.05),(0,0,.72),88)
if __name__=='__main__':
    for a in sys.argv[1:]:
        t,n=a.split(':');scena(t,int(n));rendi(f'./out/p-{t}-{n}.png',560,470,72)

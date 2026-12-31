from base_gr import *
from ingredienti_scena import fatti,foglia,pomod,vu
MW=lambda:mat('bianco','#ece4d6',.5,0,.2,.05,8);VE=lambda:mat('persiana','#1f4a3a',.42,0,.4,.1,6);LE=lambda n='legno',c='#8a5a30':mat(n,c,.6,0,.1,.3,9,.2)
def arcoP(w,h,n=28):
    """rettangolo con la testa ad arco: w largo, h alto in tutto"""
    r=w/2;f=.62;return[(-r,0)]+[(-r*math.cos(math.pi*i/n),h-r*f+r*f*math.sin(math.pi*i/n)) for i in range(n+1)]+[(r,0)]
def corn(w,h,s,y0,y1,m,bev=.012,giu=0):
    A=arcoP(w,h);B=[(x*(1+2*s/w),z+(s if i not in(0,len(A)-1) else -giu)) for i,(x,z) in enumerate(A)];n=len(A)
    V=[(x,y,z) for y in(y0,y1) for x,z in A+B];F=[]
    for i in range(n-1):F+=[(i,i+1,n+i+1,n+i),(2*n+i,3*n+i,3*n+i+1,2*n+i+1),(n+i,n+i+1,3*n+i+1,3*n+i),(i,2*n+i,2*n+i+1,i+1)]
    me=bpy.data.meshes.new('c');me.from_pydata(V,[],F);me.update();o=ob(me,m,sm=False);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;return o
def persiana(w,h,lato,ang):
    """un'anta con le stecche; il cardine e' sul lato"""
    r=w/2;f=.62;e=vu((lato*r,0,0),(0,0,-lato*ang*1.0))
    top=lambda x:h-r*f+r*f*math.sqrt(max(0,1-(x/r)**2))
    L=r-.012;m=VE();sg=-lato
    def X(u):return sg*u              # u: distanza dal cardine
    for u in(.05,L-.05):
        z=top(r-u);scat(X(u),0,z/2,.1,.055,z-.02,m,.01,par=e)
    for z0 in(.06,h*.5):scat(X(L/2),0,z0,L-.1,.05,.11,m,.01,par=e)
    n=16;P=[]
    for i in range(n+1):u=.02+(L-.04)*i/n;P.append((X(u),top(r-u)-.06))
    for a,b in zip(P,P[1:]):scat((a[0]+b[0])/2,0,(a[1]+b[1])/2,math.dist(a,b)+.02,.05,.1,m,.006,rot=(0,-math.atan2(b[1]-a[1],b[0]-a[0]),0),par=e)
    z=.16
    while z<h-.12:
        u0=.09
        # la stecca finisce dove comincia l'arco
        while u0<L-.12 and top(r-u0)-.1<z:u0+=.02
        if L-.1-u0>.04 and abs(z-h*.5)>.07:scat(X((u0+L-.1)/2),0,z,L-.1-u0,.012,.062,m,0,rot=(.75,0,0),par=e)
        z+=.058
def finestra(ang,vista=None):
    reset();w,h=2.0,3.1;corn(w,h,.2,-.16,.12,MW(),.02,.0);corn(w+.4,h+.2,.05,-.1,.12,MW(),.012);corn(w-.0,h,.012,-.05,.5,mat('strombo','#cfc4b2',.7),.0)
    scat(0,-.26,-.07,w+.75,.62,.14,MW(),.03);scat(0,-.18,-.2,w+.5,.3,.12,MW(),.02)
    for l in(-1,1):
        e=persiana(w,h,l,ang)
    for o in list(C.objects):
        if o.type=='EMPTY':o.location.y=.46
    mondo('#c9d4ea',.7);luce((-2.5,-6,4.5),(0,0,1.6),4,260,'#ffe3bd');luce((1,5,4),(0,0,1.4),4,420,'#fff0d2')
    camera((0,-11,1.75),(0,0,1.48),86)
CIB=[('#e2281c',.075),('#f0941f',.085),('#f2c230',.07),('#5b2a72',.09),('#4f9a3a',.08),('#c8d84a',.075),('#a62a2a',.08),('#f6efe2',.085)]
def cassa(x,y,z,i,par,inc=.42):
    e=vu((x,y,z),(inc,0,0),1,par);l=LE('cassa','#b98448');W,D,H_=.62,.52,.16
    scat(0,0,0,W,D,.03,l,0,par=e)
    for s in(-1,1):scat(s*W/2,0,H_/2,.03,D,H_,l,.004,par=e);scat(0,s*D/2,H_/2,W,.03,H_,l,.004,par=e)
    c,r=CIB[i%len(CIB)];m=mat('cib'+c,c,.3,0,.6,.14,6);v=mat('fgl','#4c9138',.5)
    nx=int(W/(r*1.9));ny=int(D/(r*1.9))
    for a in range(nx):
        for b in range(ny):
            px=(a+.5)/nx*W-W/2+random.uniform(-.01,.01);py=(b+.5)/ny*D-D/2;sfera(r*random.uniform(.9,1.06),(px*.94,py*.92,H_*.72+random.uniform(0,.05)+.05*math.cos(px*4)),m,e,(1,1,1.5 if c=='#5b2a72' else .92))
            if r>.074 and random.random()<.4:tubo([(px*.94,py*.92,H_*.72+r),(px*.94+.01,py*.92,H_*.72+r+.05)],.008,v,e)
def banco(x,y,z,col,seme,par=None,L=2.3,rot=0):
    random.seed(seme);e=vu((x,y,z),(0,0,rot),1,par);l=LE();d=LE('legnoS','#6a4122')
    for a in(-1,1):
        for b in(-.42,.42):scat(a*(L/2-.06),b,1.16 if b>0 else 1.08,.07,.07,2.32 if b>0 else 2.16,d,.01,par=e)
    scat(0,.05,.5,L,.8,.06,l,.01,par=e)
    for i in range(int(L/.2)):scat(-L/2+.1+i*.2,-.38,.28,.17,.03,.48,l,.006,par=e)
    n=3 if L<2.2 else 4
    for r in range(2):
        for i in range(n):cassa((i-(n-1)/2)*(L/n)*.985,-.16+r*.44,.62+r*.24,seme*3+i+r*3,e)
    # la tenda a righe, con le punte
    k=max(8,int(L/.2));w=(L+.3)/k;A=mat('t'+col,col,.75,0,0,.08,8);B=mat('tb','#f5ecda',.75,0,0,.06,8)
    for i in range(k):
        m=A if i%2==0 else B;x0=-(L+.3)/2+i*w
        N=8;V=[];F=[]
        for j in range(N+1):
            t=j/N;yy=.55-1.45*t;zz=2.42-.5*t-.1*math.sin(math.pi*t)*-.6;V+=[(x0,yy,zz),(x0+w,yy,zz)]
        for j in range(N):F.append((2*j,2*j+1,2*j+3,2*j+2))
        b0=len(V);q=8;yy=-.905;V+=[(x0,yy,1.92),(x0+w,yy,1.92)];V+=[(x0+w/2+w/2*math.cos(math.pi*u/q),yy-.01,1.79-.09*math.sin(math.pi*u/q)) for u in range(q+1)];F.append(tuple([b0]+[b0+1]+[b0+2+u for u in range(q+1)]))
        me=bpy.data.meshes.new('t');me.from_pydata(V,[],F);me.update();o=ob(me,m,par=e);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.02
def bandierine(x0,x1,y,z,cal=.35,n=18,sm=.2):
    P=['#d5402b','#f0b441','#2f7f6a','#6a3aa0','#f5ecda'];pt=lambda t:(x0+(x1-x0)*t,y,z-cal*4*t*(1-t));tubo([pt(i/8) for i in range(9)],.012,mat('filo','#e8dcc0',.8))
    for i in range(n):
        a=pt((i+.12)/n);b=pt((i+.88)/n);c=P[i%5];me=bpy.data.meshes.new('b');me.from_pydata([a,b,((a[0]+b[0])/2,y-.03,(a[2]+b[2])/2-sm*1.35)],[],[(0,1,2)]);me.update();o=ob(me,mat('ba'+c,c,.7),sm=False);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.008
def casaF(x,w,h,col,seme,y=4.2):
    random.seed(seme);m=mat('mu'+col,col,.85,0,0,.12,2.5,.1);W=MW();scat(x,y+.5,h/2,w,1,h,m);scat(x,y-.08,h-.1,w+.1,.25,.2,W,.02);scat(x,y-.03,h-.45,w,.12,.08,W,.01);scat(x,y-.03,.2,w,.1,.4,mat('zoc','#b9a893',.8))
    n=3
    for i in range(n):
        xx=x+(i-(n-1)/2)*w/n
        for zz,hh in((0.4,2.3),(3.55,1.75)):
            if zz+hh>h-.6:continue
            o=corn(.78,hh,.11,y-.1,y+.02,W,.012);o.location=(xx,0,zz);me=bpy.data.meshes.new('v');me.from_pydata([(a,y-.02,b) for a,b in arcoP(.78,hh)],[],[tuple(range(31))]);me.update();o=ob(me,mat('vet','#33475c',.1,0,1),(xx,0,zz),sm=False)
            for s in(-1,1):scat(xx+s*.61,y-.08,zz+hh/2-.08,.36,.05,hh-.2,VE(),.01);[scat(xx+s*.61,y-.115,zz+.2+q*.14,.28,.03,.05,mat('per2','#2a5c49',.5),0) for q in range(int((hh-.4)/.14))]
            scat(xx,y-.05,zz+hh*.45,.78,.03,.04,W);scat(xx,y-.05,zz+hh/2,.04,.03,hh,W)
    # balcone di ferro
    f=mat('ferro','#1c1d24',.45,.6);scat(x,y-.6,3.35,w-.1,1.2,.1,W,.01);scat(x,y-1.15,4.35,w-.1,.05,.05,f);scat(x,y-1.15,3.5,w-.1,.04,.04,f)
    for i in range(int(w/.16)):
        xx=x-w/2+.1+i*.16;scat(xx,y-1.15,3.9,.02,.02,.9,f)
        if i%2:tubo([(xx-.07,y-1.15,3.62),(xx+.06,y-1.15,3.8),(xx-.06,y-1.15,4.02),(xx+.07,y-1.15,4.2)],.011,f)
    for s in(-1,1):scat(x+s*(w/2-.12),y-1.12,1.7,.07,.07,3.4,f)
    for i in range(3):
        xx=x+(i-1)*w/3.2;sfera(.2,(xx,y-1.1,2.85),mat('fel','#3b8048',.7,0,0,.5,14,1),None,(1,1,.8));random.seed(i)
        for q in range(9):a=random.random()*6.28;foglia(.42,.06,mat('fel2','#4f9a52',.6),None,(xx,y-1.1,2.85),(-.4,0,a),arr=.9);tubo([(xx,y-1.1,3.0),(xx,y-1.1,3.35)],.008,f)
def strada(mer,notte=False):
    reset();casaF(-4.3,4.2,6.9,'#e3b04b',1);casaF(0,4.2,6.6,'#d98668',2);casaF(4.3,4.2,7.1,'#7fae9a',3)
    scat(0,2.2,-.02,20,4,.2,mat('marc','#b5a895',.9,0,0,.12,5,.2));random.seed(1);pi=[mat('ci%d'%i,c,.8,0,.1,.2,6,.3) for i,c in enumerate(('#6d6673','#5f5966','#7a7280','#686070'))]
    for r in range(26):
        for c in range(-34,35):scat(c*.27+(r%2)*.135,.05-r*.2,-.1,.25,.18,.12,pi[random.randrange(4)],.025)
    if mer:
        banco(-2.75,.9,.08,'#c8402c',1);banco(0,1.15,.08,'#2f7f6a',2);banco(2.75,.9,.08,'#d9942c',4);bandierine(-5.5,0,1.9,4.55,.5,20,.24);bandierine(0,5.5,1.9,4.55,.5,20,.24);bandierine(-4.6,4.6,.2,3.75,.55,30,.2)
        for x,y in((-1.4,.1),(1.42,.15)):
            e=vu((x,y,0));b=LE('barile','#7a4a26');giro(liscia([(0,0),(.26,0),(.32,.3),(.27,.6),(.25,.6),(.25,.52),(0,.52)],8),b,par=e);random.seed(int(x*10))
            for i in range(26):sfera(.065,(random.uniform(-.2,.2),random.uniform(-.17,.17),.57+random.uniform(0,.07)),mat('lime' if x<0 else 'coc','#8fbf3a' if x<0 else '#6b4326',.5,0,.3,.2,12),e)
    if notte:
        mondo('#1a2550',.55)
        for x in(-4.6,-1.6,1.6,4.6):luce((x,2.6,2.9),(x,3.6,1.2),.3,26,'#ffb45a');luce((x,2.6,2.9),(x,.5,0),.3,24,'#ffb45a')
        luce((-6,-6,9),(0,2,2),4,160,'#7f9aff')
    else:
        mondo('#9fc4ee',.75);s=bpy.data.lights.new('s','SUN');s.energy=3.4;s.angle=.03;s.color=(1,.84,.62);o=bpy.data.objects.new('s',s);C.objects.link(o);o.rotation_euler=(math.radians(48),0,math.radians(-38))
    camera((0,-9.5,2.0),(0,2,2.15),40)
if __name__=='__main__':
    for a in sys.argv[1:]:
        if a.startswith('f'):finestra(math.radians(float(a[1:])));rendi(f'./out/f-{a[1:]}.png',560,780,48)
        if a=='mer':strada(1);rendi('./out/mercato.png',1500,1000,40)
        if a=='gio':strada(0);rendi('./out/strada.png',1500,1000,40)
        if a=='not':strada(0,True);rendi('./out/notte.png',1500,1000,48)
        if a=='casa':
            reset();banco(-4.35,0,0,'#c8402c',1,L=2.1);banco(4.35,0,0,'#2f7f6a',4,L=2.1);bandierine(-3.35,-1.75,1.3,3.2,.18,8,.17);bandierine(-1.75,1.75,1.3,3.2,.3,17,.17);bandierine(1.75,3.35,1.3,3.2,.18,8,.17)
            mondo('#b9c6e2',.7);s=bpy.data.lights.new('s','SUN');s.energy=3;s.angle=.05;s.color=(1,.86,.68);o=bpy.data.objects.new('s',s);C.objects.link(o);o.rotation_euler=(math.radians(50),0,math.radians(-32))
            camera((0,-22,2.6),(0,0,1.7),70);rendi('./out/casamer.png',1500,928,48)

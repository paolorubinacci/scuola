"""La casa nel giorno del mercato: casa_larga.py più carretti e bandierine, nella stessa scena. python3 casa_mercato.py OUT larghezza campioni"""
import sys
from lib import REPO
G='''
import random as _R
def st(n,c,ru=.8,**k):
    if n not in M:M[n]=mat(n,c,ru,**k)
    return M[n]
def vuo(loc,rot=(0,0,0),k=1,par=None):
    e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=loc;e.rotation_euler=rot;e.scale=(k,)*3;e.parent=par;return e
_SF={}
def pal(r,loc,m,par,k=(1,1,1),rot=(0,0,0)):
    if m.name not in _SF:
        n=22;P=[(math.sin(math.pi*i/11),-math.cos(math.pi*i/11)) for i in range(12)];me=bpy.data.meshes.new('sf');me.from_pydata([(p*math.cos(2*math.pi*q/n),p*math.sin(2*math.pi*q/n),z) for p,z in P for q in range(n)],[],[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for i in range(11) for q in range(n)]);me.update();me.materials.append(m)
        for p in me.polygons:p.use_smooth=True
        _SF[m.name]=me
    o=bpy.data.objects.new('sf',_SF[m.name]);C.objects.link(o);o.location=loc;o.scale=tuple(r*q for q in k);o.rotation_euler=rot;o.parent=par;return o
st('asse','#8a5a34',.62,noise=.25,scale=7,bump=.2);st('assesc','#5a3420',.55,noise=.25,scale=6,coat=.2);st('paglia','#d8b56a',.9,noise=.3,scale=30)
# --- bandierine di stoffa: orlo, piega e peso veri
BCOL=['#5a2f86','#1f6b4a','#d9a13a','#efe2c4','#a5402b']
def bandierine(P,L,n=None,passo=None,seme=1):
    """P: due capi (x,y,z); L: altezza del triangolo. Il filo fa la sua curva, ogni bandierina si gonfia un poco"""
    rr=_R.Random(seme);a,b=Vector(P[0]),Vector(P[1]);cal=P[2];d=(b-a).length;n=n or int(d/(passo or L*.95));pt=lambda t:a+(b-a)*t-Vector((0,0,cal*4*t*(1-t)))
    curva([tuple(pt(i/40)) for i in range(41)],st('corda','#d8c7a0',.9),.0075)
    for i in range(n):
        t0=(i+.09)/n;t1=(i+.91)/n;A_=pt(t0);B_=pt(t1);w=(B_-A_).length;u=(B_-A_).normalized();c=BCOL[i%5];m=st('ban'+c,c,.88,noise=.1,scale=14,bump=.12);or_=st('orlo','#e3b765',.5)
        ro=rr.uniform(-.09,.09);gi=rr.uniform(.05,.13)*rr.choice((-1,1));N=8;V=[];F=[];VO=[]
        for r in range(N+1):
            q=r/N;hw=w/2*(1-q)
            for k in range(N+1):
                s=k/N*2-1;x=s*hw;y=-gi*L*math.sin(q*2.4)*(1-.5*s*s)-.014*math.sin(s*5+i)*q;z=-L*q*(1-.03*s*s)
                p=A_+u*(w/2)+u*(x+ro*L*q)+Vector((0,y,z));V.append(tuple(p))
        for r in range(N):
            for k in range(N):h=r*(N+1)+k;F.append((h,h+1,h+N+2,h+N+1))
        me=bpy.data.meshes.new('ban');me.from_pydata(V,[],F);me.update();o=ob('ban',me,m);[setattr(p,'use_smooth',True) for p in me.polygons];z=o.modifiers.new('s','SOLIDIFY');z.thickness=.006
        curva([[V[r*(N+1)] for r in range(N+1)]+[V[r*(N+1)+N] for r in range(N,-1,-1)]],or_,.0065*max(1,L/.25))
        curva([tuple(A_),tuple(B_)],m,.014)
# --- cassette di frutta e verdura
def cassetta(x,y,z,w,d,tipo,par,inc=.36,seme=0):
    rr=_R.Random(seme);e=vuo((x,y,z),(inc,0,0),1,par);h=.1;l=M['asse']
    box(-w/2,w/2,-d/2,d/2,0,.014,l,.003,e)
    for s in(-1,1):
        for zz in(.018,.066):box(-w/2,w/2,s*d/2-.007,s*d/2+.007,zz,zz+.04,l,.003,e)
        box(s*w/2-.008,s*w/2+.008,-d/2,d/2,.018,.106,l,.003,e)
    box(-w/2+.01,w/2-.01,-d/2+.01,d/2-.01,.014,.06,M['paglia'],0,e)
    T=dict(pom=('#c22a1c',.043,(1,1,.86)),lim=('#e8bc35',.04,(1.25,.9,.9)),mela=('#8fae3a',.042,(1,1,.95)),mel=('#46225e',.045,(.85,.85,1.75)),ara=('#d9771f',.045,(1,1,1)),coc=('#5c3a22',.062,(1,1,1.05)),pep=('#b3301d',.03,(.62,.62,2.4)),okr=('#4c8a3a',.026,(.7,.7,2.8)),cip=('#b98a4a',.045,(1,1,.9)),agl=('#ece2cd',.036,(1,1,.85)),ver=('#3f7d3a',.0,(1,1,1)))
    c,r,k=T[tipo]
    if tipo=='ver':
        for i in range(3):
            for j in range(2):
                q=vuo((-w/2+w*(i+.5)/3,-d/2+d*(j+.5)/2,.1),(rr.uniform(-.2,.2),0,rr.uniform(0,6)),1,e);g=st('lat','#5d9a45',.6,noise=.35,scale=18);g2=st('lat2','#8fbf5c',.6,noise=.25,scale=14)
                for R_,n,m,cu in((.075,9,g,.5),(.05,7,g2,1.0),(.028,5,g2,1.35)):
                    for a in range(n):
                        an=2*math.pi*a/n+R_*30;V=[];F=[]
                        for u in range(6):
                            t=u/5
                            for v in range(5):
                                s=v/4*2-1;wd=.5*R_*math.sin(math.pi*min(1,t*.85+.12))*(1+.12*math.sin(v*3+u*2));rad=R_*1.25*math.sin(t*1.3)*(1.15-cu*.35);zz=R_*1.5*t*cu*.75+.01*math.cos(s*7+u)*t;V.append((rad*math.cos(an)-s*wd*math.sin(an),rad*math.sin(an)+s*wd*math.cos(an),zz))
                        for u in range(5):
                            for v in range(4):h_=u*5+v;F.append((h_,h_+1,h_+6,h_+5))
                        me=bpy.data.meshes.new('fo');me.from_pydata(V,[],F);me.update();ob('fo',me,m,q);[setattr(p,'use_smooth',True) for p in me.polygons]
        return
    m=st('fr_'+tipo,c,.32 if tipo!='coc' else .9,noise=.16,scale=5 if tipo!='coc' else 40,coat=.35 if tipo not in('coc','cip') else 0,bump=.0 if tipo!='coc' else .8);g=st('picc','#4b7a34',.7)
    lun=k[2]>1.5;ps=r*1.9*(k[0] if not lun else k[0]);py=r*1.9*(k[1] if not lun else k[2]*.55);nx=max(2,int((w-.03)/ps));ny=max(2,int((d-.03)/py))
    for st_ in range(2):
        for i in range(nx-st_):
            for j in range(ny-st_):
                X=(i+.5+st_*.5)/nx*(w-.03)-(w-.03)/2;Y=(j+.5+st_*.5)/ny*(d-.03)-(d-.03)/2;s=rr.uniform(.9,1.08);Z=.075+st_*r*1.25*(k[2] if not lun else k[0])+rr.uniform(0,.008)
                pal(r*s,(X+rr.uniform(-.004,.004),Y,Z),m,e,k,((math.pi/2-.25 if lun else rr.uniform(-.4,.4)),rr.uniform(-.3,.3),rr.uniform(-.25,.25)))
                if tipo in('pom','mel','ara') and rr.random()<.45:pal(.012,(X,Y-(.0 if not lun else r*1.5),Z+r*.85),g,e,(1.4,1.4,.5))
def ruota(x,y,z,R,par,rag=10):
    e=vuo((x,y,z),(0,0,0),1,par);m=M['assesc'];c=lambda R_,n=48:[(R_*math.cos(2*math.pi*i/n),0,R_*math.sin(2*math.pi*i/n)) for i in range(n)]
    curva([c(R)],m,.026,True,e,3);curva([c(R+.024)],M['ferro'],.011,True,e,2)
    for i in range(rag):a=2*math.pi*i/rag;curva([(0,0,0),(R*math.cos(a),0,R*math.sin(a))],m,.013,par=e)
    cil(0,0,0,.055,.11,m,'y',32,.008,par=e);cil(0,-.058,0,.03,.03,M['ottone'],'y',24,.004,par=e)
def carretto(x,y,rot,c1,frutta,seme):
    """1,75 m di larghezza, piano a 75 cm, tenda a 1,95: misure di un carretto vero accanto a una porta di 2,3 m"""
    e=vuo((x,y,-.12),(0,0,rot),.93);A='asse';L=1.62;W_=.78;leg=st('leg'+c1,c1,.42,noise=.12,scale=5,coat=.45);cre=M['crema'];z0=.5
    # cassa dipinta, con cornice d'oro e pannelli
    box(-L/2,L/2,-W_/2,W_/2,z0,z0+.27,leg,.012,e)
    for k in range(3):
        a=-L/2+.05+k*(L-.1)/3+.02;b=a+(L-.1)/3-.04
        for p in((a,b,z0+.045,z0+.055),(a,b,z0+.215,z0+.225),(a,a+.01,z0+.045,z0+.225),(b-.01,b,z0+.045,z0+.225)):box(p[0],p[1],-W_/2-.008,-W_/2+.002,p[2],p[3],M['oro'],.002,e)
    box(-L/2-.035,L/2+.035,-W_/2-.04,W_/2+.03,z0+.27,z0+.305,M['assesc'],.01,e);box(-L/2-.02,L/2+.02,-W_/2-.02,W_/2+.02,z0-.035,z0,M['assesc'],.01,e)
    # ruote, puntelli, stanghe
    for s in(-1,1):ruota(s*.46,-W_/2-.075,.4,.36,e);ruota(s*.46,W_/2+.05,.4,.36,e)
    for s in(-1,1):box(s*(L/2-.06)-.025,s*(L/2-.06)+.025,-W_/2+.03,-W_/2+.08,.0,z0,M['assesc'],.008,e)
    # gradini di cassette
    n=4;w=(L-.02)/n
    for r_ in range(2):
        yy=-.19+r_*.37;zz=z0+.315+r_*.2
        if r_:box(-L/2+.02,L/2-.02,yy-.17,yy+.19,z0+.3,zz-.02,M['asse'],.006,e)
        for i in range(n):cassetta(-L/2+w*(i+.5)+.01,yy,zz,w-.025,.35,frutta[r_*n+i],e,.3,seme*10+r_*n+i)
    # montanti torniti
    for s in(-1,1):
        for yy,h in((-W_/2+.04,1.72),(W_/2-.04,1.9)):
            cil(s*(L/2-.035),yy,(z0+.3+h)/2,.019,h-z0-.3,cre,seg=24,bev=0,par=e)
            for q in(.12,.5,.88):cil(s*(L/2-.035),yy,z0+.3+(h-z0-.3)*q,.028,.028,M['oro'],seg=24,bev=.006,par=e)
    # tenda: tela tesa, strisce cucite, mantovana smerlata con l'orlo
    k=13;LL=L+.26;ws=LL/k;ta=st('tel'+c1,c1,.85,noise=.08,scale=12,bump=.1);tb=st('telc','#f0e5cc',.85,noise=.06,scale=12,bump=.1)
    for i in range(k):
        m=ta if i%2==0 else tb;xa=-LL/2+i*ws;V=[];F=[];N=12;Mx=4
        for j in range(N+1):
            t=j/N;yy=.46-1.02*t;zz=1.96-.03*t-.27*t*t+.0
            for q in range(Mx+1):V.append((xa+ws*q/Mx,yy,zz-.012*math.sin(math.pi*q/Mx)*math.sin(math.pi*t)))
        b0=len(V);J=7
        for j in range(1,J+1):
            t=j/J
            for q in range(Mx+1):
                s=q/Mx*2-1;V.append((xa+ws*q/Mx,-.56-.02*math.sin(t*3)-.012*math.sin(i*1.7+t*2)*t,1.66-t*(.105+.055*math.sqrt(max(0,1-s*s)))))
        for j in range(N+J):
            for q in range(Mx):h_=j*(Mx+1)+q;F.append((h_,h_+1,h_+Mx+2,h_+Mx+1))
        me=bpy.data.meshes.new('ten');me.from_pydata(V,[],F);me.update();o=ob('ten',me,m,e);[setattr(p,'use_smooth',True) for p in me.polygons];z=o.modifiers.new('s','SOLIDIFY');z.thickness=.008
        curva([V[(N+J)*(Mx+1)+q] for q in range(Mx+1)],M['oro'],.007,par=e)
    curva([(-LL/2,-.56,1.665),(LL/2,-.56,1.665)],M['oro'],.009,par=e);curva([(-LL/2,.46,1.965),(LL/2,.46,1.965)],cre,.016,par=e)
    # bilancia appesa e cartellino
    X=L/2-.36;curva([(X,-.3,1.72),(X,-.3,1.42)],M['ottone'],.006,par=e);cil(X,-.3,1.4,.062,.03,M['ottone'],'y',40,.006,par=e);cil(X,-.318,1.4,.05,.006,cre,'y',40,0,par=e)
    for a in range(3):q=a*2.09;curva([(X,-.3,1.34),(X+.09*math.cos(q),-.3+.09*math.sin(q),1.2)],M['ottone'],.003,par=e)
    cil(X,-.3,1.19,.1,.025,M['ottone'],seg=40,bev=.004,par=e,r2=.1)
carretto(-3.42,-4.62,.2,'#7a2417',['pom','lim','okr','mel','ver','ara','agl','pep'],1);carretto(3.42,-4.62,-.2,'#17594f',['coc','mela','pom','cip','lim','ver','ara','mel'],2)
# le bandierine: grandi nel cielo, piccole sotto il balcone. Mai sopra insegne e ritratti
for v in(-1,1):bandierine(((v*2.3,-.32,6.42),(v*7.22,.02,5.02),.3),.34,passo=.33,seme=3+v)
for a,b,cc in((-4.35,-3.75,.02),(-3.75,-2.33,.05),(-2.33,0,.06),(0,2.33,.06),(2.33,3.75,.05),(3.75,4.35,.02)):bandierine(((a,-.93,3.1),(b,-.93,3.1),cc),.15,passo=.165,seme=int(a*10))
'''
s=open(REPO+'/tools/scene/casa_larga.py').read()
a="s=s[:i]+ALI+s[i:]";assert s.count(a)==1
s=s.replace(a,"s=s[:i]+ALI+GG+s[i:]");
import os
if os.environ.get('VF'):
    CAM='''
_mu=mat('muro2','#c89a55',.85,noise=.16,bump=.35,scale=1.3)
for o in C.objects:
    if o.type in('MESH','CURVE'):
        for q in range(len(o.data.materials)):
            if o.data.materials[q]==M['muro']:o.data.materials[q]=_mu
cam.location=(-3.3,-11.7,1.62);c.lens=36*7.1/3.0;c.shift_y=0;S.render.resolution_x=RW;S.render.resolution_y=round(RW*4/3)
'''
    if os.environ['VF']!='mercato':G=G.replace("carretto(-3.42","if 0:carretto(-3.42").replace("carretto(3.42","\nif 0:carretto(3.42").replace("for v in(-1,1):bandierine(","for v in():bandierine(").replace("for a,b,cc in((","for a,b,cc in()and((")
    s=s.replace("s=s[:i]+ALI+GG+s[i:]","s=s[:i]+ALI+GG+s[i:];s=s.replace('bpy.context.view_layer.update()\\ndef qq(p)',CAM+'bpy.context.view_layer.update()\\ndef qq(p)')")
    CAMG=CAM
else:CAMG=''
exec(compile(s,'cl','exec'),{'GG':G,'CAM':CAMG,'__name__':'__main__'})

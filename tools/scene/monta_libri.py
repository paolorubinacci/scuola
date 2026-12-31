from PIL import Image,ImageFilter
import numpy as np,sys,os
G='/home/claude/w/gr/out/L-';np.random.seed(1)
def lap(A,x0,x1,y0,y1,k=6,it=1500,basso=False):
    """parete liscia ricostruita dai bordi: sopra, a sinistra e a destra (sotto libero, o fisso se basso)"""
    m=8;W=max(4,(x1-x0)//k);H=max(4,(y1-y0)//k);xs=np.linspace(x0,x1-1,W).astype(int);ys=np.linspace(y0,y1-1,H).astype(int)
    T=np.stack([A[max(0,y0-m):max(1,y0),max(0,x-3):x+4].mean((0,1)) if y0>0 else A[0,x] for x in xs]);R=np.stack([A[max(0,y-3):y+4,x1:x1+m].mean((0,1)) for y in ys])
    L=np.stack([A[max(0,y-3):y+4,x0-m:x0].mean((0,1)) for y in ys]) if x0>=m else None
    B=np.stack([A[y1:y1+4,max(0,x-3):x+4].mean((0,1)) for x in xs]) if basso else None
    U=np.zeros((H+2,W+2,3));U[1:-1,1:-1]=T.mean(0)
    for _ in range(it):
        U[0,1:-1]=T;U[1:-1,-1]=R;U[1:-1,0]=L if L is not None else U[1:-1,1];U[-1,1:-1]=B if basso else U[-2,1:-1];U[1:-1,1:-1]=(U[:-2,1:-1]+U[2:,1:-1]+U[1:-1,:-2]+U[1:-1,2:])/4
    o=np.stack([np.asarray(Image.fromarray(U[1:-1,1:-1,c].astype('float32')).resize((x1-x0,y1-y0),3)) for c in range(3)],-1);A[y0:y1,x0:x1]=o+np.random.normal(0,.9,(y1-y0,x1-x0,1))
def scuro(A,x0,x1,y0,y1,f=(9,5,15)):
    t=np.clip(np.linspace(0,1.6,y1-y0),0,1)[:,None,None];r=A[y0:y0+2,x0:x1].mean(0)[None];A[y0:y1,x0:x1]=r*(1-t)+np.array(f)*t+np.random.normal(0,.6,(y1-y0,x1-x0,1))
def posa(A,L,x0,x1,y0,y1,g,om=.5,parete=True,om_su=0.,gam=1.):
    """libri e oggetti nel riquadro: ombra sulla parete, poi le figure, con la luce della stanza"""
    L=np.roll(L,3,0);P=np.zeros_like(L);P[y0:y1,x0:x1]=L[y0:y1,x0:x1];a=P[...,3:]/255
    if parete:
        s=np.asarray(Image.fromarray((np.roll(a[...,0],(7,9),(0,1))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(9))).astype(float)/255*om;s[y1:]=0;s[:,:max(0,x0-30)]=0;A*=1-s[...,None]
    c=(P[...,:3]/255)**gam*255*np.array(g)
    if om_su:
        t=np.zeros(L.shape[0]);t[y0:y1]=np.linspace(1-om_su,1,y1-y0);c*=t[:,None,None]
    # contatto: il fondo dei libri e' piu' scuro
    h=np.zeros(L.shape[0]);h[max(0,y1-7):y1]=np.linspace(0,.35,min(7,y1));c*=1-h[:,None,None]
    A[:]=A*(1-a)+c*a
def apri(k):return np.asarray(Image.open('/tmp/gr/'+k+'.webp').convert('RGB')).astype(float)
def fig(k):return np.asarray(Image.open(G+k+'.png').convert('RGBA')).astype(float)
def salva(A,n):Image.fromarray(np.clip(A,0,255).astype('uint8')).save('/tmp/gr/'+n+'.webp',quality=88,method=6)
def diario():
    A=apri('diario4');L=fig('diario4');lap(A,745,1625,398,515);posa(A,L,755,1605,390,515,(1.72,1.6,1.5),.55,gam=.92)
    for i,(t,b) in enumerate(((600,749),(762,905),(918,1060),(1074,1216),(1230,1370))):
        x0,x1=1885,2322;k=1.45-.17*i;scuro(A,x0,x1,t+4,b);posa(A,L,x0,x1,t+4,b,(k*1.05,k*.95,k*.95),0,False,.35,.92)
    salva(A,'diario5')
def diariov():
    A=apri('diario4-v');L=fig('diario4-v');lap(A,412,1352,672,830);posa(A,L,420,1345,672,830,(1.6,1.5,1.42),.55,gam=.92);lap(A,412,1352,935,1091);posa(A,L,420,1345,935,1091,(1.72,1.6,1.5),.55,gam=.92)
    for i,(t,b) in enumerate(((1378,1526),(1538,1670),(1682,1815),(1827,1959),(1972,2104))):
        x0,x1=1542,1768;k=1.35-.13*i;scuro(A,x0,x1,t,b);posa(A,L,x0,x1,t,b,(k*1.05,k*.95,k*.95),0,False,.35,.92)
    salva(A,'diario5-v')
def locale():
    A=apri('locale3');L=fig('locale3')
    for y,J in((681,((212,260),(271,321),(330,381))),(836,((286,336),(342,389)))):
        for a,b in J:
            q=np.linspace(0,1,b-a)[None,:,None];A[y:y+13,a:b]=A[y:y+13,a-5:a].mean(1)[:,None]*(1-q)+A[y:y+13,b:b+4].mean(1)[:,None]*q
        S_=A[y+13:y+52,96:200];n=356-205;ix=np.abs((np.arange(n)+104)%208-104).clip(0,103).astype(int);ix=103-ix;A[y+13:y+52,205:356]=S_[:,ix];A[y+13:y+52,356:398]=A[y+13:y+52,34:76]
    lap(A,0,425,566,681);lap(A,0,425,724,836)
    posa(A,L,0,420,560,681,(.86,.84,.92),.5,gam=.95);posa(A,L,0,420,715,836,(.86,.84,.92),.5,gam=.95);salva(A,'locale4')
def oggi(k,n,R,g):
    A=apri(k);L=fig(k)
    for x0,x1,t,b in R:scuro(A,x0,x1,t,b,(6,4,10));posa(A,L,x0,x1,t,b,g,0,False,.3)
    salva(A,n)
if __name__=='__main__':
    for z in sys.argv[1:]:
        if z=='d':diario()
        if z=='dv':diariov()
        if z=='l':locale()
        if z=='o':oggi('larga3','larga4',((144,318,1189,1293),(331,504,1189,1293),(144,318,1312,1405),(331,504,1312,1405)),(.74,.68,.72))
        if z=='ov':oggi('verticale2','verticale3',((0,83,1941,2037),(94,255,1941,2037),(0,83,2050,2141),(94,255,2050,2141)),(.72,.66,.7))

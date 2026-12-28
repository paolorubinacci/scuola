"""vetrina del Diario nella casa: lampada a sinistra, calamaio con la penna d'oca a destra, come nella stanza"""
import cv2,numpy as np
from PIL import Image,ImageDraw
S=8
con=cv2.imread('../cal/o-con.png').astype(np.float32);al=cv2.imread('../cal/o-solo.png',-1)[...,3].astype(np.float32)/255
ys,xs=np.where(al>.3);bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1);con=con[bb[1]:bb[3],bb[0]:bb[2]];al=al[bb[1]:bb[3],bb[0]:bb[2]]
base=np.where(al[-60:]>.3)[1];bxc=(base.min()+base.max())/2
def masch(W,H,f):
    m=Image.new('L',(W*S,H*S));f(ImageDraw.Draw(m));return np.asarray(m.resize((W,H),Image.BOX)).astype(np.float32)/255
CF={'larga':dict(o=(110,860),s=2.2857,sh=[(511,56),(561,56),(588,114),(483,114)],st=(529,112,541,200),ba=(510,193,560,212),vai=203,pen=(531,214,52),L=474,R=602,Rm=668),
    'alta3':dict(o=(470,1040),s=1.6,sh=[(311,11),(349,11),(366,49),(295,49)],st=(326,48,336,112),ba=(311,109,351,117),vai=93,pen=(322,117,44),L=290,R=None,Rm=None)}
for n,c in CF.items():
    for l in('notte','tramonto','mattino','pomeriggio'):
        a=cv2.imread(f'{n}-{l}.webp',-1).astype(np.float32);ox,oy=c['o'];s=c['s'];X=lambda x:x/s+ox;Y=lambda y:y/s+oy
        W,H=170,110;x0=int(X(c['sh'][3][0]))-20;y0=int(Y(c['sh'][0][1]))-12;q=lambda x,y:((X(x)-x0)*S,(Y(y)-y0)*S)
        def dis(d):d.polygon([q(*p) for p in c['sh']],fill=255);d.rectangle([q(*c['st'][:2]),q(*c['st'][2:])],fill=255);d.ellipse([q(*c['ba'][:2]),q(*c['ba'][2:])],fill=255)
        W=min(W,a.shape[1]-x0);m=masch(W,H,dis);pz=a[y0:y0+H,x0:x0+W,:3].copy()
        cx=X((c['sh'][0][0]+c['sh'][1][0])/2)
        if n=='alta3':  # la metà destra tocca la cornice: si specchia la sinistra
            for x in range(W):
                sx=2*cx-(x+x0)-x0
                if x+x0>cx and 0<=sx<W-1:i=int(sx);f=sx-i;pz[:,x]=pz[:,i]*(1-f)+pz[:,i+1]*f;m[:,x]=m[:,i]*(1-f)+m[:,i+1]*f
        # via la lampada: ogni riga si ricuce con quello che ha ai lati
        yb=int(Y(c['ba'][3]))+3;xl=int(X(c['L']))
        for y in range(int(Y(c['sh'][0][1]))-3,yb):
            if n=='larga':
                r_=c['Rm'] if l=='mattino' and Y(50)<y<Y(180) else c['R']
                if y>=Y(196):r_=min(r_,604-(y-Y(196))*s*1.15)
                xr=int(X(r_));A=a[y,xl-3:xl+1,:3].mean(0);B=a[y,xr:xr+4,:3].mean(0);t=np.linspace(0,1,xr-xl+1)[:,None];a[y,xl:xr+1,:3]=A*(1-t)+B*t
            else:
                fr=int(X(367.5));A=a[y,xl-3:xl+1,:3].mean(0);a[y,xl:fr+1,:3]=np.where((np.arange(xl,fr+1)>=X(366.6))[:,None],a[y,xl:fr+1,:3],A)
        z=(slice(int(Y(c['sh'][0][1]))-6,int(Y(c['ba'][1]))-3),slice(xl-2,int(X(c['R'] or 362))+2));a[z][...,:3]=cv2.GaussianBlur(a[z][...,:3],(0,0),2.2)
        # la lampada al posto nuovo, col suo alone sul muro
        dx=X(c['vai'])-cx;yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]] if 0 else np.ogrid[0:a.shape[0],0:a.shape[1]]
        g=np.exp(-(((xx-X(c['vai']))/26)**2+((yy-Y(c['sh'][3][1])-6)/20)**2));g=np.where(yy<Y(c['ba'][1]+1),g,0)[...,None];a[...,:3]+=g*np.array([12,24,14])*(1 if n=='larga' else .8)
        M=np.float32([[1,0,x0+dx],[0,1,y0]]);P=cv2.warpAffine(pz,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR);K=cv2.warpAffine(m,M,(a.shape[1],a.shape[0]))[...,None];a[...,:3]=a[...,:3]*(1-K)+P*K
        # calamaio
        px,py,h=c['pen'];f=h/con.shape[0];w=round(con.shape[1]*f);A_=cv2.resize(al,(w,h),interpolation=cv2.INTER_AREA)[...,None];C_=cv2.resize(con*al[...,None],(w,h),interpolation=cv2.INTER_AREA)
        X0=round(X(px)-bxc*f);Y0=round(Y(py))-h;
        sh=np.exp(-(((xx-X(px))/ (13*h/50))**2+((yy-Y(py)+1)/2.6)**2))[...,None];a[...,:3]*=1-.45*sh
        a[Y0:Y0+h,X0:X0+w,:3]=a[Y0:Y0+h,X0:X0+w,:3]*(1-A_)+C_*(1.06)
        Image.fromarray(cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_BGRA2RGBA)).save(f'n-{n}-{l}.png')
o=Image.new('RGB',(1640,1240))
for i,l in enumerate(('notte','tramonto','mattino','pomeriggio')):
    o.paste(Image.open(f'n-larga-{l}.png').convert('RGB').crop((110,860,460,1070)).resize((800,480),Image.LANCZOS),(i%2*820,i//2*490));o.paste(Image.open(f'n-alta3-{l}.png').convert('RGB').crop((470,1040,720,1190)).resize((400,240),Image.LANCZOS),(i*410,990))
o.save('z.png')

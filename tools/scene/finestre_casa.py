"""Le due finestre al piano terra della casa sempre aperte sulla cucina di Domani, viste da fuori: l'inverso di quello che si vede da dentro (Paolo, 31/12/2026, 08:56)"""
import cv2,numpy as np,sys
from PIL import Image
R=sys.argv[1] if len(sys.argv)>1 else '/home/claude/scuola/';O=sys.argv[2] if len(sys.argv)>2 else R;K=4
D={g:np.asarray(Image.open(R+f'oggi/stanza/domani6{g}.webp').convert('RGB')).astype(np.float32) for g in('','g')}
def opening(a,cx,cy,hw,hh):
    x0,x1,y0,y1=int(cx-hw),int(cx+hw),int(cy-hh),int(cy+hh);p=a[y0:y1,x0:x1,:3].astype(np.float32);g=((p[...,1]>p[...,0]*1.12)&(p[...,1]>=p[...,2]*.9)).astype(np.uint8)
    g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));n,l,s,_=cv2.connectedComponentsWithStats(g);i=1+np.argmax(s[1:,4]);x,y,w,h=s[i,:4];m=(l==i).astype(np.uint8);C,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m[:]=0;cv2.drawContours(m,C,-1,1,-1);return x0+x,y0+y,w,h,m[y:y+h,x:x+w]
def persp(im,q,W,H):
    h,w=im.shape[:2];return cv2.warpPerspective(im,cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(q)),(W,H),flags=cv2.INTER_AREA,borderValue=(0,0,0,0))
def finestra(A,box,sx,luce):
    x,y,w,h,m=box;W,H=w*K,h*K;MM=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),K*.45).clip(0,1)
    MM=np.clip((MM-.5)*2.2+.5,0,1);leaf=cv2.resize(A[y:y+h,x:x+w,:3].astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);a=np.dstack([leaf,MM*255])
    # la stanza, allo specchio e di scorcio: a sinistra della casa c'è la destra di Domani
    d=D['' if luce in('notte','tramonto') else 'g'];S=2360/1200;yy0,yy1=150,770;cw=(yy1-yy0)*w/h*1.06;c0=1022-cw if sx else 178
    r=d[int(yy0*S):int(yy1*S),int(c0*S):int((c0+cw)*S)][:,::-1];k=.06*H
    q=[[0,0],[W,k*1.0],[W,H-k*.7],[0,H]] if sx else [[0,k],[W,0],[W,H],[0,H-k*.7]]
    r=cv2.copyMakeBorder(r,30,30,0,0,cv2.BORDER_REPLICATE);i=persp(np.dstack([r,np.full(r.shape[:2],255,np.float32)]),[[-2,-k],[W+2,k*.1],[W+2,H-k*.1],[-2,H+k*.4]] if sx else [[-2,k*.1],[W+2,-k],[W+2,H+k*.4],[-2,H-k*.1]],W,H)[...,:3]
    i*={'notte':(1.0,.93,.82),'tramonto':(.98,.92,.86),'mattino':(.95,.95,.97),'pomeriggio':(.96,.96,.97)}[luce]
    # ombra del muro sulla stanza: più buio in alto e verso i bordi
    dist=cv2.distanceTransform((MM>.5).astype(np.uint8),cv2.DIST_L2,5);i*=(.55+.45*np.clip(dist/(.1*W),0,1))[...,None];yv=np.linspace(0,1,H)[:,None,None];i*=.82+.18*np.clip(yv*2.2,0,1)
    # vetro in alto: il battente di sotto è alzato
    tono=np.array({'notte':(150,128,118),'tramonto':(214,186,170),'mattino':(226,226,226),'pomeriggio':(236,234,230)}[luce],np.float32);mid=int(H*.5)
    ys=np.arange(H)[:,None];xs=np.arange(W)[None];rf=np.clip(1-np.abs((xs+ys*.55-W*.95)/(.16*W)),0,1)*(ys<mid)*.16;i=i*(1-rf[...,None])+tono*rf[...,None]*1.05
    def barra(x0,x1,y0,y1):
        nonlocal i
        z=np.zeros((H,W),np.float32);z[int(max(0,y0)):int(y1),int(max(0,x0)):int(x1)]=1;om=cv2.GaussianBlur(np.roll(z,(int(.008*H),int(.012*W)),(0,1)),(0,0),.012*W)*.5;i=i*(1-om[...,None]);z=cv2.GaussianBlur(z,(0,0),K*.35);sf=1-.14*np.clip((ys-y0)/max(1,y1-y0),0,1);i=i*(1-z[...,None])+(tono[None,None]*sf[...,None])*z[...,None]
    t=.026*W;barra(W/2-t*.8,W/2+t*.8,0,mid);barra(0,W,H*.27-t*.7,H*.27+t*.7);barra(0,W,mid-t*1.7,mid+t*1.7)
    bo=np.clip(1-dist/(.055*W),0,1)*(ys<mid);bo=(bo>.02).astype(np.float32);bo=cv2.GaussianBlur(bo,(0,0),K*.35);i=i*(1-bo[...,None])+tono*bo[...,None]*.93
    # le due persiane socchiuse, sui loro cardini
    for v in(0,1):
        f=a[:,:W//2] if not v else a[:,W//2:];f=f.copy();lar=.18*W;e=.022*H
        q=[[0,0],[lar,-e*.2],[lar,H+e],[0,H]] if not v else [[W-lar,-e*.2],[W,0],[W,H],[W-lar,H+e]]
        f[...,:3]*=(1.06 if v==(0 if sx else 1) else .8);p=persp(f,q,W,H);al=(p[...,3:4]/255).clip(0,1)
        om=cv2.GaussianBlur(np.roll(al[...,0],int((.05 if not v else -.05)*W),1),(0,0),.03*W)*.55;i=i*(1-om[...,None]);i=i*(1-al)+p[...,:3]*al
    out=cv2.resize(i.clip(0,255),(w,h),interpolation=cv2.INTER_AREA);mm=cv2.resize(MM,(w,h),interpolation=cv2.INTER_AREA)[...,None]
    B=A[y:y+h,x:x+w,:3].astype(np.float32);A[y:y+h,x:x+w,:3]=(B*(1-mm)+out*mm).clip(0,255).astype(np.uint8)
for casa,n2,P in(('larga','larga2',[(705,955,75,130),(1695,955,75,130)]),('alta3','alta4',None)):
    box=None
    for l in('pomeriggio','mattino','tramonto','notte'):
        A=np.asarray(Image.open(R+f'casa/{casa}-{l}.webp').convert('RGBA')).copy();H,W=A.shape[:2]
        if box is None:
            P=P or[(W*.177,H*.6,W*.06,H*.1),(W*.823,H*.6,W*.06,H*.1)];box=[opening(A,*p) for p in P];print(casa,[b[:4] for b in box])
        for b,sx in zip(box,(1,0)):finestra(A,b,sx,l)
        Image.fromarray(A).save(O+f'casa/{n2}-{l}.webp',quality=90,method=5,alpha_quality=95)

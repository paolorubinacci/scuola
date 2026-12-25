"""i disegni della stanza e della sala nei file del sito"""
from PIL import Image,ImageFilter
import numpy as np,os
O='/home/claude/w/site/stanza/';os.makedirs(O,exist_ok=True);L='/home/claude/w/larga/'
def strati(p,k,z):
    z=np.array(Image.open(L+z).convert('RGB')).astype(float)/255
    for i in range(1,6):
        a=np.array(Image.open(L+f'{p}{i}.png').convert('RGB')).astype(float)/255;w=np.clip(1-(1-a)/np.maximum(1-z,.02),0,1)
        Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)).save(O+f'{k}{i}.webp',quality=80,method=5)
def oro(f,box,o):
    b=np.array(Image.open(L+f).convert('RGB')).astype(float)/255
    if box:
        H,W=b.shape[:2];y0,y1,x0,x1=[int(q) for q in(box[0]*H,box[1]*H,box[2]*W,box[3]*W)];t=b[y0:y1,x0:x1];m=np.clip((t[...,0]-t[...,2]*.9-.05)/.12,0,1)*np.clip((t.mean(-1)-.42)/.12,0,1);g=np.array([.86,.64,.33])*np.clip(t.mean(-1)/.8,.55,1.12)[...,None];b[y0:y1,x0:x1]=t*(1-m[...,None])+g*m[...,None]
    Image.fromarray((np.clip(b,0,1)*255).astype('uint8')).save(O+o,quality=86,method=6)
def casa(l,f,k):  # l'oro dell'insegna uguale a quello della casa stretta
    im=Image.open(f).convert('RGBA');W,H=im.size;a=np.array(im).astype(float);r=a[:round(H*.185)];mx=r[...,:3].max(-1);rel=(r[...,0]-r[...,2])/np.maximum(mx,1)
    q=r[...,:3].mean(-1);m=np.clip((rel-.33)/.22,0,1)*(r[...,3]>200)*(q>25);X=np.arange(W)/W;m*=((X>.35)&(X<.65))[None];mu=q[m>.9].mean()
    t=np.array([212,172,100])*k*(np.clip(q/mu,.45,1.35)**.35)[...,None];r[...,:3]=r[...,:3]*(1-m[...,None])+np.clip(t,0,255)*m[...,None]
    Image.fromarray(a.astype('uint8')).save('/home/claude/paolorubinacci/scuola/casa/larga-'+l+'.webp',quality=86,method=6)
if __name__=='__main__':
    import sys
    if 's' in sys.argv[1]:oro('base_s.png',(.12,.21,.4,.6),'larga.webp');strati('l','l','l0.png')
    if 'a' in sys.argv[1]:oro('qb.png',None,'alta.webp');strati('q','a','q0.png')
    K=dict(notte=.95,tramonto=1,mattino=1.03,pomeriggio=1.04)
    for l in K:
        f=L+('tram.png' if l=='tramonto' else l+'/base.png')
        if 'c' in sys.argv[1] and os.path.exists(f):casa(l,f,K[l]);print(l)

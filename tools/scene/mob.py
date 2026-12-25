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
def nuova(l,k):  # la casa verticale (alta/<luce>/base.png)
    global L
    im=Image.open(f'/home/claude/w/alta/{l}/base.png').convert('RGBA');W,H=im.size;a=np.array(im).astype(float);r=a[:round(H*.115)];mx=r[...,:3].max(-1);rel=(r[...,0]-r[...,2])/np.maximum(mx,1)
    q=r[...,:3].mean(-1);m=np.clip((rel-.33)/.22,0,1)*(r[...,3]>200)*(q>25);X=np.arange(W)/W;m*=((X>.33)&(X<.67))[None];mu=q[m>.9].mean()
    t=np.array([212,172,100])*k*(np.clip(q/mu,.45,1.35)**.35)[...,None];r[...,:3]=r[...,:3]*(1-m[...,None])+np.clip(t,0,255)*m[...,None]
    Image.fromarray(a.astype('uint8')).save('/home/claude/paolorubinacci/scuola/casa/alta-'+l+'.webp',quality=84,method=6)
if __name__=='__main__':
    import sys
    if 'n' in sys.argv[1]:
        import json
        for l,k in dict(notte=.95,tramonto=1,mattino=1.03,pomeriggio=1.04).items():
            f=f'/home/claude/w/alta/{l}/base.png'
            if os.path.exists(f):nuova(l,k);print('alta',l)
        f='/home/claude/w/alta/ferro/ferro.png'
        if os.path.exists(f):
            im=Image.open(f);b=im.getbbox();im.crop((0,b[1],im.width,b[3])).save('/home/claude/paolorubinacci/scuola/casa/alta-ferro.webp',quality=88);json.dump({'top':b[1]/im.height*16.5/12.82*100},open('/home/claude/w/alta/ferro.json','w'));print('ferro',b)
    if 'v' in sys.argv[1]:
        L='/home/claude/w/alta/';im=Image.open(L+'base_a.png').convert('RGB');b=np.array(im).astype(float)/255;H,W=b.shape[:2];y0,y1,x0,x1=int(.08*H),int(.155*H),int(.3*W),int(.7*W);t=b[y0:y1,x0:x1]
        m=np.clip((t[...,0]-t[...,2]*.95+.0)/.07,0,1);m=np.array(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype(float)/255;lu=t.mean(-1);mu=np.median(lu[m>.9]);yy=np.linspace(1.1,.86,t.shape[0])[:,None]
        g=np.array([.89,.67,.35])*(np.clip(lu/mu,.5,1.5)**.45*yy)[...,None];b[y0:y1,x0:x1]=t*(1-m[...,None])+g*m[...,None];Image.fromarray((np.clip(b,0,1)*255).astype('uint8')).save(O+'verticale.webp',quality=85,method=6)
        if os.path.exists(L+'p0.png'):strati('p','v','p0.png')
    if 's' in sys.argv[1]:oro('base_s.png',(.12,.21,.4,.6),'larga.webp');strati('l','l','l0.png')
    if 'a' in sys.argv[1]:oro('qb.png',None,'alta.webp');strati('q','a','q0.png')
    K=dict(notte=.95,tramonto=1,mattino=1.03,pomeriggio=1.04)
    for l in K:
        f=L+('tram.png' if l=='tramonto' else l+'/base.png')
        if 'c' in sys.argv[1] and os.path.exists(f):casa(l,f,K[l]);print(l)

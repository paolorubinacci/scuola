from PIL import Image,ImageDraw,ImageFilter
import numpy as np,sys
def nicchia(A,png):
    N=Image.open(png).convert('RGB').resize((2360,1642),3);k=1.967
    # il vano dentro l'arco (misure sull'immagine da 1200)
    P=[(257,601),(257,289)];
    for i in range(41):
        t=i/40;x=257+(943-257)*t;P.append((x,289-84*np.sin(np.pi*t)**.86))
    P+=[(943,289),(943,601)]
    m=Image.new('L',(2360,1642));ImageDraw.Draw(m).polygon([(a*k,b*k) for a,b in P],fill=255);m=m.filter(ImageFilter.GaussianBlur(1.6))
    a=np.asarray(m).astype(float)[...,None]/255;n=np.asarray(N).astype(float)
    # ombra dell'arco sul fondo: sotto l'architrave e ai lati e' piu' scuro
    s=np.asarray(m.filter(ImageFilter.GaussianBlur(26))).astype(float)/255;o=np.clip((s-.45)/.5,0,1)[...,None]*.55+.45;o[1130:]=1
    return A*(1-a)+n*o*a
if __name__=='__main__':
    A=np.asarray(Image.open('/tmp/gr/locale3.webp').convert('RGB')).astype(float);B=nicchia(A,sys.argv[1]);Image.fromarray(np.clip(B,0,255).astype('uint8')).save('/tmp/gr/dom-n.png')

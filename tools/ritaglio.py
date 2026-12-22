"""Ritagli degli spartiti: avvisa se qualcosa tocca il bordo (scritte del rigo vicino o segni tagliati) e dà a tutti lo stesso margine.
python3 tools/ritaglio.py controlla img/x.png.enc …    |    python3 tools/ritaglio.py rifila ingresso.png uscita.png [largo]
«largo» = la larghezza non cambia (partiture con cursore: le posizioni x della mappa restano valide)."""
import sys,os
import cv2,numpy as np
def leggi(f):
    b=open(f,'rb').read()
    if f.endswith('.enc'):
        q=os.path.join(os.path.dirname(os.path.abspath(__file__)),'scuola.py');g={'__file__':q};exec(open(q).read().split('cmd=sys.argv[1]')[0],g);b=g['dec'](b)
    return cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_COLOR)
def bordi(a):
    k=a.min(2)<150;return [n for n,r in (('sopra',k[:2]),('sotto',k[-2:])) if r.any()]
def rifila(a,largo=False):
    k=a.min(2)<190;ys=np.where(k.any(1))[0];xs=np.where(k.any(0))[0];H,W=k.shape;m=round(W*.016)
    y0,y1=ys[0]-m,ys[-1]+1+m;x0,x1=(0,W) if largo else (xs[0]-m,xs[-1]+1+m);p=max(0,-y0,-x0,y1-H,x1-W)
    return cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT,value=(255,)*3)[y0+p:y1+p,x0+p:x1+p]
if __name__=='__main__':
    if sys.argv[1]=='controlla':
        for f in sys.argv[2:]:
            b=bordi(leggi(f));print(f,'tocca il bordo: '+', '.join(b) if b else 'ok')
    else: cv2.imwrite(sys.argv[3],rifila(leggi(sys.argv[2]),'largo' in sys.argv[4:]))

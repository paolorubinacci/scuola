"""Dalle immagini di casa.py (fin/ e fin2/) ai file in casa/: ritagli, fotogrammi delle porte, oro uguale a quello del logo."""
import json
from PIL import Image
O='casa/';import os;os.makedirs(O,exist_ok=True)
P=json.load(open('fin/punti.json'));b=Image.open('fin/base.png').convert('RGB');W,H=b.size
b.save(O+'casa.webp',quality=88,method=6)
f=Image.open('fin/ferro.png').convert('RGBA');bb=f.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox();print(bb,W,H)
f.crop((0,bb[1],W,bb[3])).save(O+'ferro.webp',quality=85,method=6);json.dump({'top':'%.3f'%(100*bb[1]/H)},open('fin/ferro.json','w'))
N=6
for k in(1,2):
    x,y,w,h=P[f'p{k}'];x0,y0,x1,y1=round(x*W/100),round(y*H/100),round((x+w)*W/100),round((y+h)*H/100)
    P[f'p{k}']=[100*x0/W,100*y0/H,100*(x1-x0)/W,100*(y1-y0)/H]
    s=Image.new('RGB',((x1-x0)*N,y1-y0))
    for i in range(N):s.paste(Image.open(f'fin2/apre{i+1}.png').convert('RGB').crop((x0,y0,x1,y1)),(i*(x1-x0),0))
    s.save(O+f'porta{k}.webp',quality=85,method=6)
json.dump(P,open('fin/punti.json','w'));json.dump({'n':N},open('fin/n.json','w'))
print(b.getpixel((W//2,6)),b.getpixel((10,10)),b.getpixel((W//2,H-5)))
# l'oro dell'insegna e della cassa come quello del logo (#d6b06a)
import numpy as np
a=np.array(b).astype(float)
def oro(x0,y0,x1,y1,ell=False):
    r=a[y0:y1,x0:x1];d=r[...,0]-r[...,2];m=np.clip((d-28)/45,0,1)
    if ell:
        yy,xx=np.mgrid[0:y1-y0,0:x1-x0];m=m*((((xx-(x1-x0)/2)/((x1-x0)/2))**2+((yy-(y1-y0)/2)/((y1-y0)/2))**2)<1)
    L=r.mean(-1);mu=L[m>.9].mean();t=np.array([212,172,100])*(np.clip(L/mu,.45,1.35)**.8)[...,None];r[:]=r*(1-m[...,None])+np.clip(t,0,255)*m[...,None]
oro(400,40,1240,225);oro(446,1470,556,1580,True)
b=Image.fromarray(a.astype('uint8'));b.save(O+'casa.webp',quality=88,method=6)
b.crop((400,20,1240,240)).save('ic3.png');b.crop((280,1350,720,1620)).save('ic4.png')

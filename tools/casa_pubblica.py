"""Dalle immagini di casa.py ai file in casa/: v2 = base+ferro, v2a = apre, v2b = alto con ALTO=B. python3 pubb2.py CARTELLA_OUT"""
import json,sys,os,numpy as np
from PIL import Image
O=sys.argv[1]+'/';os.makedirs(O,exist_ok=True)
P=json.load(open('v2/punti.json'));A=Image.open('v2/base.png').convert('RGB');W,H=A.size
def oro(im,y1):
    a=np.array(im).astype(float);r=a[:y1];d=r[...,0]-r[...,2];m=np.clip((d-34)/45,0,1);L=r.mean(-1);mu=L[m>.9].mean()
    t=np.array([212,172,100])*(np.clip(L/mu,.45,1.35)**.35)[...,None];r[:]=r*(1-m[...,None])+np.clip(t,0,255)*m[...,None];return Image.fromarray(a.astype('uint8'))
yo=round(H*.19)
sv=lambda im,n:im.save(O+n,quality=88,method=6)
sv(oro(A,yo),'casa.webp')
if os.path.exists('v2b/fatto'):
    B=Image.open('v2b/alto.png').convert('RGB');y=round(H*.205);C=A.copy();C.paste(B.crop((0,0,W,y)),(0,0));C=oro(C,yo);sv(C,'casaB.webp');print('alto B',C.getpixel((W//2,3)),C.getpixel((5,3)),C.getpixel((W-5,3)))
f=Image.open('v2/ferro.png').convert('RGBA');bb=f.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox();f.crop((0,bb[1],W,bb[3])).save(O+'ferro.webp',quality=85,method=6);json.dump({'top':'%.3f'%(100*bb[1]/H)},open('v2/ferro.json','w'))
for k in(1,2):
    x,y,w,h=P[f'p{k}'];x0,y0,x1,y1=round(x*W/100),round(y*H/100),round((x+w)*W/100),round((y+h)*H/100);P[f'p{k}']=[100*x0/W,100*y0/H,100*(x1-x0)/W,100*(y1-y0)/H]
    s=Image.new('RGB',((x1-x0)*6,y1-y0))
    for i in range(6):s.paste(Image.open(f'v2a/apre{i+1}.png').convert('RGB').crop((x0,y0,x1,y1)),(i*(x1-x0),0))
    s.save(O+f'porta{k}.webp',quality=85,method=6)
json.dump(P,open('v2/punti.json','w'))
print(A.getpixel((W//4,3)),A.getpixel((5,3)))

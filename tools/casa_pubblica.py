"""Dalle immagini di casa.py ai file in casa/. Cartelle: F/<luce>/ con base.png e apre1-6.png (LUCE=<luce> casa.py F/<luce> 1640 48 base ; … 24 apre), v2/ferro.png. python3 casa_pubblica.py CARTELLA_OUT"""
import json,sys,os,numpy as np
from PIL import Image
O=sys.argv[1]+'/';os.makedirs(O,exist_ok=True);LUCI=dict(notte=.95,tramonto=1,mattino=1.03,pomeriggio=1.04)
for l,k in LUCI.items():
    if not os.path.exists(f'F/{l}/b.ok'):continue
    im=Image.open(f'F/{l}/base.png').convert('RGBA');W,H=im.size;a=np.array(im).astype(float);r=a[:round(H*.19)];mx=r[...,:3].max(-1);rel=(r[...,0]-r[...,2])/np.maximum(mx,1)
    L=r[...,:3].mean(-1);m=np.clip((rel-.33)/.22,0,1)*(r[...,3]>200)*(L>25);mu=L[m>.9].mean()  # l'oro dell'insegna uguale a quello del logo
    t=np.array([212,172,100])*k*(np.clip(L/mu,.45,1.35)**.35)[...,None];r[...,:3]=r[...,:3]*(1-m[...,None])+np.clip(t,0,255)*m[...,None]
    Image.fromarray(a.astype('uint8')).save(O+l+'.webp',quality=86,method=6)
    if not os.path.exists(f'F/{l}/a.ok'):continue
    P=json.load(open(f'F/{l}/punti.json'))
    for n in(1,2):
        x,y,w,h=P[f'p{n}'];x0,y0,x1,y1=round(x*W/100),round(y*H/100),round((x+w)*W/100),round((y+h)*H/100)
        s=Image.new('RGB',((x1-x0)*6,y1-y0))
        for i in range(6):s.paste(Image.open(f'F/{l}/apre{i+1}.png').convert('RGB').crop((x0,y0,x1,y1)),(i*(x1-x0),0))
        s.save(O+f'porta{n}-{l}.webp',quality=80,method=6)

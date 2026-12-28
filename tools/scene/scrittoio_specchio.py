"""scambia i due capi dello scrittoio (la scena è simmetrica): lampada a sinistra, capo libero a destra"""
import cv2,numpy as np
for n,cx,r in(('d3',1180,dict(y0=850,y1=1176,e0=(312,905),e1=(329,1145),fuori=600,pen=[((690,975),(752,1112))],pot=(722,1096,768,1146),pan=1160)),('d3v',884,dict(y0=1590,y1=1965,e0=(290,1660),e1=(306,1905),fuori=560,pen=[((425,1745),(492,1893))],pot=(456,1870,502,1908),pan=1950))):
    a=cv2.imread(f'../sh/{n}.png').astype(np.float32);H,W=a.shape[:2];orig=a.copy()
    # togliere la vecchia penna e il vecchio calamaio
    m=np.zeros((H,W),bool)
    if n=='d3':P=[(695,978),(728,1045),(743,1112)];x0,y0,x1,y1=714,1094,772,1150
    else:P=[(432,1752),(461,1812),(478,1884)];x0,y0,x1,y1=452,1864,504,1914
    mm=np.zeros((H,W),np.uint8);cv2.polylines(mm,[np.array(P,np.int32)],False,255,24);cv2.rectangle(mm,(x0,y0),(x1,y1),255,-1);m=mm>0
    for y in np.where(m.any(1))[0]:
        xs=np.where(m[y])[0];l,q=xs[0]-1,xs[-1]+1;A=a[y,l-6:l+1].mean(0);B=a[y,q:q+7].mean(0);t=((np.arange(l+1,q)-l)/(q-l))[:,None];a[y,l+1:q]=A*(1-t)+B*t
    g=cv2.GaussianBlur(a,(0,0),3);k=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)[...,None]
    b=a.copy();ys,xs=np.where(m);zone=(slice(ys.min()-6,ys.max()+6),slice(xs.min()-8,xs.max()+8))
    # sul muro si ammorbidisce, sul piano no (si perderebbe il bordo)
    wall=np.arange(H)[:,None,None]<(1090 if n=='d3' else 1855);a=np.where((k>0)&wall,a*(1-k)+g*k,a)
    # specchio
    s=a[:,::-1] if W==2*cx else None;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);dx=np.abs(xx-(cx-.5));t=np.clip((yy-r['e0'][1])/(r['e1'][1]-r['e0'][1]),0,1.3);bordo=r['e0'][0]+(r['e1'][0]-r['e0'][0])*t
    w=np.clip((dx-bordo-1)/3,0,1)*np.clip((r['fuori']-dx)/90,0,1)*np.clip((yy-r["y0"])/50,0,1)*np.clip((r['y1']-yy)/14,0,1);w=w[...,None]
    # l'alone: il muro specchiato conserva la luce del punto in cui arriva
    out=a*(1-w)+s*w;cv2.imwrite(n+'-s.png',out.clip(0,255).astype(np.uint8))

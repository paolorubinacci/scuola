import cv2,numpy as np
for v,n,q in(('o','d3',(1500,1740,900,1180)),('v','d3v',(1190,1390,1655,1960))):
    a=cv2.imread(n+'-s.png').astype(np.float32);x0,x1,y0,y1=q
    R=lambda f,fl=1:cv2.resize(cv2.imread(f'{v}-{f}.png',fl).astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
    c,s,o=R('con'),R('senza'),R('solo',-1);al=o[...,3:]/255
    z=a[y0:y1,x0:x1];rap=np.clip((c+4)/(s+4),0,1.35);amb=z*rap
    yy,xx=np.mgrid[0:y1-y0,0:x1-x0];f=np.clip(np.minimum.reduce([xx/14,(x1-x0-1-xx)/14,yy/14,(y1-y0-1-yy)/14]),0,1)[...,None]
    a[y0:y1,x0:x1]=z*(1-f)+(amb*(1-al)+c*al)*f;cv2.imwrite(n+'-f.png',a.clip(0,255).astype(np.uint8))

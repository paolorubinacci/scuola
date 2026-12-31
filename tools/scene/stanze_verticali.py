import sys;sys.argv=['x'];sys.path[:0]=['/home/claude/w/gr','/tmp']
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,json
from monta import lap
from giorno import giorno,rosso
WI=[(294,1417,400),(1474,1417,400)]
D='/home/claude/scuola/oggi/stanza/';W,H=1768,2561;im=lambda A:Image.fromarray(np.clip(A,0,255).astype('uint8'));op=lambda f:np.asarray(Image.open(f).convert('RGB')).astype(float)
_s=Image.open('/home/claude/w/r3/out/gs-strada.png').convert('RGBA');_s=_s.crop(_s.getbbox());R=_s.height/_s.width
fw_=400;fh_=round(fw_*R);FX=[94,W-94-fw_];FY=1090
chiara=lambda A:255*np.clip(A/255*1.12,0,1)**.80
def finestre(A):
    Y,X=np.arange(H)[:,None],np.arange(W)[None]
    for i,x in enumerate(FX):
        A*=1+np.exp(-(((X-x-fw_/2)/330)**2+((Y-FY-fh_/2)/330)**2))[...,None]*np.array((.3,.26,.2))
        a=np.asarray((_s if i==0 else _s.transpose(0)).resize((fw_,fh_),3))[...,3]/255.;m=np.zeros((H,W));m[FY+8:FY+8+fh_,x+4:x+4+fw_]=a;A*=(1-.5*cv2.GaussianBlur(m,(0,0),10))[...,None]
# ---------- Oggi
O0=op(D+'verticale4.webp');F=[(314,667,367,476),(700,667,367,476),(1087,667,367,476),(507,1290,367,476),(893,1290,367,476)]
A=O0.copy();met=O0[1788:1840,985:1022].copy();mm=((met[...,0]>met[...,2]*1.45)&(met[...,0]>34)).astype(float);mm=cv2.GaussianBlur(cv2.morphologyEx(mm,cv2.MORPH_CLOSE,np.ones((5,5))),(0,0),.8)[...,None]
lap(A,14,W-14,498,1840-52,8,6000,True)
fw,fh=338,438;Q=[(528,700),(902,700),(528,1290),(902,1290)]
cx=884;yl=508;h_=142;lp=O0[yl:yl+h_,cx-52:cx+52];bg=cv2.GaussianBlur(O0,(0,0),1)[yl:yl+h_,[cx-52,cx+51]].mean(1,keepdims=True);al=np.clip(np.clip((bg.mean(-1)-lp.mean(-1)-1.5)/10,0,1)+np.clip((lp.mean(-1)-bg.mean(-1)-10)/20,0,1),0,1)[...,None]
SRC=[1,2,3,4]
for (x,y),i in zip(Q,SRC):
    X,Y,ww,hh=F[i];p=np.asarray(im(O0[Y:Y+hh,X:X+ww]).resize((fw,fh),3)).astype(float);m=np.zeros((H,W));m[y+10:y+fh+10,x+4:x+fw+4]=1;A*=(1-.5*cv2.GaussianBlur(m,(0,0),10))[...,None];A[y:y+fh,x:x+fw]=p;c=x+fw//2;t=y-159;A[t:t+h_,c-52:c+52]=A[t:t+h_,c-52:c+52]*(1-al)+lp*al
A=chiara(A);B=13
for x,y in Q:p=A[y+B:y+fh-B,x+B:x+fw-B];p*=np.where(p[...,:1]>p[...,2:]*2,.8,1.06);p[:]=np.minimum(p,238)
rosso(A,(Q[0][0]+B,Q[0][1]+B,fw-2*B,fh-2*B));SP=A.copy();U=SP.copy()
for x,y in Q:U[y+B:y+fh-B,x+B:x+fw-B]*=.70
z=np.asarray(Image.open(D+'y2.webp').convert('RGB').resize((W,H),3)).astype(float);VAL=np.ones((H,W,1))
for a,b,c,d in F:VAL[b-4:b+d+6,a-6:a+c+8]=0
for i,(x,y) in enumerate(Q):
    dx,dy=x+fw//2-884,y-667;zz,v=np.roll(z,(dy,dx),(0,1)),np.roll(VAL,(dy,dx),(0,1));l=zz.mean(-1,keepdims=True)/255;m=np.zeros((H,W,1));m[y+B:y+fh-B,x+B:x+fw-B]=1;c=x+fw//2;s=np.zeros((H,W));s[y-165:y-10,c-60:c+60]=1;s=cv2.GaussianBlur(s,(0,0),5)[...,None]
    b=cv2.GaussianBlur(zz*v,(0,0),14)/(cv2.GaussianBlur(v,(0,0),14)[...,None]+.02);g=np.clip((np.arange(H)-(y-420))/90,0,1)*np.clip((y+fh+40-np.arange(H))/160,0,1);zz=(zz*s+b*(1-s))*np.maximum(g[:,None,None],0)
    t=np.clip(1-(np.arange(H)[:,None,None]-y)/fh,0,1)**1.4;L=SP*(1-m)+m*np.minimum(SP*(.72+.24*t),238);q=zz*(1-m);L=255-(255-L)*(255-q)/255
    o=255*np.clip(1-(255-np.clip(L,0,254))/np.maximum(255-U,3),0,1)
    for j,(X_,Y_) in enumerate(Q):
        if j!=i:o[Y_+B:Y_+fh-B,X_+B:X_+fw-B]=0
    im(o).resize((884,1280),3).save(D+f'n{i+1}.webp',quality=82,method=6)
finestre(U);im(U).save(D+'oggi7-v.webp',quality=86,method=6);im(giorno(U,WI,[(x+B,y+B,fw-2*B,fh-2*B) for x,y in Q])).save(D+'oggi7g-v.webp',quality=86,method=6)
f=lambda x,y,w,h:f'left:{x/W*100:.3f}%;top:{y/H*100:.3f}%;width:{w/W*100:.3f}%;height:{h/H*100:.3f}%'
J={'SV4':{f'm{i+1}':f(x+B,y+B,fw-2*B,fh-2*B) for i,(x,y) in enumerate(Q)},'FV':[[round(x/W*100,3),round(FY/H*100,3),round(fw_/W*100,3),round(fh_/H*100,3)] for x in FX]}
# ---------- Domani
O=op('/tmp/gr/locale4-v.webp' if False else D+'locale4-v.webp');A=O.copy();X=np.arange(W)[None,:,None].astype(float)
g=cv2.GaussianBlur(O,(0,0),9);top=g[486:492].mean(0);y0,y1=480,1903
lc=g[y0:y1,248:256].mean(1);rc=g[y0:y1,1514:1522].mean(1);l0=lc[:12].mean(0);r0=rc[:12].mean(0)
t=np.clip((np.arange(W)-262)/(1506-262),0,1)[None,:,None];n=(lc/l0)[:,None]*(1-t)+(rc/r0)[:,None]*t;w=top[None]*n+np.random.normal(0,.9,(y1-y0,W,1));m=np.clip((np.arange(W)-256)/14,0,1)*np.clip((1512-np.arange(W))/14,0,1);m=m[None,:,None]*np.clip(np.arange(y1-y0)/10,0,1)[:,None,None]
A[y0:y1]=A[y0:y1]*(1-m)+w*m
# a sinistra, dietro il tavolo: zoccolo e pannelli come nel resto della parete
P=208;S=A.copy();S[1896:2126,274:482]=O[1896:2126,274-P:482-P]
mk=Image.new('L',(W,H));d=ImageDraw.Draw(mk);d.polygon([(274,1890),(560,1890),(560,1936),(391,1936),(378,2086),(345,2070),(326,2102),(322,2126),(274,2126)],fill=255);mk=np.asarray(mk.filter(ImageFilter.GaussianBlur(1))).astype(float)[...,None]/255
S[1896:2126,482:560]=O[1896:2126,274:275]*0+A[1896:1897,482:560]*0+O[1896:2126,60:138];A=A*(1-mk)+S*mk
# a destra, sopra il piano, la fascia bianca
S=A.copy();S[1896:1912,1200:1500]=O[1896:1912,1520:1521];mk=np.zeros((H,W,1));mk[1896:1908,1200:1496]=1;A=A*(1-mk)+S*mk
A=255*(np.clip(A/255,0,1)**.86)
finestre(A)
N=Image.open('/home/claude/w/gr/out/nicv.png').convert('RGBA').resize((W,H),3);n=np.asarray(N).astype(float)[...,:3]
arc=lambda h,a,b:[(884-h,2140)]+[(884-h*np.cos(np.pi*k/60),a-(a-b)*np.sin(np.pi*k/60)**.92) for k in range(61)]+[(884+h,2140)]
def ma(p,bl):q=Image.new('L',(W,H));ImageDraw.Draw(q).polygon(p,fill=255);return np.asarray(q.filter(ImageFilter.GaussianBlur(bl))).astype(float)/255
M=ma(arc(351,840,590),1);sh=ma([(x+6,y+10) for x,y in arc(351,840,590)],16);
giu=np.clip((np.arange(H)-1914)/8,0,1)[:,None]          # sotto il piano di cottura restano i mobili di prima
fg=np.zeros((H,W));  # libro, tavolo e piano restano davanti
q=Image.new('L',(W,H));d=ImageDraw.Draw(q);d.polygon([(391,1936),(612,1936),(607,2085),(640,2110),(660,2200),(300,2260),(322,2126),(378,2086)],fill=255);d.polygon([(1072,1906),(1500,1906),(1520,2300),(1080,2300)],fill=255);fg=np.asarray(q.filter(ImageFilter.GaussianBlur(.8))).astype(float)/255
A*=(1-.45*sh*(1-M)*(1-fg)*np.clip((2120-np.arange(H))/10,0,1)[:,None])[...,None]
inn=ma(arc(302,868,642),.8);K=M*(1-fg)*(1-giu*inn);A=A*(1-K[...,None])+n*K[...,None]
# il fiore di loto
O2=255*(np.clip(O/255,0,1)**.86);yy,xx=np.mgrid[0:H,0:W];e=((xx-884)/104)**2+((yy-598)/62)**2;b=cv2.GaussianBlur((e<1).astype(float),(0,0),3);c=np.abs(O-w[0].mean(0)[None,None]*1).sum(-1) if 0 else np.linalg.norm(O-g[500,884][None,None],axis=-1);b*=np.clip((c-26)/26,0,1);A=A*(1-b[...,None])+O2*b[...,None]
bx=lambda i:(884+(-147 if i%2==0 else 147)-123,[1238-362+60,1656-362+60][i//2],246,362-60-13)
rosso(A,(604,870,266,360));im(A).save(D+'domani7-v.webp',quality=86,method=6);im(giorno(A,WI,[])).save(D+'domani7g-v.webp',quality=86,method=6)
J['DV4']={**{f'm{i+1}':f(*bx(i)) for i in range(4)},**{f'p{i+1}':f(884+(i-1.5)*150-58,1800,116,108) for i in range(4)}}
json.dump(J,open('/tmp/v4.json','w'));print(J)
c=Image.new('RGB',(1700,1231));c.paste(im(U).resize((850,1231)),(0,0));c.paste(im(A).resize((850,1231)),(850,0));c.save('/tmp/k1.png')

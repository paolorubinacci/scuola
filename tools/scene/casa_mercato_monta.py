from PIL import Image,ImageFilter
import numpy as np,cv2,subprocess,io,json
R='/home/claude/w/r3/';S='/home/claude/scuola/casa/'
def old(f):return Image.open(io.BytesIO(subprocess.check_output(['git','-C','/home/claude/scuola','show',f'bb32097:casa/{f}.webp']))).convert('RGBA')
for k,n in(('ml','larga'),('ma','alta3')):
    for l in('mattino','pomeriggio','tramonto','notte'):
        N=Image.open(f'{R}{k}-{l}/base.png').convert('RGBA');W,H=N.size;O0=old(f'{n}-{l}');O=np.asarray(O0.resize((W,H),1)).astype(np.int16);A=np.asarray(N).astype(np.int16)
        pa=lambda X:X[...,:3]*(X[...,3:4]/255)
        d=np.abs(pa(A)-pa(O)).max(2)+np.abs(A[...,3]-O[...,3])*.6
        d=cv2.medianBlur(np.clip(d,0,255).astype(np.uint8),5)
        s=W/1400 if k=='ml' else W/700
        M=np.zeros((H,W),np.uint8)
        # bandierine: dove cambia, vicino ai fili
        B=(d>16).astype(np.uint8);z=np.zeros_like(B)
        if k=='ml':
            for x0,y0,x1,y1 in((25,80,500,260),(900,80,1375,260),(262,396,1140,424)):z[int(y0*s):int(y1*s),int(x0*s):int(x1*s)]=1
            C=((75,575,440,865),(965,575,1330,865));sh=(98,434,236,506)
        else:
            for x0,y0,x1,y1 in((0,50,200,140),(498,50,700,140),(0,274,700,302)):z[int(y0*s):int(y1*s),int(x0*s):int(x1*s)]=1
            C=((0,740,240,1060),(482,690,700,950));sh=(205,384,304,440)
        B=cv2.morphologyEx(B*z,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));B=cv2.morphologyEx(B,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));M=np.maximum(M,cv2.GaussianBlur(cv2.dilate(B,np.ones((5,5),np.uint8))*255,(0,0),1.3))
        # carretti: la loro sagoma con le ombre, sfumata
        D=(d>14).astype(np.uint8);zc=np.zeros_like(D)
        for x0,y0,x1,y1 in C:zc[max(0,int(y0*s)):int(y1*s),max(0,int(x0*s)):int(x1*s)]=1
        D=cv2.morphologyEx(D*zc,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));D=cv2.morphologyEx(D,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8))
        m,L,st,_=cv2.connectedComponentsWithStats(D);
        for i in range(1,m):
            if st[i,4]<5000*(s/1.43)**2:D[L==i]=0
        P=cv2.GaussianBlur(cv2.dilate(D,np.ones((13,13),np.uint8))*255,(0,0),5);P=np.where(cv2.dilate(D,np.ones((3,3),np.uint8))>0,np.maximum(P,250),P).astype(np.uint8);M=np.maximum(M,P)
        X=A.copy().astype(np.uint8);X[...,3]=(A[...,3]*(M/255.)).astype(np.uint8);X[X[...,3]==0]=0
        q=Image.fromarray(X);q.save(f'{S}mer-{"larga" if k=="ml" else "alta"}-{l}.webp',quality=80,method=6,alpha_quality=88)
        # libri nuovi nella vetrina della casa di sempre
        G=O0.copy();w,h=G.size;f=w/W;x0,y0,x1,y1=[int(v*s*f) for v in sh];big=N.resize((w,h),1).crop((x0,y0,x1,y1));mk=Image.new('L',big.size,0);mk.paste(255,(6,6,big.width-6,big.height-6));G.paste(big,(x0,y0),mk.filter(ImageFilter.GaussianBlur(3)));G.save(f'{S}{n}-{l}.webp',quality=84,method=6)
        if l in('mattino','notte'):
            T=O0.resize((W,H),1);T=G.resize((W,H),1);T.alpha_composite(q);bg=Image.new('RGBA',(W,H),(150,190,230,255) if l=='mattino' else (20,26,60,255));bg.alpha_composite(T);bg.convert('RGB').save(f'/tmp/mer-{k}-{l}.png')

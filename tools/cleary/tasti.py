import cv2,numpy as np,subprocess,json,sys
# tasti blu del video -> note (tempo del file)
def geom(k,t):
    if k=='b':return 106.0,27.3,388
    return None
def trova(f):  # (x del Do1, larghezza del tasto, y in alto della tastiera)
    H=f.shape[0];g=f.max(2);best=None
    for y in range(60,H-250):
        r=g[y,90:1180];
        if (r<60).mean()>.97 and (g[y+90:y+100,90:1180]>150).mean()>.4 and (g[y+45,90:1180]<70).mean()>.25:best=y
    return best
BL={0:0,2:1,4:2,5:3,7:4,9:5,11:6};NE={1:.44,3:1.61,6:3.37,8:4.54,10:5.68}
def leggi(k,x0,w,off=0,fps=30):
    out=[];W,H=(1280,900) if k=='b' else (1280,1068)
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',k+'.mp4','-vf',f'fps={fps}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);i=0;ys=None
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        f=np.frombuffer(b,np.uint8).reshape(H,W,3)
        if i%30==0:
            y=trova(f);ys=y if y else ys
        S=set()
        if ys:
            for m in range(23,89):
                o,n=divmod(m-24,12)
                if n in BL:x=x0+(o*7+BL[n])*w;yy=slice(ys+72,ys+88)
                else:x=x0+(o*7+NE[n]-.0)*w;yy=slice(ys+20,ys+52)
                x=int(round(x));
                if x<84 or x>1192:continue
                q=f[yy,x-3:x+4].reshape(-1,3).astype(int)
                if (q[:,0]-q[:,2]>70).mean()>.6:S.add(m)
        out.append(S);i+=1
    return out,ys
if __name__=='__main__':
    k=sys.argv[1];x0,w=float(sys.argv[2]),float(sys.argv[3]);O,y=leggi(k,x0,w);on={};N=[]
    for i,S in enumerate(O+[set()]):
        for m in S:on.setdefault(m,i)
        for m in [m for m in on if m not in S]:N.append((round(on[m]/30,3),m,round((i-on[m])/30,3)));del on[m]
    N.sort();json.dump(N,open(k+'_tasti.json','w'));print(k,len(N),y,N[:10])

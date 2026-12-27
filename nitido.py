"""Rende piu' nitido un pezzo di video cifrato (Real-ESRGAN general x4v3, ridotto a 2x). SCUOLA_PW=... python3 nitido.py pezzo.enc uscita.enc [max]"""
import sys,os,subprocess,time,numpy as np,torch,cv2,openvino as ov
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from spandrel import ModelLoader
K=lambda s:PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=s,iterations=200000).derive(os.environ['SCUOLA_PW'].encode())
b=open(sys.argv[1],'rb').read();open('/tmp/in.mp4','wb').write(AESGCM(K(b[:16])).decrypt(b[16:28],b[28:],None))
a=torch.load('realesr-general-x4v3.pth',map_location='cpu')['params'];w=torch.load('realesr-general-wdn-x4v3.pth',map_location='cpu')['params']
class M(torch.nn.Module):
    def __init__(s):super().__init__();s.m=ModelLoader().load_from_state_dict({k:a[k]*.5+w[k]*.5 for k in a}).model.eval()
    def forward(s,x):return torch.nn.functional.avg_pool2d(s.m(x.permute(0,3,1,2)/255.),2).clamp(0,1).permute(0,2,3,1)*255
W,H=474,360
with torch.inference_mode():net=ov.compile_model(ov.convert_model(M().eval(),example_input=torch.zeros(1,H,W,3),input=[1,H,W,3]),'CPU',{'PERFORMANCE_HINT':'LATENCY'})
r=subprocess.Popen(['ffmpeg','-v','error','-i','/tmp/in.mp4','-vf','hqdn3d=1.2:1.2:4:4','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','948x720','-r','30000/1001','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','/tmp/out.mp4'],stdin=subprocess.PIPE)
n=f=0;pr=None;t=time.time();mx=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
while n<mx:
    q=r.stdout.read(W*H*3)
    if len(q)<W*H*3:break
    x=np.frombuffer(q,np.uint8).reshape(1,H,W,3)
    if pr is None or cv2.absdiff(x[0],pr[0]).max()>6:
        y=(net(x.astype(np.float32))[0][0]+.5).astype(np.uint8).tobytes();pr=x;f+=1
    o.stdin.write(y);n+=1
    if n%300==0:print(n,f,round(time.time()-t),flush=True)
o.stdin.close();o.wait();r.kill();print('fotogrammi',n,'calcolati',f,round(time.time()-t),flush=True)
s=os.urandom(16);iv=os.urandom(12);open(sys.argv[2],'wb').write(s+iv+AESGCM(K(s)).encrypt(iv,open('/tmp/out.mp4','rb').read(),None))

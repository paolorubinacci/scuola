"""Trascrive le tracce in piu' modi: an.py CARTELLA_IN CARTELLA_OUT. Ogni passata -> json [[inizio,fine,nota,forza],...]"""
import sys,os,json,subprocess,warnings,time;warnings.filterwarnings('ignore')
import numpy as np,torch
torch.set_num_threads(os.cpu_count())
I,O=sys.argv[1:3];os.makedirs(O,exist_ok=True);SR=44100
def c_e(k):return any(os.path.exists(f'{I}/{k}.{e}') for e in('wav','mp3'))
def car(k):
    p=next(f'{I}/{k}.{e}' for e in('wav','mp3') if os.path.exists(f'{I}/{k}.{e}'))
    d=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(d,np.float32).reshape(-1,2).copy()
def som(*k):
    X=[car(z) for z in k];m=min(map(len,X));return sum(x[:m] for x in X)
def alt(x,s):   # tutto piu' acuto di s semitoni (e piu' veloce): stessa musica, altri tasti
    import soxr;return soxr.resample(x,SR*2**(s/12),SR).astype(np.float32)
T0=time.time()
def scrivi(n,N):json.dump([[round(float(a),4),round(float(b),4),int(p),int(v)] for a,b,p,v in N],open(f'{O}/{n}.json','w'));print(n,len(N),round(time.time()-T0),'s',flush=True)
import transkun,moduleconf
D=os.path.dirname(transkun.__file__)+'/pretrained/'
conf=moduleconf.parseFromFile(D+'2.0.conf');mod=conf['Model'].module.TransKun(conf=conf['Model'].config).eval()
ck=torch.load(D+'2.0.pt',map_location='cpu',weights_only=False);mod.load_state_dict(ck.get('best_state_dict',ck.get('state_dict')),strict=False)
torch.set_grad_enabled(False)
def tk(x,s=0):
    y=alt(x,s) if s else x;f=2**(s/12)
    N=mod.transcribe(torch.from_numpy(y),discardSecondHalf=False)
    return [(n.start*f,n.end*f,n.pitch-s,n.velocity) for n in N if n.pitch>0]
piano=c_e('piano');P=car('piano') if piano else car('mix')
for n,s in(('tk0',0),('tk+1',1),('tk-1',-1),('tk+2',2)):scrivi(n,tk(P,s))
if piano:
    scrivi('tkmix',tk(car('mix')))
    if c_e('bass'):scrivi('tkpb',tk(som('piano','bass')));scrivi('tkb',tk(car('bass')))
# secondo programma, architettura diversa (Kong et al.)
try:
    import piano_transcription_inference as pti,librosa
    t=pti.PianoTranscription(device='cpu')
    for n,s in(('bd0',0),('bd+1',1)):
        y=alt(P,s) if s else P;f=2**(s/12);z=librosa.resample(y.mean(1),orig_sr=SR,target_sr=16000)
        scrivi(n,[(e['onset_time']*f,e['offset_time']*f,e['midi_note']-s,e['velocity']) for e in t.transcribe(z,None)['est_note_events']])
except Exception as e:print('secondo programma non riuscito:',repr(e)[:800],flush=True)

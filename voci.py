"""Separa piano e voce di un pezzo audio cifrato e trascrive la voce isolata. python voci.py 03"""
import sys,os,json,glob,subprocess
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
K=lambda s:PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=s,iterations=200000).derive(os.environ['SCUOLA_PW'].encode())
def dec(b):return AESGCM(K(b[:16])).decrypt(b[16:28],b[28:],None)
def enc(b):
    s=os.urandom(16);iv=os.urandom(12);return s+iv+AESGCM(K(s)).encrypt(iv,b,None)
p=sys.argv[1];os.makedirs('/tmp/s',exist_ok=True);os.makedirs('out',exist_ok=True)
open('/tmp/a.flac','wb').write(dec(open(f'au/a{p}.enc','rb').read()))
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/a.flac','/tmp/a.wav'],check=True)
from audio_separator.separator import Separator
s=Separator(output_dir='/tmp/s',output_format='WAV',log_level=30,mdxc_params={"segment_size":256,"override_model_segment_size":False,"batch_size":1,"overlap":2,"pitch_shift":0});s.load_model('BS-Roformer-SW.ckpt');print(s.separate('/tmp/a.wav'),flush=True)
for k in ('piano','vocals'):
    f=glob.glob(f'/tmp/s/*({k})*')[0];subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-sample_fmt','s16',f'/tmp/{k}.flac'],check=True)
    open(f'out/{p}-{k}.enc','wb').write(enc(open(f'/tmp/{k}.flac','rb').read()))
del s;import gc;gc.collect()
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',device='cpu',compute_type='int8');o={}
for k,f in (('voce','/tmp/vocals.flac'),('mix','/tmp/a.wav')):
    g,_=m.transcribe(f,language='en',vad_filter=False,beam_size=5,word_timestamps=True,condition_on_previous_text=False,hallucination_silence_threshold=2)
    o[k]=[dict(s=round(x.start,2),e=round(x.end,2),t=x.text.strip(),p=round(x.no_speech_prob,3),l=round(x.avg_logprob,2),w=[[round(w.start,2),round(w.end,2),w.word,round(w.probability,2)] for w in (x.words or [])]) for x in g];print(k,len(o[k]),flush=True)
open(f'out/{p}-testo.enc','wb').write(enc(json.dumps(o).encode()))

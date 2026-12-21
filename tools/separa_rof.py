import sys,os,json,re,time
from audio_separator.separator import Separator
wav,out=sys.argv[1],sys.argv[2]
mdir=os.environ.get('SEP_MODELS',os.path.expanduser('~/.cache/audio-separator'))
t=time.time()
s=Separator(output_dir=out,model_file_dir=mdir,output_format='WAV',log_level=30)
s.load_model('BS-Roformer-SW.ckpt')
fs=s.separate(wav)
m={}
for f in fs:
    g=re.search(r'_\(([^)]+)\)_',os.path.basename(f))
    if g: m[g.group(1).lower()]=f if os.path.isabs(f) else os.path.join(out,f)
print(json.dumps({'stems':m,'sec':round(time.time()-t,1)}))

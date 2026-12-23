"""Rigenera sw.js (app offline) con l'elenco di tutti i file del sito e una versione nuova.
Da lanciare dopo ogni modifica:  python3 tools/pwa.py"""
import os,json,hashlib
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skip={'src','tools','.git','lavori'};files=['./']
for d,ds,fs in os.walk(R):
    ds[:]=[x for x in ds if x not in skip and not x.startswith('.')]
    for f in fs:
        p=os.path.relpath(os.path.join(d,f),R)
        if p in ('sw.js','CNAME','robots.txt','data.json') or f.startswith('.') or f.endswith(('.txt','.py','.yml')) or f.startswith(('video.','originale.')):continue  # i video si scaricano quando si aprono
        files.append(p.replace(os.sep,'/'))
files.sort()
# impronta di ogni file: per i .enc il loro IV (cambia a ogni cifratura), per gli altri l'inizio dello sha256. Il dispositivo riscarica solo quelli che cambiano
def impronta(f):
    b=open(os.path.join(R,f),'rb')
    return b.read(28)[16:].hex() if f.endswith('.enc') else hashlib.sha256(b.read()).hexdigest()[:12]
ids={f:impronta(f) for f in files[1:] if f!='index.html'}
v=hashlib.sha256((json.dumps(ids)+impronta('index.html')).encode()).hexdigest()[:10]
tpl=open(os.path.join(R,'tools','sw.tpl.js')).read()
open(os.path.join(R,'sw.js'),'w').write(tpl.replace('__VERSION__',v).replace('__IDS__',json.dumps(ids,separators=(',',':'))))
print('sw.js',v,len(ids),'file')

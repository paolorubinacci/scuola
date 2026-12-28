"""apri|chiudi: l'unico passo con la password. Audio e risultati sono sempre cifrati nel repository e negli artefatti."""
import sys,os,glob,json
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
S=bytes.fromhex(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'salt.hex')).read().strip())
K=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=S,iterations=200000).derive(os.environ['SCUOLA_PW'].encode())
c,a,b=sys.argv[1:4];os.makedirs(b,exist_ok=True)
for f in glob.glob(a+'/*'):
    d=open(f,'rb').read();n=os.path.basename(f)
    if c=='apri' and n.endswith('.enc'):open(f'{b}/{n[:-4]}','wb').write(AESGCM(K).decrypt(d[16:28],d[28:],None))
    if c=='chiudi':
        iv=os.urandom(12);open(f'{b}/{n}.enc','wb').write(S+iv+AESGCM(K).encrypt(iv,d,None))

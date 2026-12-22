"""Battute e struttura di una registrazione, con i modelli migliori disponibili (gira su GitHub Actions, senza password).
  python battute_modelli.py beat CARTELLA    -> beat.json   (Beat This!, CPJKU: battiti e primi tempi; brano intero e sola batteria)
  python battute_modelli.py forma CARTELLA   -> forma.json  (SongFormer, ASLP-lab: intro, strofa, ritornello, assolo...)
CARTELLA contiene mix.wav e, se c'e', drums.wav."""
import sys, os, json, time
cosa, d = sys.argv[1], sys.argv[2]
t = time.time()
if cosa == 'beat':
    import numpy as np, soundfile as sf
    from beat_this.inference import Audio2Frames, Spect2Frames
    from beat_this.model.postprocessor import Postprocessor
    a2f = Audio2Frames(checkpoint_path='final0', device='cpu')
    post = Postprocessor(type='minimal', fps=50)
    out = {}
    for k in ('mix', 'drums'):
        f = os.path.join(d, k + '.wav')
        if not os.path.exists(f): continue
        x, sr = sf.read(f, dtype='float32')
        b, db = a2f(x.mean(1) if x.ndim > 1 else x, sr)
        bt, dt = post(b, db)
        out[k] = {'beats': [round(float(v), 3) for v in bt], 'downbeats': [round(float(v), 3) for v in dt],
                  'lb': [round(float(v), 2) for v in b.numpy()], 'ld': [round(float(v), 2) for v in db.numpy()]}
    json.dump(out, open(os.path.join(d, 'beat.json'), 'w'))
else:
    import torch
    from huggingface_hub import snapshot_download
    loc = snapshot_download(repo_id='ASLP-lab/SongFormer', repo_type='model', ignore_patterns=['SongFormer.pt', '*.bin.old'])
    sys.path.append(loc); os.environ['SONGFORMER_LOCAL_DIR'] = loc
    from transformers import AutoModel
    m = AutoModel.from_pretrained(loc, trust_remote_code=True, low_cpu_mem_usage=False)
    m.to('cpu').eval()
    with torch.no_grad(): r = m(os.path.join(d, 'mix.wav'))
    json.dump(r, open(os.path.join(d, 'forma.json'), 'w'), default=lambda o: getattr(o, 'tolist', lambda: str(o))())
print(cosa, d, round(time.time() - t, 1), 's', flush=True)

"""Groove in loop: dai battiti riconosciuti (lavori/battute-*.json.enc, Beat This!) alla griglia di battute usata dal sito.
  SCUOLA_PW=... python3 tools/griglia.py      -> groove/griglie.json.enc
Per ogni registrazione: {b:[battiti], bars:[indici dei primi tempi in b], m, bpm, ton, sez:[{i,n,nome,tag}], nota}
Le sezioni vengono, in ordine: da tools/griglie-forma.json (controllate a mano sull'armonia del basso e sulla voce),
altrimenti da SongFormer (se c'e'), altrimenti gruppi di 8 battute. In griglie-forma.json: {"brano/reg": {"sez": [[prima battuta, quante, nome, tag]],
"ton", "due": true (battute in 2: si tiene un battito ogni due), "unite": true (due battute piccole = una vera, dopo «due»), "doppio": true (ogni battuta riconosciuta ne vale due), "quale": "mix|drums", "fine": ultima battuta, "no": true (niente batteria)}}
Se l'analisi ha «mio» ({beats, downbeats, m}: percorso migliore sui due riconoscimenti, anche col tempo che cambia) si usa quello."""
import sys, os, json, glob, re, subprocess, tempfile
import numpy as np
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scuola.py')).read().split("cmd=sys.argv[1]")[0])
IT = {'intro': 'Intro', 'verse': 'Strofa', 'chorus': 'Chorus', 'bridge': 'Bridge', 'inst': 'Strumentale', 'outro': 'Finale', 'pre-chorus': 'Pre-chorus', 'solo': 'Assolo'}


def regolari(b):
    """dopo ogni battito prende quello riconosciuto piu' vicino a dove deve cadere il prossimo; se manca, lo mette lui"""
    b = np.array(b, float); med = np.median(np.diff(b)); i = 0
    while i < len(b) - 4 and np.ptp(np.diff(b[i:i + 4])) > .25 * med: i += 1
    o = list(b[i:i + 2])
    while o[-1] < b[-1] - .3 * med:
        loc = np.median(np.diff(o[-9:])) if len(o) > 3 else med
        p = o[-1] + loc; j = int(np.argmin(abs(b - p)))
        o.append(b[j] if abs(b[j] - p) < .22 * loc else p)
    return np.array(o)


def griglia(a, f):
    if 'mio' in a['beat'] and not f.get('quale'): return fine(f, a, *libera(a['beat']['mio'], f))  # battiti che seguono il tempo vero, rallentando: gia' battute
    q = a['beat']; k = f.get('quale', 'mix'); b = regolari(q[k]['beats']); m = f.get('m', 4)
    s = np.zeros(len(b))
    for w, p in (('mix', 1), ('drums', .5)):
        if w in q:
            L = q[w]['ld']; s += p * np.clip([max(L[max(0, int(round(t * 50)) - 2):int(round(t * 50)) + 3] or [-9]) for t in b], -8, 8)
    fase = int(np.argmax([s[r::m].mean() for r in range(m)]))  # una fase sola per tutto il brano
    sicuro = float(s[fase::m].mean() - max(s[r::m].mean() for r in range(m) if r != fase))
    B = list(range(fase, len(b), m))
    if f.get('doppio'): B = sorted(B + [i + m // 2 for i in B if i + m // 2 < len(b)]); m //= 2
    if f.get('due'):
        ten = [i for i in range(len(b)) if (i - fase) % 2 == 0]; pos = {i: j for j, i in enumerate(ten)}
        B = [pos[i] for i in B]; b = b[ten]; m //= 2
    if f.get('unite'): B = B[::2]; m *= 2  # due battute piccole ne fanno una vera (brani contati in 2)
    if 'fine' in f: B = B[:f['fine'] + 1]
    b = b[:min(len(b), B[-1] + m)]
    bar = b[B]; g = {'b': [round(float(t), 3) for t in b], 'bars': B, 'm': m, 'bpm': round(60 / float(np.median(np.diff(b))), 1), 'sicuro': round(sicuro, 1)}
    return fine(f, a, g, bar)


def libera(q, f):
    b = np.array(q['beats'], float); m = q['m']; B = [int(np.argmin(abs(b - t))) for t in q['downbeats']]
    if 'fine' in f: B = B[:f['fine'] + 1]
    b = b[:min(len(b), B[-1] + m)]; B = [i for i in B if i < len(b)]
    return {'b': [round(float(t), 3) for t in b], 'bars': B, 'm': m, 'bpm': round(60 / float(np.median(np.diff(b))), 1), 'sicuro': 9}, b[B]


def fine(f, a, g, bar):
    B = g['bars']
    if f.get('sez'): sez = [dict(zip(('i', 'n', 'nome', 'tag', 'lev'), x)) for x in f['sez']]
    elif a.get('forma'):
        seg = a['forma'] if isinstance(a['forma'], list) else a['forma'].get('segments', []); sez = []; conta = {}
        near = lambda t: int(np.argmin(abs(bar - t)))
        for x in seg:
            i, j = near(x['start']), near(x['end'])
            if j <= i or x['label'] in ('silence', 'end'): continue
            n = IT.get(x['label'], x['label']); conta[n] = conta.get(n, 0) + 1; sez.append({'i': i, 'n': j - i, 'nome': n + ('' if n in ('Intro', 'Finale') else f' {conta[n]}')})
        g['nota'] = 'Le sezioni le ha riconosciute il computer: se una non torna, tocca la battuta giusta e scegli quante battute.'
    else:
        sez = [{'i': i, 'n': min(8, len(B) - 1 - i), 'nome': f'Battute {i + 1}–{min(i + 8, len(B) - 1)}'} for i in range(0, len(B) - 1, 8)]
        g['nota'] = 'Ho riconosciuto le battute ma non ancora le sezioni: tocca la battuta da cui partire e scegli quante battute.'
    g['sez'] = sez
    for x in ('ton', 'nota'):
        if f.get(x): g[x] = f[x]
    return g


def tratti(x, g, SR=22050):
    """per ogni battuta: gli attacchi della batteria (grancassa, rullante, piatti) su 48 posizioni, e il volume"""
    H, W = 110, 512; n = (len(x) - W) // H; w = np.hanning(W); fr = np.fft.rfftfreq(W, 1 / SR)
    F = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, W)[::H][:n] * w, axis=1))
    E = np.stack([np.log1p(200 * np.sqrt((F[:, (fr >= a) & (fr < b)] ** 2).mean(1))) for a, b in ((30, 140), (140, 2500), (4500, 11000))], 1)
    D = np.vstack([np.zeros((3, 3)), np.maximum(0, E[3:] - E[:-3])]); t = (np.arange(n) * H + W / 2) / SR
    b = np.array(g['b']); B = g['bars']; m = g['m']; med = np.median(np.diff(b)); o = []; v = []
    for j, i in enumerate(B):
        be = [b[i + q] if i + q < len(b) else b[-1] + (i + q - len(b) + 1) * med for q in range(m + 1)]
        if j + 1 < len(B): be[-1] = b[B[j + 1]]
        gt = np.interp(np.arange(49) * m / 48, np.arange(m + 1), be) - (be[1] - be[0]) * m / 96; r = np.zeros((48, 3))
        for q in range(48):
            k = (t >= gt[q]) & (t < gt[q + 1])
            if k.any(): r[q] = D[k].max(0)
        o.append(.5 * r + .25 * np.roll(r, 1, 0) + .25 * np.roll(r, -1, 0)); a, z = int(be[0] * SR), int(be[-1] * SR)
        v.append(10 * np.log10((x[a:z] ** 2).mean() + 1e-9) if a < z <= len(x) else -90)
    return np.array(o), np.array(v)


def rappresentativo(k, g):
    """il giro pronto della barra (regola di Paolo, 23/12/2026): un giro intero, quello la cui batteria somiglia di piu' a tutte le altre battute
    del brano, senza vuoti ne' stacchi strani; mai intro o finale, e a parita' non il primo. «Strofa 1, a/b/c» conta come un giro solo."""
    p = f'{R}/ascolti/{k}/drums.mp3.enc'
    if not os.path.exists(p): return None
    giri = []
    for s in g['sez']:
        if re.match(r'Intro|Finale|Battut|Intermezzo', s['nome']): continue
        q = re.match(r'(.*\d), [a-z]$', s['nome']); n = q.group(1) if q else s['nome']
        if q and giri and giri[-1]['nome'] == n and giri[-1]['i'] + giri[-1]['n'] == s['i']: giri[-1]['n'] += s['n']; continue
        giri.append({'i': s['i'], 'n': s['n'], 'nome': n, 'tag': '' if q else s.get('tag') or ''})
    if not giri: return None
    q = [s['n'] for s in giri]; n = max(set(q), key=lambda z: (q.count(z), z)); primo = giri[0]['i']; giri = [s for s in giri if s['n'] == n]
    with tempfile.NamedTemporaryFile(suffix='.mp3') as f:
        f.write(dec(open(p, 'rb').read())); f.flush()
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f.name, '-ac', '1', '-ar', '22050', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    T, v = tratti(x, g); U = (T / (T.std(axis=(0, 1), keepdims=True) + 1e-6)).reshape(len(T), -1); U = U - U.mean(1, keepdims=True); U /= np.linalg.norm(U, axis=1, keepdims=True) + 1e-9
    ok = v > np.median(v) - 12; S = U @ U.T; np.fill_diagonal(S, np.nan); t = np.nanmean(np.where(ok[None], S, np.nan), 1); t[~ok] = 0
    voto = lambda s: t[s['i']:s['i'] + n].mean() + .25 * np.percentile(t[s['i']:s['i'] + n], 10) - .03 * (s['i'] == primo) - .02 * bool(s['tag'])
    s = max(giri, key=voto); return {'i': s['i'], 'n': n, 'nome': s['nome']}


if __name__ == '__main__':
    F = json.load(open(R + '/tools/griglie-forma.json')); out = {}
    cat = json.load(open(R + '/ascolti/catalog.json'))
    prima = json.loads(dec(open(R + '/groove/griglie.json.enc', 'rb').read())) if os.path.exists(R + '/groove/griglie.json.enc') else {}
    for p in sorted(glob.glob(R + '/lavori/battute-*.json.enc')):
        br, rid = re.match(r'battute-(.+?)-(.+)\.json\.enc', os.path.basename(p)).groups(); k = br + '/' + rid
        f = F.get(k, {})
        if f.get('no'): out[k] = {'no': 1}; continue
        a = json.loads(dec(open(p, 'rb').read()))
        if 'beat' not in a or br not in cat: continue
        g = griglia(a, f); g.setdefault('ton', next((q.get('ton') for q in cat[br]['r'] if q['id'] == rid), None) or cat[br].get('ton')); out[k] = g
        vec = dict(prima.get(k) or {}); rap = vec.pop('rap', None)
        if vec != json.loads(json.dumps(g)) or not rap: rap = rappresentativo(k, g)
        if rap: g['rap'] = rap
        print('   giro pronto:', rap)
        print(k, len(g['bars']), 'battute,', g['bpm'], 'bpm, m', g['m'], '| sicurezza primo tempo', g['sicuro'], '|', [(s['nome'], s['n']) for s in g['sez']][:6], '…', flush=True)
    os.makedirs(R + '/groove', exist_ok=True); nuovo = json.dumps(out, ensure_ascii=False).encode(); p = R + '/groove/griglie.json.enc'
    if not os.path.exists(p) or dec(open(p, 'rb').read()) != nuovo: open(p, 'wb').write(enc(nuovo))

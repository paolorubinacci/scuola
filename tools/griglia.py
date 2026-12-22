"""Groove in loop: dai battiti riconosciuti (lavori/battute-*.json.enc, Beat This!) alla griglia di battute usata dal sito.
  SCUOLA_PW=... python3 tools/griglia.py      -> groove/griglie.json.enc
Per ogni registrazione: {b:[battiti], bars:[indici dei primi tempi in b], m, bpm, ton, sez:[{i,n,nome,tag}], nota}
Le sezioni vengono, in ordine: da tools/griglie-forma.json (controllate a mano sull'armonia del basso e sulla voce),
altrimenti da SongFormer (se c'e'), altrimenti gruppi di 8 battute. In griglie-forma.json: {"brano/reg": {"sez": [[prima battuta, quante, nome, tag]],
"ton", "due": true (battute in 2: si tiene un battito ogni due), "doppio": true (ogni battuta riconosciuta ne vale due), "quale": "mix|drums", "fine": ultima battuta, "no": true (niente batteria)}}"""
import sys, os, json, glob, re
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
    if 'fine' in f: B = B[:f['fine'] + 1]
    b = b[:min(len(b), B[-1] + m)]
    bar = b[B]; g = {'b': [round(float(t), 3) for t in b], 'bars': B, 'm': m, 'bpm': round(60 / float(np.median(np.diff(b))), 1), 'sicuro': round(sicuro, 1)}
    if f.get('sez'): sez = [dict(zip(('i', 'n', 'nome', 'tag'), x)) for x in f['sez']]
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


if __name__ == '__main__':
    F = json.load(open(R + '/tools/griglie-forma.json')); out = {}
    cat = json.load(open(R + '/ascolti/catalog.json'))
    for p in sorted(glob.glob(R + '/lavori/battute-*.json.enc')):
        br, rid = re.match(r'battute-(.+?)-(.+)\.json\.enc', os.path.basename(p)).groups(); k = br + '/' + rid
        f = F.get(k, {})
        if f.get('no'): out[k] = {'no': 1}; continue
        a = json.loads(dec(open(p, 'rb').read()))
        if 'beat' not in a or br not in cat: continue
        g = griglia(a, f); g.setdefault('ton', cat[br].get('ton')); out[k] = g
        print(k, len(g['bars']), 'battute,', g['bpm'], 'bpm, m', g['m'], '| sicurezza primo tempo', g['sicuro'], '|', [(s['nome'], s['n']) for s in g['sez']][:6], '…', flush=True)
    os.makedirs(R + '/groove', exist_ok=True); nuovo = json.dumps(out, ensure_ascii=False).encode(); p = R + '/groove/griglie.json.enc'
    if not os.path.exists(p) or dec(open(p, 'rb').read()) != nuovo: open(p, 'wb').write(enc(nuovo))

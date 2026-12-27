"""Decifra le registrazioni per l'analisi delle battute e cifra i risultati (l'unico passo che usa SCUOLA_PW).
  python tools/battute_io.py manca beat|forma                        -> elenco JSON delle registrazioni da analizzare
  python tools/battute_io.py apri TMP [brano/registrazione ...]   -> TMP/<brano>__<reg>/{mix,drums}.wav
  python tools/battute_io.py chiudi TMP                            -> lavori/battute-<brano>-<reg>.json.enc
  python tools/battute_io.py tracce TMP                            -> ascolti/<brano>/<reg>/<traccia>.mp3.enc (nuova separazione)"""
import sys, os, json, glob, subprocess
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scuola.py')).read().split("cmd=sys.argv[1]")[0])
cosa, T, solo = sys.argv[1], sys.argv[2], sys.argv[3:]
def gia(b, r):
    f = f'{R}/lavori/battute-{b}-{r}.json.enc'
    return json.loads(dec(open(f, 'rb').read())) if os.path.exists(f) else {}
cat = json.load(open(R + '/ascolti/catalog.json'))
def con_batteria(r): return r['k'] == 'audio' and r.get('st') == 'pronto' and ('drums' in (r.get('stems') or []) or r.get('griglia'))  # griglia: piano solo, battute dal piano
if cosa == 'manca':  # quali registrazioni non hanno ancora i battiti (beat) o la struttura (forma)
    F = json.load(open(R + '/tools/griglie-forma.json'))
    # la struttura serve solo dove le sezioni non sono gia' controllate a mano; oltre 400 s SongFormer finisce la memoria
    print(json.dumps([b + '/' + r['id'] for b, x in cat.items() for r in x['r'] if con_batteria(r) and T not in gia(b, r['id'])
                      and not F.get(b + '/' + r['id'], {}).get('no') and not (T == 'forma' and (F.get(b + '/' + r['id'], {}).get('sez') and not F[b + '/' + r['id']].get('verifica') or (r.get('dur') or 0) > 400))]))
elif cosa == 'apri':
    for b, x in cat.items():
        for r in x['r']:
            if not con_batteria(r): continue
            if solo and b + '/' + r['id'] not in solo: continue
            d = os.path.join(T, b + '__' + r['id']); os.makedirs(d, exist_ok=True)
            for k in ('mix', 'drums'):
                if not os.path.exists(f"{R}/ascolti/{b}/{r['id']}/{k}.mp3.enc"): continue
                m = os.path.join(d, k + '.mp3'); open(m, 'wb').write(dec(open(f"{R}/ascolti/{b}/{r['id']}/{k}.mp3.enc", 'rb').read()))
                subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', m, '-ar', '44100', '-ac', '2', m[:-3] + 'wav'], check=True); os.remove(m)
            print(d, flush=True)
elif cosa == 'chiudi':
    for d in sorted(glob.glob(T + '/*__*')):
        b, r = os.path.basename(d).split('__'); n, o = 0, gia(b, r)
        for k in ('beat', 'forma'):
            f = os.path.join(d, k + '.json')
            if os.path.exists(f): o[k] = json.load(open(f)); n = 1
        if n: open(f'{R}/lavori/battute-{b}-{r}.json.enc', 'wb').write(enc(json.dumps(o).encode())); print(b, r, list(o), flush=True)
else:
    for d in sorted(glob.glob(T + '/*__*')):
        b, r = os.path.basename(d).split('__')
        for w in glob.glob(d + '/tracce/*.wav'):
            k = os.path.basename(w)[:-4]; m = w[:-3] + 'mp3'
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', w, '-c:a', 'libmp3lame', '-b:a', '192k' if k in ('drums', 'bass') else '128k', m], check=True)
            open(f'{R}/ascolti/{b}/{r}/{k}.mp3.enc', 'wb').write(enc(open(m, 'rb').read())); print(b, r, k, flush=True)
        q = next((q for q in cat[b]['r'] if q['id'] == r), None)  # le tracce nuove vanno dichiarate nel catalogo (prima la chitarra era dentro «Altro»)
        if q:
            q['stems'] = [k for k in ('drums', 'bass', 'guitar', 'piano', 'vocals', 'other') if os.path.exists(f'{R}/ascolti/{b}/{r}/{k}.mp3.enc')]; q['sep'] = 'BS-RoFormer SW'
    json.dump(cat, open(R + '/ascolti/catalog.json', 'w'), ensure_ascii=False, indent=1)

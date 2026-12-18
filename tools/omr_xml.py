"""lavori/<nome>.omr.pdf.enc -> lavori/<nome>.mxl.enc (MusicXML di Audiveris, uno per pagina/movimento, in uno zip cifrato), poi cancella il PDF.
Serve a Claude per trascrivere le partiture delle lezioni (le note vanno sempre verificate sull'immagine)."""
import os, glob, subprocess, tempfile, zipfile, io
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scuola.py')).read().split("cmd=sys.argv[1]")[0])
AUD = os.environ.get('AUDIVERIS', 'audiveris')
for f in sorted(glob.glob(R + '/lavori/*.omr.pdf.enc')):
    nome = os.path.basename(f)[:-len('.omr.pdf.enc')]
    tmp = tempfile.mkdtemp(); pdf = os.path.join(tmp, nome + '.pdf'); open(pdf, 'wb').write(dec(open(f, 'rb').read()))
    out = os.path.join(tmp, 'out'); os.makedirs(out)
    p = subprocess.run([AUD, '-batch', '-transcribe', '-export', '-output', out, '--', pdf], capture_output=True, text=True, timeout=2400)
    print((p.stdout + p.stderr)[-3000:])
    z = io.BytesIO()
    with zipfile.ZipFile(z, 'w') as zf:
        for m in sorted(glob.glob(out + '/**/*.mxl', recursive=True) + glob.glob(out + '/**/*.xml', recursive=True)):
            zf.write(m, os.path.relpath(m, out))
    open(R + '/lavori/%s.mxl.enc' % nome, 'wb').write(enc(z.getvalue()))
    os.remove(f); print(nome, 'ok', flush=True)

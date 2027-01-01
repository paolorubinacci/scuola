import json,subprocess,shutil
m=json.loads(open('/tmp/r.txt').read().strip().splitlines()[-1])['stems']
for k,f in m.items():
    shutil.copy(f,f'/tmp/in/{k}.wav');subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-b:a','192k' if k!='piano' else '256k',f'/tmp/out/{k}.mp3'],check=True)

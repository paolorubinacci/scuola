import json,subprocess
m=json.loads(open('/tmp/r.txt').read().strip().splitlines()[-1])['stems']
for k,f in m.items():subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-b:a','192k',f'/tmp/in/{k}.mp3'],check=True)

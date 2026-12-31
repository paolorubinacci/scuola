import json,os,sys,subprocess,shutil
j=json.load(open('lavori.json'))[int(sys.argv[1])];o=os.path.abspath('uscita/'+j['out']);os.makedirs(o)
e=dict(os.environ,DIS=j['DIS'],COSA3=j['COSA3'],FR=j['FR'],SALTA='1')
if j['DIARIO']:e['DIARIO']='1'
r=subprocess.run([sys.executable,'st_bes.py',o,'2360',str(j['sm']),'','x'],cwd='/home/claude/w/gat',env=e,capture_output=True,text=True)
print(r.stdout[-1500:],r.stderr[-3000:]);n=len([x for x in os.listdir(o) if x.endswith('.png')]);print(n);sys.exit(0 if n==len(j['FR'].split(',')) else 1)

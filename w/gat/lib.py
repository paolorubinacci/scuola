import re
REPO='/home/claude/paolorubinacci/scuola'
SALA=open('/home/claude/w/sala/sala2.py').read()
def tra(s,a,b):i=s.index(a);return s[i:s.index(b,i)]
PIANO=tra(SALA,'def piano():','piano()\n')          # la funzione, senza chiamata
SGAB=tra(SALA,'def sgab(','sgab(0,-1.32)')
MATS=tra(SALA,"M['parete']=","# parete con due")

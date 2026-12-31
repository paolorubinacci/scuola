import re
REPO='/home/claude/w/r3'
SALA=open(REPO+'/tools/scene/sala3.py').read().replace("REPO='/home/claude/paolorubinacci/scuola'","REPO='/home/claude/w/r3'")
def tra(s,a,b):i=s.index(a);return s[i:s.index(b,i)]
PIANO=tra(SALA,'def piano():','piano()\n')
SGAB=tra(SALA,'def sgab(','sgab(0,-1.32)')
MATS=tra(SALA,"M['parete']=","# parete con due")

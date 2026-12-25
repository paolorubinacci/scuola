"""La stanza di Oggi a tutto schermo per iPhone: la stessa di stanza.py, coi manifesti su due file. python3 stanza_alta.py OUT larghezza campioni accese nome"""
import sys,os
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
s=open(QUI+'/stanza.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
ZC=6.75  # quanto sale la cornice
r('"W=9.7;H=6.75")','"W=7.8;H=11.3")')
r('(("4.0,4.08","5.02,5.1"),("4.08,4.2,","5.1,5.22,"),("4.2,4.27","5.22,5.29"),("3.9,4.0,","4.92,5.02,"),("4.27,6.4","5.29,7.2"))','(("4.0,4.08","8.62,8.7"),("4.08,4.2,","8.7,8.82,"),("4.2,4.27","8.82,8.89"),("3.9,4.0,","8.52,8.62,"),("4.27,6.4","8.89,12"))')
r("box(-8,8,0,.3,-.2,7,","box(-8,8,0,.3,-.2,12,")
r("testo('Oggi',0,4.68,1.2","testo('Oggi',0,7.98,1.5")
r("tappeto(-2.05,2.05,-2.45,-.95)","tappeto(-1.75,1.75,-2.75,-.95)")
r("lamp(i+1,(i-2)*PASSO,3.7,-.32)","lamp(i+1,PX[i],PZ[i]+2.3,-.3)");r('"k=1.15\\n"','"k=.92\\n"');r('"l.energy=88;"','"l.energy=62;"')
r("PASSO=1.83;MW=1.62;MZ=(1.4,3.42)","MW=1.6;MH=2.06;PX=[-1.7,0,1.7,-.85,.85];PZ=[4.33,4.33,4.33,1.6,1.6]")
r("x=(i-2)*PASSO;q=","x=PX[i];MZ=(PZ[i],PZ[i]+MH);q=")
r("X=v*1.72;box(X-.68,X+.68,","X=v*1.7;box(X-.68,X+.68,")
r("cam.location=(0,-D2,1.9)","cam.location=(0,-D2,3.4)");r("((5.75-H/2)-1.9)/W","((9.35-H/2)-3.4)/W")
r("(0,0,1.8),3,150,","(0,0,3.6),3,210,");r("area((-5,-7,6)","area((-5,-7,8)");r("area((6,-7,5),(0,0,1.5),3,85","area((6,-7,6),(0,0,3),3,120");r("area((0,-3.4,5.4),(0,-.3,.6),1.6,75","area((0,-3.6,6.4),(0,-.3,1.6),1.8,110")
r("rq((i-2)*PASSO-MW/2+.055,(i-2)*PASSO+MW/2-.055,MZ[0]+.055,MZ[1]-.055,-.022)","rq(PX[i]-MW/2+.055,PX[i]+MW/2-.055,PZ[i]+.055,PZ[i]+MH-.055,-.022)")
r("t1=rq(-2.4,-1.04","t1=rq(-2.38,-1.02");r("t2=rq(1.04,2.4","t2=rq(1.02,2.38")
r("sot=rq(-1.4,1.4,4.22,4.42,0)","sot=rq(-1.4,1.4,7.24,7.46,0)");r("oggi=rq(-.8,.8,4.2,4.8,-.05)","oggi=rq(-.8,.8,7.6,8.4,-.05)")
r("OUT+'/stanza.json'","OUT+'/stanza_alta.json'")
exec(compile(s,'stanza_alta','exec'))

import random
def pasto(G,c,p0,p1,t,f,k,r_,pasta=0,sc=1.0):
    """scodella (zuppa) o piatto di pasta, con la posata in mano: mani e polsi"""
    c=np.array(c);B=vuoto(tuple(c),(0,0,0),sc,G);tubo([(0,0,0,.034),(0,0,.006,.044),(0,0,.022,.066),(0,0,.045,.084),(0,0,.072,.092)],M['cotto'],B,30,56,True);anello((0,0,.0725),(0,0,1),.0915,.0045,M['cottob'],B);anello((0,0,.05),(0,0,1),.0868,.0028,M['cottob'],B)
    if pasta:
        R=random.Random(4);corpo([((0,0,.068),(.08,.08,.024)),((0,0,.088),(.05,.05,.022))],M['spag'],B,.005,3)
        for i in range(26):
            a=R.uniform(0,6.28);d=R.uniform(0,.052);x,y=d*math.cos(a),d*math.sin(a);q=R.uniform(.018,.034);u=R.uniform(0,3.1);P=[]
            for w in range(5):
                X=x+q*math.cos(u+w*1.05);Y=y+q*math.sin(u+w*1.05);h=math.hypot(X,Y);P.append((X,Y,.114-.42*h if h<.05 else .093-.5*(h-.05),.0046))
            tub(P,M['spag2' if i%3 else 'spag'],B).name='baffo'
        corpo([((0,-.005,.112),(.036,.034,.012)),((-.02,-.03,.102),(.02,.018,.01)),((.026,-.022,.103),(.02,.016,.01))],M['pomo'],B,.004,3)
        for x,y,z in((-.018,-.018,.122),(.02,.0,.124),(.004,-.038,.112)):ell((x,y,z),(.0155,.0155,.014),M['polp'],B)
        for x,y in((0,.012),(-.03,.01),(.03,-.03)):ell((x,y,.127-.2*abs(x)),(.0095,.006,.003),M['verdura'],B,(.3,.2,x*30)).name='baffo'
    else:
        cil(0,0,.0725,.088,.004,M['zuppa'],'z',56,0,par=B)
        for x,y,m,q in((-.045,-.03,'gambero',.017),(.03,-.045,'verdura',.012),(.05,.01,'gambero',.016),(-.01,-.062,'pagine',.01),(-.06,.012,'verdura',.011),(.012,-.02,'pagine',.0095)):ell((x,y,.0765+.0015*math.sin(4*math.pi*f+x*40)),(q,q*.8,q*.5),M[m],B).name='baffo'
    p0,p1=np.array(p0),np.array(p1);pm=(p0+p1)/2+np.array((-.03,-.07,0));gi=math.sin(4*math.pi*(f-.68)/.32)*math.sin(math.pi*(f-.68)/.32) if f>.68 else 0
    p=(1-t)**2*p0+2*t*(1-t)*pm+t*t*p1+np.array((.014*gi,0,-.004*abs(gi)));hx=p+sc*np.array((-.105,-.018,-.012+.03*(1-t)));pieno=.02<t and f<.42;V=lambda x,y,z:p+sc*np.array((x,y,z))
    if pasta:
        for q in(-1,0,1):tub([(*V(-.02,q*.0085,.002),.0028),(*V(.004,q*.009,-.004),.0028),(*V(.026,q*.0075,.004),.0018)],M['argento'],G)
        if pieno:
            corpo([(tuple(V(.006,0,0)),(.024*sc,.021*sc,.021*sc))],M['spag'],G,.004,2)
            for i in range(4):tub([(*V(-.012+i*.011+.004*math.sin(w),.0215*math.cos(w),.0225*math.sin(w)),.0042) for w in[2*math.pi*j/8 for j in range(9)]],M['spag2'],G).name='baffo'
            for i,l_ in enumerate((.05,.032)):
                l=l_*(1-max(0,(t-.6)/.4)*.85)*sc;b_=V(-.002+i*.014,-.013,-.014);o_=.008*math.sin(6*math.pi*f+i);tub([(*b_,.0042),(*(b_+np.array((o_*.5,0,-l*.5))),.0042),(*(b_+np.array((o_,0,-l))),.0035)],M['spag2'],G).name='baffo'
    else:
        ell(tuple(p),(.021*sc,.015*sc,.008*sc),M['argento'],G)
        if pieno:ell(tuple(V(0,0,.004)),(.0165*sc,.011*sc,.006*sc),M['zuppa'],G).name='baffo'
    tub([(*V(-.016,-.002,.002),.0042),(*((p+hx)/2+np.array((0,-.002,.012))),.0038),(*(hx+np.array((-.02,0,-.004))),.0052)],M['argento'],G)
    N=lambda x,y,z:tuple(hx+k*np.array((x,y,z)));H=[(N(-.022,.012,-.012),(.03*k,.028*k,.03*k))]
    for q in(-1,0,1):H+=dito([N(-.02,-.006,-.014+q*.02),N(.004,-.02,-.012+q*.019),N(.018,-.008,-.012+q*.017)],(r_*1.05,r_,r_*.9),9)
    H+=dito([N(-.018,0,.014),N(.012,-.004,.02)],(r_,r_*.95),6);hb=c+sc*np.array((.078,0,.022));H+=[(tuple(hb+k*np.array((.012,.018,-.012))),(.03*k,.032*k,.03*k))]
    for q in(-1,0,1):
        a=-.5+q*.34*k/sc;H+=dito([tuple(c+sc*np.array((.105*math.cos(a),.105*math.sin(a),.02))),tuple(c+sc*np.array((.098*math.cos(a-.05),.098*math.sin(a-.05),.045)))],(r_*1.1,r_*.95),6)
    return H,hx+k*np.array((-.05,.03,-.02)),hb+k*np.array((.035,.035,-.012))
nm('spag','#e3b34e',.5);nm('spag2','#f7d684',.45);nm('polp','#7a3a1e',.6)

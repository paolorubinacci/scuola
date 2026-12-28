/* Il pianoforte della Scuola: Yamaha C5, registrazioni «Salamander Grand Piano V3» di Alexander Holm (CC BY 3.0).
   16 forze per nota, rumore dei tasti, risonanza delle corde che si spengono, pedale (anche a metà), stanza.
   Lo stesso motore gira nell'AudioWorklet (dal vivo) e in node (per fare i file). Solo calcolo: niente DOM, niente rete. */
class PianoMotore{
constructor(sr){this.sr=sr;this.S=new Map();this.R={r:new Map(),h:new Map(),i:new Map(),g:[],u:[]};this.V=[];this.ped=0;this.pgiu=false;this.vol=1;this.amb=.5;this.toc=0;this.D=null;this.meter=0;
 /* sinc a 8 punti, 256 fasi */
 const P=256,T=this.T=new Float32Array((P+1)*8),I0=x=>{let s=1,t=1;for(let k=1;k<20;k++){t*=(x/2/k)**2;s+=t}return s};for(let p=0;p<=P;p++){let s=0;for(let k=0;k<8;k++){const x=k-3-p/P,w=Math.abs(x)>=4?0:I0(7*Math.sqrt(1-(x/4)**2))/I0(7);T[p*8+k]=(Math.abs(x)<1e-9?1:Math.sin(Math.PI*x*.94)/(Math.PI*x*.94))*w;s+=T[p*8+k]}for(let k=0;k<8;k++)T[p*8+k]/=s}
 /* la stanza: otto linee di ritardo */
 const L=[1433,1601,1867,2053,2251,2399,2617,2797].map(x=>Math.round(x*sr/48000));this.F={L,b:L.map(n=>new Float32Array(n)),i:L.map(()=>0),lp:new Float64Array(8),g:L.map(n=>10**(-3*n/sr/1.25)),pre:new Float32Array(Math.round(.014*sr)*2),pi:0,hp:[0,0]};
 this.lg=1;this.LA=48;this.lb=new Float32Array(96);this.li=0}
/* dal suono decodificato (Float32, 48 kHz) a 16 bit; la coda, dove gli acuti si sono già spenti, a metà frequenza */
static prepara(d,L,R){const th=(()=>{let p=0;for(let i=0;i<L.length;i++){const a=Math.abs(L[i]);if(a>p)p=a}return p*.1})();let on=0;while(on<L.length&&Math.abs(L[on])<=th)on++;const da=Math.max(0,on-d.a),n=Math.min(d.n,L.length-da),f=x=>{const v=Math.round(x*32767);return v>32767?32767:v<-32768?-32768:v},nh=Math.min(n,Math.round((d.t?9:d.m<45?1.5:2.5)*48000)),A=new Int16Array((nh+8)*2);
 for(let i=0;i<nh+8&&da+i<L.length;i++){A[2*i]=f(L[da+i]);A[2*i+1]=f(R[da+i])}let B=null;if(n>nh+64){const b0=nh-64,m=Math.floor((n-b0)/2);B=new Int16Array(m*2);const H=PianoMotore.H||(PianoMotore.H=(()=>{const h=[],N=31;let s=0;for(let k=0;k<N;k++){const x=k-15,w=.54+.46*Math.cos(Math.PI*x/15.5);h.push((x?Math.sin(Math.PI*x*.46)/(Math.PI*x):.46)*w);s+=h[k]}return h.map(v=>v/s)})());
  for(let i=0;i<m;i++){let a=0,b=0;const c=da+b0+2*i-15;for(let k=0;k<31;k++){a+=H[k]*(L[c+k]||0);b+=H[k]*(R[c+k]||0)}B[2*i]=f(a);B[2*i+1]=f(b)}}return{...d,n,nh,A,B}}
metti(s){if(!s.t){this.S.set(s.l*1000+s.m,s)}else if(s.t==='g'||s.t==='u')this.R[s.t].push(s);else this.R[s.t].set(s.m,s)}
dati(D){this.D=D}
/* livello naturale (dB) di una nota a una certa forza, continuo tra uno strato e l'altro */
liv(i,v){const{T,vc}=this.D;let k=0;while(k<14&&v>vc[k+1])k++;const f=(v-vc[k])/(vc[k+1]-vc[k]);return T[i][k]+(T[i][k+1]-T[i][k])*Math.max(-.9,f)+20*Math.log10(1-.73*(1-(v/127)**2))}
strato(v){const vc=this.D.vc;let b=0;for(let k=1;k<16;k++)if(Math.abs(vc[k]-v)<Math.abs(vc[b]-v))b=k;return b+1}
giu(m,v){if(!this.D)return;v=Math.max(1,Math.min(127,this.toc?127*(v/127)**(this.toc>0?.72:1.35):v));const i=Math.max(0,Math.min(29,Math.round((m-21)/3))),r=21+3*i,l=this.strato(v);let s=null;for(let d=0;d<16&&!s;d++)s=this.S.get((l+d)*1000+r)||this.S.get((l-d)*1000+r);if(!s)return;
 for(const o of this.V)if(o.m===m&&!o.t){o.tasto=false;o.via=300}
 if(this.V.length>=88){let q=0;for(let k=1;k<this.V.length;k++)if((this.V[k].tasto?1:0)*4+this.V[k].e*this.V[k].g/(1+this.V[k].x/48000)<(this.V[q].tasto?1:0)*4+this.V[q].e*this.V[q].g/(1+this.V[q].x/48000))q=k;this.V.splice(q,1)}
 this.V.push({s,x:0,r:2**((m-r+this.D.tun[i]/100)/12)*48000/this.sr,g:s.g*10**((this.liv(i,v)-this.D.T[i][s.l-1])/20),e:1,m,v,tasto:true,t:0,via:0,z0:0,z1:0,sp:0,q:0})}
su(m){for(const o of this.V)if(o.m===m&&o.tasto&&!o.t){o.tasto=false;const e=o.x/48000/o.r;this.rumore(this.R.r.get(m),(1-.82*(1-(o.v/127)**2))*10**(-2*e/20)*(this.pgiu?.5:1),1);if(!this.pgiu)this.eco(o,1)}}
/* le corde che restano a vibrare quando lo smorzatore si appoggia */
eco(o,k){if(o.q||o.m>88)return;o.q=1;const e=o.x/48000/o.r,L=o.v>44,R=L?this.R.h:this.R.i,r=21+3*Math.max(0,Math.min(22,Math.round((o.m-21)/3))),dk=o.m<29?6:o.m<38?7:o.m<50?8:9;this.rumore(R.get(r),(1-(L?.92:.95)*(1-(o.v/127)**2))*10**(-dk*e/20)*k,2**((o.m-r)/12))}
rumore(s,g,r){if(s&&g>1e-4)this.V.push({s,x:0,r:r*48000/this.sr,g:s.g*g,e:1,m:-1,v:0,tasto:true,t:s.t,via:0,z0:0,z1:0,sp:0,q:1})}
/* 0…1: sotto un quarto gli smorzatori toccano, sopra i due terzi sono alzati, in mezzo sfiorano */
pedale(p){this.ped=p<.22?0:p>.66?1:((p-.22)/.44)**.6;const g=p>=.4;if(g===this.pgiu)return;this.pgiu=g;const R=this.R[g?'g':'u'];for(const o of this.V)if(o.t==='g')o.via=350;if(R.length)this.rumore(R[Math.random()*R.length|0],1,1);
 if(!g){const W=this.V.filter(o=>!o.tasto&&!o.t&&!o.via&&!o.q);for(const o of W)this.eco(o,1/Math.sqrt(W.length))}}
zitto(){for(const o of this.V)o.via=400;this.ped=0;this.pgiu=false}
rendi(oL,oR){const n=oL.length,T=this.T,V=this.V;oL.fill(0);oR.fill(0);
 for(let k=V.length-1;k>=0;k--){const o=V[k],s=o.s,e0=o.e;let dB=0;if(o.via)dB=o.via;else if(!o.tasto&&!o.t&&o.m<=88)dB=(1-this.ped)*(o.m<40?95+(o.m-21)*2.4:o.m<70?140+(o.m-40)*2.6:218+(o.m-70)*4);
  if(dB>0){o.e*=10**(-dB*n/this.sr/20);o.sp=Math.min(1,o.sp+dB*n/this.sr/45)}const ge=(o.e-e0)/n;let g=e0*o.g/32768,dg=ge*o.g/32768,x=o.x;const r=o.r,fin=s.B?s.n-10:Math.min(s.n,s.nh)-1,cr=s.nh-24,b0=s.nh-64,c=o.sp>0?1-Math.exp(-6.2832*(9000*(1-o.sp)**2+900)/this.sr):1;let z0=o.z0,z1=o.z1,vivo=true;if(o.sp>0&&!o.zz){o.zz=1;z0=o.u0||0;z1=o.u1||0}let a=0,b=0;
  for(let i=0;i<n;i++){if(x>=fin){vivo=false;break}let D,y;if(s.B&&x>=cr){D=s.B;y=(x-b0)/2}else{D=s.A;y=x}const j=y|0,p=(y-j)*256,pi=p|0,pf=p-pi,q=pi*8;let h=(j-3)*2;a=0;b=0;if(h>=0&&h+16<=D.length)for(let w=0;w<8;w++,h+=2){const cc=T[q+w]+(T[q+8+w]-T[q+w])*pf;a+=cc*D[h];b+=cc*D[h+1]}else if(h<0){a=D[j*2]||0;b=D[j*2+1]||0}
   if(c<1){z0+=c*(a-z0);z1+=c*(b-z1);a=z0;b=z1}oL[i]+=a*g;oR[i]+=b*g;g+=dg;x+=r}
  o.x=x;o.z0=z0;o.z1=z1;o.u0=a;o.u1=b;if(!vivo||o.e<3e-4)V.splice(k,1)}
 /* stanza */
 const F=this.F,P=F.pre.length/2,wet=this.amb*.42;for(let i=0;i<n;i++){const l=oL[i],r=oR[i],p=F.pi*2;const xl=F.pre[p],xr=F.pre[p+1];F.pre[p]=l;F.pre[p+1]=r;if(++F.pi>=P)F.pi=0;let s=0;const v=this._v||(this._v=new Float64Array(8));for(let k=0;k<8;k++){const y=F.b[k][F.i[k]]*F.g[k];F.lp[k]+=.42*(y-F.lp[k]);v[k]=F.lp[k];s+=v[k]}s*=.25;for(let k=0;k<8;k++){F.b[k][F.i[k]]=(k&1?xr:xl)*.35+v[k]-s+1e-20;if(++F.i[k]>=F.L[k])F.i[k]=0}
  let wl=v[0]-v[2]+v[4]-v[6],wr=v[1]-v[3]+v[5]-v[7];F.hp[0]+=.02*(wl-F.hp[0]);F.hp[1]+=.02*(wr-F.hp[1]);wl-=F.hp[0];wr-=F.hp[1];
  /* volume e protezione dei picchi, con un millisecondo di anticipo */
  const a=(l+wl*wet)*this.vol,b=(r+wr*wet)*this.vol,m=Math.max(Math.abs(a),Math.abs(b)),t=m>.89?.89/m:1;if(t<this.lt||this.lt==null){this.lt=t;this.lh=this.LA}else if(this.lh>0)this.lh--;else this.lt+=(1-this.lt)*.0004;this.lg+=(this.lt-this.lg)*(this.lt<this.lg?.09:.02);const q=this.li*2,ol=this.lb[q]*this.lg,or=this.lb[q+1]*this.lg;this.lb[q]=a;this.lb[q+1]=b;if(++this.li>=this.LA)this.li=0;oL[i]=ol>.98?.98:ol<-.98?-.98:ol;oR[i]=or>.98?.98:or<-.98?-.98:or}}
ev(d){if(d.k==='giu')this.giu(d.m,d.v);else if(d.k==='su')this.su(d.m);else if(d.k==='ped')this.pedale(d.p);else if(d.k==='s')this.metti(d.s);else if(d.k==='dati')this.dati(d.d);else if(d.k==='vol')this.vol=d.v;else if(d.k==='amb')this.amb=d.v;else if(d.k==='toc')this.toc=d.v;else if(d.k==='zitto')this.zitto()}}
if(typeof registerProcessor==='function')registerProcessor('piano-scuola',class extends AudioWorkletProcessor{constructor(){super();this.M=new PianoMotore(sampleRate);this.Q=[];this.port.onmessage=e=>{const d=e.data;if(d.k==='via'){this.Q=[];this.M.zitto();return}if(d.t!=null&&d.t>currentTime+.002){this.Q.push(d);this.Q.sort((a,b)=>a.t-b.t)}else this.M.ev(d)}}
process(_,o){const t=currentTime+128/sampleRate;while(this.Q.length&&this.Q[0].t<t)this.M.ev(this.Q.shift());const c=o[0];if(c.length>1)this.M.rendi(c[0],c[1]);return true}});
if(typeof module!=='undefined')module.exports=PianoMotore;

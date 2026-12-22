/* Worker: allunga (ratio) e traspone (semi = semitoni) un pezzo di audio con Rubber Band 3.3, motore R3 «finer», in modalità offline
   (studia tutto il pezzo prima di elaborarlo: è la modalità di qualità più alta). Entra {id,ch:[Float32Array],sr,ratio,semi,batt}, esce {id,ch}. */
"use strict";
let X=null;
async function carica(bytes){const no=()=>52;let ex;const i=await WebAssembly.instantiate(bytes,{env:{emscripten_notify_memory_growth(){}},
 wasi_snapshot_preview1:{proc_exit:no,fd_read:no,fd_write:(fd,iov,n,pnum)=>{const m=new Uint32Array(ex.memory.buffer);let t=0;for(let k=0;k<n;k++){t+=m[(iov>>2)+1+2*k]}m[pnum>>2]=t;return 0},fd_seek:no,fd_close:no,environ_sizes_get:no,environ_get:no,clock_time_get:no}});
 ex=(i.instance||i).exports;ex._initialize();return ex}
function stira(ex,ch,sr,ratio,semi,fine){const n=ch[0].length,C=ch.length,B=8192,opt=(fine===false?0:0x20000000)|0x10000|0x10000000|(fine===false?0x00000400:0)|(semi?0x02000000:0);
 const st=ex.rb_new(sr,C,opt,ratio,Math.pow(2,(semi||0)/12));ex.rb_set_expected_input_duration(st,n);ex.rb_set_max_process_size(st,B);
 const pp=ex.wasm_malloc(4*C),bp=ch.map(()=>ex.wasm_malloc(B*4));const ptr=()=>{const m=new Uint32Array(ex.memory.buffer);bp.forEach((b,i)=>m[(pp>>2)+i]=b)};
 const N=Math.round(n*ratio)+B*4,out=ch.map(()=>new Float32Array(N));let w=0;
 const put=(r,k)=>{ptr();ch.forEach((c,i)=>new Float32Array(ex.memory.buffer,bp[i],B).set(c.subarray(r,r+k)))};
 const get=()=>{for(;;){const a=ex.rb_available(st);if(a<1)break;ptr();const k=ex.rb_retrieve(st,pp,Math.min(B,a));if(!k)break;const q=Math.min(k,N-w);out.forEach((o,i)=>o.set(new Float32Array(ex.memory.buffer,bp[i],q),w));w+=q;if(w>=N)break}};
 for(let r=0;r<n;r+=B){const k=Math.min(B,n-r);put(r,k);ex.rb_study(st,pp,k,r+k>=n?1:0)}
 for(let r=0;r<n;r+=B){const k=Math.min(B,n-r);put(r,k);ex.rb_process(st,pp,k,r+k>=n?1:0);get()}get();
 bp.forEach(b=>ex.wasm_free(b));ex.wasm_free(pp);ex.rb_delete(st);return out.map(o=>o.slice(0,w))}
/* batteria: gli attacchi (bacchetta, cassa, rullante) restano quelli della registrazione, copiati al campione sopra l'audio rallentato; si allungano solo le code */
function colpi(ch,sr){const h=Math.round(sr/1000),n=Math.floor(ch[0].length/h),L=new Float32Array(n),o=[];
 for(let i=0;i<n;i++){let q=1e-9;for(let j=i*h;j<(i+1)*h;j++){let y=0;for(const c of ch)y+=c[j];q+=y*y}L[i]=10*Math.log10(q/h/ch.length/ch.length)}
 let mx=-200;for(const v of L)if(v>mx)mx=v;
 for(let i=6,last=-99;i<n-6;i++){const d=L[i]-L[i-6];if(d<9||L[i]<mx-42||i-last<55)continue;let b=d,k=i;for(let j=1;j<=6;j++)if(L[i+j]-L[i+j-6]>b){b=L[i+j]-L[i+j-6];k=i+j}
  let a=k-6;while(a<k&&L[a+1]-L[a]<2)a++;last=k;o.push(a*h)}return o}
function attacchi(src,out,sr,ratio){const pre=Math.round(sr*.004),fi=Math.round(sr*.003),len=Math.round(sr*.05),fo=Math.round(sr*.022),sh=Math.round(sr*.004),on=colpi(src,sr),n=src[0].length,N=out[0].length;
 on.forEach((t,q)=>{const nx=on[q+1]||n,l=Math.min(len,Math.max(Math.round(sr*.02),nx-t-pre-fo)),s0=t-pre,p0=Math.round(t*ratio)-pre;if(s0<0||s0+pre+l+fo>=n||p0-sh<0||p0+pre+l+fo+sh>=N)return;
  let best=-1e9,bs=0;for(let d=-sh;d<=sh;d+=4){let c=0,e=1e-9;for(let i=0;i<fo;i+=3){const a=src[0][s0+pre+l+i],b=out[0][p0+d+pre+l+i];c+=a*b;e+=b*b}c/=Math.sqrt(e);if(c>best){best=c;bs=d}}
  const p=p0+bs;
  /* il rallentamento «anticipa» un po' il colpo (pre-eco): nei 30 ms prima riporto il volume a quello della registrazione */
  const w=Math.round(sr*.022),z=Math.round(sr*.012);if(p-w-z>0&&s0-w>0){let a=1e-9,b=1e-9;for(const c of src)for(let i=s0-w;i<s0;i+=2)a+=c[i]*c[i];for(const c of out)for(let i=p-w;i<p;i+=2)b+=c[i]*c[i];
   const r=Math.min(1,Math.sqrt(a/b));if(r<.9)for(const c of out)for(let i=0;i<w+z;i++){const k=i<z?1+(r-1)*i/z:r;c[p-w-z+i]*=k}}
  for(let c=0;c<src.length;c++)for(let i=0;i<pre+l+fo;i++){const g=i<fi?i/fi:i<pre+l?1:1-(i-pre-l)/fo;out[c][p+i]=src[c][s0+i]*g+out[c][p+i]*(1-g)}});return on.length}
if(typeof importScripts==='function'){const pronto=fetch('rubberband.wasm').then(r=>{if(!r.ok)throw new Error('HTTP '+r.status);return r.arrayBuffer()}).then(carica);
 onmessage=async e=>{const {id,ch,sr,ratio,semi,fine,batt}=e.data;try{X=X||await pronto;const o=stira(X,ch,sr,ratio,semi,fine);if(batt)attacchi(ch,o,sr,ratio);postMessage({id,ch:o},o.map(c=>c.buffer))}catch(err){postMessage({id,err:String(err&&err.message||err)})}}}
else module.exports={carica,stira,attacchi,colpi};

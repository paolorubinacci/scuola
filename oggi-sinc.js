/* Le scelte e la pratica di «Oggi» uguali su tutti i dispositivi (Paolo, 26/12/2026).
   Un solo file cifrato, sul ramo «dati» (non fa ripubblicare il sito). Ogni voce porta l'ora dell'ultima modifica: vince la più recente. */
(()=>{const L=(k,d)=>{try{return JSON.parse(localStorage.getItem('scuola-'+k))??d}catch{return d}},M=(k,v)=>{try{localStorage.setItem('scuola-'+k,JSON.stringify(v))}catch{}};
const U='https://api.github.com/repos/PaoloRubinacci/scuola/contents/oggi.json.enc',VOCI=['sc','ov','gs','dur','giorni','ses','bx','grx','bas','gt','k12','prog','noi','vi','frasi','rec','vg','man','riga','ab','fis'],SALE=new TextEncoder().encode('nola-oggi-stato!');
let CH=null;const chiave=()=>CH=CH||(async()=>{const k=await crypto.subtle.importKey('raw',new TextEncoder().encode(L('pw','')),'PBKDF2',false,['deriveKey']);return crypto.subtle.deriveKey({name:'PBKDF2',salt:SALE,iterations:200000,hash:'SHA-256'},k,{name:'AES-GCM',length:256},false,['encrypt','decrypt'])})();
const b64=u=>{let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)};
const cifra=async o=>{const iv=crypto.getRandomValues(new Uint8Array(12)),c=new Uint8Array(await crypto.subtle.encrypt({name:'AES-GCM',iv},await chiave(),new TextEncoder().encode(JSON.stringify(o)))),u=new Uint8Array(12+c.length);u.set(iv);u.set(c,12);return b64(u)};
const apri=async t=>{const u=Uint8Array.from(atob(t.replace(/\s/g,'')),c=>c.charCodeAt(0));return JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:u.slice(0,12)},await chiave(),u.subarray(12))))};
/* il cronometro acceso resta una cosa del dispositivo: agli altri arrivano solo i minuti */
const puro=(k,v)=>{if(k==='ses'&&v){const{run,...r}=v;return r}return v??null},vuoto=v=>v==null||(Array.isArray(v)?!v.length:typeof v==='object'&&!Object.keys(v).length);
const segna=()=>{const X=L('oggi',null);if(!X)return[];const T=L('oggi-t',{}),V=L('oggi-v',{}),ca=[];for(const k of VOCI){const j=JSON.stringify(puro(k,X[k]));if(V[k]===j)continue;const prima=!(k in V);V[k]=j;T[k]=prima?(vuoto(X[k])?0:1):Date.now();ca.push(k)}if(ca.length){M('oggi-t',T);M('oggi-v',V)}return ca};
/* la prima volta nessuno dei due è più nuovo: si tiene tutto quello che c'è */
const somma=(k,a,b)=>{if(vuoto(a))return b;if(vuoto(b))return a;if(k==='sc'){const o={};for(const t of new Set([...Object.keys(a),...Object.keys(b)]))o[t]=[...new Set([...(a[t]||[]),...(b[t]||[])])];return o}if(k==='giorni')return b.length>a.length?b:a;if(k==='frasi'){const i=new Set(a.map(f=>f.id));return[...a,...b.filter(f=>!i.has(f.id))]}if(k==='ses'){const q=s=>(s.sec||[]).reduce((x,y)=>x+y,0);return q(b)>q(a)?b:a}if(['bx','grx','bas','gt','k12','prog','vi','rec','ab'].includes(k))return{...b,...a};return b};
/* R = quello in rete. Ritorna quello che cambia qui e se c'è da mandare */
/* la pratica non si perde mai: della stessa giornata si tengono i minuti più alti di ogni parte, chiunque li abbia scritti; una giornata chiusa resta chiusa */
const pratica=(a,b,nuovo,ga,gb)=>{const q=s=>(s&&s.sec||[]).reduce((x,y)=>x+y,0);if(!a||!b){if(!a&&!b)return null;const v=a||b,gv=a?ga:gb,gn=a?gb:ga;return gn>gv?null:v}
 if(ga!==gb)return ga>gb?a:b;if((a.az||0)!==(b.az||0))return(a.az||0)>(b.az||0)?a:b;const n=nuovo==='a'?a:b,v=n===a?b:a,mx=(x,y)=>x&&y&&x.length===y.length?x.map((z,i)=>Math.max(z||0,y[i]||0)):x||y||null;if(!n.sec||!v.sec)return q(b)>q(a)?b:a;const o={...n,sec:mx(n.sec,v.sec)};if('sz' in n||v.sz)o.sz=mx(n.sz,v.sz);return o};
const unisci=R=>{const X=L('oggi',null)||{},T=L('oggi-t',{}),V=L('oggi-v',{}),qui={};let manda=false;const out={t:{},v:{}};
 const gl=[(X.giorni||[]).length,R?(R.v.giorni||[]).length:0];for(const k of VOCI){const a=puro(k,X[k]),ta=T[k]||0,b=R?R.v[k]??null:null,tb=R?R.t[k]||0:0;let v=a,t=ta;if(tb>ta){v=b;t=tb}else if(tb===ta&&ta===1&&JSON.stringify(a)!==JSON.stringify(b)){v=somma(k,a,b);t=Date.now()}
  if(R&&k==='ses'){v=pratica(a,b,tb>ta?'b':'a',gl[0],gl[1]);t=Math.max(ta,tb)}if(R&&k==='giorni'&&gl[0]!==gl[1]){v=gl[0]>gl[1]?a:b;t=Math.max(ta,tb)}
  if(JSON.stringify(v)!==JSON.stringify(a)){qui[k]=k==='ses'&&v?{...v,run:!!(X.ses&&X.ses.run)}:v;V[k]=JSON.stringify(v)}T[k]=t;if(t!==tb||JSON.stringify(v)!==JSON.stringify(b))manda=true;out.t[k]=t;out.v[k]=v}
 if(Object.keys(qui).length){M('oggi',{...X,...qui})}M('oggi-t',T);M('oggi-v',V);return{qui,manda,out}};
let giro=Promise.resolve(),tm=null,ult=0,riprova=0;
/* com'è andata, da mostrare in Oggi: ok = quando è stato salvato in rete, no = perché non ci riesce */
const ST={ok:L('oggi-ok',0),no:null},dico=(no)=>{const p=JSON.stringify([ST.no,Math.floor(ST.ok/6e4)]);ST.no=no;if(!no){ST.ok=Date.now();M('oggi-ok',ST.ok)}if(p!==JSON.stringify([ST.no,Math.floor(ST.ok/6e4)]))dispatchEvent(new Event('oggi-stato'))};
/* una richiesta che non risponde (iPad che si addormenta) non deve fermare quelle dopo */
const rete=(u,o={})=>{const c=new AbortController(),t=setTimeout(()=>c.abort(),20000);return fetch(u,{...o,signal:c.signal}).then(async r=>{const x=await r.text();return{ok:r.ok,status:r.status,x}}).finally(()=>clearTimeout(t))};
/* un rifiuto passeggero di GitHub si riprova da solo: si dice solo se dura. Gli ultimi errori viaggiano col salvataggio, così si può capire da lontano */
let fila=0,pausa=0;const no=(k,r)=>{let m='';try{m=JSON.parse(r.x).message||''}catch{}const e=L('oggi-err',[]);e.push([Date.now(),r?r.status:0,String(m).slice(0,90),k]);M('oggi-err',e.slice(-8));if(r&&(r.status===429||r.status===403&&/rate|limit|abuse/i.test(m))){pausa=Date.now()+75000;k='attesa'}if(++fila>=3||k==='scaduta'||k==='permesso')dico(k)};
const una=async()=>{if(!L('pw','')||Date.now()<pausa)return;segna();const t=L('gh',null);if(navigator.onLine===false){dico(t?'linea':'chiave');return}const h={Accept:'application/vnd.github+json'};if(t)h.Authorization='Bearer '+t;
 let r=await rete(U+'?ref=dati&x='+Math.floor(Date.now()/(t?1e4:9e4)),{headers:h,cache:'no-store'});let morta=0;if(t&&r.status===401){no('scaduta',r);morta=1;r=await rete(U+'?ref=dati&x='+Math.floor(Date.now()/9e4),{headers:{Accept:h.Accept},cache:'no-store'})}
 let sha,R=null;if(r.ok){const j=JSON.parse(r.x);sha=j.sha;try{R=await apri(j.content)}catch{no('letto',r);return}}else if(r.status!==404){if(!morta)no('rete '+r.status,r);return}
 const{qui,manda,out}=unisci(R);if(Object.keys(qui).length)dispatchEvent(new CustomEvent('oggi-nuovo',{detail:qui}));
 if(!t){dico('chiave');return}if(morta)return;if(!manda){fila=0;dico(null);return}out.e=L('oggi-err',[]);
 const w=await rete(U,{method:'PUT',headers:{...h,'Content-Type':'application/json'},body:JSON.stringify({message:'Oggi: scelte e pratica',branch:'dati',content:await cifra(out),...(sha?{sha}:{})})});ult=Date.now();
 if(w.ok){riprova=fila=0;dico(null);return}no(w.status===401?'scaduta':w.status===403||w.status===404?'permesso':'rete '+w.status,w);if((w.status===409||w.status===422)&&riprova<6){riprova++;setTimeout(vai,1200*riprova+Math.random()*1500)}else riprova=0};
const vai=()=>giro=giro.then(una).catch(()=>dico('linea'));
/* dopo una scelta si manda subito; mentre il tempo corre, una volta al minuto */
const tocca=()=>{const c=segna();if(!c.length)return;const solo=c.every(k=>k==='ses'||k==='man'),X=L('oggi',{}),ms=solo&&X.ses&&X.ses.run?Math.max(1500,60000-(Date.now()-ult)):1200;if(tm&&tm.q<=Date.now()+ms)return;if(tm)clearTimeout(tm.id);tm={q:Date.now()+ms,id:setTimeout(()=>{tm=null;vai()},ms)}};
window.OSINC={tocca,vai,segna,unisci,stato:ST,chiave:k=>{M('gh',k);M('key-bad',0);ST.no=null;return vai().then(()=>ST.no)}};if(!/^(localhost|127\.0\.0\.1)$/.test(location.hostname)||window.OSINC_PROVA){vai();setInterval(()=>document.hidden||tm||vai(),L('gh',null)?15000:120000);document.addEventListener('visibilitychange',()=>vai());addEventListener('online',vai)}})();

/* versione nuova pronta mentre l'app è aperta: lo dice, e si aggiorna con un tocco (la pratica resta com'è) */
(()=>{const s=navigator.serviceWorker;if(!s||!s.controller)return;const cerca=()=>s.getRegistration().then(r=>r&&r.update()).catch(()=>{});setInterval(()=>document.hidden||cerca(),240000);document.addEventListener('visibilitychange',()=>document.hidden||cerca());
s.addEventListener('controllerchange',()=>{if(document.getElementById('nuova'))return;const b=document.createElement('button');b.id='nuova';b.textContent='C’è una versione nuova: aggiorna';b.style.cssText='position:fixed;z-index:9999;left:50%;transform:translateX(-50%);top:calc(10px + env(safe-area-inset-top,0px));background:#ffb866;color:#1b2440;border:0;padding:12px 20px;font:700 16px/1.2 system-ui,sans-serif;box-shadow:0 4px 18px rgba(5,10,34,.45);cursor:pointer';b.onclick=()=>location.reload();document.body.append(b)})})();

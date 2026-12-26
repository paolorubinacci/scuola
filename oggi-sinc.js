/* Le scelte e la pratica di «Oggi» uguali su tutti i dispositivi (Paolo, 26/12/2026).
   Un solo file cifrato, sul ramo «dati» (non fa ripubblicare il sito). Ogni voce porta l'ora dell'ultima modifica: vince la più recente. */
(()=>{const L=(k,d)=>{try{return JSON.parse(localStorage.getItem('scuola-'+k))??d}catch{return d}},M=(k,v)=>{try{localStorage.setItem('scuola-'+k,JSON.stringify(v))}catch{}};
const U='https://api.github.com/repos/PaoloRubinacci/scuola/contents/oggi.json.enc',VOCI=['sc','ov','gs','dur','giorni','ses','bx','grx','bas','gt','k12','prog','noi','vi','frasi','rec','vg','man','riga','ab'],SALE=new TextEncoder().encode('nola-oggi-stato!');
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
const unisci=R=>{const X=L('oggi',null)||{},T=L('oggi-t',{}),V=L('oggi-v',{}),qui={};let manda=false;const out={t:{},v:{}};
 for(const k of VOCI){const a=puro(k,X[k]),ta=T[k]||0,b=R?R.v[k]??null:null,tb=R?R.t[k]||0:0;let v=a,t=ta;if(tb>ta){v=b;t=tb}else if(tb===ta&&ta===1&&JSON.stringify(a)!==JSON.stringify(b)){v=somma(k,a,b);t=Date.now()}
  if(JSON.stringify(v)!==JSON.stringify(a)){qui[k]=k==='ses'&&v?{...v,run:!!(X.ses&&X.ses.run)}:v;V[k]=JSON.stringify(v)}T[k]=t;if(t!==tb||JSON.stringify(v)!==JSON.stringify(b))manda=true;out.t[k]=t;out.v[k]=v}
 if(Object.keys(qui).length){M('oggi',{...X,...qui})}M('oggi-t',T);M('oggi-v',V);return{qui,manda,out}};
let giro=Promise.resolve(),et=null,tm=null,ult=0;
const una=async()=>{if(navigator.onLine===false||!L('pw',''))return;segna();const t=L('gh',null),h={Accept:'application/vnd.github+json'};if(t)h.Authorization='Bearer '+t;
 const r=await fetch(U+'?ref=dati'+(t?'':'&x='+Math.floor(Date.now()/9e4)),{headers:h,cache:'no-cache'});let sha,R=null;if(r.ok){const j=await r.json();sha=j.sha;try{R=await apri(j.content)}catch{return}}else if(r.status!==404)return;
 const{qui,manda,out}=unisci(R);if(Object.keys(qui).length)dispatchEvent(new CustomEvent('oggi-nuovo',{detail:qui}));
 if(manda&&t){const w=await fetch(U,{method:'PUT',headers:{...h,'Content-Type':'application/json'},body:JSON.stringify({message:'Oggi: scelte e pratica',branch:'dati',content:await cifra(out),...(sha?{sha}:{})})});ult=Date.now();if(w.status===409||w.status===422)setTimeout(vai,1200+Math.random()*1500)}};
const vai=()=>giro=giro.then(una).catch(()=>{});
/* dopo una scelta si manda subito; mentre il tempo corre, una volta al minuto */
const tocca=()=>{const c=segna();if(!c.length)return;const solo=c.every(k=>k==='ses'||k==='man'),X=L('oggi',{}),ms=solo&&X.ses&&X.ses.run?Math.max(1500,60000-(Date.now()-ult)):1200;if(tm&&tm.q<=Date.now()+ms)return;if(tm)clearTimeout(tm.id);tm={q:Date.now()+ms,id:setTimeout(()=>{tm=null;vai()},ms)}};
window.OSINC={tocca,vai,segna,unisci};if(!/^(localhost|127\.0\.0\.1)$/.test(location.hostname)||window.OSINC_PROVA){vai();setInterval(()=>document.hidden||tm||vai(),L('gh',null)?15000:120000);document.addEventListener('visibilitychange',()=>vai());addEventListener('online',vai)}})();

/* versione nuova pronta mentre l'app è aperta: lo dice, e si aggiorna con un tocco (la pratica resta com'è) */
(()=>{const s=navigator.serviceWorker;if(!s||!s.controller)return;const cerca=()=>s.getRegistration().then(r=>r&&r.update()).catch(()=>{});setInterval(()=>document.hidden||cerca(),240000);document.addEventListener('visibilitychange',()=>document.hidden||cerca());
s.addEventListener('controllerchange',()=>{if(document.getElementById('nuova'))return;const b=document.createElement('button');b.id='nuova';b.textContent='C’è una versione nuova: aggiorna';b.style.cssText='position:fixed;z-index:9999;left:50%;transform:translateX(-50%);top:calc(10px + env(safe-area-inset-top,0px));background:#ffb866;color:#1b2440;border:0;padding:12px 20px;font:700 16px/1.2 system-ui,sans-serif;box-shadow:0 4px 18px rgba(5,10,34,.45);cursor:pointer';b.onclick=()=>location.reload();document.body.append(b)})})();

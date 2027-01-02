/* Scuola offline — generato da tools/pwa.py, non modificare a mano (il modello è tools/sw.tpl.js).
   1) Un solo magazzino di file (C), che resta tra un aggiornamento e l'altro: ogni file ha la sua impronta (IDS) e si riscarica SOLO se è cambiato.
      Lo scaricamento per l'uso offline lo guida la pagina, un file alla volta («avanti»), e si ferma mentre si guarda un video.
   2) I video cifrati si leggono a pezzi: «flusso/<file>.mp4.enc» risponde alle richieste Range decifrando solo la parte che serve
      (AES-GCM è un AES-CTR col contatore che parte da 2: la chiave la mette la pagina in IndexedDB dopo la password). */
const IDS=__IDS__,V='__VERSION__',C='scuola-file',FONTS='scuola-fonts';
const NET_FIRST=u=>u.endsWith('/')||u.endsWith('index.html')||u.endsWith('ascolti/catalog.json');
const hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
let HO=null;const ho=()=>HO=HO||caches.open(C).then(c=>c.match('__ids')).then(r=>r?r.json():{}).catch(()=>({}));
let sTm=null;async function segna(k,id){const h=await ho();if(id)h[k]=id;else delete h[k];const c=await caches.open(C);await c.put('__ids',new Response(JSON.stringify(h)))}
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.add(new Request('./',{cache:'reload'}))).catch(()=>{}))});
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const vecchi=async()=>(await caches.keys()).filter(k=>/^scuola-/.test(k)&&k!==C&&k!==FONTS);
/* il file giusto già sul dispositivo: nel magazzino, o in quelli delle versioni di prima (l'impronta di un .enc è il suo IV: byte 16–28) */
async function qui(k){const h=await ho();if(IDS[k]&&h[k]===IDS[k]){const r=await (await caches.open(C)).match(k);if(r)return r}
 if(IDS[k]&&/\.enc$/.test(k))for(const n of await vecchi()){const r=await (await caches.open(n)).match(k);if(r){const b=await r.clone().blob();if(hex(await b.slice(16,28).arrayBuffer())===IDS[k])return r}}return null}
async function metti(k,r){await (await caches.open(C)).put(k,r);await segna(k,IDS[k])}
let coda=Promise.resolve();
async function avanti(){const h=await ho(),T=Object.keys(IDS),m=T.filter(k=>h[k]!==IDS[k]).sort((a,b)=>/\.mp4\.enc$/.test(a)-/\.mp4\.enc$/.test(b));   // i video per ultimi
 if(!m.length){for(const n of await vecchi())await caches.delete(n);const c=await caches.open(C);for(const k of Object.keys(h))if(!IDS[k]){await c.delete(k);await segna(k,null)}return{ok:T.length,total:T.length}}
 const k=m[0];const v=await qui(k);if(v){await metti(k,v);for(const n of await vecchi())await (await caches.open(n)).delete(k)}
 else{for(const n of await vecchi())await (await caches.open(n)).delete(k);const r=await fetch(new Request(k,{cache:'no-store'}));if(r.status===404)await segna(k,IDS[k]);else if(!r.ok)throw new Error(r.status);else await metti(k,r)}
 return{ok:T.length-m.length+1,total:T.length}}
/* ---- video a pezzi ---- */
let CH=null;const chiave=()=>CH=CH||new Promise((ok,ko)=>{const q=indexedDB.open('scuola-sw',1);q.onupgradeneeded=()=>q.result.createObjectStore('k');q.onerror=()=>ko(q.error);q.onsuccess=()=>{const d=q.result,g=d.transaction('k').objectStore('k').get('ctr');g.onsuccess=()=>{d.close();g.result?ok(g.result):ko(new Error('chiave'))};g.onerror=()=>ko(g.error)}}).catch(e=>{CH=null;throw e});
const TESTE={};
async function testa(k){if(TESTE[k])return TESTE[k];const c=await qui(k);
 if(c){const b=await c.blob(),h=await b.slice(0,28).arrayBuffer();return{salt:hex(h.slice(0,16)),iv:new Uint8Array(h.slice(16)),tot:b.size-44,blob:b}}
 const r=await fetch(k,{headers:{Range:'bytes=0-27'},cache:'no-store'});if(r.status!==206){try{r.body.cancel()}catch(e){}throw new Error('niente Range')}
 const h=await r.arrayBuffer(),t=+(/\/(\d+)$/.exec(r.headers.get('content-range')||'')||[])[1];if(h.byteLength!==28||!t)throw new Error('testa');return TESTE[k]={salt:hex(h.slice(0,16)),iv:new Uint8Array(h.slice(16)),tot:t-44}}
async function flusso(req,k){const [K,T]=await Promise.all([chiave(),testa(k)]);if(K.salt!==T.salt)throw new Error('sale');
 const m=/bytes=(\d*)-(\d*)/.exec(req.headers.get('range')||'');let s=0,e=T.tot-1;if(m){if(m[1]===''){s=Math.max(0,T.tot-+m[2])}else{s=+m[1];if(m[2]!=='')e=Math.min(e,+m[2])}}
 if(s>=T.tot)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+T.tot}});
 const dec=(buf,off)=>{const c=new Uint8Array(16);c.set(T.iv);new DataView(c.buffer).setUint32(12,2+off/16);return crypto.subtle.decrypt({name:'AES-CTR',counter:c,length:32},K.key,buf)};
 let pos=s-s%16,salta=s%16;const fine=e+1,P=1<<18;let rd=null,resto=new Uint8Array(0),ab=null;
 const body=new ReadableStream({
  async pull(ctl){try{
   if(pos>=fine){ctl.close();return}
   let pz;
   if(T.blob){const z=Math.min(fine,pos+P);pz=new Uint8Array(await T.blob.slice(28+pos,28+z).arrayBuffer())}
   else{if(!rd){ab=new AbortController();const r=await fetch(k,{headers:{Range:`bytes=${28+pos}-${28+e}`},cache:'no-store',signal:ab.signal});if(r.status!==206)throw new Error('HTTP '+r.status);rd=r.body.getReader()}
    let parti=[resto],n=resto.length,fin=false;while(n<65536&&!fin){const x=await rd.read();if(x.done)fin=true;else{parti.push(x.value);n+=x.value.length}}
    const u=new Uint8Array(n);let o=0;for(const p of parti){u.set(p,o);o+=p.length}const q=fin||pos+n>=fine?n:n-n%16;pz=u.subarray(0,q);resto=u.slice(q);if(fin&&pos+n<fine)throw new Error('interrotto')}
   const d=new Uint8Array(await dec(pz,pos));pos+=pz.length;ctl.enqueue(salta?d.subarray(salta):d);salta=0;if(pos>=fine)ctl.close()}
   catch(x){ctl.error(x)}},
  cancel(){try{ab&&ab.abort()}catch(x){}}});
 const H={'Content-Type':'video/mp4','Accept-Ranges':'bytes','Content-Length':String(e-s+1),'Cache-Control':'no-store'};if(m)H['Content-Range']=`bytes ${s}-${e}/${T.tot}`;
 return new Response(body,{status:m?206:200,headers:H})}
/* ---- groove su iPhone e iPad: «anello/<id>_<byte del loop>_<hz>_<canali>_<giri>.wav» è un WAV lunghissimo che non esiste: i pezzi richiesti si prendono dal loop, girando in tondo.
   Così il lettore non deve tenere in memoria decine di MB (due file grandi insieme davano errore). Il loop lo manda la pagina («anello»). ---- */
const LC='loop-groove',LOOP={};
async function anelloMetti(id,b){LOOP[id]=b;const c=await caches.open(LC);await c.put('/anello-'+id,new Response(b));const l=await c.keys();for(const q of l.slice(0,Math.max(0,l.length-4)))await c.delete(q);const m=Object.keys(LOOP);if(m.length>4)delete LOOP[m[0]]}
/* «anello2/…_<byte del conto>»: prima il conto (una volta sola), poi il giro senza fine (Paolo, 2/1/2027: il metronomo perdeva il tempo quando il lettore ricominciava) */
async function anello(req,nome){const [id,n0,sr0,ch0,g0,c0]=nome.replace(/\.wav$/,'').split('_'),n=+n0,sr=+sr0,ch=+ch0,C0=+(c0||0),D=C0+n*+g0,tot=44+D;
 if(!LOOP[id]){const r=await (await caches.open(LC)).match('/anello-'+id);if(!r)return new Response('manca',{status:404});LOOP[id]=await r.blob()}
 const B=LOOP[id],h=new DataView(new ArrayBuffer(44)),t=(o,z)=>{for(let i=0;i<4;i++)h.setUint8(o+i,z.charCodeAt(i))};
 t(0,'RIFF');h.setUint32(4,36+D,true);t(8,'WAVE');t(12,'fmt ');h.setUint32(16,16,true);h.setUint16(20,1,true);h.setUint16(22,ch,true);h.setUint32(24,sr,true);h.setUint32(28,sr*ch*2,true);h.setUint16(32,ch*2,true);h.setUint16(34,16,true);t(36,'data');h.setUint32(40,D,true);
 const m=/bytes=(\d*)-(\d*)/.exec(req.headers.get('range')||'');let s=0,e=tot-1;if(m){if(m[1]==='')s=Math.max(0,tot-+m[2]);else{s=+m[1];if(m[2]!=='')e=Math.min(e,+m[2])}}
 if(s>=tot)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+tot}});
 let pos=s;const body=new ReadableStream({async pull(c){try{if(pos>e){c.close();return}let u;
   if(pos<44)u=new Uint8Array(h.buffer.slice(pos,Math.min(44,e+1)));else if(pos-44<C0){const p=pos-44;u=new Uint8Array(await B.slice(p,Math.min(C0,p+262144,p+e+1-pos)).arrayBuffer())}else{const p=(pos-44-C0)%n;u=new Uint8Array(await B.slice(C0+p,C0+Math.min(n,p+262144,p+e+1-pos)).arrayBuffer())}
   pos+=u.length;c.enqueue(u);if(pos>e)c.close()}catch(x){c.error(x)}}},{highWaterMark:1});
 const H={'Content-Type':'audio/wav','Accept-Ranges':'bytes','Content-Length':String(e-s+1),'Cache-Control':'no-store'};if(m)H['Content-Range']=`bytes ${s}-${e}/${tot}`;return new Response(body,{status:m?206:200,headers:H})}
/* ---- senza rete, o con una rete che non risponde (Wi-Fi dell'aereo, hotspot senza segnale: Paolo, 28/12/2026, app bianca in volo).
   Regola ferma: se una copia è sul dispositivo, la rete ha al massimo ATT millisecondi; poi si usa la copia, e quello che arriva dopo serve per la volta dopo. ---- */
/* dopo la prima volta che non risponde, per mezzo minuto non si aspetta più */
let muta=0;const ATT=2500,copia=async k=>(await (await caches.open(C)).match(k))||(await caches.match(k,{ignoreSearch:true}))||null;
/* rete() = promessa della risposta; cop = la copia (o null) */
async function presto(rete,cop){if(!cop)return rete();if(self.navigator.onLine===false)return cop;let t;const r=await Promise.race([rete().then(x=>x.ok||x.type==='opaque'?x:cop,()=>cop),new Promise(o=>t=setTimeout(()=>{muta=Date.now();o(cop)},Date.now()-muta<30000?200:ATT))]);clearTimeout(t);return r}
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 if(/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){e.respondWith(caches.open(FONTS).then(async c=>{const hit=await c.match(r),net=()=>fetch(r).then(x=>{if(x.ok||x.type==='opaque')c.put(r,x.clone());return x});if(hit){e.waitUntil(net().catch(()=>{}));return hit}return presto(net,/googleapis/.test(u.hostname)?new Response('',{headers:{'Content-Type':'text/css'}}):Response.error())}));return}
 if(u.origin!==location.origin)return;
 const key=decodeURIComponent(u.pathname.replace(/^\//,''))||'./';
 if(key.startsWith('flusso/')){e.respondWith(flusso(r,key.slice(7)).catch(x=>new Response(String(x),{status:503})));return}
 if(/^anello2?\//.test(key)){e.respondWith(anello(r,key.replace(/^anello2?\//,'')).catch(x=>new Response(String(x),{status:503})));return}
 if(NET_FIRST(u.pathname)||r.cache==='no-store'||u.searchParams.has('t')){const nav=NET_FIRST(u.pathname);let fine;e.waitUntil(new Promise(o=>fine=o));
  const net=()=>fetch(r.mode==='navigate'?new Request(r.url,{cache:'no-store',credentials:'same-origin'}):new Request(r,{cache:'no-store'})).then(async x=>{if(x.ok&&nav&&!x.redirected){const y=x.clone();caches.open(C).then(c=>c.put(key,y)).catch(()=>{}).then(fine)}else fine();return x},x=>{fine();throw x});
  setTimeout(()=>fine(),20000);
  e.respondWith(copia(key).then(async h=>{h=h||(r.mode==='navigate'?await copia('./'):null);return presto(net,h)}).catch(()=>Response.error()));return}
 if(r.headers.has('range'))return;
 e.respondWith(qui(key).then(async h=>{if(h)return h;return presto(()=>fetch(r).then(x=>{if(x.status===200&&IDS[key]){const y=x.clone();metti(key,y).catch(()=>{})}return x}),await copia(key))}).catch(()=>Response.error()))});
self.addEventListener('message',e=>{const d=e.data||{},p=e.ports&&e.ports[0];if(!p)return;
 if(d.t==='avanti')e.waitUntil(coda=coda.catch(()=>{}).then(avanti).then(x=>p.postMessage(x),x=>p.postMessage(/quota/i.test(x&&x.name||x)?{pieno:1}:{err:String(x)})));
 if(d.t==='anello')e.waitUntil(anelloMetti(d.id,d.b).then(()=>p.postMessage({ok:1}),x=>p.postMessage({err:String(x)})));
 if(d.t==='flusso'){CH=null;e.waitUntil(chiave().then(k=>p.postMessage({ok:k.salt}),x=>p.postMessage({err:String(x)})))}});

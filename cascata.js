/* Vedere quello che suona il pianista, mentre si ascolta o si trascrive un passaggio (Paolo, 31/12/2026, 03:34).
   La cascata è la stessa di «Le mani» (src/app.html, CAS): se cambia lì, si rifà anche questo file.
   PASSO.vista({cat,gri,mid},k,a,b) -> {cv, ora(t), passo(t,verso)->[tempo,note], lib}; k = brano/registrazione; a, b = secondi del disco */
window.PASSO=(()=>{const isBlack=m=>[1,3,6,8,10].includes(((m%12)+12)%12);
/* La cascata delle note: tre disegni sullo stesso motore. cascata(cx,W,H,t,o)
   o = {n:[[inizio,durata,nota,'R'|'L',forza]], bat:[tempi delle battute], q:[tempi dei quarti], lo, hi, sec, KH, stile:1|2|3|4 (4 = Bayou: i nastri con i nomi, sull'acqua scura con le lucciole), fine, nomi} */
const CAS=(()=>{
const nero=m=>[1,3,6,8,10].includes(((m%12)+12)%12),NOMI=['Do','Re♭','Re','Mi♭','Mi','Fa','Sol♭','Sol','La♭','La','Si♭','Si'];
const COL={R:{c:'#6fb0ff',l:'#d9ebff',s:'#3a78e6',k:'111,176,255'},L:{c:'#ff9468',l:'#ffe1cf',s:'#dd7034',k:'255,148,104'}};
const tela=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(h));return c};
const SP={},alone=k=>{if(SP[k])return SP[k];const c=tela(128,128),x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,`rgba(${k},.9)`);g.addColorStop(.25,`rgba(${k},.42)`);g.addColorStop(.6,`rgba(${k},.1)`);g.addColorStop(1,`rgba(${k},0)`);x.fillStyle=g;x.fillRect(0,0,128,128);return SP[k]=c};
const pill=(x,a,b,w,h,r)=>{r=Math.min(r,w/2,h/2);x.beginPath();x.moveTo(a+r,b);x.arcTo(a+w,b,a+w,b+h,r);x.arcTo(a+w,b+h,a,b+h,r);x.arcTo(a,b+h,a,b,r);x.arcTo(a,b,a+w,b,r);x.closePath()};
const tasto=(x,a,b,w,h,r)=>{x.beginPath();x.moveTo(a,b);x.lineTo(a+w,b);x.lineTo(a+w,b+h-r);x.arcTo(a+w,b+h,a+w-r,b+h,r);x.lineTo(a+r,b+h);x.arcTo(a,b+h,a,b+h-r,r);x.closePath()};
const rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const geo=(W,o)=>{const wh=[];for(let m=o.lo;m<=o.hi;m++)if(!nero(m))wh.push(m);const ww=W/wh.length,X={};wh.forEach((m,i)=>X[m]=[i*ww,ww]);const sp={1:-.62,3:-.38,6:-.66,8:-.5,10:-.34};for(let m=o.lo;m<=o.hi;m++)if(nero(m)){const w=ww*.6;X[m]=[X[m-1][0]+ww+w*sp[m%12],w]}return{wh,ww,X}};
/* tutto quello che non si muove si disegna una volta sola */
const FER={};
function fermo(W,H,Y,dp,o,G){const k=[W,H,Y,dp,o.lo,o.hi,o.stile].join();if(FER[k])return FER[k];const c=tela(W*dp,H*dp),x=c.getContext('2d');x.scale(dp,dp);const{wh,ww,X}=G,s=o.stile;
 /* lo sfondo è della pagina: la tela resta trasparente, così la scena continua oltre la tastiera */
 if(s===3||s===4)for(let m=o.lo;m<=o.hi;m++)if(nero(m)){const q=x.createLinearGradient(0,0,0,Y);q.addColorStop(0,'rgba(16,9,34,0)');q.addColorStop(.4,'rgba(16,9,34,.26)');q.addColorStop(1,'rgba(16,9,34,.34)');x.fillStyle=q;x.fillRect(X[m][0],0,X[m][1],Y)}
 if(s<3)for(const m of wh)if(m%12===0||m%12===5){const q=x.createLinearGradient(0,0,0,Y);q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(1,m%12?'rgba(255,255,255,.05)':'rgba(255,255,255,.11)');x.fillStyle=q;x.fillRect(X[m][0]-.5,0,1,Y)}
 /* dove comincia ogni ottava: una riga sottile a ogni Do, dorata al Do centrale */
 if(s===4)for(const m of wh)if(m%12===0){const q=x.createLinearGradient(0,0,0,Y),k=m===60?'240,180,76':'214,196,255',a=m===60?.62:.26;q.addColorStop(0,`rgba(${k},0)`);q.addColorStop(.35,`rgba(${k},${a*.6})`);q.addColorStop(1,`rgba(${k},${a})`);x.fillStyle=q;x.fillRect(X[m][0]-.75,0,1.5,Y)}
 /* tastiera */
 const K=H-Y;x.fillStyle='#0f0a1e';x.fillRect(0,Y,W,K);
 for(const m of wh){const q=x.createLinearGradient(0,Y,0,H);q.addColorStop(0,'#cfc6d8');q.addColorStop(.07,'#f3ecdf');q.addColorStop(.86,'#fffaf0');q.addColorStop(.93,'#f7efe0');q.addColorStop(1,'#d9cdbd');x.fillStyle=q;tasto(x,X[m][0]+.6,Y,ww-1.2,K-2,Math.min(5,ww*.2));x.fill()}
 const f=x.createLinearGradient(0,Y,0,Y+5);f.addColorStop(0,'#7d2740');f.addColorStop(1,'rgba(80,20,40,0)');x.fillStyle=f;x.fillRect(0,Y,W,5);
 return FER[k]=c}
function neri(x,W,H,Y,o,G,on){const K=(H-Y)*.62;for(let m=o.lo;m<=o.hi;m++)if(nero(m)){const[a,w]=G.X[m],l=on[m],d=l?1.5:0;x.fillStyle='rgba(20,10,30,.28)';tasto(x,a+1,Y,w+2,K+3,3);x.fill();
  const q=x.createLinearGradient(a,0,a+w,0);if(l){const c=COL[l.h];q.addColorStop(0,c.s);q.addColorStop(.5,c.c);q.addColorStop(1,c.s)}else{q.addColorStop(0,'#0c0815');q.addColorStop(.5,'#241c33');q.addColorStop(1,'#0c0815')}x.fillStyle=q;tasto(x,a,Y,w,K+d,Math.min(4,w*.22));x.fill();
  const z=x.createLinearGradient(0,Y,0,Y+K);z.addColorStop(0,'rgba(255,255,255,.03)');z.addColorStop(.86,l?'rgba(255,255,255,.4)':'rgba(255,255,255,.17)');z.addColorStop(.9,'rgba(255,255,255,.05)');x.fillStyle=z;tasto(x,a+w*.17,Y,w*.66,K*.92+d,Math.min(3,w*.18));x.fill()}}
function cascata(x,W,H,t,o){const dp=o.dp||1,KH=o.KH,Y=H-KH,G=geo(W,o),{X,ww}=G,s=o.stile,pp=Y/o.sec,on={},vis=[];
 x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,x.canvas.width,x.canvas.height);x.drawImage(fermo(W,H,Y,dp,o,G),0,0);x.setTransform(dp,0,0,dp,0,0);
 x.save();x.beginPath();x.rect(0,0,W,Y);x.clip();
 /* battute e quarti: segni leggeri, il numero in un tondo */
 const SG=[];for(const q of o.q){const y=Y-(q-t)*pp;if(y<0||y>Y)continue;const b=o.bat.findIndex(z=>Math.abs(z-q)<.05),a=Math.min(1,y/(Y*.25));x.globalAlpha=a;if(b>=0){x.fillStyle='rgba(214,196,255,.34)';x.fillRect(0,y-.5,W,1)}else{x.strokeStyle='rgba(214,196,255,.15)';x.setLineDash([1.5,7]);x.lineCap='round';x.lineWidth=1.5;x.beginPath();x.moveTo(3,y);x.lineTo(W,y);x.stroke();x.setLineDash([])}
  if(b>=0&&b<o.nb){x.fillStyle='rgba(214,196,255,.9)';x.font='700 13px "BarlowSC",Targa,sans-serif';x.textAlign='left';const nu=o.num?o.num(b):b+1;if(nu!=='')x.fillText(nu,7,y-6);if(o.sig)SG.push([o.sig(b),y,a])}x.globalAlpha=1}
 if(s===4){/* il riflesso dell'acqua: strisce sottili che scivolano piano, più fitte in alto */
  x.lineCap='round';for(let i=0;i<30;i++){const f=rnd(i+200),y=Y*(.02+.72*f*f)+Math.sin(t*.5+i)*2,l=W*(.05+.13*rnd(i+230))*(.75+.25*Math.sin(t*.7+i*1.9)),px=((rnd(i+260)*1.2-.1)*W+t*(3+5*rnd(i+290)))%(W*1.15)-W*.07,a=(.05+.1*(.5+.5*Math.sin(t*.9+i*2.3)))*(1-f*f*.8);x.strokeStyle=`rgba(126,205,214,${a})`;x.lineWidth=1.1+1.1*rnd(i+310);x.beginPath();x.moveTo(px,y);x.quadraticCurveTo(px+l/2,y+2.6*Math.sin(t+i),px+l,y);x.stroke()}}
 if(s===2||s===4)for(let i=0;i<26;i++){const a=.5+.5*Math.sin(t*(.6+rnd(i))+i*2.1),px=rnd(i+40)*W+Math.sin(t*.25+i)*9,py=Y*(.12+.85*rnd(i+80))+Math.cos(t*.2+i*1.7)*7,r=5+7*rnd(i+9);x.globalAlpha=.1+.24*a;x.drawImage(alone('255,236,160'),px-r,py-r,r*2,r*2)}x.globalAlpha=1;
 /* le note, dalla più lontana */
 for(let i=0;i<o.n.length;i++){const[a,d,m,h,v]=o.n[i],k=X[m];if(!k||a>t+o.sec+.2||a+d<t-1&&t-a>1)continue;if(a<=t&&t<a+Math.max(d,.09))on[m]={h,a,v};if(t-a<.75||a+d>t)vis.push(o.n[i])}
 for(const[a,d,m,h,v]of vis){const[kx,kw]=X[m],c=COL[h],yb=Y-(a-t)*pp,b=nero(m),fuo=a>=o.fine-.02||a<(o.inizio??-1e9)-.05,w=b?Math.min(kw*1.12,ww*.72):ww*.8,cx=kx+kw/2,hh=Math.max(w*(s===2?.6:.98),d*pp-2),yt=yb-hh,al=(fuo?.34:1)*Math.min(1,Math.max(0,(yb+4)/(Y*.16)));if(yt>Y+2||al<=0)continue;x.globalAlpha=al;const suo=a<=t;
  if(s===1){const e=suo?1:Math.max(0,1-(a-t)/.5);x.globalCompositeOperation='lighter';x.globalAlpha=al*(.2+.35*e);x.drawImage(alone(c.k),cx-w*1.5,Math.max(yt,-40)-w*.9,w*3,Math.min(yb,Y)-Math.max(yt,-40)+w*1.8);x.globalCompositeOperation='source-over';x.globalAlpha=al;const q=x.createLinearGradient(0,yt,0,yb);q.addColorStop(0,b?c.s:c.c);q.addColorStop(Math.max(0,1-w*1.1/hh),b?c.c:c.c);q.addColorStop(1,c.l);x.fillStyle=q;pill(x,cx-w/2,yt,w,hh,w/2);x.fill();x.fillStyle='rgba(255,255,255,.3)';pill(x,cx-w*.3,yt+w*.24,w*.17,Math.max(w*.3,hh-w*.6),w);x.fill()}
  else if(s===2){const r=Math.min(w*.46,13)*(.82+.3*v),y=suo?Y:yb-r*.4,q=x.createLinearGradient(0,yt,0,y);q.addColorStop(0,`rgba(${c.k},0)`);q.addColorStop(.35,`rgba(${c.k},.45)`);q.addColorStop(1,`rgba(${c.k},.95)`);x.fillStyle=q;x.beginPath();x.moveTo(cx,yt-r*1.2);x.quadraticCurveTo(cx+r*.75,(yt+y)/2,cx+r*.86,y);x.lineTo(cx-r*.86,y);x.quadraticCurveTo(cx-r*.75,(yt+y)/2,cx,yt-r*1.2);x.fill();if(!suo){x.globalCompositeOperation='lighter';x.globalAlpha=al*.75;x.drawImage(alone(c.k),cx-r*2.7,y-r*2.7,r*5.4,r*5.4);x.globalCompositeOperation='source-over';x.globalAlpha=al;const z=x.createRadialGradient(cx,y-r*.2,0,cx,y,r);z.addColorStop(0,'#fff');z.addColorStop(.45,c.l);z.addColorStop(1,c.c);x.fillStyle=z;x.beginPath();x.arc(cx,y,r,0,7);x.fill()}}
  else if(s===4){/* lontane sono lucciole, vicine ai tasti diventano nastri netti col loro nome */
   const u=suo?1:Math.min(1,Math.max(0,(yb/Y-.3)/.36)),L=1-u,r=Math.min(w/2,9),pul=.85+.15*Math.sin(t*3+m*1.7+a*2);
   x.globalCompositeOperation='lighter';x.globalAlpha=al*(.16+.62*L*pul);const g=w*(1.25+.55*L);x.drawImage(alone(c.k),cx-g,yb-w/2-g,g*2,g*2);if(hh>w*1.6){x.globalAlpha=al*.3*L;x.drawImage(alone(c.k),cx-w*1.2,yt-w*.5,w*2.4,hh+w)}x.globalCompositeOperation='source-over';
   x.globalAlpha=al*(.62+.38*u);x.fillStyle=b?c.s:c.c;pill(x,cx-w/2,yt,w,hh,r);x.fill();
   if(L>0){x.globalAlpha=al*L*pul;const z=x.createRadialGradient(cx,yb-w*.5,0,cx,yb-w*.5,w*.62);z.addColorStop(0,'#fffdf2');z.addColorStop(.4,c.l);z.addColorStop(1,`rgba(${c.k},0)`);x.fillStyle=z;pill(x,cx-w/2,Math.max(yt,yb-w*1.2),w,Math.min(hh,w*1.2),r);x.fill()}
   if(u>0&&w>=(b?17:20)&&hh>=16){x.globalAlpha=al*u;x.fillStyle=b?'#fff':'#1c1236';x.font=`700 ${b?Math.min(13,w*.6):Math.min(14,w*.56)}px "BarlowSC",Targa,sans-serif`;x.textAlign='center';x.fillText(NOMI[m%12],cx,yb-Math.min(hh/2-5,6.5))}}
  else{x.fillStyle=b?c.s:c.c;pill(x,cx-w/2,yt,w,hh,Math.min(w/2,9));x.fill();if(w>=20&&hh>=17){x.fillStyle=b?'#fff':'#1c1236';x.font=`700 ${Math.min(14,w*.56)}px "BarlowSC",Targa,sans-serif`;x.textAlign='center';x.fillText(NOMI[m%12],cx,yb-Math.min(hh/2-5,6.5))}}
  x.globalAlpha=1}
 /* le sigle sopra le note, su un fondo appena scuro */
 for(const[g,y,a]of SG){x.globalAlpha=a;x.font='700 15px "BarlowSC",Targa,sans-serif';x.textAlign='left';const l=x.measureText(g).width;x.fillStyle='rgba(18,14,44,.72)';pill(x,20,y-21,l+12,19,6);x.fill();x.fillStyle='#ffcf97';x.fillText(g,26,y-6)}x.globalAlpha=1;
 /* contatto con i tasti */
 for(const[a,d,m,h,v]of vis){const e=t-a;if(e<0||a>=o.fine-.02||a<(o.inizio??-1e9)-.05)continue;const[kx,kw]=X[m],cx=kx+kw/2,c=COL[h];
  if(s===1&&e<.75){const f=1-e/.75;x.globalCompositeOperation='lighter';const L=ww*(3.2+2*v);x.globalAlpha=f*f*.95;x.drawImage(alone(c.k),cx-L/2,Y-L*.55,L,L*1.1);for(let i=0;i<7;i++){const z=i+m*9+Math.round(a*100),g=(rnd(z)-.5)*2.1,u=26+46*rnd(z+3),px=cx+g*u*e*1.5,py=Y-u*e*2.1+70*e*e,r=(1.2+1.7*rnd(z+7))*f;x.globalAlpha=f;x.fillStyle=c.l;x.beginPath();x.arc(px,py,r,0,7);x.fill()}x.globalCompositeOperation='source-over'}
  if((s===2||s===4)&&e<.7){const f=1-e/.7;for(const q of[1,.55]){x.globalAlpha=f*.8*q;x.strokeStyle=c.l;x.lineWidth=1.6;x.beginPath();x.ellipse(cx,Y-1,ww*(.4+2.4*(1-f)*q),ww*(.12+.62*(1-f)*q),0,Math.PI,2*Math.PI);x.stroke()}x.globalAlpha=f;x.drawImage(alone(c.k),cx-ww*1.3,Y-ww*1.3,ww*2.6,ww*2.6)}
  x.globalAlpha=1}
 x.restore();
 /* tasti premuti */
 for(const m in on)if(!nero(+m)){const[a,w]=X[m],c=COL[on[m].h],q=x.createLinearGradient(0,Y,0,H);q.addColorStop(0,c.c);q.addColorStop(s>2?1:.75,s>2?c.c:c.l);if(s<3)q.addColorStop(1,'#fff6e8');x.fillStyle=q;tasto(x,a+.6,Y,w-1.2,KH-1,Math.min(5,w*.2));x.fill()}
 for(const m of G.wh){const c=m%12===0,l=on[m];if(!c&&!l)continue;const z=Math.max(11.5,Math.min(15,ww*.52)),t=c?'Do'+(m/12-1):NOMI[m%12];x.font=`700 ${z}px "BarlowSC",Targa,sans-serif`;x.textAlign='center';const w=x.measureText(t).width+7,px=Math.max(w/2+1,Math.min(W-w/2-1,X[m][0]+ww/2));
  /* ogni Do col suo numero, anche sui tasti stretti; il Do4, quello centrale, in oro */
  if(!l&&(m===60||w>ww)){x.fillStyle=m===60?'#f0b44c':'#fbf4e7';pill(x,px-w/2,H-13-z*.86,w,z+7,5);x.fill()}x.fillStyle=l?'#241640':m===60?'#2b1640':'#5f5470';x.fillText(t,px,H-11)}
 neri(x,W,H,Y,o,G,on);
 if(s!==3){x.globalCompositeOperation='lighter';for(const m in on){const[a,w]=X[m],c=COL[on[m].h];x.globalAlpha=.5;x.drawImage(alone(c.k),a+w/2-ww*1.5,Y-ww*.8,ww*3,ww*2.4)}x.globalAlpha=1;x.globalCompositeOperation='source-over'}}
return{cascata,geo,nero}})();
function midiToKb(buf,title){const d=new DataView(buf);let p=0;
 const str=n=>{let s='';for(let i=0;i<n;i++)s+=String.fromCharCode(d.getUint8(p+i));p+=n;return s};
 const vlq=()=>{let v=0,b;do{b=d.getUint8(p++);v=v*128+(b&127)}while(b&128);return v};
 if(str(4)!=='MThd')throw new Error('MIDI non valido');const hl=d.getUint32(p);p+=4;const nt=d.getUint16(p+2),div=d.getUint16(p+4)||480;p+=hl;
 let tempo=0,tsig=0;const tracks=[];
 for(let t=0;t<nt&&p<d.byteLength-8;t++){const id=str(4),len=d.getUint32(p);p+=4;const end=p+len;if(id!=='MTrk'){p=end;continue}
  let tick=0,run=0;const on={},notes=[];
  while(p<end){tick+=vlq();let st=d.getUint8(p);if(st&128){p++;if(st<0xf0)run=st}else st=run;const ty=st&0xf0;
   if(st===0xff){const mt=d.getUint8(p++),l=vlq();if(mt===0x51&&!tempo)tempo=(d.getUint8(p)<<16)|(d.getUint8(p+1)<<8)|d.getUint8(p+2);if(mt===0x58&&!tsig)tsig=d.getUint8(p);p+=l}
   else if(st===0xf0||st===0xf7){p+=vlq()}
   else if(ty===0x90||ty===0x80){const n=d.getUint8(p),v=d.getUint8(p+1);p+=2;const k=(st&15)*128+n;
    if(ty===0x90&&v>0)(on[k]=on[k]||[]).push([tick,v]);else{const s=(on[k]||[]).shift();if(s)notes.push([s[0],tick-s[0],n,s[1]])}}
   else if(ty===0xc0||ty===0xd0)p+=1;else p+=2}
  p=end;if(notes.length)tracks.push(notes)}
 const bpm=Math.round(60e6/(tempo||500000)),two=tracks.length===2,out=[];
 tracks.forEach((ns,i)=>ns.forEach(([s,l,m,v])=>out.push([s/div,Math.max(.05,l/div),m,two?(i===0?'R':'L'):(m>=60?'R':'L'),Math.max(.25,v/127)])));
 out.sort((a,b)=>a[0]-b[0]);if(!out.length)throw new Error('MIDI vuoto');
 return {title:title||'MIDI',notes:out,bpm,beats:tsig||4,key:null,length:Math.max(...out.map(n=>n[0]+n[1]))}}
const NOTE=new Map(),leggi=(f,k)=>{if(!NOTE.has(k))NOTE.set(k,(async()=>{const[b,r]=k.split('/'),[c,g]=await Promise.all([f.cat(),f.gri()]),m=c[b]&&c[b].r.find(q=>q.k==='midi'&&q.da===r);if(!m)return null;const kb=midiToKb(await f.mid('ascolti/'+b+'/'+m.f),''),s=60/kb.bpm,G=g&&g[k];return{n:kb.notes.map(n=>[n[0]*s,Math.max(.05,n[1]*s),n[2],n[3],n[4]]),q:G&&G.b||[],bat:G&&G.b?G.bars.map(i=>G.b[i]).filter(x=>x!=null):[],bpm:G&&G.bpm,ton:G&&G.ton}})().catch(e=>{NOTE.delete(k);throw e}));return NOTE.get(k)};
async function vista(f,k,a,b){const D=await leggi(f,k);if(!D)return null;const l=D.n.filter(n=>n[0]>=a-.05&&n[0]<b-.03);if(!l.length)return null;/* tasti larghi (Paolo, 2/1/2027): si vede solo la zona che serve, di tutte e due le mani o di una. Su iPhone, se le mani sono lontane, si parte dalla destra */
  let lo,hi,h='';const due=l.some(n=>n[3]==='L')&&l.some(n=>n[3]!=='L'),zona=x=>{h=x;const m=(x?l.filter(n=>(n[3]==='L')===(x==='L')):l).map(n=>n[2]);lo=Math.min(...m)-2;hi=Math.max(...m)+2;while(hi-lo<23){if((hi-lo)%2)lo--;else hi++}lo=Math.max(21,lo);hi=Math.min(108,hi);while(isBlack(lo))lo--;while(isBlack(hi))hi++};zona('');if(due&&innerWidth<700&&hi-lo>36)zona('R');
  const n=D.n.filter(z=>z[0]>a-3&&z[0]<b+4),i0=D.bat.findIndex(z=>z>a-.15),nb=Math.max(1,D.bat.filter(z=>z>a-.15&&z<b-.15).length),bt=(b-a)/nb,cv=document.createElement('canvas'),cx=cv.getContext('2d');cv.className='pcas';cv.setAttribute('role','img');cv.setAttribute('aria-label','Le note che suona, sulla tastiera');let t0=a+.004;
  const ora=t=>{t0=t;const W=cv.clientWidth,H=cv.clientHeight,dp=Math.min(3,devicePixelRatio||1);if(!W||!H||!cv.isConnected)return;if(cv.width!==Math.round(W*dp)||cv.height!==Math.round(H*dp)){cv.width=Math.round(W*dp);cv.height=Math.round(H*dp)}cx.setTransform(dp,0,0,dp,0,0);const bi=Math.max(1,(hi-lo+1)*7/12),KT=Math.round(Math.max(56,Math.min(H*.52,W/bi*4.6)));CAS.cascata(cx,W,H,t,{n:h?n.filter(z=>(z[3]==='L')===(h==='L')):n,bat:D.bat,q:D.q,nb:1e9,lo,hi,sec:Math.max(1.6,Math.min(3.2,bt*2)),KH:KT,stile:4,inizio:a,fine:b,dp,num:x=>x>=i0&&x<i0+nb?x-i0+1:''})};
  new ResizeObserver(()=>ora(t0)).observe(cv);const T=[];for(const z of l)if(!T.length||z[0]-T.at(-1)>.045)T.push(z[0]);
  return{cv,ora,due,get h(){return h},mano(x){zona(x);ora(t0)},get t(){return t0},bpm:D.bpm,ton:D.ton,passo(t,v){const x=v>0?T.find(q=>q>t+.03)??T[0]:T.filter(q=>q<t-.03).at(-1)??T.at(-1);return[x,l.filter(z=>z[0]>=x-.01&&z[0]<x+.05).map(z=>z[2])]}}}
return{vista}})();

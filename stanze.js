/* Le tre stanze in fila: Diario, Domani, Oggi (Paolo, 26/12/2026). Si passa da una all'altra come con una carrellata: la parete scorre e la luce della barra scorre con lei.
   Diario sta nella pagina della Scuola, Domani e Oggi in oggi/: la copertina #rmc tiene la stanza sullo schermo mentre la pagina nuova si apre. */
/* l'alba di Parigi del giorno dopo (la stessa di oggi-sinc.js) */
window.ALBA=d=>{const[y,m,g]=d.split('-').map(Number),R=Math.PI/180,la=48.79,lo=2.36,T=Date.UTC(y,m-1,g+1),n=T/864e5-10957.5+.5-lo/360,M=(357.5291+.98560028*n)%360,C=1.9148*Math.sin(M*R)+.02*Math.sin(2*M*R),l=(M+C+282.9372)%360,tr=n+.0053*Math.sin(M*R)-.0069*Math.sin(2*l*R),de=Math.asin(Math.sin(l*R)*Math.sin(23.44*R)),w=Math.acos((Math.sin(-.833*R)-Math.sin(la*R)*Math.sin(de))/(Math.cos(la*R)*Math.cos(de)))/R;return(tr-w/360+10957.5)*864e5};
window.RM=(()=>{
const N=['diario','domani','oggi'],L=matchMedia('(orientation:landscape) and (min-width:900px)'),B=/\/oggi\//.test(location.pathname)?'../':'',MS=740,EA='cubic-bezier(.6,.02,.2,1)',
 F={diario:['casa/diario2.webp','casa/diario2-v.webp'],domani:['oggi/stanza/locale.webp','oggi/stanza/locale2-v.webp'],oggi:['oggi/stanza/larga3.webp','oggi/stanza/verticale2.webp']},
 src=k=>B+F[k][+!L.matches],G=B+'icons/giglio.webp',calma=()=>matchMedia('(prefers-reduced-motion: reduce)').matches,
 E=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e},esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const X=()=>{try{return JSON.parse(localStorage.getItem('scuola-oggi'))||{}}catch(e){return{}}},iso=t=>{const x=new Date(t);return`${x.getFullYear()}-${String(x.getMonth()+1).padStart(2,'0')}-${String(x.getDate()).padStart(2,'0')}`};
/* il giorno di pratica, da un'alba all'altra */
const oggi=()=>{const x=X(),g=(x.giorni||[]).slice(-1)[0];if(x.ses&&x.ses.d0)return iso(new Date(x.ses.d0).getTime()+432e5);if(!x.ses&&g&&window.ALBA&&Date.now()<ALBA(g.d))return g.d;const i=iso(Date.now()-864e5);return window.ALBA&&Date.now()<ALBA(i)?i:iso(Date.now())};
const due=r=>{const i=String(r||'').lastIndexOf(' in ');return i<0?[r||'','']:[r.slice(0,i),r.slice(i+1)]};
const tit=k=>{const x=X();if(k==='diario'){const d=new Date(oggi()+'T12:00');return[d.toLocaleDateString('it-IT',{weekday:'long'}),d.toLocaleDateString('it-IT',{day:'numeric',month:'long'})]}if(k==='domani')return due(x.fd&&x.fd.r);const g=(x.giorni||[]).slice(-1)[0];return due(!x.ses&&g&&g.rg&&window.ALBA&&Date.now()<ALBA(g.d)?g.rg:x.riga)};
const titolo=k=>{const[a,b]=tit(k);return`<h1 class="rmt"><b>${k}</b>${a?`<span class="rmx"><i>${esc(a)}</i><small>${esc(b)}</small></span>`:''}</h1>`};
const barra=(qui,va)=>{const n=E('nav','stn','<i class="stt"></i>');n.setAttribute('aria-label','Le stanze');n.dataset.q=N.indexOf(qui);for(const k of N){const b=E('button','',k[0].toUpperCase()+k.slice(1));b.type='button';if(k===qui)b.setAttribute('aria-current','page');b.onclick=()=>{if(k!==qui)va(k)};n.append(b)}return n};
const quadro=k=>`<div class="sto"><img class="fon" src="${src(k)}" alt="">${titolo(k)}</div>`;
let corre=0;
/* z = .stz della stanza di adesso */
function passa(z,qui,a,fine){if(corre)return;const n=z.querySelector('.stn');if(calma()){fine();return}corre=1;const d=N.indexOf(a)>N.indexOf(qui)?1:-1,w=z.querySelector('.rmw'),q=E('div','rmw',quadro(a)),im=q.querySelector('img');q.style.transform=`translateX(${d*100}%)`;w.after(q);
 const p=im.decode?Promise.race([im.decode().catch(()=>{}),new Promise(r=>setTimeout(r,500))]):Promise.resolve();
 p.then(()=>{z.classList.add('pas');if(n){n.dataset.q=N.indexOf(a);n.querySelectorAll('button').forEach((b,i)=>N[i]===a?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'))}const o={duration:MS,easing:EA,fill:'forwards'};w.animate([{transform:'none'},{transform:`translateX(${-d*100}%)`}],o);q.animate([{transform:`translateX(${d*100}%)`},{transform:'none'}],o);
  setTimeout(()=>{corre=0;try{sessionStorage.setItem('stanza-da',qui)}catch(e){}fine()},MS+20)})}
/* chi arriva: dalla casa si entra (come una porta), dalle altre stanze compaiono solo le scritte */
const arriva=z=>{let da='';try{da=sessionStorage.getItem('stanza-da')||'';sessionStorage.removeItem('stanza-da')}catch(e){}if(!da){scopri();return}z.classList.add(da==='casa'?'dac':'arr');setTimeout(()=>z.classList.remove('dac','arr'),900);const im=z.querySelector('.fon');(im&&im.decode?Promise.race([im.decode().catch(()=>{}),new Promise(r=>setTimeout(r,900))]):Promise.resolve()).then(()=>requestAnimationFrame(scopri))};
const scopri=()=>{const c=document.getElementById('rmc');if(!c||c.classList.contains('via'))return;c.classList.add('via');setTimeout(()=>c.remove(),320)};
/* la copertina: si mette mentre la pagina si apre, solo se si viene da un'altra stanza */
function copri(k){let da='';try{da=sessionStorage.getItem('stanza-da')||''}catch(e){}if(!da||da==='casa'||document.getElementById('rmc'))return;const c=E('div','stz'+(L.matches?'':' vt'),`<div class="rmw">${quadro(k)}</div>`);c.id='rmc';const g=E('span','gig',`<img src="${G}" alt="">`);c.append(g,barra(k,()=>{}));(document.body||document.documentElement).append(c);setTimeout(scopri,7000)}
return{N,L,src,G,titolo,tit,barra,passa,arriva,copri,scopri,oggi,due}})();

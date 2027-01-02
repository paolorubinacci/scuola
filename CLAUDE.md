# Scuola · istruzioni per Claude

Sito-scuola personale di Paolo: https://scuola.paolorubinacci.com (repository pubblico: tutti i contenuti sono cifrati).
Prima di toccare qualcosa: `git pull --rebase`. Più chat lavorano sullo stesso repository.

## Regola ferma sui contenuti
Il corso è l'unica fonte. Niente brani, esempi, contesti o spiegazioni che non vengano dal video o dal PDF della lezione,
a meno che Paolo non lo chieda. Il testo del PDF si cita alla lettera; il parlato si trascrive con i minuti del player del corso.

## Come costruire una lezione (video + PDF)
Prima di scrivere, confronta video e PDF e scegli una delle due forme. **Nel dubbio, sempre la forma B.**

**A · Intrecciata** (solo se video e PDF vanno nello stesso ordine e parlano degli stessi esempi):
trascrizione del video con i passaggi suonati (`clip`), e la parte del PDF inserita nel punto giusto.
Si usa solo se OGNI esempio del PDF corrisponde con certezza a un momento del video (stesse note, o il tutor lo nomina).

**B · Video integrale + PDF nel suo ordine** (quando l'ordine non coincide, o gli esempi del video sono diversi da quelli del PDF):
1. `{"t":"parte","id":"video","kick":"Parte 1","text":"Il video"}`, poi un blocco `film` con il video INTERO (niente tagli, niente rimontaggio):
   `{"t":"film","src":"clips/lN-film.mp4.enc","dur":"11:48","sezioni":[{"da":"0:05","a":"0:55","titolo":"…","testo":"lN-s1","pdf":["lN-pdf2"]}],"suonati":[{"da":"0:17","a":"0:31","label":"…"}]}`
   - `sezioni`: solo dove il cambio di argomento è chiaro da quello che dice il tutor. Titoli brevi, descrittivi, senza interpretazioni.
   - `suonati`: tutti i momenti in cui suona (sulla barra diventano segni dorati; toccandoli si ripetono in loop).
   - `pdf`: SOLO se l'associazione è certa (il tutor nomina quell'esempio, o suona esattamente le note scritte). Altrimenti niente link.
   - Il lettore mostra solo la sezione in corso (titolo, ‹ ›, i momenti suonati di quella sezione, che si ripetono in loop): niente liste lunghe.
   - Le partiture del PDF NON le abbina Claude: le abbina Paolo dal sito («🔗 Abbina partitura», per ogni momento suonato).
     Si salvano in `abbinamenti/abbinamenti.json.enc` ({"nola-7":{"1:26":["img/….png.enc"]}}); durante quel momento
     «♫ Partitura» le mostra sopra il video, in alto (lontano dalle mani). Sotto ogni partitura del PDF compare «▶ Nel video».
   - Sotto il video c'è l'indice delle sezioni (numerate come sulla barra). La trascrizione resta chiusa dietro «Accedi alla trascrizione»;
     il PDF resta intero, con titoli sobri numerati («PDF · 1») e un indice iniziale: il font Nola solo per i titoli delle Parti.
   - «Concetti chiave»: un riquadro quadrato per CATEGORIA (ritmo, armonia, musicisti…), con dentro l’elenco dei suoi concetti; mai due riquadri con la stessa categoria (il rendering raggruppa da solo per `g`).
2. Sotto, la trascrizione divisa con le stesse sezioni: `{"t":"h","id":"lN-s1","text":"…"}` + paragrafi `p` con `time` (i minuti diventano link al punto del video).
3. `{"t":"parte","id":"pdf","kick":"Parte 2","text":"Il PDF, nell'ordine in cui è scritto"}`, poi il PDF dall'inizio alla fine, nel SUO ordine:
   titoli `{"t":"h","id":"lN-pdf1","text":"…"}`, testo alla lettera (`quote`), partiture (`img`) con la loro tastiera (`kb`).
   OGNI partitura con note ha la sua tastiera (`kb`) subito dopo l'`img` (anche più di una). Dalla lezione 7 in poi
   (o con `"kbHide":true` sulla lezione) le tastiere sono nascoste: sulla partitura c'è un cerchietto in basso a destra,
   in una fascia sotto le note (non copre mai la partitura), che le mostra/nasconde. Il rendering lo fa da solo.
   **Partiture lunghe** (più righi, es. il chorus intero della lezione 10): un `img` per rigo con `"wide":true,"w":…,"h":…` (PNG ingrandito 3×)
   e subito dopo la sua `kb` a due mani con `"score":[{src,w,h,b0,len,map:[[battito,x 0–1],…]}]`:
   un cursore segue la partitura mentre suona. In testa una `kb` con tutte le battute, `"strip":true` e `"btn":"…"` (la partitura sta dentro la tastiera).
   **Ritagli:** niente scritte del rigo vicino, niente sigle o legature tagliate: `python3 tools/ritaglio.py controlla img/….png.enc` (nulla deve toccare il bordo), `rifila` dà il margine uguale.
   **Grandezza (regola di Paolo, 22/12/2026):** ogni spartito si vede SEMPRE intero, anche su iPhone; ingrandire è solo una scelta (lente `.zbt`, o un tocco sullo spartito: `zoomSpartito`).
   Mai lasciare una partitura lunga senza tastiera: si ingrandisce, si trascrive e si verifica ogni testa di nota sull'immagine.
4. Mai la stessa cosa in due posti; mai un argomento del PDF spezzato in sezioni diverse; mai un esempio del video
   presentato come se fosse quello del PDF (o viceversa) se non è certo.
5. «pratica»: ogni lezione ha `"pratica":[…]`, le cose su cui ci si può esercitare (dal video e dal PDF, brevi): diventano le scelte di «Su cosa ti sei esercitato?» e «Cosa stai registrando?».
6. «In breve» e «Concetti chiave»: riassumono il video e il PDF tenendoli distinti («nel video…», «nel PDF…»).

Peso (GitHub Pages: 1 GB per sito, 100 MB per file): nei video di Paddy Milner si comprime solo il riquadro della faccia (`addroi=0:0:1280:544:0.32`, crf 21), mani e tastiera restano nitide.
Cleary e i tutorial PianoGroove: risoluzione piena della registrazione (2360×1394), `-g 240` e un fotogramma chiave all'inizio di ogni passaggio. In futuro i video passeranno su Cloudflare R2.
Il video integrale: H.264 720p circa 1 Mbps, `-movflags +faststart`, tastiera di Soundslice compresa; sotto i 95 MB; cifrato con `tools/scuola.py enc`.
**Niente sigla** (regola di Paolo, 25/11/2026): il video comincia dopo i titoli iniziali del corso e finisce prima di quelli finali.
**Registrazioni di Paolo** (23/12/2026): se torna indietro o riprende in un secondo video, le giunzioni si trovano confrontando l'audio (è identico al campione); se ha accelerato il lettore, la percentuale si legge nella barra di Soundslice e si riporta a 1x (`rubberband` con timemap, video con setpts). Quando compare la barra di stato dell'iPad l'immagine scende di 32 px su 1640: il ritaglio la segue. Se è tornato indietro, quasi sempre è per una notifica comparsa in alto: tagliare PRIMA che appaia e controllare che non ne resti nessuna. Prova dei video in locale: server con Range, altrimenti `flusso` non va.
Nel blocco `film` si mette `"t0":"0:05"` = il minuto del player del corso in cui comincia il file: tutti i tempi (sezioni, suonati, trascrizione)
restano quelli del player del corso, il lettore li converte da solo. `dur` = minuto del player in cui finisce il file.

**C · Corso di Jon Cleary (`cleary`, PianoGroove)** — il file contiene SOLO i passaggi suonati, il parlato è tutto in trascrizione:
- blocco `film` con `"tagli":[[da,a],…]` (secondi del player del corso): il file è la somma dei tagli, il lettore converte i tempi. Tutti i minuti restano quelli del corso.
- `sezioni` = i «Lesson Chapters» originali (titoli e minuti dagli screenshot di Paolo). Un capitolo senza tagli porta al testo.
- `suonati` = un momento per ogni passaggio; nel testo, al punto giusto, un blocco `{"t":"mom","da","a","label","img"}` (stesso `da`): toccandolo il lettore si sposta lì, nel testo. MAI a schermo intero da solo (regola di Paolo, 22/12/2026): c'è il bottone ⛶.
- trascrizione integrale aperta (non dietro un bottone); i punti dubbi in `<span class="dub">[… ?]</span>`. Niente testi di canzoni.
- video accelerati: `p = velocità·t − scarto` (lo scarto si legge dal timer del player); audio riportato a 1x con pedalboard.time_stretch(high_quality=True), video con setpts, 30 fps, ritaglio 2360×1394, senza rimpicciolire.
- tutorial «Tipitina» (lezione 5 del corso, 12:44): per ora solo nel Repertorio (`ascolti/tipitina/rtutor`, versione `cleary`); quando si sistema il corso, recuperarlo da lì.
- colori in `.t-nola.t-jc` e `.course.nola.jc`.

**Repertorio · navigazione** (regola di Paolo, 23/12/2026: come i videocorsi, ben navigabile, font leggero quando i titoli sono tanti):
- elenco (`renderElenco`): un tocco sul brano porta DRITTO ai suoi pianeti, mai un passaggio in mezzo. Accanto al titolo le facce delle versioni; a destra la tonalità, grande, tutta dello stesso colore: mai associare le tonalità ai colori (regola di Paolo, 23/12/2026).
- ogni brano ha nel catalogo `ton`, `bar` (struttura in poche parole: «Blues di 8 battute»), `breve` (storia in due o tre frasi, da fonti verificate) e `strut` (la struttura in una frase, contata sul corso o sul Groove): si mettono sempre quando si aggiunge un brano. Ogni brano ha almeno una versione (`v`), così ha i suoi pianeti.
- ordine (regola di Paolo, 23/12/2026): `pri` nel catalogo; gerarchia chiara: titoli di sezione più grandi dei brani, con filetto; in cima, su una fascia sua e con brani più grandi, «Da registrare» (Junco Partner, Somebody Changed the Lock, Tipitina, Such a Night). Nell'elenco niente note sugli obiettivi (piano solo, con la band…): solo titolo, struttura, tonalità, facce.
- «Video» è solo per esecuzioni e live; tutorial e lezioni (`c`: Tutorial, Lezione) stanno nella scheda «Tutorial» (`TUTC`). Quando un brano è registrato o le priorità cambiano, si aggiornano lì.
- «Il brano» è la prima voce di ogni brano: storia, struttura e tutti gli spartiti, di qualunque versione (`mieBrano`).
- brano (`ascCosmo`): su iPad in orizzontale il cielo resta fermo a sinistra e il materiale scorre a destra (`.mondo`); si apre sempre su «Storia e struttura».
- più video nella stessa versione: si scelgono da un elenco (`.vsel`), uno solo alla volta in pagina. Il font Nola resta solo nel titolo «Repertorio» e sul sole.

**Repertorio · video:** già grandi, un tocco e partono, con la scritta del caricamento; comandi nostri (`videoCtl`), così a schermo intero restano i pallini degli strumenti.
Un tutorial navigabile è una risorsa `k:"video", c:"Tutorial"` con `dati:"<id>/film.json.enc"` = `{film:{…come sopra…,"intest":"Il tutorial"},testo:[blocchi h e p]}` (cifrato: il catalogo è pubblico). Le caricature stanno solo tra i pianisti del Repertorio (`v[].img`), mai nell'intestazione dei corsi.

## Home, colori e Groove (22/12/2026)
- **Home** (`renderHome`, `.t-home`): una casa di New Orleans con il cielo e la luce che seguono l'ora vera. Tre livelli diversi, mai sullo stesso piano (regola di Paolo, 22/12/2026):
  le PORTE sono i videocorsi (toccandole si aprono), i MAESTRI alle finestre (con la scritta sopra) il Repertorio, la BAND in strada il Groove (scritto sulla cassa). Niente bianco e blu, niente strisce o cartelli in più.
  Le immagini in `casa/` si rifanno con `tools/casa.py` (Blender: `pip install bpy potracer`; `base`, `apre` = 6 fotogrammi delle porte, `ferro` = ringhiera trasparente sopra i maestri) e `tools/casa_pubblica.py`;
  `ALTO=A` = frontone ad arco (scelto da Paolo il 23/12/2026; il nome resta con aria attorno, mai a filo della cornice), `ALTO=B` = fascia scura piena (con `alto` si rifà solo la parte alta). `punti.json` dà le posizioni in % di insegne, porte e finestre. Un corso nuovo = una porta nuova in `PORTE` e una riga in `PO`.
  **Cielo dinamico** (23/12/2026; per ora sempre l'ora di Parigi, regola di Paolo: niente posizione dalla rete, che con una VPN sbaglia; il viola chiaro non gli piaceva): `CIELO` calcola l'altezza del sole a Parigi, `cieloDipingi` disegna sfumatura, stelle, luna e nuvole, `casaLuce(data)` sfuma le quattro immagini trasparenti
  `casa/{notte,tramonto,mattino,pomeriggio}.webp` (variabile `LUCE` di `tools/casa.py`; porte che si aprono: `porta<n>-<luce>.webp`). Per provare un'ora: `casaLuce(new Date('2026-12-23T14:00:00+01:00'))` nella console.
  Ogni cambio alla casa va rifatto con tutte e quattro le luci (circa 30 minuti). Band scelta da Paolo il 23/12/2026 (`BAND=scelta`, predefinita): misure vere (contrabbasso 4/4, cassa da 22"), tappeto, i due strumenti girati uno verso l'altro con un angolo simile, contrabbasso a destra leggermente inclinato, in primo piano, mai nascosto dietro; «Groove» in Leckerli One (`fonts/LeckerliOne.ttf`). Per rifare solo la zona della band: `strada` (e `apre` per le porte), poi si incolla sulle quattro immagini.
  **Striscia dell'orologio** (regola di Paolo, 23/12/2026: il cielo continua, mai una fascia viola): la colora iOS con lo sfondo di `html`/`body`, che sulla home è `--ciel` (il blu in cima al cielo in quel momento); su iPad la colonna di destra parte dallo stesso colore e sfuma nel viola.
  **Ingresso** (`casaIntro`, regola di Paolo, 23/12/2026): mai la casa a pezzi né fasce di colore. Aprendo l'app c'è un cielo solo, come la schermata d'avvio; appena le immagini sono pronte la casa appare intera, al buio, si accendono i tre lampioni e sale la luce (2,3 secondi; di giorno senza lampioni). Una volta sola per apertura, un tocco lo salta.
  **Tutta la casa in una schermata, sempre** (regola di Paolo, 23/12/2026): misure con `100dvh` (mai `100vh`: su iPad e iPhone conta lo spazio sotto le barre di Safari); provare anche altezze ridotte (iPad 1180×712, iPhone 390×664). La casa riempie sempre la sua colonna, senza bordi vuoti: provare con i margini di sicurezza dell'iPad (`--safe-b:20px`), che Chrome non simula. In orizzontale la home è ferma (`.hpag` fissa): non si scorre e non rimbalza; semmai scorre solo la colonna di destra.
  I maestri alle finestre si avvicinano col cursore o al tocco e aprono il Repertorio. Solo pianisti (regola di Paolo, 23/12/2026; `altro` nel catalogo esclude chi non lo è, come Earl King): Paddy il primo a sinistra, Cleary l'ultimo a destra, tutti e cinque visibili su iPhone. Le caricature hanno tutte la stessa inquadratura.
  **Zone da toccare ben distinte** (regola di Paolo, 25/12/2026): fino alla soglia delle porte si aprono solo i corsi, anche dove passano piatti e manico del contrabbasso; sotto la soglia (dall'82,6%) solo il Groove.
  I tasti sulla figura hanno `position:absolute` DOPO `all:unset` (che lo toglie): se si cambiano, controllare con `elementFromPoint` che ogni figura apra la sua sezione.
  Sotto la casa solo l'essenziale (regola di Paolo, 23/12/2026): cosa vuole fare oggi, la prossima lezione, il Diario. Cronometro nella barra; obiettivi e sincronizzazione nel Diario.
  Le caricature arrivano dal catalogo (`v[].img`, cifrate): prima chi non ha una porta; dal sesto in poi alle finestre laterali.
  **Testata** (regola di Paolo, 23/12/2026): continua la fascia del titolo, stesso colore (`--hc`, deciso da `theme()`); mai una striscia bianca, mai la scritta «Indietro», mai il logo nel quadrato, mai il nome della pagina ripetuto.
  Solo il giglio trasparente (`icons/giglio.webp`, porta alla home) e il fuoco con i giorni; la freccia senza testo compare solo nelle lezioni, nei brani e nei singoli groove. Il titolo è sempre l'elemento più grande: «Continua» sta su una riga, con il solo contorno.
  **Colori degli strumenti:** niente azzurro. Tempo e metronomo mattone (Groove), pratica blu notte (mai ocra, regola di Paolo, 23/12/2026), libreria viola smorzato (`#533a6b`, mai più acceso degli altri: i colori della barra hanno tutti lo stesso peso); il Diario usa blu notte e oro.
  Ogni stanza ha i suoi colori: Paddy blu notte/oro, Cleary petrolio/corallo (`t-jc`), Repertorio viola (`t-rep`), Groove mattone (`t-gr`). Angoli vivi.
  **Ingresso con la password** (`#gate`, regola di Paolo, 23/12/2026: coerente con l'app, mai più pagina bianca): la stessa casa e la stessa luce della home, senza maestri; entrando si affacciano. Immagini d'avvio di iPhone e iPad in `icons/avvio-*.jpg`.
  L'app si apre sulla home. «Oggi» legge `pref.domani` in `progresso/stato.json.enc` (`{testo,t,da:'chat',quando:'Stasera',prima:'piano precedente'}`).
  In arrivo da Paolo: idee per la mano destra e per la sinistra, divise in categorie (una porta nuova). Niente contenuti inventati.
- **Barra** (`#dock`, `dkDraw`): la prima icona è la home, una casetta uguale alle altre (regola di Paolo, 23/12/2026: mai un cerchio a parte né il giglio), colorata di petrolio quando si è sulla home; in cima su iPad in orizzontale. Poi l'unico posto per gli strumenti, tre icone: tempo (metronomo e groove insieme, un solo numero), pratica (cronometro, registra, diario), brani.
  Su iPhone in basso, si rimpicciolisce scorrendo; su iPad in orizzontale sta in verticale nel margine sinistro. Regola di Paolo (22/12/2026): pochi pulsanti, solo gli essenziali, raggruppati per contesto; mai altri bottoni sparsi sulla pagina.
  Il groove della barra continua cambiando pagina; i loop pronti sono quelli salvati da Paolo e uno per registrazione (`dkPronti`): il giro intero più rappresentativo (`rap`, calcolato da `rappresentativo` in `tools/griglia.py`), mai il primo che capita.
  La libreria si apre sopra la barra, bassa (quattro brani in vista), con lo stesso vetro degli altri pannelli (`.dk-g`), e si riduce dal suo stesso bottone in basso. Il bottone del pannello aperto è colorato, uguale per tutti e tre, con la sua icona (mai una freccia).
  Tutti e tre i pannelli si aprono e si chiudono con la stessa animazione «a risucchio» dal loro bottone (`dkRisucchio`, regola di Paolo, 23/12/2026): mai transizioni diverse per uno solo.
- **Pratica automatica** (regola di Paolo, 23/12/2026): groove e ritmi non avviano mai la pratica; la avvia lui, o il metronomo (`autoPrac`).
- **Groove** (`#groove`, `#groove-<brano>-<reg>`): batteria (e basso) in loop su battute intere.
  `lavori/battute-*.json.enc` (Beat This!, SongFormer) + `tools/griglie-forma.json` (sezioni controllate a mano) → `python3 tools/griglia.py` → `groove/griglie.json.enc`.
  Un brano nuovo con tracce separate si analizza da solo (`battute.yml`, dopo «Ascolti»). Poi controlla le sezioni: note del basso per battuta, voce, forma del corso; scrivile in `griglie-forma.json`. Mai dare un nome (strofa, chorus) se non è certo: «Parte 1» e una nota.
  **Chi suona** (regola di Paolo, 23/12/2026): batteria, con il basso, tutta la band; a parte il tasto Piano (`st.on.piano`), che entra ed esce senza fermare il loop. Band senza piano = mix meno la traccia del piano (`np`). `nopiano` nel catalogo se il piano non c'è.
  Icone degli strumenti (`VSICO`, anche sui video): game-icons, CC BY 3.0; il contrabbasso è disegnato da noi. Velocità sempre in «bpm».
  Nel browser: `grAggancia` (ogni battuta sul colpo vero), `grAllinea` (fine allineata all'inizio), `grBuf` (giunzione continua), `vendor/rubberband/stira.js` (Rubber Band R3, attacchi della batteria copiati dalla registrazione).
  **Suono su iPhone e iPad** (23/12/2026: dal Web Audio partiva a scatti, rallentato e con rumori): lì i groove suonano da due lettori `<audio>` (`GREL`, `grSuona`), non dal Web Audio. Il loop cucito va al service worker («anello/…» in `tools/sw.tpl.js`), che lo serve come un WAV di 20 minuti a pezzetti;
  i lettori si sbloccano dentro il tocco (`grSblocca`); per cambiare velocità o strumenti il secondo parte muto, si allinea e si scambia. Mai versioni provvisorie: suona quello di prima finché il nuovo è pronto. Il groove scelto si prepara aprendo il pannello (`dkPrepara`). Al massimo sei tracce in memoria (`grDec`).
  Riaprendo l'app la velocità torna quella del disco. Il pannello della barra non si ridisegna mai sotto il dito (`dkPan`, `DK.giu`): il tocco andava perso e il − poteva restare premuto. Mentre suona qualcosa non si scarica niente per l'offline.
  **Per provare l'audio usare WebKit, non Chrome:** `apt-get install webkit2gtk-driver xvfb pulseaudio gstreamer1.0-libav`, MiniBrowser con user agent iPad via selenium, uscita registrata con `parec` e confrontata con il loop.
  I loop salvati da Paolo e le correzioni dell'uno: `groove/miei.json.enc` (non toccarlo a mano).

- **Una musica alla volta** (23/12/2026): il groove della barra ferma video e tracce del Repertorio (`dkZitti`), e un video o le tracce fermano lui. Tonalità sempre in italiano (Fa, Si♭, «min»), anche sulle tastiere.
- **Sincronizzazione** (`sincTutto`): manda tutto, poi rilegge da GitHub e dice «Tutto al sicuro» solo se c'è davvero ogni cosa di quel dispositivo (serve prima di reinstallare l'app). Senza chiave, `syncModal` si apre da sola sulla home: un tasto incolla la chiave dagli appunti.
  La chiave non va mai scritta nel repository, neanche cifrata.

- **Pagina di un corso** (`renderCourse`, regola di Paolo, 23/12/2026): i capitoli (`sec`) in una schermata, si apre un capitolo alla volta; su iPad le lezioni accanto, su iPhone sotto. Il font Nola è decorato: solo nel titolo del corso, mai su elenchi o tanti titoli vicini. Un capitolo con il nome di un brano del catalogo porta al suo mondo nel Repertorio.

## Pratica di oggi (`oggi/`, 25/12/2026)
- Lo strumento quotidiano (comping, lick in 12 tonalità, turnaround, brano nella tonalità del giorno, tecnica): pagina a parte, `oggi/index.html` apre `oggi/tool.html.enc` con la password già salvata. Si entra dal primo tasto sotto la casa (`data-oggi`).
- Media in `oggi/{audio,dischi,video,note}/*.enc`, stesso sale; i video passano da `flusso/oggi/video/…`, il resto lo decifra la pagina (`fetch` ridefinito in testa a `tool.html`).
- Per modificarlo: decifra `tool.html.enc` (salt|iv|testo), modifica, ricifra con `tools/scuola.py enc`, poi `pwa.py`.
- Stato in `scuola-oggi` (chiave `oggi` di PREFK: si sincronizza); i minuti vanno in `scuola-giorni` come il cronometro. Il tempo di una tappa parte solo quando si suona qualcosa aperto da «Oggi».
- Giro dei giorni (regola di Paolo, 25/12/2026): blues, New Orleans, jazz, funk; la tonalità gira a parte. Titoli: «Materiale» (non Repertorio) e «Comping»; font Nola solo nel titolo della pagina.
- **Voicing e concatenazioni solo dai didatti** (regola di Paolo, 25/12/2026): mai un accordo, un passaggio o una linea senza spartito, MIDI o video che li mostri. Trasporre va bene, ma ogni esercizio si sposta tutto insieme e tra una tonalità e l'altra al massimo di una quinta (`trE`), con una battuta vuota in mezzo.
- **Priorità: New Orleans.** Giro di sei giorni: New Orleans, blues, New Orleans, jazz, New Orleans, funk. Lo shuffle ribattuto (stile Chicago) sta solo in fondo alla pagina Comping, mai proposto. Blues: le 12 battute di Cleary lontano dallo shuffle, poi una tecnica del tutorial di comping. Jazz: il tutorial.
- La giornata si fa in due giri (metà tempo e poi l'altra metà), così le cose si alternano. Nessuna spiegazione a schermo: Paolo vuole che i metodi per restare costante siano impliciti.
- Solo esercizi dei corsi, note rilette sugli spartiti. Video tutti presenti (25/12/2026), compresi i «10 lick» e le otto tecniche del comping.

## Video e uso offline (23/12/2026)
- I video partono subito e si scaricano mentre si guardano: `videoIn` (pagina) + `flusso/<file>.mp4.enc` (service worker, `tools/sw.tpl.js`), che decifra solo i pezzi richiesti (AES-GCM = AES-CTR dal contatore 2; chiave in IndexedDB, `flussoPronto`). Se non va, si torna da soli al file intero. Per questo ogni mp4 va fatto con `-movflags +faststart` e cifrato con `tools/scuola.py enc` (stesso sale).
- `play()` va chiamato dentro il tocco, prima di ogni attesa: altrimenti iPhone e iPad lasciano il video fermo all'inizio.
- Un aggiornamento del sito riscarica SOLO i file cambiati (`IDS` in `sw.js`: impronta di ogni file, scritta da `tools/pwa.py`), uno alla volta e mai mentre si guarda un video (`offlineTutto`). Mai tornare a un magazzino nuovo per ogni versione: riscaricava centinaia di MB a ogni pubblicazione.

## Strumenti
- `SCUOLA_PW=… python3 tools/scuola.py decrypt|build|enc` (password: la dà Paolo; mai scriverla nel repository).
  `src/app.html` è il sorgente; `index.html` si rigenera con `build` dopo `decrypt` (prende i dati delle lezioni da `data.json`, che non si committa).
- Dopo ogni modifica: `python3 tools/pwa.py` (app offline).
- Trascrizione del parlato: dal sandbox i modelli non si scaricano. Cifra l'audio in `lavori/<nome>.audio.enc` e fai push:
  GitHub Actions (`parlato.yml`) scrive `lavori/<nome>.trascr.json.enc` con i tempi parola per parola.
- Se `git pull --rebase` va in conflitto su `index.html`/`sw.js`: prendi la versione del remoto, `decrypt`, riapplica la tua modifica a `data.json` o `src/app.html`, `build`, `pwa.py`.
- Prima di pubblicare: controlla la pagina su iPad in orizzontale e su iPhone (niente sovrapposizioni, pulsanti grandi abbastanza).

## iPad a tutta pagina, barra e matita (Paolo, 25/12/2026)
- **iPad in orizzontale**: la home è la casa intera a tutto schermo (`casa/larga-<luce>.webp`, `.hpag.larga`), Oggi è la stanza con cinque manifesti (`oggi/stanza/`). Niente colonne scure accanto al disegno.
- **iPhone e iPad in verticale** (25/12 sera): la casa cresce di un piano con le stesse due vetrine, cinque finestre soltanto, cielo sopra il tetto e poco selciato (`casa/alta-<luce>.webp`, `.hpag.alta`, `tools/scene/casa_alta.py`); Oggi ha i manifesti su due file (`oggi/stanza/verticale.webp`). Mai un elenco attaccato sotto un disegno: ogni cosa sta nella scena, senza rimpicciolirla.
- La vetrina di sinistra apre il **Diario**, quella di destra **Oggi**.
- **Barra**: su iPad nell'angolo in basso a sinistra, dove cade il pollice; Home sempre nello stesso punto. Verticale nelle pagine, orizzontale sul selciato della casa. Non copre mai testo né pulsanti: in verticale il testo le lascia una corsia di 96 px. I pannelli si aprono di fianco.
- **Nola Mardi Gras** solo per insegna, titoli di pagina e scritta scolpita OGGI. Cartelli, numeri, nomi e titoli interni in Barlow Semi Condensed.
- **Lampade di Oggi**: si accendono con i minuti suonati. Le finestre della stanza hanno gli scuri chiusi, perché di giorno abbiano senso.
- **Apple Pencil** (`matita.js`): la Pencil scrive sugli spartiti, il dito scorre. Nessuna modalità da attivare. La barretta compare solo quando si scrive, a destra se c'è margine, altrimenti nella testata. Segni in `scuola-mat-<spartito>`, sincronizzati.
- Scene 3D: `tools/scene/` (Blender, bpy); le trascrizioni MIDI automatiche dei brani vanno sempre dichiarate come automatiche.
- **Pratica di Oggi**: il tempo conta SOLO dopo «Inizia la pratica» e la conferma (1, 2, 3 o 4 ore). Esplorare, ascoltare o aprire una tastiera non conta mai. Pausa e ripresa a mano; riaprendo l'app resta in pausa.
- **Le mani** (`#mani-<brano>-<registrazione>`, motore del Groove + `renderMani`): trascrizioni MIDI divise in battute e sezioni con la griglia del Groove, piano dal disco, dalla tastiera o muto, batteria/basso/band, loop, velocità, tonalità, nota per nota, MIDI da scaricare. Serve un brano con tracce separate, griglia e `*-mid` con `da`.
- **Luna**: fase vera (`luna()`), sempre intera nello schermo.
- Julien Brunetaud: scrivere solo il nome, senza «Trio».
- **La principessa e il ranocchio** (`#bayou`, 25/12/2026): mondo a sé del Repertorio, il bayou di notte. Ogni ninfea grande è una canzone (`mondo:'principessa'`, `ord` nel catalogo, otto posti), dentro restano i pianeti con le versioni, con la palette `t-bay`. Ci si arriva dalla fascia nel Repertorio e dal cartello «Bayou» davanti alla casa. Niente personaggi né immagini Disney. Scene: `tools/scene/bayou.py`, `cartello.py`.
- **Pianoforte**: `piano/dinamiche/<nota>_<0-3>.mp3`, Salamander V3 a quattro dinamiche; `sampleFor(m,v)` sceglie il campione dalla forza della nota.
- **Balcone**: i ritratti sono solo cinque (Milner, Dr. John, Booker, Longhair, Cleary). Julien Brunetaud no, finché Paolo non manda il disegno nuovo.
- **Bayou, titolo**: il logo del film mandato da Paolo (25/12/2026), senza sfondo, in `img/principessa.webp.enc` (cifrato: non metterlo mai in chiaro nel repository).

## Cleary, lezioni 6 e 7 (25/12/2026)
- Paolo a volte registra a velocità diverse (100–200%): prima di tutto si legge il timer e la percentuale del player fotogramma per fotogramma e si ricava la mappa file → minuto del corso (tratti di velocità costante), poi video e audio tornano a 1x.
- **Le note vengono dai tasti che si illuminano di blu nel video** (`tools/cleary/tasti.py`): Do1 a x=106, tasto bianco 27,3 px a 1280 px di larghezza. Gli spartiti si leggono a occhio e si confrontano con quei tasti; le esecuzioni con i soli accordi scritti sono i tasti illuminati, scanditi sulle battute evidenziate in celeste.
- Il testo delle tastiere «come lo suona qui» = esecuzione, non spartito: mani ricavate seguendo i movimenti (vedi sotto).
- **Oggi, giorni in Do**: gli esempi di Jon Cleary vengono per primi in comping, lick, turnaround e tecnica (`inDo`, `diJC`, `primaJC`; regola di Paolo).
- Casa dell'iPhone: porte, finestre di Diario e Oggi e balcone sulla stessa scala e sugli stessi assi (x=±1,5); le aperture diminuiscono salendo (2,5 · 2,05 · 1,34).
- Trascrizioni, note e testi delle lezioni non vanno mai in chiaro in `tools/` (il repository è pubblico): restano solo in data.json cifrato.
- **Lezioni 8 («12 Bar Blues») e 9 («Frenchman Street Blues»)**: tutta l'esecuzione è in tastiera, rigo per rigo e intera col cursore; note = tasti illuminati, battute = riquadro celeste del video. Gli esempi della sinistra e della destra sono letti dallo spartito.
- Il MIDI «12-Bar-Blues-Performance» mandato da Paolo NON è l'esecuzione della lezione 8 (controllato: note diverse): viene dal Blues Masterclass.
- Programma del corso (dalla pagina di PianoGroove): 1 Course Introduction · 2–4 Rhythmic Studies · 5–7 Harmony & Improvisation · 8–11 Tunes & Arrangements. Il corso è completo: la 10 «Moonburn» è arrivata il 26/12/2026 (minuto del corso = file + 5,1 s). I titoli delle sue sezioni sono di Claude (i «Lesson Chapters» originali non ci sono ancora: se Paolo manda lo screenshot, si sostituiscono). Il pannello «Congratulations» copre gli ultimi 3,4 s: lì l'immagine è ferma e continua l'audio.

## Regole del 26/12/2026
- **Ogni volta che un disegno cambia geometria, cambia NOME** (`casa/alta3-*.webp` → `alta4-*`): il telefono può mostrare la pagina nuova col disegno vecchio ancora in memoria, e le scritte cadono fuori dai cartelli (è successo a Paolo). Nome da cambiare in `mob.py` e `home.py`.
- Le scritte dei cartelli si stringono da sole (`stringiInsegne`): mai fuori, mai sul filetto. Prova sempre con le misure del suo iPhone: 393×852, area sicura 59 sopra e 34 sotto, e con le scritte lunghe («Com’è andata oggi?», «New Orleans in Sol♭»).
- **Carattere di titoli e cartelli: Barlow Semi Condensed** (`BarlowSC`, in Oggi `Titolo`/`Targa`): a Paolo piace (Repertorio). NolaMardiGras resta per i titoli grandi. Le proporzioni delle scritte sui cartelli della casa le sceglie lui da un artifact.
- **Registrazioni con scorrimento**: Paolo a volte fa scorrere la pagina mentre registra. Si segue la barra grigia del player fotogramma per fotogramma, il ritaglio la segue, e alla fine si controlla che tutto il video resti fermo.

## Oggi: regole della pratica (26/12/2026, dette da Paolo mentre si esercitava)
- **Comping: uno solo al giorno**, corto (1–2 battute, massimo 4, massimo due accordi), ritmico, da portare nelle 12 tonalità. Altri esercizi solo se sono i passi del corso per arrivarci (metà del tempo resta a quello finale). Le forme intere (`fo:1`) stanno col brano del giorno. «Cambia comping» c'è sempre.
- New Orleans a famiglie: la **rumba** (Tipitina come modello) è un terzo dei giorni; dentro ogni famiglia si propone quello fatto meno (`giorni[].c`), e uno già girato nelle 12 tonalità (`k12`) non torna finché ce ne sono altri.
- Il tempo conta solo con un esercizio aperto e va alla tappa di quell'esercizio (`TAPPA`, `tocco`), anche in pausa. La lampada si accende solo a cose finite; nel comping cresce a ogni passo. Sotto i manifesti: «6 di 10′», poi «38′ fatti».
- «Avanti» passa prima agli altri esercizi della stessa tappa. La giornata non finita resta il giorno dopo; si può chiudere con la versione da un'ora.
- Ogni esercizio e ogni lick (blues, jazz, New Orleans, funk) ha: metronomo, batteria, batteria e basso, groove da scegliere, Ricomincia, 12 tonalità coi giri per tonalità, di seguito o con una battuta di conto. Un'anticipazione in levare è l'ultima nota del giro e fa da perno verso la tonalità dopo. Niente tastiera illuminata negli esercizi di comping, niente «La so in…».
- **Cose da provare dai corsi**: solo indicazioni dette dai maestri, con lezione e minuto; lui le prende o le scarta (`noi`). La prima: la sesta nell'accordo di I (Cleary 11, 3:16).
- Programma dei giorni (`prog`): lo decide lui, l'app glielo chiede quando chiude la giornata.
- **Sincronizzazione**: `oggi-sinc.js`, file `oggi.json.enc` sul ramo `dati` (non fa ripubblicare il sito); ogni voce vince con l'ora più recente, il cronometro acceso resta del dispositivo. Una voce nuova di `X` da sincronizzare va aggiunta a `VOCI`. I minuti della stessa giornata si uniscono tenendo i più alti; in alto a destra in Oggi si vede sempre «Salvato alle…» o, se manca la chiave o la linea, l'avviso con «Incolla la chiave». `oggi` non sta più in `PREFK` (riscriveva la giornata con uno stato vecchio). La giornata porta la data di quando è cominciata (`ses.d0`, fino alle 5).

## Le mani (26/12/2026)
- **Se c'è uno spartito, la divisione è quella dello spartito** (rigo sopra destra, rigo sotto sinistra): mai un taglio a un'altezza fissa. Le lezioni 8, 9 e 11 leggono le teste delle note dal rigo.
- Le trascrizioni dei dischi non hanno spartito: si segue ogni mano nel tempo (apertura, salti, posizione) e si prende il percorso più comodo. Provato sui pezzi con lo spartito: 90–99 note su 100 alla mano giusta.

## Bayou
- Nessuna freccia indietro in `#bayou`; la scritta del film è senza il marchio sopra. La pagina di un brano del mondo `principessa` non ha il sistema solare: `bayouSky`, ninfea al centro (`casa/bayou-acqua.webp`, `bayou-fiore.webp`) e versioni come lucciole.

## Rubare una frase, e scriverla (26/12/2026)
- Il disco sta **dentro** la pagina dove si scrive (`nastro` in `foglio.js`): bottone arancione = il pezzo scelto, in giro, dal 35% al 100%; i bordi del pezzo si trascinano. «La mia» risuona quello che ha scritto.
- **A mano** (`foglio`, Apple Pencil; col dito solo se la Pencil non è mai stata usata): si scrive e, alla fine, «Trasforma in note». Legge `MANO.leggi`: una piccola rete allenata sulla raccolta HOMUS (100 musicisti) dà il nome ai segni, la geometria trova travi, altezze, accordi, terzine, legature. Note giuste circa 9 su 10 su mani mai viste: dopo si corregge coi tasti, e le note dubbie sono indicate.
- Tasti: due tasti premuti insieme, o un tocco sopra o sotto una nota già scritta, fanno un accordo. Chiave e misura si scelgono. La bozza (`scuola-bozza`) resta sul dispositivo finché non si salva.
- Tono del furto: entra, esci, portala via, il bottino, i gradi. Mai frasi inventate in bocca ai maestri.

## Turnaround: cosa lo è e cosa no (26/12/2026)
- Paolo non si fida delle etichette dei corsi: prima di chiamarlo turnaround, controllare l'armonia e il testo. Milner chiama «turnaround» il **posto** (le ultime due battute): `fe2` e `fe3` sono riempitivi su Fa–Do, e l'app lo dice. `sos`, `slud`, `cro` sono passaggi che vengono prima.
- «Il Do che torna» (`tdo`, nc/oggi_ex4.py): Professor Longhair, ultime due battute di tutti i dieci chorus di «Tipitina» 1974, dal piano separato. Se una cosa non ha spartito la si propone lo stesso, dicendo da dove viene e facendola sentire sul disco («Rubala dal disco»).

## Oggi: titolo, proposte, salvataggio (26/12/2026, notte)
- Il titolo su iPad è testo (`.tit`): «OGGI» e accanto stile e tonalità **della giornata** («Blues in Do»), niente altro. La stanza è `stanza/larga3.webp` con le luci `z1..5.webp`, senza titolo dipinto (larga/stanza_senza.py). Su iPhone resta dipinto.
- Una giornata non è mai vuota: se tra i suoi materiali manca qualcosa per quello stile lo propone l'app (`PROP`). La tecnica scelta in un giorno resta fissata per quello stile (`X.fis`): nei giorni New Orleans tornano «I trilli del turnaround» finché non la cambia lui. La tonalità di un giorno si fissa con `prog[n].k`.
- I trilli di Cleary sono **trilli** (parola sua), non tremolo.
- `oggi-sinc.js`: se la chiave non si ricava si riprova; se il file in rete non si apre, si salva in `oggi-<dispositivo>.json.enc` (ramo `dati`), da unire a mano. Gli ultimi errori viaggiano nel campo `e`.

## Regole dette nella notte del 26/12/2026
- **La giornata va da un'alba all'altra** (`ALBA` in oggi-sinc.js, Parigi). Una giornata chiusa resta nella stanza, con i suoi minuti e le sue luci, fino all’alba; si può riaprire (`X.ria`, che vince nella sincronizzazione). Le cinque lampade della finestra di casa sono le stesse della stanza (`X.luci`, `g.lu`, `lampOggi`).
- **Testata uguale ovunque**: giglio sempre in alto a sinistra, giorni sempre a destra, a filo dei bordi. La freccia indietro è un pallino in basso a destra nello stile della barra (`#indietro`), mai nella testata.
- La barra gira sul perno della casetta passando da distesa (casa) a in piedi (altre pagine): `dkGira`.
- Trascrizioni su iPad: la colonna di sinistra sta tutta nella schermata (`mnAlt`). Nessuna pagina deve lasciare una striscia vuota in fondo.
- Bayou: su iPad il logo del film intero (`principessa.webp`), su iPhone quello senza la scritta sopra (`principessa2.webp`).

## Tre stanze: Diario, Domani, Oggi (26/12/2026)
- In fila da sinistra: **Diario** (il passato: verde petrolio, libri, scrittoio) · **Domani** · **Oggi** (blu, quadri, pianoforte). Il domani sta in mezzo: è una scelta di Paolo e non va spiegata nell'app. Si passa con la pillola `.stn`, sempre nello stesso posto; la stanza nuova entra dal lato giusto (`sessionStorage stanza-da`).
- **Domani** (`/oggi/#domani`, `nc/domani.js`): un ristorante di New Orleans prima dell'apertura, disegno nostro (non una copia di Tiana's Place: è Disney). Cinque lavagne e cinque pentole al posto dei quadri; toccando si sceglie e sotto la pentola si accende il fuoco. Le scelte stanno in `X.prog[n]` = {s,k,c,lick,ta,br,tec} e valgono quando quel giorno arriva (all'alba, se oggi è chiusa). Il libro apre la pagina di domani del Diario, il pianoforte porta a Oggi.
- **Diario** (`#diario`, `#diario-AAAA-MM-GG`, `#diario-quaderni` = quello vecchio): a sinistra ciò che ha suonato (`g.rg`, `g.tx`; in corso `X.fg`, domani `X.fd`), a destra scrive: «A mano» (matita.js, chiave `mat-dia-<data>`) o «In testo». Deve motivare, non confondere: la volta prima, ultimi sette giorni, totale.
- Disegni: Blender `stanza_diario.py`, `stanza_locale.py` (iPad e `alta` per iPhone). Geometria nuova = nome di file nuovo.
## Comandi uguali dappertutto (26/12/2026)
- Giglio in alto a sinistra = casa, sempre nello stesso punto. Freccia tonda in basso a destra = indietro. Mai frecce in alto a sinistra. Nelle stanze niente freccia.
- La barra della pratica è una pillola che galleggia, non una striscia. Forme tonde in tutta Oggi; le targhe «Materiale» e «La giornata» restano come sono.
- Prima di aggiungere una funzione in Oggi controllare che il nome non esista già (`colpo` doppio aveva rotto il loop).

## Le tre stanze hanno un solo scheletro: `stanze.css` e `stanze.js` (26/12/2026, pomeriggio)
- Misure, titolo (iPad accanto, iPhone sotto), barra Diario/Domani/Oggi e pallino stanno lì e valgono per la pagina della Scuola, per `oggi/index.html` e per lo strumento. Non rifarli in una stanza sola.
- Nelle tre stanze niente barra degli strumenti e niente «Inizia la pratica»: c'è la barra delle stanze e **un pallino** in basso a destra (Diario: i quaderni di prima; Domani: scrivi; Oggi: play, anello dei minuti, freccia quando il passo è finito, luna quando è chiusa).
- Passaggio: `RM.passa` (la parete scorre e la luce della barra scorre con lei, 740 ms). Tra due documenti la copertina `#rmc` tiene la stanza sullo schermo. Dalla casa si entra in Diario e in Oggi con la stessa animazione (`dentro`, poi `dac`).
- I quaderni di prima si aprono dai libri sulla mensola, dallo scaffale o dal pallino: mai una targa.
- **Scritte**: nei quadri e nelle lavagne passa `ordina()`; un titolo lungo va a capo e si stringe, mai fuori. Prima di pubblicare: `t81.py` (tutti i titoli possibili) e `t82.py` (tutte le pagine). Niente frasi di riempimento («Tocca per scrivere», «La giornata è ancora da suonare»): se non c'è niente si mostra il programma, o la carta a righe.
- L'inchiostro del Diario sta solo sulla pagina di destra (`.dcar`), così è uguale su iPad e iPhone.
- Le vecchie migrazioni di Oggi non devono passare sopra ai dati arrivati da un altro dispositivo.

## Comping, cascata e pianoforte (26/12/2026)
- Comping: i voicing semplici vanno SEMPRE sulla forma intera (blues 12 battute; jazz progressioni come 2-5-1-6). Solo le figure New Orleans complesse (roll, frasi) stanno su 2 battute, massimo 4 e massimo 2 accordi. Ogni tecnica del tutorial ha il suo video, con Piano, Accenti, Niente, e gli stessi accenti nel lettore in tutte le tonalità.
- Prima di cambiare un esercizio (comping, lick, turnaround, tecnica; Oggi e Domani) si apre l'anteprima: video, tastiera, suono; poi «Scegli questo» o «Vedi gli altri».
- Cascata delle note: disegno «Bayou» uguale ovunque. In alto le note sono lucciole, verso i tasti diventano nastri netti col nome. Acqua e lucciole restano una finezza: mai a scapito della leggibilità.
- Pianoforte: `piano/c7/` viene dagli originali del Salamander (Yamaha C5, A. Holm, CC-BY 3.0), 7 dinamiche. `piano/dinamiche/` è quello vecchio, tenuto per chi ha ancora la pagina in memoria: si può togliere più avanti.
- Pagina di un esercizio in Oggi: tutto in una schermata, senza scorrere. iPad: a sinistra video o spartito, a destra tastiera e comandi; iPhone: due schede. I bottoni che galleggiano non coprono mai i comandi (prova: t96 nel lavoro locale).
- Libro delle stanze: righe e scritte passano da `RM.libro` (stanze.js), che segue la forma vera della pagina. Mai righe dritte in CSS sopra il libro disegnato.

## Le mani nei brani di piano solo (27/12/2026)
- Un brano senza traccia `drums` è `st.solo`: la guida per colpi e battute (`grGuida`) è il piano isolato, o `mix` se è solo strumentale. Mai chiedere `drums`: dava «HTTP 404» in tutti i brani del DVD di Dr. John.
- Comandi: con la voce → Disco / Tastiera / Muto e «Da solo / Con la voce»; strumentale → solo Disco / Tastiera. Scelta salvata a parte (`mani-solo`).
- Aggiungendo un tipo nuovo di registrazione, premere play in `#mani-…` per OGNI brano prima di pubblicare.

## Turnaround e DVD di Dr. John (27/12/2026)
- **Materiale → Turnaround** (`#turnaround`; un esercizio solo: `#x-<id>`): a famiglie (`g`, nell'ordine di `EX`). La prima voce è la base, le altre sono varianti rientrate. Ogni riga dice la fonte (`fo2` o `l`) e cosa c'è: video, tastiera, spartito. In fondo quello che turnaround non è (`Riempire…`, `Passaggi…`). Paolo dirà quali tenere e quali togliere: gliene basta una decina.
- Un turnaround uguale a uno che c'è già, con piccole variazioni (roll, trilli, tonica sotto), va nella sua famiglia, mai come famiglia nuova.
- **Ogni `cl` deve avere il suo file** `oggi/video/<id>.mp4.enc`: i 15 video del DVD mancavano e «Come lo suona» non partiva. Prima di pubblicare, aprire e far partire ogni esercizio.
- Brani del DVD, forme dette da Paolo e contate sulle note: All by Myself, C.C. Rider (ultimo 12 + 1), Frankie and Johnny (rhumba alla Longhair) = giri da 12 in Do; Blueberry Hill = sezioni da 8 in 12/8. Mai un'intro di una battuta staccata dal giro, mai 24 per 12 (`unite` in `griglie-forma.json`).
- Trascrizione del piano nel sandbox: `pip install transkun audioop-lts`, e se `torch.jit.script` manca sostituirlo con l'identità. Seconda prova con l'audio alzato di un semitono, poi si confrontano.
- **Più chat pubblicano insieme**: committare PRIMA di `git pull --rebase` (mai `stash pop` + `add -A`), e prima del push controllare che `grep -c '^<<<<<<<' index.html src/app.html` dia 0. `oggi/tool.html.enc` è cifrato e git non lo fonde: decifrare le tre versioni e unirle con `git merge-file`.

## Oggi: si modifica sulla versione pubblicata (27/12/2026)
- `oggi/tool.html.enc` non si ricostruisce da zero: si decifra l'ultima versione su origin, si cambia il pezzo che serve, si cifra di nuovo. Così il lavoro delle altre chat resta.
- Turnaround: elenco per lezione, nell'ordine in cui sono presentati. Uno sta sotto un altro (`v`) solo se l'insegnante o il PDF lo presenta come sua variazione. `no` = non è un turnaround, sta in fondo; `d` = la nota sul dubbio.
- I principali sono `X.sc.ta` (al massimo 15), i nomi in codice `X.nomi`: li decide Paolo, gli altri non si cancellano.
- `drj:1` = le frasi del tutorial su Dr. John, pagina `#drjohn`: note lette dai tasti accesi sullo schermo e controllate sull'audio.
- **Anteprime (regola di Paolo, 27/12/2026)**: il tasto di ascolto nelle liste suona l'audio originale (`oggi/video/an-<id>.mp4.enc`, elenco `ANT`), tagliato dove la frase viene suonata; la tastiera solo se l'originale non esiste. Ogni voce nuova nasce con la sua anteprima, e si controlla il livello dell'audio, non solo che «parta».
- **Le frasi rubate sono lick (Paolo, 27/12/2026)**: per averne uno bastano i due punti sul disco (`da`, `ab`), stile New Orleans di partenza; le note sono facoltative. `es:1` = scritta a parole da «Ho studiato altro». `valeL` dice se una frase vale come lick, `conNote` se ha le note: spartito e groove solo con `conNote`.
- **Una cosa sola per tappa (regola di Paolo, 27/12/2026)**: quello che sceglie prende il posto di quello che c'era, mai in aggiunta. Si passa da `studia(t,id)` (e `lascia` per togliere); `tecDi` dà sempre un solo esercizio; il comping scelto parte senza i passi (`solo:1`), che si rimettono con un tocco.

## Frasi scritte a mano (28/12/2026)
- La trascrizione automatica della scrittura e l'inserimento coi tasti a Paolo non vanno bene: **da rifare con lui**. Intanto «A mano» → «Salva» tiene il foglio com'è (`f.ink` impacchettato da `impacca`/`spacca`, `f.im` = righe e misure del foglio) e vale come lick (`haInk`, `valeL`). «Trasforma in note» resta una scelta secondaria; salvando a mano le note trascritte si buttano. Il foglio si rilegge con `foglioL`.
- Con un clone parziale non lanciare `tools/pwa.py` (perderebbe i file mancanti dall'elenco): si cambia solo l'impronta del file in `IDS` e la versione.
- Foglio a mano, misure (Paolo, 28/12/2026): due righi su iPad, in cima a ognuno la fascia degli accordi (`FASC`) e poi molto spazio per le note alte (`im.su`); i fogli più vecchi si allargano da soli (`misF`). Accordi in `f.sg` = [rigo, x, sigla], sigle inglesi: bottone «Accordo» o un tocco della Pencil nella fascia; toccandoli si cambiano, trascinandoli si spostano.
- **Oggi ↔ Diario passa da Domani** (Paolo, 28/12/2026): `RM.passa` attraversa la stanza di mezzo senza fermarsi, 1050 ms, con la luce della barra allo stesso passo.

## Scrittoio del Diario (28/12/2026)
- `casa/diario4.webp` e `diario4-v.webp`: lampada a sinistra, calamaio di cristallo con penna d'oca a destra (Paolo: la penna di prima sembrava una cannuccia). Rifatto in Blender: `tools/scene/calamaio.py`, `scrittoio_specchio.py`, `calamaio_monta.py`.

## Giorni saltati (Paolo, 28/12/2026)
- In Oggi, play → «Oggi non posso» (anche da «La giornata»; vale pure per ieri e l'altro ieri): motivo e giorno del recupero, entro tre giorni. Il recupero è una doppia sessione: almeno due ore nello stesso giorno (118′ contati). Un giorno doppio ne recupera uno solo.
- Dati in `X.sal` = [{d, m, r}], sincronizzati (`VOCI`). Le regole stanno in un posto solo, `SALTI` in `oggi-sinc.js`: le usano Oggi, il cartello della casa (`oggiRiga`), il Diario (`dSalto`) e i giorni di fila (`streakDays`).
- La serie resta accesa finché si può recuperare; il giorno recuperato conta, uno perso la spegne. Se il giorno scelto passa senza doppia, il recupero slitta da solo fino al limite.

## I Do sulle tastiere (Paolo, 28/12/2026)
- Ogni Do porta sempre il suo numero (Do2, Do3…), anche sui tasti stretti; **Do4 = Do centrale (MIDI 60), sempre in oro**, con la riga dorata nella cascata. Mai scrivere solo «Do».
- In «Le mani» la legenda dice in che zona sta ogni mano nelle battute scelte (es. «Sinistra Do2–Do4»): gli serve per capire in quale ottava accompagnare quando c'è il basso.
- Legenda sotto la tastiera di «Le mani»: **sinistra a sinistra, destra a destra**, come le note (Paolo, 28/12/2026).

## Palestra di scrittura (`scrivi/`, Paolo, 28/12/2026)
- Pagina a sé, senza contenuti dei corsi, che funziona senza rete: Paolo insegna la sua mano (segni New Orleans per primi, battute da ricopiare, parole), prova tre modi di inserire le note e dice come vuole il suo sistema.
- Salva in IndexedDB `nola-scrivi`; con rete e chiave manda tutto cifrato (stessa cifratura di `oggi.json.enc`) in `scrittura-<dispositivo>.json.enc` sul ramo `dati`. Tratti: `s` = liste piatte x,y,pressione,ms; `g` = misure del foglio (`sp` spazio, `y` prima linea dall'alto).
- Il bottone sulla casa è stato tolto il 29/12/2026 (i dati sono arrivati tutti); la pagina resta a `/scrivi/`.
- Safari su iPhone e iPad non ha il Web MIDI: una tastiera USB non arriva a un sito.

## Trascrizioni del piano rifatte (28/12/2026)
- 32 brani: tre passate del riconoscimento (originale, un semitono sopra, uno sotto) e un giudice allenato su piano vero di Dr. John mescolato a una band. **Mai togliere le note gravi perché «la fondamentale è nel basso isolato»**: il separatore la dà quasi sempre al basso (in «Goin’ Back» ne mancavano 350).
- Verifiche fatte: le gravi non sono il basso che trapela (tempi diversi di 20–27 ms, forma d’onda diversa); risuonate, somigliano al piano isolato più di prima.
- Mani: percorso con apertura al massimo di 16 semitoni e senza salti impossibili, pesi tarati sugli spartiti dei corsi e sulle mani di Dr. John viste dall’alto nel DVD.
- **Percentuali di accuratezza: si dicono a Paolo in chat, mai nell’app.**
- Pagina `domani/`: programma di due sessioni senza rete (scrive in `X.prog`), con l’elenco cifrato `lista.json.enc`: rifarlo quando cambiano gli esercizi.

## Pianoforte e tastiera vera (28/12/2026)
- `piano-motore.js`: motore del pianoforte (AudioWorklet dal vivo, node per fare i file): 16 forze per nota, livelli pareggiati tra note vicine, tasti, risonanze, pedale anche a metà, stanza. Campioni in `piano/cs/` (Yamaha C5 «Salamander V3», A. Holm, CC BY 3.0): 111 MB, **fuori da `IDS`**: li scarica solo `tastiera.js` nella cache «nola-piano».
- `tastiera.js`: compare solo dove c’è il Web MIDI (Safari no: su iPad MIDIWeb Browser). Suona, registra col clic o libera, partitura a due righi, MIDI. «Leggero» = 7 forze, scelto da solo se la memoria non basta.
- La «Tastiera» delle pagine Le mani usa ancora `piano/c7/`: passare al motore nuovo solo se Paolo lo chiede dopo il confronto.
- **Doppia sessione**: nel giorno di recupero, chiusa la prima giornata, Oggi propone «Comincia la seconda sessione» (`X.due`), con quello scelto in `domani/` (anche la nuova: `prog[n].nuova`).

## Mani da sole, e giri con l'attacco (Paolo, 28/12/2026)
- «Le mani»: di base tutte e due; `st.mn` = 'L' o 'R' fa sentire e vedere una mano sola. Il disco non si può dividere: con una mano sola suona la tastiera, e tornando a tutte e due torna la scelta di prima.
- `lev` in una sezione della griglia (quinto valore in `griglie-forma.json`) = battute di attacco prima della battuta 1: si vedono col punto e non si contano. «All by Myself»: il primo giro ha l'attacco e 11 battute (contato su voce, IV e V).

## Due sessioni in un giorno (Paolo, 29/12/2026)
- Le sceglie prima di cominciare in `domani/` («Due sessioni»). La prima è una giornata normale; chiusa la prima, Oggi propone «Comincia la seconda sessione» (`X.due`, `SECONDA`, `NV2`).
- La seconda con `prog[n].nv` è la **nuova** («La rumba»): Nel groove (`rz`, i tipi di rumba), Ruba (`rb`), Comping blues, Lick, Turnaround. Ordine in `ORD()`, minuti in `MINU()`. La rana dorme sulla poltrona e suona quando il comping è fatto (solo iPad in orizzontale). La giornata di sempre non cambia e non ha la rana.
- Tipi di rumba: uno per disco, contati sulla sinistra del piano, mai inventati. Ogni tipo ha il disco da cui viene.
- **Registrare una frase** (`VOCE`): quando non riesce a scriverla la suona e si registra (IndexedDB `nola-voci`, copia cifrata `voce-…` sul ramo `dati`). Una frase può essere un lick o un comping (`f.tp`).
- `sw.js`: se una copia è sul dispositivo la rete ha al massimo 2,5 secondi, poi si usa la copia. Mai tornare ad aspettare una rete muta: in volo l'app restava bianca.
- Alla pagina «Due sessioni» si arriva da dentro l'app: «Due sessioni in un giorno» sotto «Quanto tempo hai?», ne «La giornata» e nel cambio stile di Domani (`dueL`).
- **Animali, regola completa (Paolo, 29/12/2026; da fare mercoledì 30/12 dopo le 19:30, iPhone e iPad)**: comping jazz = coccodrillo in Oggi e rana nel Diario; comping blues = rana in Oggi e coccodrillo nel Diario. In Oggi dorme e suona a comping finito. Nel Diario, toccandolo, si apre il diario dei giorni passati di quel genere (rana = blues, coccodrillo = jazz): NON cambia animale. Martedì 29, seconda sessione: solo la rana.

## Trascrizioni nel Repertorio (Paolo, 29/12/2026)
- Un riquadro deve dire **che cosa si apre**: brano, pianista e disco («Fess at Home, 1973», «Dal vivo a Londra, 1983»), con chi suona. Mai descrivere il lavoro fatto («Il piano, battuta per battuta»). `trCard`; una sola trascrizione = riquadro grande.
- Nel catalogo ogni registrazione ha `disco` e `con`: si mettono SEMPRE aggiungendo un brano. Se il disco non si sa, si chiede a Paolo, mai inventarlo (mancano i due Junco Partner di Booker e Dr. John).
- Senza traccia di basso niente tasto «Con il basso» (`MNB`).

## Lick jazz sul 2-5-1-6 (Paolo, 29/12/2026)
- Un lick jazz è un esercizio (`EX`, `c:'lick'`, `j:1`) più una voce in `LIK` (`lk:3`, `ex`): pagina uguale al comping, stesse basi e opzioni, 12 tonalità. Destra = il lick, sinistra = le guide tones, per rinforzare il comping. Il primo è `jl1`; gli altri della raccolta «Major II V I Turn Around Licks» si aggiungono allo stesso modo.
- Nei giorni jazz, se Paolo non sceglie altro, il lick è `jl1` (`tocca`).

## Giorni jazz: turnaround e tecnica (Paolo, 29/12/2026)
- Il giro del jazz è **II V I VI, un accordo per battuta**, mai I VI II V: il turnaround è `gtj` (accordi della sinistra letti dallo spartito dei «Major II V I Turn Around Licks»). `gt` e `op` (I VI II V, due accordi per battuta) restano solo per il blues.
- Tecnica nei giorni jazz, se non sceglie altro: `acd`, acciaccature con un dito solo a due mani (`tecDi`). La sinistra è aggiunta da Claude su richiesta sua, e la pagina lo dice.

## Comping jazz: errore corretto, interfaccia da rifare con Paolo (29/12/2026, 19:14)
- **Nel 2-5-1-6 jazz il I è maggiore settima (Fmaj7), mai settima di dominante**: vale per i voicing e per la base. Il tutorial di comping è un BLUES: le sue ultime quattro battute (F7, due accordi per battuta) non sono un 2-5-1-6 jazz e non si propongono nei giorni jazz. `tj1` porta a `tjg`.
- L'interfaccia di comping e lick va rifatta (aspettare gli esempi di Paolo): **una sola**, uguale per guide tones, lick e giorni blues/jazz con rana e coccodrillo. **Al centro la backing track, fatta bene, con tutta la sequenza degli accordi visibile, divisa per battute, che passa da una tonalità all'altra.** Video e trascrizione MIDI servono (per vedere le mani) ma vengono dopo. Niente scritte incomprensibili tipo «Giro 1, battute 9–12».

## Minuti suonati fuori dall'app (Paolo, 29/12/2026)
- Se con la pratica accesa passa a un'altra app (YouTube), iOS ferma la pagina e il cronometro. Al ritorno Oggi chiede se contare i minuti (`minutiDl`), nella tappa giusta; «Aggiungi minuti suonati fuori dall'app» sta anche ne «La giornata» e in ogni tappa. I minuti passano sempre da `aggiungi(p,sec)`: tappa, passi del comping e Diario.
- **Doppia sessione = due ore in tutto** (Paolo, 29/12/2026): due sessioni da un'ora bastano, mai obbligarlo a due ore l'una. Nel giorno di recupero si parte proponendo 1 ora.
- Seconda sessione: i due quadri della rumba («Nel groove», «Ruba») hanno la cornice d’oro (`stanza/oro-z.webp`, `oro-y.webp`); 29/12: 20, 25, 30 comping, 10 lick, 5 turnaround.
- Minuti scelti da lui per una giornata sola: `prog[n].mi` = {d: durata sostituita, m: [comping, lick, turnaround, brano, tecnica], t: nome}, in un giro solo (`MIEI`). Il 29/12: 35, 15, 10, 25, 5 (30 minuti di tecnica per lui sono troppi).

## Playlist nella libreria (Paolo, 30/12/2026)
- `LQ` / `LQA` in `src/app.html`: «Playlist» (tutte le registrazioni, di seguito), ordine casuale (`lib-caso`), ripeti il brano. Tenendo premuto un brano (480 ms) si apre «Metti in coda», con la versione da scegliere: parte subito dopo quello in ascolto, anche a caso.
- Un solo lettore `<audio>`, mai ricreato: si sblocca nel tocco (`lqSblocca`) e il file del brano dopo è già pronto (`lqPronto`), così continua a schermo spento. Un brano che non si apre si salta. Una musica alla volta: `libZitto`.
- In Oggi, Diario e Domani (`oggi/`, un altro documento) la playlist si ferma.

## Ruba, rifatto (Paolo, 30/12/2026)
- Dove il brano ha la trascrizione, «Ruba» apre SUBITO «Le mani» (`goMani`): niente ricerca a orecchio, niente pagina in mezzo. Lì il riquadro `data-rbk` (`rubaD`, `rubaS`) salva le battute scelte: nome in codice e uso (Per gli assoli, Comping, Turnaround), senza cambiare pagina.
- Passaggio dei dati: Oggi scrive `X.fu` {k, p, r, da, nb}; la pagina della Scuola conta i secondi visibili in `scuola-ruba-sec` e mette le frasi in `scuola-ruba-coda`; al ritorno `tornato` aggiunge i minuti alla stessa tappa (senza chiedere), riprende la pratica e salva le frasi (`f.mb` = {k, da, n}).
- Salvare una frase non fa MAI partire la tappa Lick (`SALVD`). Niente scrittura a mano né sul pentagramma da «Ruba»: arriverà una notazione simile a Finale.
- La pagina con la forma d'onda resta solo per i dischi senza trascrizione.
- Anche i sette dischi di base (`tippl`, `tipdj`, `junco`, `jplong`, `lock`, `such76`, `such99`) aprono le loro mani: `b`, `r`, `ma` si aggiungono sopra `goMani`. Tolti gli «Accenti» dal comping (fuori tempo, Paolo 30/12/2026): non rimetterli.
- Per i dischi senza trascrizione un solo tasto «Salva», con gli stessi tre usi e il nome già proposto («Titolo 1»).

## I giorni New Orleans sono un brano solo (Paolo, 30/12/2026)
- Superata la sera stessa da Paolo: **si comincia da Esplora** (`NBR`, `espN`, `X.esp` con `s:'nola'`), conto alla rovescia di 45 minuti al massimo, sempre obbligatorio nei giorni New Orleans; i minuti usati contano come pratica (tappa 3). È completa, e la luce si accende, quando ci sono le quattro ricette (`RS`): groove o tecnica, comping (un voicing), frase della destra, turnaround. Ognuna va almeno scritta a parole o registrata; la notazione arriverà. «Ruba» non esiste più.
- Poi una tappa per ricetta (`pRic`, 15′ l'una nella versione da un'ora): comping, frase e turnaround in quattro tonalità, col metronomo (piano solo) o con la band (le mani col piano muto, `X.fu.semi`).
- Le ricette stanno in `X.ricO` (giornata in corso o prossima) e `X.ricD` (preparate in Domani mentre quella di oggi è aperta): chiudendo la giornata D diventa O. In **Domani** c'è lo stesso Esplora: chi prepara la sera prima parte dalle quattro tappe. Disegno uguale nei due casi.
- Rumba, esempi: «Tipitina», «Her Mind Is Gone», «Frankie and Johnny» (`EBR.nola`).
- Pratica avviata dalla home senza aprire pagine: alla fine si sceglie tra Groove, Comping, Frase, Turnaround (`QUATTRO`), e i minuti vanno in quella tappa di Oggi (`scuola-min-coda`), senza contarli due volte.
- La seconda sessione, se non sceglie, è il giorno dopo del programma (`prova` 0), non più «La rumba», che resta una scelta in `domani/`.

## Comping e lick jazz: una pagina sola, con la base vera (Paolo, 30/12/2026)
- `pJz` in `oggi/tool.html.enc`: comping (`tjg`) e lick (`jl1`–`jl10`: `j:1`, `h` di quattro accordi, `len:16`) hanno la stessa pagina. Al centro le tonalità con gli accordi, uno per battuta; battuta in corso e tonalità dopo in evidenza, un tocco su una riga parte da lì. Nel comping niente tastiera; nel lick solo se la chiede, in una tonalità sola.
- La base è quella sotto i lick dell'MP3 di Paolo «Major II V I Turn Around Licks»: basso e batteria separati dal piano, quattro giri veri (`oggi/audio/jz1-<bpm>-<tonalità>.mp3.enc`; un impulso 0,2 secondi prima della musica dà l'inizio esatto). Mai rimettere basso e batteria finti nei giorni jazz.
- `jl2`–`jl10` sono trascritti in automatico dall'audio (45 frasi in tutto): titoli veri solo dagli screenshot di Paolo.

## Ogni giorno New Orleans, più jazz o blues (Paolo, 30/12/2026)
- Prima sessione New Orleans; seconda jazz o blues, a turno (`altro2`). Il funk non torna da solo.
- Jazz e blues (`JBR`, `ses.jb`): due tappe sole, comping 15′ e lick 15′, stessa base. Primo giro a 110, secondo a 130; tonalità per quarte o nell'ordine che sceglie lui (`X.cj`). Comping: posizioni split (terza e settima a sinistra; quinta e nona, o tredicesima e nona, a destra), poi close voicing; mai le guide tones da sole. Resta lo stesso finché non lo cambia. Il lick blues va su un solo accordo di settima, per quarte: manca la base blues.
- **Esplora** (`X.esp`, `X.tes`): conto alla rovescia di 45 minuti, un brano, le mani. Nei giorni jazz e blues è una cosa in più, mai obbligatoria. Senza scriverla (o registrarla) una frase non si guadagna; premio = un oggetto per il coccodrillo (jazz) o la rana (blues). Pensata anche per pop e funk.

## Scrivere le note (Paolo, 30/12/2026)
- `notaEd` in `oggi/tool.html.enc` (sorgente del pezzo: cercare «la notazione»). Regole sue: niente tastiera; pentagramma grande che scorre; durate e pause sotto, e la scelta resta; alterazioni sopra, si accendono e poi si tocca la nota; stessa verticale = accordo; stessa nota = rossa, e tenendola premuta si sposta; stanghette e pause mancanti da sole; il punto anche dopo, su una nota o un accordo già scritto, e se non c'è posto si blocca e decide lui che cosa togliere; toccando la chiave o la misura si cambiano; sigle sopra il rigo, che suonano come un pad; play sempre.
- Dati: `nt` = {m, k, rg: S|B|2, sw, bpm, R, L, ac}; ogni cosa ha `t` e `d` (un quarto = 24), le note sono [passo, alterazione vera]. Sta nelle ricette, nelle frasi e nelle scoperte (`.nt`); `ntCarta` la mostra e la suona, `ntTras` la porta in un'altra tonalità. Mai obbligatoria per completare Esplora.
- La rana c'è anche su iPhone e iPad in verticale nei giorni blues, sulla poltrona (`stanza/poltrona.webp`).

## Oggi e Domani: solo il titolo (Paolo, 31/12/2026)
- Accanto a OGGI e DOMANI niente stile né tonalità («Blues in Do»): blues e New Orleans non si alternano più, stanno nello stesso giorno; se è un giorno jazz o blues lo dice l'animale. Vale anche per l'insegna della casa. Accanto (sotto, su iPhone) c'è solo la **data**, come nel Diario, in tutte e tre le stanze (`tit` in `stanze.js`; Paolo, 31/12/2026, 02:44). In Domani, toccando il titolo si cambiano stile e tonalità.

## Rana e coccodrillo: la pratica blues o jazz (Paolo, 31/12/2026). Vale questo dove contrasta con quanto sopra
- I cinque quadri di Oggi sono **sempre New Orleans** (Esplora, Groove, Comping, Frase, Turnaround). Blues o jazz, a turno (`altS(n)`, `prog[n].a`, `ses.a`, `g.a`), stanno nell'animale sulla poltrona: rana = blues, coccodrillo = jazz (`stanza/cocco-*.webp`). Dorme finché il comping non è fatto.
- Toccandolo si apre subito a tutto schermo il **comping** (`pJb`, `#jb-1`), poi **Lick** (`-2`) ed **Esplora** (`-3`, pratica in più). «Vedi il tutorial» (`-0`) è un tasto, non conta. Griglia a sinistra e comandi a destra su iPad, sotto su iPhone. Nel lick la griglia resta identica e sotto si aggiunge solo la frase scritta; la tastiera è solo a richiesta, senza cascata, coi tasti lunghi come quelli veri (`tasL`).
- Al primo play chiede «Vuoi avviare la pratica?» (`PRS`): mai farla partire da sola. «Ascolta il lick» lo suona una volta sola; ritoccando si ferma. Minuti in `ses.sec[5]` e `[6]` (una `ses` può avere cinque o sette parti: mai scartarla per la lunghezza).
- **Sempre due giri** di tutte le tonalità, il secondo più veloce, velocità modificabili: comping 110 e 130, lick 90 e 100 (`X.cj.cv`, `.lv`). Comping: posizioni split, per tutti e due (`X.cj.tc`).
- Jazz: solo 2-5-1 (accordo I per due battute), 4 volte per tonalità, 12 tonalità per quarte. Base `oggi/audio/jk1-<90|100|110|130>-<tonalità>.mp3.enc`: dal video di Paolo «2-5-1 All Keys, no piano», già suonato in tutte le tonalità (mai trasposto). Niente 2-5-1-6 né 1-6-2-5 finché non lo chiede.
- Blues: 12 battute, una volta per tonalità, 8 tonalità in quest'ordine: Sol, Do, Fa, Si♭, Si, Mi, La, Re (anche meno, se vuole). Il giro è quello del tutorial: I IV I I · IV IV I VI · IIm V · **I VI · II V** (due accordi nelle ultime due battute, `H12B`). Base `bb-<bpm>-<tonalità>`: contrabbasso e batteria veri del video jazz di Paolo, montati quarto per quarto nella tonalità giusta, mai trasposti. Mai lo shuffle di Chicago.
- **Lick blues: un solo accordo di settima, 8 battute per tonalità** (base `bd-…`), stessa sequenza; niente dischi lì.
- «Cambia backing track» (`BTK`, `bt-*.mp3.enc`): i dischi New Orleans da 8, 12 e 16 battute con batteria e basso, senza piano né voce, ognuno con la sua griglia, nella tonalità del disco e in quelle vicine (`ks`: da due a tre in più, si traspongono solo basso, chitarra e fiati, mai la batteria); partono dalla velocità del disco (`X.cj.bv`).
- Lick del giorno: `jScegli`, ▶ fa sentire l'originale. I lick jazz sono nati sul 2-5-1-6: nella quarta battuta il 6, 7 e 8 suonano sul VI.
- **Pratica breve** (`emDl`, `X.eme`): 10 o 15 minuti, metà comping e metà lick, quattro tonalità per volta; conta per i giorni di fila e la giornata resta aperta. Sta in «Quanto tempo hai?», «La giornata» e «Oggi non posso».
- Esplora: sempre 45 minuti, è un timer.

## Porta a casa, ovunque (Paolo, 31/12/2026)
- `portaCasa(o)` in `src/app.html`: un solo pannello per prendere un passaggio da corsi e tutorial (`film`, `clip`), tastiere degli spartiti (`kbHTML`), video e dischi del Repertorio, mani e groove. Si ritoccano inizio e fine (mezzo secondo), si sceglie Lick / Comping / Turnaround / Groove, lo stile e il nome. «Salva e trascrivi» apre subito la notazione in Oggi (`#trascrivi-<id>`). Ogni lettore nuovo deve averlo.
- In Oggi: `f.vi` = {s: file cifrato, a, b, au}, `f.nt` = le note (da una tastiera arrivano già scritte, `ntDaKb`), `pasV(f)` = il lettore del passaggio in giro e rallentato. Una frase scritta vale come lick su tutte le basi (`conEv`). In fondo alla lista si trovano solo i lick dei corsi: i suoi vengono prima.
- **Esplora è un timer che gira in tutta l'app** (`espGiro`, `espDove`, `espChip` nella testata), non un brano solo.
- **Notazione** (Paolo, 31/12/2026: «quasi perfetta», non cambiarne il funzionamento): le terzine sono gruppi (`n.tz` = {r, t, u}); mettendo una nota terzinata nascono subito i tre posti; dentro il gruppo ogni durata è terzinata; un solo 3 per gruppo, con la parentesi se la trave non basta (`ntGruppi`). Click sempre presente, bpm e tastiera sia nella scrittura sia nel rigo da leggere (`ntCarta`, `ntTas`). Un tocco a destra di una nota vale il posto dopo. Una frase scritta si vede con questa notazione anche nella pagina del lick.
- **Esplora non parte mai da un brano** (Paolo, 31/12/2026, 02:23): «Comincia» avvia il timer e apre l'app (`espGiro('')`); la scorciatoia porta a corsi, Repertorio, Groove; «Torna dov'eri» usa `scuola-esp-qui`. Quello che porta a casa durante Esplora New Orleans riempie da solo la ricetta giusta (Groove, Comping, Frase, Turnaround) se è vuota.
- Nei corsi ogni momento suonato della sezione ha il suo «Porta a casa» accanto (`.fmr`); lo stesso tasto c'è a schermo intero e, quando qualcosa suona e il tasto non si vede, in una pillola che segue (`casaPil`, `CASAU`). Nel pannello l'inizio e la fine si trascinano, o si fissano mentre suona («Comincia qui», «Finisci qui»). I tasti «Porta a casa» sono sempre dorati.
- **Il bottino di Esplora** (Paolo, 31/12/2026, 02:51): `bottino.js`, un solo disegno per la pagina della Scuola e per Oggi. Quattro pentole di colori diversi (Groove, Comping, Frase, Turnaround) che si riempiono; se ne prendono quante se ne vuole. «Chiudi l'esplorazione» chiede quale usare solo dove ce n'è più di una; le altre restano nel Materiale, in «Le mie» (filtro per tipo). Mai chiudere Esplora da sola quando le quattro sono piene.
- Finché Esplora è in corso c'è una pentola nella barra (`espChip`, `data-k=esp`), in ogni pagina, col tempo e quanti pezzi: toccandola si apre il bottino lì dove si è, mai Oggi o Domani. Niente più striscia nella testata.
- Passaggio dei dati: `scuola-ruba-coda` (presi), `scuola-ruba-via` (tolti), `scuola-esp-chiusa` {f, t, sc} (chiusa dalla Scuola): li legge `tornato` in Oggi.
- **Torna dove l'hai presa** (Paolo, 31/12/2026, 03:06): ogni cosa salvata ricorda da dove viene (`f.lez`, `f.mb`, `f.vi`, `f.kt`, `f.tab`) e ci riporta: stesse battute, stesso punto del video, stesso spartito. Vale nel bottino, nel Materiale, nelle ricette del giorno e nella pagina del lick (`tornaB`, `tornaVai`; dalla Scuola `tornaLi`; passaggio `scuola-torna`). La fonte è scritta sotto. `f.ap` = i suoi appunti.
- Nelle mani e nei groove «Porta a casa» sta accanto al nome delle battute, sempre in vista. Toccando il 3 una terzina si scioglie; toccando il video della trascrizione si allarga.
- **Notazione, secondo giro** (Paolo, 31/12/2026, 03:14): gomma per la singola nota (`T.g`, `gomma`), acciaccature fino a tre (`T.a`, `e.gr`), toccando tra due note se ne inserisce una e le altre si spostano, terzine intere (`inserisci`); le note si allargano finché la battuta non riempie il foglio (`fx` in `ntSvg`); «Tastiera» prende il posto dello spartito (`.nte.sot`).
- Mentre Esplora è in corso nessuna tappa si accende («Frase, in pausa» era un errore): `TAPPA` risponde null tranne che nelle pagine della rana e del coccodrillo.
- **La barretta di «Porta a casa»** (Paolo, 31/12/2026, 03:18): `casaPil` / `.cpil`, sempre in fondo allo schermo e uguale ovunque: dice che cosa si sta per prendere (`el._casa()` di ogni lettore, o le battute scelte) e il tasto dorato. Mai un tasto da cercare scorrendo, mai riquadri quadrati. Quello che è già a casa resta dorato per sempre, con il suo nome: battute (`.grbs .oro`, `.gror`), passaggi dei video (`.fmr.oro`, `.fm.oro`); lo dice `presi()`.
- **Bottino e menu** (Paolo, 31/12/2026, 03:24–03:38): `bottino.js` (tolte le frasi di prima dove contrastano). Toccando una pentola si apre con dentro tutto quello che ha preso; ogni pezzo ha la sua pagina: prima la SUA trascrizione (`nota.js`, la stessa notazione di Oggi), il video solo se lo chiede, mai fasce nere, pausa/velocità/loop, appunti, «Torna dove l'hai presa». Alla fine una pagina sola, «Il menu di domani», con l'assaggio di ognuno; si può cercare altro per una cosa sola. Pentole disegnate in 3D (`oggi/stanza/pentola-<tipo>-<0..3>.webp`, `tools/scene/pentole.py`), coerenti con la cucina di Domani.
- **Trascrivere vedendo** (Paolo, 31/12/2026, 03:34): se il disco ha la trascrizione MIDI, sopra lo spartito c'è la cascata delle SUE note (`cascata.js`, `PASSO.vista`), rallentabile, in giro, nota per nota. Mai la tastiera sotto mentre scrive: solo se la chiede, per rivedersi. `nota.js` e `cascata.js` sono copie del codice di Oggi e di «Le mani»: se cambia lì si rifanno.
- **Ingredienti** (Paolo, 31/12/2026, 03:34): `ingredienti.js` (`ING`), 50 ingredienti veri, mai piatti pronti, mai obbligatori. `f.ic` = id; si sceglie in «Porta a casa», nel bottino e nella pagina della frase; si vede nelle liste, nelle battute dorate e nei quadri di Oggi e Domani al posto del volto. Dalla Scuola passa a Oggi con `scuola-ruba-coda` o `scuola-ruba-ic`.
- **Esplora non è un quadro: è una finestra sempre aperta a sinistra** (Paolo, 31/12/2026, 04:09–04:27; seconda versione nell'artifact «La finestra di Esplora», da costruire nell'app dopo il suo sì). Oggi: finestra a sinistra, quattro quadri sopra il piano, dischi sotto la finestra. Domani: finestra al posto delle mensole, sempre sul mercato; quattro lavagne e quattro pentole. In Oggi dà sul mercato solo se manca la spesa, altrimenti sulla strada all'ora vera. Sul davanzale UN cesto se ha scelto icone, barattoli se non ne ha: toccandolo si vede e si cambia. Toccando la finestra partono i 45 minuti e si esce davanti alla casa, col mercato montato finché Esplora è in corso (nessuna pagina del mercato). Scene: `tools/scene/oggi_finestra.py`, `casa_mercato.py`, `domani_nicchia.py`, `domani_monta.py` (con `lib_locale.py` al posto di `lib.py`).
- **Libri, dischi, mappamondo e barattoli** (31/12/2026): modellati in Blender (`tools/scene/libri.py`) e montati sulle stanze (`tools/scene/monta_libri.py`): dorsi veri con nervature, tasselli e titoli, pagine, mappamondo con i continenti (Natural Earth), barattoli appoggiati. File nuovi: `casa/diario5*.webp`, `oggi/stanza/locale4.webp`, `larga4.webp`, `verticale3.webp`.
- **Colori dei quattro tipi, uguali ovunque** (Paolo, 31/12/2026, 04:19): Groove rosso scuro, Comping crema, Frase viola, Turnaround verde: pentole (`pentola2-*`), lavagne, quadri, scritte (`TC`, `TL` in `bottino.js`).
- **La pagina di un pezzo** (`BOT.vedi`, `carta`): una schermata, mai scorrere su iPad: a sinistra il lettore, a destra «Torna dove l'hai presa», ingrediente, appunti, Trascrivi, Cambia. In alto Indietro e Chiudi. Mai «Torna a Esplora».
- **Andata e ritorno**: ogni «Torna dove l'hai presa» scrive `scuola-rit` {u, id, n}; `ritPil` tiene in vista «Torna a …», che riporta alla stessa schermata (`oggi/#vedi-<o|d>-<ricetta>`, `oggi/#pezzo-<id>`, o il bottino sul posto).
- **La pentola sta sempre nella barra**: spenta, apre «Andiamo al mercato?» (per domani, per oggi, decido dopo: `e.g`); passa a Oggi con `scuola-esp-via`. Alla fine, nel menu, si può cambiare: oggi, domani, un'altra volta (`m` = solo nel Materiale).

## Una schermata, sempre (Paolo, 31/12/2026, 06:17)
- **Regola**: ogni schermata che si apre deve stare in una pagina sola, su iPad e su iPhone. Si scorre solo se il contenuto è lungo per natura (testo di una lezione, PDF, elenchi). I comandi principali stanno sempre nella prima schermata. Prima di pubblicare si prova una giornata intera (mercato, quadri in ordine sparso, rana) e si misurano le pagine che scorrono.
- **Lezione** (`lzSchede`, `lzApri`): schede Video, PDF, Testo, In breve; si apre sul video, con il primo fotogramma (`_ant`). Su iPad video a sinistra, sezione e indice a destra; su iPhone l'indice si apre toccando il titolo della sezione. `scrollIntoView` apre da solo la scheda giusta. Lezioni senza video intero: Lezione, In breve.
- **Le mani e il Groove**: su iPhone prima le battute della sezione scelta, poi i comandi; le altre sezioni sono una riga. La barretta «Porta a casa» sta sotto la colonna di sinistra, mai sopra i comandi.
- **Porta a casa**: su iPad il passaggio a sinistra, le scelte a destra. **Ingredienti**: tutti in vista su iPad, quattro schede su iPhone.
- **Esercitarsi su un quadro** (`pRic`, `.r2`): passaggio, quattro tonalità, metronomo e band in una schermata. L'ordine dei quadri lo decide lui.
- **Scegliere cosa va in un quadro** (`ricSc`): prima quello che ha già in casa, poi «Vai al mercato», poi «Scrivi o registra». Mai più «Torna a Esplora».

## Finestre, mercato, animali (Paolo, 31/12/2026, 05:24–06:17)
- Oggi e Domani hanno le stesse due finestre a ghigliottina, nello stesso punto e della stessa misura (`FP` in `stanze.js`): cambia solo quello che si vede fuori (`oggi/stanza/fin-<o|d>-<s|d><m|s><g|t|n>.webp`). In Oggi mercato finché manca la spesa, poi strada, con cesto o vasi sul davanzale. Mai scritte sulle finestre, mai zoom.
- Di giorno le stanze sono più chiare (`…6g`), senza fasci di luce; `html[data-luce]` = g, t, n.
- Quattro quadri nei giorni New Orleans (`.q4`); un quadro vuoto ha solo il nome fra due filetti, niente play né minuti.
- **Mercato davanti alla casa** (`casaMerc`, `casa/mer-<larga|alta>-<luce>.webp`): solo mentre Esplora è in corso, sopra la casa di sempre. Scene `casa_mercato.py`, `casa_alta_mercato.py`; carretti dritti, mai storti.
- **La pentola nella barra c'è sempre**, spenta; accesa solo durante Esplora. Toccandola chiede solo «Vuoi andare al mercato?», qualunque giorno sia; per quando usare la spesa si decide alla fine.
- **Esplora della rana e del coccodrillo** (`mercJ`): stesse regole del mercato, più i brani di quel genere. Quello che prende diventa il lick della pagina; se lo scrive, lo registra o lo annota guadagna un oggetto (`oggi/stanza/premi.webp`, ordine di `OGT`).
- **Diario**: sulla poltrona dorme l'animale che NON è in Oggi (`genDia`); toccandolo si aprono i giorni di quel genere (`#diario-blues`, `#diario-jazz`).
- Il turno tra blues e jazz passa solo se quella parte è stata suonata almeno tre minuti (`altS`, `genOggi`, `alt` in `domani/`): altrimenti si ripropone.
- In verticale il pavimento continua sotto la barra (riflesso dell'immagine): mai una striscia vuota.
- **Quadri: una figura sola** (Paolo, 31/12/2026, 07:49; `figR`): l'icona dell'ingrediente se l'ha scelto, altrimenti il volto del pianista. Figure, nomi, frasi e minuti allineati nei quattro quadri; il play è una pillola piccola sulla riga dei minuti, mai più larga. Le scritte dei quattro quadri stanno SEMPRE alla stessa altezza, con o senza figura, col play o senza. I volti si ritagliano dentro il loro anello dorato (115%) e l'anello lo disegna il CSS.
- **Finestre in verticale**: più grandi e più basse, sull'iPhone tagliate a metà dal bordo dello schermo (`FP[1]`, `*7-v.webp`); stesso punto in Oggi e Domani.
- **Risparmio** (Paolo, 31/12/2026, almeno fino al 4 gennaio 2027): meno crediti possibile. Un solo giro di modifiche, una sola prova con tutto insieme, poche immagini da guardare.
- **Carretti visti da dentro**: invertiti rispetto alla casa. Da fuori rosso a sinistra e verde a destra; dalle finestre di Oggi e Domani verde a sinistra e rosso a destra.
- **Diario, terzo giro** (Paolo, 31/12/2026, 08:03): si sfoglia col dito come un libro (`dSfoglia`, `dDito`: su iPad il foglio gira sul dorso, su iPhone sul bordo sinistro; la Pencil scrive e basta); `renderLibro` rifà solo il foglio, mai lo sfondo. Toccando fuori dal libro si chiude, anche nella pagina dell'animale. Segnalibro rosso lungo quanto il libro. In `#diario-jazz` e `#diario-blues` solo comping e lick davvero di quel genere. L'animale del Diario dorme, legge o mangia, un giorno per volta (`posDia`).
- **Passaggio tra le stanze**: `.pas` è la classe del passaggio (`.stz.pas`): non usare mai `.pas` per altro senza `:not(.stz)`. Una regola omonima spostava la stanza di 14 px: era la striscia blu in basso e lo scatto.
- **Due animali in arrivo, rimandati** (Paolo, 31/12/2026, 08:09–08:16; non lavorarci finché non lo chiede): procione = pop (cappello bianco, giacca e pantaloni bianchi, camicia nera, occhiali neri; col comping pop canta al microfono), maiale = funk (camicia rosso scuro a fiori arancioni, occhiali tondi rossi, tastiera a tracolla). La prima versione non è al livello di rana e coccodrillo: più comici, meno umani, testa più grande, niente gambe né vestito lunghi; il maiale molto più grasso, più funk e meno giocondo; il procione deve credersi un figo.
- **Tra le stanze** (Paolo, 31/12/2026, 08:49): si passa anche con uno swipe forte e deciso (in `stanze.js`, clicca la barra). Su iPhone la mezza finestra a destra di Domani e quella a sinistra di Oggi sono UNA finestra sola, stessa scena; tra Diario e Domani c'è la parete (`muro-d*.webp`). La barra dell'iPhone sta al centro esatto, anche con la pentola.
- **Animazioni di rana e coccodrillo**: webp animati, mai più fogli da scorrere: in Oggi `rana3-*`, `cocco3-*` (96 pose), nel Diario `rana5-*`, `cocco5-*` (dorme e legge 72, mangia 120). La rana mangia una zuppa, il coccodrillo la pasta; il coccodrillo dorme lento (6,4 s a respiro). I fotogrammi si calcolano su GitHub Actions da un ramo temporaneo, da cancellare dopo.
- **Finestre della casa** (Paolo, 31/12/2026, 08:56): le due al piano terra sono SEMPRE aperte sulla cucina di Domani, persiane socchiuse, viste da due angolazioni: l'inverso di quello che si vede da Domani. `casa/larga2-*`, `casa/alta4-*`, fatte da `tools/scene/finestre_casa.py`.

## Brani nuovi ed Esplora jazz e blues (Paolo, 1/1/2027)
- **La principessa e il ranocchio**: sette canzoni su otto ninfee. «Gonna Take You There» e «Ma Belle Evangeline» NON hanno il piano (`nopiano`, nessuna traccia `piano`, niente «Le mani»). Manca solo «Never Knew I Needed» (Ne-Yo, titoli di coda): non l'ha chiesta. Una sessione di pratica nel bayou: la vuole, ma deve ancora decidere come; non inventarla.
- **Battute che seguono il tempo vero**: nell'analisi cifrata `beat.mio` = {m, beats, downbeats}, percorso migliore sui due riconoscimenti; `tools/griglia.py` lo usa da solo. Serve per i brani a tempo libero (`friendsontheotherside`) e dove il riconoscimento salta tra metà e doppio.
- **Dischi non accordati a 440**: il riconoscimento delle note crolla (Fats Domino 1955: 104 note invece di 2333). Misurare l'intonazione, riaccordare le tracce, trascrivere, riportare i tempi a quelli del disco.
- **Esplora jazz e blues**: due pentole sole, Comping e Lick, blu come la rana (blues) o verde acqua come il coccodrillo (jazz): `oggi/stanza/pentola3-<rana|cocco>-<comp|f>-<0..3>.webp`, `SG`/`CG`/`TG` in `bottino.js`. «Porta a casa» durante quell'Esplora propone solo Comping e Lick. Chiudendo, il comping scelto va in `X.cj.cm[genere]` e compare scritto nella prima scheda della pratica (`CM` in `pJb`), il lick nella seconda.
- **Registrare un brano in Oggi**: BR, DISCHI, CTL, VERS (riga «brani del 1/1/2027») e `domani/lista.json.enc` (`br`, `ct`).
- Separazione e passate di trascrizione: ramo `analisi` (workflow «Principessa»), un lavoro per brano, risultati cifrati in `fuori/`.

## «Solo piano» nelle mani, su iPhone (Paolo, 1/1/2027)
- Su iPhone i comandi «Piano» e «Con» stanno sotto l'elenco delle sezioni: accanto al titolo delle battute c'è `.mnso` (`data-solop`, solo fino a 640 px). Un tocco isola il piano del disco, un altro rimette quello che suonava prima (`st._sp`). È acceso anche quando si sceglie «Disco» + «Da solo» più in basso. Non compare dove il piano non è una traccia separata.

## Una pratica rimasta aperta non ferma la data (Paolo, 1/1/2027)
- La data delle tre stanze viene da `ses.d0`: una sessione mai chiusa le teneva ferme al 30 dicembre. Ora `rinnova` (`oggi-sinc.js`), dopo ogni lettura dalla rete: sotto i tre minuti la sessione riparte da oggi (`az` + 1, così vince nella sincronizzazione); dai tre minuti in su resta aperta il giorno dopo, poi si chiude da sola alla sua data.

## Notazione, Materiale, Diario e casa (Paolo, 2/1/2027, 01:41–01:52)
- **Ingrandire il pentagramma** (`zoom` in `notaEd`): tasti in alto o due dita, che servono anche a spostarsi; un dito scrive. Su iPhone, ingrandendo, il pannello del disco si mette da parte. Classe `ntzm` (`gra` esiste già per altro).
- **Ottava**: `n.ot` = [{r, t, f, o}] (o = 1 8va, −1 8vb; f = 1e6 fino in fondo). Le note restano dove le ha scritte; `ntSuo(n)` le dà come suonano: usarla SEMPRE prima di ricavare MIDI o suono. Uguale in `nota.js`.
- **Alterazioni**: quella messa da lui si scrive sempre (terzo valore della nota) e non fa mai il contrario di quello che ha chiesto; con una nota rossa scelta cambia quella. Con due righi si arriva almeno al Fa sotto il violino.
- **Accordi**: prima il tasto «Accordi» (`T.c`), poi il tocco dove vanno. Spento, la fascia sopra non apre niente; acceso, nessun tocco scrive note.
- **Tastiera sopra il foglio** (`cascata.js`): solo la zona che serve, con Sinistra / Due mani / Destra. Su iPhone `.cas{height:250px}` tagliava il pannello.
- **Categorie** (`CATE`, `setTp`, `catB`): Groove, Comping, Lick, Turnaround; «Le mie» è divisa così, i suoi turnaround stanno anche in Materiale → Turnaround. La categoria si cambia dalla pagina della frase.
- **Esplora jazz e blues**: anche Turnaround. Alla fine di base si salva e basta («Salva nel Materiale»); usarli nella pratica è una scelta, mai un obbligo.
- **Diario**: il lick è quello suonato davvero (`ses.su` = {id: secondi}), non quello scelto dopo. «Trovato esplorando» elenca quello che ha preso quel giorno (`f.q`); tutto si tocca e si apre (`oggi/#pezzo-…`, `#x-…`; quarto valore di `tx`).
- **Sfoglio del Diario** (`dSfoglia`): il foglio è fatto di strisce incernierate che si piegano; l'ombra passa da una all'altra senza gradini. Solo trasformazioni e opacità, mai ridisegnare a ogni fotogramma.
- **Casa**: quattro lampade, come i quadri (`larga3-*`, `alta5-*`); a comping finito il coccodrillo (jazz) o la rana (blues) suona sul tetto sopra Oggi, solo su iPad in orizzontale (`casa/tetto-*.webp`, `aniOggi`). In futuro una posa apposta. Le finestre piccole portano a Domani. Un ritratto per pianista: conta `v.id`.
- **Cambiare categoria dopo** (Paolo, 2/1/2027, 02:22): nella pagina di ogni pezzo del bottino (`carta`, `.bkt`) c'è la riga Groove / Comping / Frase / Turnaround. Dalla Scuola passa con la coda o con `scuola-ruba-tp`; in Oggi `botCat` sposta anche la ricetta già pronta. Non togliere mai questa possibilità dove si vede una cosa salvata.
- **Paddy Milner nelle mani** (Paolo, 2/1/2027): Junco Partner, Somebody Changed the Lock e Tipitina (`rmilnera`) hanno battute, sezioni e cascata come gli altri brani (`rmilnera-mid`, `info.spart:1`). La lettura ottica dello spartito da sola non basta (circa una nota su cinque non si sente nel disco): valgono gli attacchi sentiti nella registrazione, le mani vengono dallo spartito, con un taglio solo per attacco. Nel tempo swing il battito scivola facilmente sulla croma in levare: controllare sempre le fondamentali del basso sui primi tempi. L'introduzione di Tipitina segue le stanghette dello spartito. Brani senza batteria: non compaiono nel Groove.
- **«Aggiungilo tu»** (Paolo, 2/1/2027, 02:38): sotto ogni pentola, sempre, anche a tempo finito: una cosa capita si scrive a parole o con le note su un foglio vuoto, senza prenderla da un brano (`tuo` in `bottino.js`, `o.aggiungi`; frase con `es:1`, testo in `ap`). Mai obbligarlo a portare a casa un pezzo per poter annotare un'idea.
- **Più spartiti nella stessa cosa** (Paolo, 2/1/2027, 03:03): il primo in `f.nt`, gli altri in `f.nx`; si sfogliano coi numeri (`ntNum`, in `bottino.js` `mSp`), «Aggiungi un altro spartito» sempre accanto. `#trascrivi-<id>-<i>` apre quello giusto. Bottino, Materiale, quadri e pratica jazz/blues li mostrano tutti.
- **Legature** (Paolo, 2/1/2027, 03:06): `e.lg` = 1 lega una nota o un accordo a quello dopo (tasto accanto alla terzina: si accende e si tocca la prima delle due; con una nota rossa scelta la lega subito). Stessa altezza = un suono solo, anche oltre la stanghetta; altezze diverse = arco di legato. Prima di ricavare suono o MIDI passare da `ntUnite(ntSuo(n))`. Uguale in `nota.js`.

## Due sessioni separate, e il play che parte sempre (Paolo, 2/1/2027, 03:13–03:14)
- **New Orleans** (almeno un'ora: quattro quadri da 15′) e **jazz o blues** (almeno mezz'ora: comping e lick da 15′, nell'animale) sono due sessioni diverse: mai proporre, mostrare o aprire l'una dentro l'altra. `s.p` è solo la tappa New Orleans (0–4), `s.pj` quella dell'animale (5–6); `sepa(s)` corregge gli stati vecchi, `PQ(s)` dice dove va il tempo. Passando dall'una all'altra il tempo si ferma e si riparte col play. Anello, minuti mancanti e durata di Oggi contano solo New Orleans; finita quella, il jazz si propone a parte.
- **Il play della pratica vale sempre**: un'Esplora rimasta aperta (anche a tempo finito) faceva rispondere null a `TAPPA`, il tempo non partiva e il play portava al lick jazz. Ora avviando la pratica Esplora va in pausa da sola (`espP(false)`), con dentro tutto quello che ha preso.
- Lo stato vero di Paolo si legge con `git fetch origin dati` e poi `FETCH_HEAD`: nel clone ridotto `origin/dati` resta vecchio.

## Metronomo, barra nella pratica, pratica che continua (Paolo, 2/1/2027, 04:55–05:27)
- **Un giro non ricomincia mai riportando indietro il lettore** (`currentTime=0`, `onended`): si perdevano fino a 170 ms a ogni battuta. Tutto quello che gira passa da `ANELLO` (`nota.js`) → `anello2/…` nel service worker: conto una volta sola, poi un solo WAV di mezz'ora senza giunzioni. Dove non si può, si torna al vecchio modo. Da misurare sempre in WebKit, registrando l'uscita e contando i millisecondi tra i colpi: devono essere identici.
- **Su quali movimenti batte**: `BATTI` (`nota.js`), chiave `scuola-metro` (`acc`: -1 muto, 2 accento), una scelta sola per tutta l'app; quattro tasti e «2 e 4» nel pannello del tempo e nelle pagine della pratica (`battiR`). Il conto iniziale è sempre di quattro colpi.
- **La barra degli strumenti c'è in ogni pagina della pratica** (`strum` in Oggi): è quella vera della Scuola, `index.html?strumenti` in un riquadro trasparente (`STRU`, `struVia`), grande quanto lei e a tutto schermo solo con un pannello aperto. In `STRU` niente home, sincronizzazione, cronometro. Non nelle tre stanze. Attenzione: in Oggi la classe `.v` nasconde, non usarla.
- **Uscendo da Oggi la pratica continua** (`esciA`, `X.fu` con `q`, `l`, `v`): la pagina della Scuola conta i secondi in ogni schermata (`PRA`, `scuola-prat`, `scuola-ruba-sec`) e nella barra c'è il bottone con la tappa e il tempo: Pausa, Registra, Torna alla pratica (che riapre la stessa pagina). Mentre continua, il cronometro della Scuola non parte (doppio conteggio). Dopo mezz'ora di assenza va in pausa da sola.

## Il baule del coccodrillo e della rana (Paolo, 2/1/2027, 06:31)
- Gli oggetti guadagnati con Esplora jazz e blues non si indossano (diventerebbero troppo vestiti): stanno in un **baule da viaggio aperto** accanto alla poltrona, nel Diario, in Oggi e nella pagina dei giorni di quel genere, e si vedono uno per uno. `RM.baule`, `bauleI`, `bauleApri` in `stanze.js` (stile compreso: lo strumento di Oggi non carica `stanze.css`).
- Compaiono dal **giorno di pratica dopo** quello in cui li ha trovati (`t.d < oggi()`), mai lo stesso giorno, e restano per sempre. Dati: `X.tes` (`s` genere, `o` oggetto, `t` il pezzo trovato, `d` giorno).
- Sedici oggetti (`OGT` in Oggi, `OGN` in `stanze.js`, `premi2.webp`: stesso ordine), estratti a caso tra quelli che manca (`nuovoO`). Finiti i sedici si ripetono. Toccando il baule si apre in grande; toccando un oggetto si legge il nome e da quale pezzo viene.
- Disegni: `tools/scene/premi2.py` (baule in due strati, `baule-d` e `baule-f`: gli oggetti stanno in mezzo). Fino a quattro oggetti sono grandi, poi prendono il loro posto (`POS`).

## Salvata adesso, completata dopo (Paolo, 2/1/2027, 06:41)
- In Esplora (per oggi, per domani, New Orleans, jazz o blues) per salvare una cosa **basta il nome**: spartito, spiegazione e registrazione si aggiungono quando vuole, anche giorni dopo. Nel frattempo sta nel quadro di domani e nel Materiale.
- «Aggiungi lo spartito» e «Aggiungi una spiegazione» ci sono ovunque si veda la cosa: bottino, Materiale, quadro (`pRic`), comping e lick jazz o blues (`pJb`). `completa(f)` porta l'aggiunta nelle ricette di oggi e di domani che la usano (le ricette sono copie: senza, il quadro restava vuoto).
- Jazz e blues: se alla chiusura di Esplora la cosa ha solo il nome, `f.pm` = genere; l'oggetto per il baule arriva quando la completa.
- Gli oggetti del baule sono SOLO di Esplora jazz e blues. Quello che prende con New Orleans avrà un altro modo di vedersi: lo decide lui.
- Provando in locale bloccare `api.github.com`: senza segnatempo lo stato in rete vince e cancella i dati di prova.

## Il nome si cambia ovunque (Paolo, 2/1/2027, 06:46)
- Nella pagina di ogni pezzo salvato (bottino, ricette, frasi, esercizio) il **nome** si tocca e si cambia, accanto agli appunti: `nomeI` / `o.rinomina` in `bottino.js`, `nmB` / `setNm` in Oggi (aggiorna anche `ricO` e `ricD`). Dalla Scuola passa con la coda o con `scuola-ruba-nm`. Non togliere mai questa possibilità dove si vede una cosa salvata.
- I due giri di «All by Myself» presi quella mattina hanno avuto il nome detto da lui in chat («2-beat feel - second line (piano solo)» e «… - variazione»), con una correzione che vale solo per quelli.
- **Anche lo stile si vede e si cambia** (Paolo, 2/1/2027, 07:00): riga New Orleans / Blues / Jazz sotto la categoria (`stileI` / `o.stile` in `bottino.js`; `botSt`, `scuola-ruba-st` dalla Scuola; `setSt` in Oggi). Una cosa blues o jazz non va mai nei quadri New Orleans: cambiando stile la ricetta lascia il posto a un'altra dello stesso tipo.
- I passaggi presi da un tutorial hanno come nome di partenza l'etichetta del momento («Le due mani»), non il titolo del brano.

## Correggere ed eliminare una cosa salvata (Paolo, 2/1/2027, 07:19)
- **Cambia le battute** (o inizio e fine, per i video) ovunque si veda una cosa salvata: `BOT.misura` in `bottino.js`, una finestra sola per la Scuola e per Oggi. Dalla Scuola `botMis` (coda o `scuola-ruba-mis`), in Oggi `setMis` / `misR` (aggiorna anche `ricO` e `ricD`). Note, appunti, nome, ingrediente restano quelli di prima: mai obbligarlo a salvare due volte.
- **Elimina** ovunque: cestino in ogni riga di «Le mie», riga di comandi in cima alla pagina della cosa (`azB`), quadri e bottino. `eliminaF` chiede conferma e dice se sta in un quadro; `cancF` toglie tutto (lick, ricette, comping scelto). Solo le cose salvate da lui: gli esercizi dei corsi non si cancellano.

## Un principale e gli extra (Paolo, 2/1/2027, 07:26)
- Ogni quadro New Orleans ha UN principale, che gli dà nome e figura, e quanti extra vuole: `v.ex` = id delle frasi, `v.exd` = tonalità fatte di ognuna. Si scelgono nel menu alla fine di Esplora («+ Extra» accanto a ogni riga) e in `ricSc`. Toccando un extra come principale i due si scambiano.
- Sul quadro solo un «+1» in alto a destra (`piuB`); nella pagina del quadro (`BOT.vedi`, `schede`) e in quella di esercizio (`pRic`, `.rxt`, `RX`) due schede in cima, Principale ed Extra. Il tempo va alla stessa tappa. Mai un quadro in più, mai due nomi sullo stesso quadro. Eliminando il principale, il primo extra prende il suo posto.
- **Esplora fatta di notte, a giornata chiusa**: «domani» è la giornata dopo l'alba, quindi le sue ricette stanno in `ricO` (`normQ`, `dormA`; nella Scuola `espQ` per la scritta). Resta aperta finché lui non sceglie. La coda della Scuola si vuota solo dopo aver salvato (`codaR`).

## Esercizi tra i lick (Paolo, 2/1/2027, 07:42)
- `LIK` con `lk:4`, scritto in `nt`: un esercizio mandato da lui come immagine, ritrascritto nella nostra notazione. Sta in Materiale → Lick → «Esercizi», si può scegliere come lick, ma non si propone MAI da solo (`no1`). Il primo: `sts`, «Seste e terze concatenate».
- Pagina sua (`pEser`, `ntRigheL`): la frase intera su più righi, mai da scorrere di lato, play e dodici tonalità, niente altro. `nt.gr` = durata di una trave (48 = quattro crome), `nt.am` = accenti.

## Il bottino non sta mai su un dispositivo solo (Paolo, 2/1/2027, 08:43–08:45)
- Successo davvero: esplorazione sull'iPad di notte, al mattino il telefono ha aperto Esplora a tempo finito e l'ha chiusa per tutti; il bottino era solo in `scuola-ruba-coda` dell'iPad. Ora: **a tempo finito Esplora si ferma e resta aperta**, la chiude solo lui (`espN`); mai `espFine` da sola.
- `oggi-sinc.js`: voci nuove `cop` ({dispositivo: coda}) e `tolte` (id eliminati), in chiavi loro (`GV`), perché Oggi riscrive X dalla sua memoria. `bottega` prepara la lista di questo dispositivo, `assorbi` prende quella degli altri (evento `oggi-coda` → `codaR`). **Le frasi si uniscono sempre** (mai «vince l'elenco più nuovo»): sparisce solo quello che sta in `tolte`. Chi elimina una frase deve passare da `botTogli`. Prova: due dispositivi simulati con un GitHub finto.
- `esp.pg` = minuti di quell'esplorazione già contati.
- **Scorrere tra le stanze** è leggero: parte durante il gesto, da 34 px. Annulla lo «swipe forte e deciso» del 31/12.
- **Quello che prende in un'esplorazione passa davanti ai quadri vecchi** (Paolo, 2/1/2027, 08:57): in `codaR` sostituisce la ricetta rimasta da prima, salvo che l'abbia scelta lui dopo (`v.sc`, messo da `ricUsa`). `notte2` vale solo per l'esplorazione della notte del 2 gennaio: si può togliere dal 3.

## Blues nel Materiale, non nel Repertorio (Paolo, 2/1/2027)
- I blues mandati da lui per rubare frasi hanno `mondo:'materiale'` nel catalogo e id che comincia con `mat` (`matcaveau`, `matlyin`): stanno SOLO in Materiale → Lick → «Blues da cui rubare» e nell'Esplora blues; mai in Repertorio, Groove, libreria o giri pronti. In Oggi sono voci di `BR` con `mat:'blues'`. «Porta a casa» li propone già come Blues e la freccia torna a Oggi.
- `matcaveau`: il pianista non è identificato, non scriverne il nome finché non lo dice Paolo. Forma contata sul contrabbasso. `matlyin`: piano solo, battiti seguiti nota per nota (rubato), prima battuta = attacco.
- Baule su iPad: accanto alla poltrona, grande in proporzione (`.bauO`, `.bauD`), mai in mezzo al tappeto.

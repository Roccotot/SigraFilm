# Sito Sigra Film

Sito statico pubblicato con GitHub Pages: <https://roccotot.github.io/SigraFilm/>

Tutto il sito è un solo file, `index.html`, con CSS e JavaScript incorporati.
Non serve compilare niente: quello che è nel ramo è quello che va online.

```
index.html                      la pagina (CSS e JS inclusi)
404.html                        la pagina per gli indirizzi che non esistono
noc/index.html                  la scorciatoia www.sigrafilm.it/noc
giulidiprova/index.html         la scorciatoia www.sigrafilm.it/giulidiprova (GiuLi di prova)
mappa/                          la mappa dei cinema per i clienti (www.sigrafilm.it/mappa)
supporttool/                    il Support Tool, aperto con il PIN (www.sigrafilm.it/supporttool)
robots.txt, sitemap.xml         le indicazioni per i motori di ricerca
fonts/                          i caratteri Inter e Sora, serviti da qui
img/                            logo e immagini fisse
caroselli/                      le foto della galleria
  didascalie.txt                i testi sotto le foto
strumenti/aggiorna_galleria.py  rigenera la galleria
strumenti/aggiorna_numeri.py    riallinea i numeri all'inventario
strumenti/aggiorna_versione.py  marca la pagina con data e ora
strumenti/verifica_css.py       controlla che il foglio di stile sia integro
strumenti/verifica_link.py      controlla che i collegamenti interni portino a pagine che esistono
.github/workflows/galleria.yml  fa rigenerare la galleria da sola su GitHub
```

## La galleria è un carosello

Le foto scorrono una accanto all'altra: una per volta sul telefono, due sul
tablet, tre sullo schermo grande. Avanza da sola ogni cinque secondi e si
ferma appena qualcuno la tocca, ci passa sopra o la raggiunge da tastiera.
C'è anche un pulsante di pausa, perché una cosa che si muove da sola deve
sempre poter essere fermata.

Sotto, la pista è un normale contenitore che scorre: sul telefono il dito
funziona da solo, e continua a funzionare anche se il JavaScript non parte.

## Aggiungere foto alla galleria

**Dal browser, senza installare niente:**

1. Vai in [`caroselli/`](../../tree/main/caroselli) su GitHub.
2. **Add file → Upload files**, trascina le foto, **Commit changes**.
3. Aspetta un minuto. Un'automazione genera le versioni leggere,
   aggiorna `index.html` e ricommitta da sola. Puoi seguirla nella
   scheda **Actions**.

Le foto compaiono in ordine alfabetico di nome file: **la prima è quella che
apre il carosello**, la sola visibile subito sul telefono. Per cambiare
l'ordine basta rinominarle
(`C1.jpg`, `C2.jpg`, …).

Per togliere una foto: cancella l'originale (il `.jpg`). Le versioni
generate spariscono da sole.

### Le didascalie

Il testo che appare passando sopra una foto si scrive in
[`caroselli/didascalie.txt`](caroselli/didascalie.txt), una riga per foto:

```
C1.jpg = Sala cinema · impianto di proiezione
```

Una foto senza riga qui riceve una didascalia ricavata dal nome del file
(`arena_estiva-2.jpg` → «Arena estiva 2»). Se il nome non dice nulla — come
quelli che escono da telefono e macchina fotografica, `WhatsApp Image 2026-08-27
at 20.28.37` o `IMG_4821` — al suo posto compare «Installazione Sigra Film»:
meglio una riga neutra che un nome di file esposto sul sito e letto ad alta
voce da chi usa uno screen reader.

Conviene comunque scriverla: è anche il testo che leggono i non vedenti e i
motori di ricerca.

### Formati e dimensioni

Vanno bene `.jpg`, `.jpeg` e `.png`. **Carica pure i file grandi appena
scaricati dalla macchina fotografica**: lo script genera da solo una copia
da 720 px per la griglia e una da 1400 px per l'ingrandimento, e la pagina
carica solo quelle. Le foto scattate col telefono vengono raddrizzate
automaticamente in base all'orientamento.

I dati EXIF **non** finiscono online: le copie generate non li riportano,
quindi posizione GPS e modello del telefono restano fuori dal sito.

### Se preferisci farlo dal computer

```bash
pip install pillow
python3 strumenti/aggiorna_galleria.py
```

Poi committa `caroselli/` e `index.html`. Lo script è ripetibile: rilanciarlo
non rifà il lavoro già fatto.

## I numeri del sito

I quattro numeri della sezione «Chi siamo» e le sale contate nell'occhiello
della testata arrivano dall'inventario del
[Support-Tool](https://github.com/Roccotot/Support-Tool). Quando l'inventario
cambia, per riallinearli:

```bash
git clone https://github.com/Roccotot/Support-Tool ../Support-Tool   # una volta sola
python3 strumenti/aggiorna_numeri.py ../Support-Tool/index.html
```

Lo script riscrive da solo i numeri dentro `index.html` (i riquadri, la
testata e la descrizione che Google mostra sotto il titolo); poi basta
committare. Gli anni di attività si contano da soli dall'anno in corso.
Dal Support-Tool non esce nulla che dica quali sale sono clienti: solo dei
conteggi.

Lo script si chiamava `aggiorna_mappa.py` e riscriveva anche le coordinate di
una mappa di copertura, tolta dal sito a settembre 2026 insieme a Leaflet e
alle mattonelle OpenStreetMap.

## Le altre immagini

- `img/logo_sigra.png` — il logo, usato nell'intestazione, nel piè di pagina
  e come icona della scheda del browser.
- `img/banner_cinema*.{jpg,webp}` — lo sfondo della testata.
- `img/Logos-1280px-2-1.{jpg,webp}` — la tabella dei marchi.

Se sostituisci una di queste, rigenera anche le versioni `-960` / `-1600` /
`.webp` che le affiancano, oppure chiedi e si aggiorna il codice.

## I caratteri

Inter e Sora stanno in `fonts/`, non si caricano da Google Fonts: così
nessuna visita passa l'indirizzo IP del visitatore a Google, cosa che in
Europa è già stata giudicata un trattamento senza consenso, e la pagina non
aspetta server esterni. Sono i file variabili del sottoinsieme latino, uno per
famiglia, che coprono tutti i pesi usati. Entrambi sono sotto licenza SIL Open
Font License, che ne permette la ridistribuzione.

## Il Portale assistenza NOC

L'indirizzo vero del portale è scritto solo in `noc/index.html`. Il tasto
nella testata del sito punta lì, quindi se il portale cambia indirizzo basta
correggere quel file.

## Support Tool e mappa clienti

`supporttool/` e `mappa/` **non si modificano a mano**: le genera lo script
`pubblica_sigrafilm.mjs` del repository Support-Tool, che ne è la sorgente.

- `supporttool/` contiene la dashboard NOC con i dati **cifrati** con il PIN
  (AES-256-GCM): la pagina chiede il PIN e decifra nel browser. Con un PIN
  di 4 cifre la protezione ferma i curiosi, non chi prova tutte le
  combinazioni sul file scaricato.
- `mappa/` contiene la mappa pubblica, con un file dati ridotto a nomi,
  città, sale e coordinate: nessun indirizzo IP.

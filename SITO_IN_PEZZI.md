# Il sito in pezzi, per poter lavorare in due

COSTRUTTORE CAPO (unico) · 1/1/2027 · solo documento, nessun codice. Chiesto dall'ispettore (13:12). Corsia lenta: lo legge l'ispettore. Sito vero solo con la parola di Maurizio.

## 1. Com'è oggi, e perché ci si pesta i piedi
- La pagina del cliente è **un file solo**: `wk/wk342p.js`, 723 058 byte, 2 255 righe, 586 funzioni, tutto dentro un unico guscio `(function(){ … })()`. La riga 3 da sola è lo stile: 103 924 caratteri.
- Ogni lavoro è uno script (`build_client.py`) che cerca frasi esatte nel file intero, le sostituisce e scrive **un altro file intero**. Due costruttori che partono dalla stessa base producono due file interi diversi: chi pubblica per secondo cancella il primo. Per questo ruota, «Commande envoyée», «Utiliser mes points» e le correzioni sono in fila dietro un solo costruttore.
- Anche Git non aiuta: due modifiche sulla stessa riga lunga sono sempre uno scontro.

## 2. Come si divide, senza cambiare una riga di ciò che vede il cliente
**Si taglia, non si riscrive.** Il file si taglia a confine di riga in pezzi numerati, nell'ordine in cui sono oggi. Montare = incollare i pezzi uno dopo l'altro. Niente si sposta, niente si riformatta: il file montato è uguale a oggi byte per byte.

Cartella nuova `pagina/`:
- `pagina/ORDINE.txt`: l'elenco dei pezzi, uno per riga, nell'ordine di montaggio. È l'unica verità sull'ordine.
- `pagina/pezzi/NN-nome.js`: i pezzi. Da soli non sono programmi: gira solo il file montato.
- `pagina/monta.py`: legge `ORDINE.txt`, incolla, scrive il file e stampa l'impronta. Non fa altro.
- `pagina/IMPRONTA.txt`: l'impronta (sha256) del file montato che è online, con data e chi l'ha pubblicato.

Pezzi proposti. I confini sono stati cercati nel file, ma li conferma il COSTRUTTORE PAGINE al momento del taglio. Le righe sono quelle di `wk342p`:

| Pezzo | Dentro | Righe oggi |
|---|---|---|
| `00-testa-stile` | apertura del guscio e lo stile grande | 1–4 |
| `05-prodotti-attrezzi` | i prodotti scritti nella pagina, attrezzi di base, altri stili | 5–154 |
| `10-stili-testi-foto` | stili delle schermate, testi comuni, foto | 155–300 |
| `20-scena` | bevande disegnate, ingresso animato, effetti | 301–636 |
| `30-menu` | elenco, vetrina che gira, scheda del prodotto | 637–900 |
| `40-prenota-piede` | prenotare un tavolo; oggi qui stanno anche i testi del piede e delle pagine di legge | 901–1050 |
| `45-navigazione-suoni` | passaggio fra le schermate, suoni, fogli | 1051–1200 |
| `50-carrello-attrezzi` | righe, totali, suggerimenti, ordine di prima | 1201–1414 |
| `52-carrello-schermata` | il carrello disegnato: **qui entra la ruota** | 1415–1439 |
| `54-dati` | la schermata dei dati | 1440–1447 |
| `56-verifica` | la schermata di verifica e i testi di «Utiliser mes points» | 1448–1502 |
| `60-conto-punti-home` | «Il mio ROSSO», punti, i miei ordini, consegna, Home | 1503–1950 |
| `70-invio` | installa l'app, zona di consegna, bozza dei dati, invio dell'ordine | 1951–1998 |
| `80-ordine-inviato` | ricevuta e **«Commande envoyée»** | 1999–2102 |
| `90-ritorno-amico` | usa i punti quando torna, invita un amico | 2103–2247 |
| `95-stili-di-coda` | gli stili aggiunti in fondo e la chiusura | 2248–2255 |

Il punto che conta: ruota (pezzo 52), «Utiliser mes points» (56) e «Commande envoyée» (80) finiscono in tre file diversi. Oggi sono nello stesso.

Il file è cresciuto un lavoro dopo l'altro, quindi i temi non sono sempre in ordine (il piede sta vicino alla prenotazione, la Home in mezzo al conto). Al primo taglio va bene così: conta che i byte non cambino. Rimettere ogni cosa al suo posto è il passo 5.

Regole del taglio: solo a fine riga; dove si può all'inizio di una funzione (una funzione che disegna più schermate, come quella del carrello, si può tagliare fra una schermata e l'altra: i byte restano gli stessi); nessun pezzo vuoto; nessun file in `pezzi/` che non sia in `ORDINE.txt`. Lo stile grande (riga 3) e i blocchi di testi restano pezzi a sé, come sono: spezzarli vorrebbe dire cambiare i byte.

## 3. Come si prova che il risultato è identico a oggi
1. **Impronta prima e dopo.** Prima del taglio si scrive l'impronta del file di partenza. Dopo, `monta.py` deve dare la stessa. Per `wk342p` è `7211a5d46335050665b64a0c0cdf1ac4a064f80cfc7f13a1a3b916d5bfa0365d`.
2. **Prova automatica** `pagina/monta.test.mjs`: montato = file di partenza byte per byte; ogni pezzo finisce a fine riga; elenco e cartella coincidono.
3. **Le prove che ci sono già** (`c4`, `n23`, `i51`, `inviato`, `i26`, `interruttori` …) girano sul file montato: stessi verdi di prima.
4. **Online**: l'impronta di ciò che è sul sito di prova prima e dopo il caricamento (`prove/ops.py` lo fa già) deve essere la stessa. Stessa impronta = il cliente non può vedere differenze.

Già provato a vuoto, in locale, senza scrivere niente nel repository: `wk342p` tagliato nei 16 pezzi qui sopra e rimontato dà la stessa impronta. Il file non ha ritorni a capo di Windows né segni nascosti in testa.

## 4. Come si lavora dopo
- Chi prende un lavoro scrive i pezzi che tocca: «PRESA · COSTRUTTORE PAGINE · N-23 · pezzi 50 e 80».
- **Pezzi diversi = si lavora insieme. Stesso pezzo = in fila.** Lo decide chi ha scritto PRESA per primo.
- Gli script di costruzione restano come sono, con una differenza sola: leggono e scrivono il loro pezzo, non il file intero. La regola «la frase deve esserci esattamente una volta» resta.
- Monta e pubblica una persona sola per uscita, dal ramo comune, e scrive l'impronta nel commit «PUBBLICATO» e in `IMPRONTA.txt`.
- Un pezzo nuovo (una funzione nuova grande) nasce come file suo e si aggiunge a `ORDINE.txt`: così non allunga i pezzi degli altri.

## 5. In che ordine, senza fermare il COSTRUTTORE PAGINE
| Passo | Cosa | Quando | Online cambia? |
|---|---|---|---|
| 0 | Questo documento, letto dall'ispettore | ora | no |
| 1 | Il taglio. Si taglia **l'ultima pagina del PAGINE** (quella con la ruota), non la 342p: così il suo lavoro è dentro dal primo minuto. Mezz'ora concordata con lui in cui non cambia la pagina. Impronta uguale, prova verde, un commit | quando scrive FINITO sulla ruota | no |
| 2 | Gli script dei lavori ancora aperti passano ai pezzi (ruota, «Commande envoyée», carrello su telefono). Quelli vecchi restano storia | subito dopo | no |
| 3 | Prima pubblicazione sul **sito di prova** dal file montato: impronta uguale a quella online | stesso giorno | no |
| 4 | Da qui può entrare il secondo COSTRUTTORE PAGINE | dopo il passo 3 | no |
| 5 | Facoltativo, più avanti, un pezzo alla volta: mettere ogni funzione nel pezzo giusto e rendere leggibile lo stile. Qui i byte cambiano: non basta l'impronta, servono tutte le prove più le schermate a 320, 360 e 390 px nelle quattro lingue | quando serve | solo prova |

Sito vero: nessun passo lo tocca. La prima uscita vera fatta dal montato avrà la stessa impronta del file che sarebbe uscito comunque, e parte solo con la parola di Maurizio per quell'uscita.

## 6. Rischi, e come si evitano
- **Due basi diverse** (342p e 342p con la ruota): si taglia una volta sola, dalla più avanti.
- **Un pezzo dimenticato o fuori ordine**: la prova confronta elenco, cartella e impronta.
- **Ritorno a una versione vecchia**: i file interi `wk/wkNNNp.js` già pubblicati restano dove sono; si torna indietro come oggi.
- **Fine riga cambiati da un editor**: i pezzi si leggono e si scrivono sempre senza conversione, e la prova lo controlla.

## 7. Fuori da questo documento
- Il server del sito (`wk341t.js`, 1,6 MB) ha lo stesso problema. Stesso metodo, dopo la pagina, con un documento suo.
- Le prove che partono dal solo repository (I-36) aiutano il passo 3 ma non lo bloccano.

## Non provato
Il taglio vero nel repository, gli script passati ai pezzi, il caricamento online dal montato. I nomi e i confini dei pezzi sono una proposta: li conferma il COSTRUTTORE PAGINE, che conosce il file meglio di tutti.

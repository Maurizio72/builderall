# R1030 · ora sbagliata nel messaggio «confermato» · COSTRUTTORE 4, 30/12/2026
Dopo una proposta accettata, `waCust` scriveva l'ora chiesta all'inizio (`slot`) e non quella accettata (`ptime`). Corretto nell'Office italiano e francese, 4 lingue del cliente. Nient'altro cambia (2 righe).
- Correzione: `python3 c4/build_c4.py src dst`, vale per qualsiasi versione del worker.
- Prova: `W=wk/file.js node --test c4/c4.test.mjs`. 32/32 dopo; prima 24 rosse su 32.
- `wk/wk299-r1030.js` 91f34bd23d79 (base wk299, online il 30/12 alle 11:30) · `wk/wk308-r1030.js` e11de505413c · `wk/wk308t-r1030.js` db7f54bf503f (base wk308t, sul sito di prova alle 11:30)
- Non pubblicato. Non provato: Office aperto nel browser, telefono vero, app YouFive.
- Aperto, non corretto: ordine per un ALTRO giorno con ora proposta. `ptime` non ha il giorno, quindi `ordDue` lo mette a oggi e la stampa perde il giorno.

# R1030 · l'ora accettata si vede ovunque, col suo giorno · COSTRUTTORE 4, 30/12/2026
Due difetti: 1) il messaggio «confermato» scriveva l'ora chiesta (`slot`) e non quella accettata (`ptime`); 2) `ptime` è solo HH:MM, quindi un ordine per un altro giorno con ora proposta finiva a oggi e perdeva il giorno in lista, stampa, messaggi e pagina del cliente.
Correzione: nel database e verso YouFive `ptime` resta HH:MM; verso Office e cliente esce con il giorno dello slot (`ptDay`). Office italiano e francese.
- `python3 c4/build_c4.py src dst`: vale per qualsiasi versione del worker.
- `W=wk/file.js node --test c4/c4.test.mjs` (32 prove, 4 lingue) · `W=wk/file.js MOD=<cartella con miniflare@4 e playwright-core> node --test c4/percorso.test.mjs` (3 percorsi, Office a 360 px)
- `wk/wk299-r1030.js` 24a18587a1de (base wk299 f018566dfa57, online) · `wk/wk310-r1030.js` 240448ec9c59 · `wk/wk310t-r1030.js` 6458ee97eb23 (basi 69517e9e0b98 e 879bb682ef6b, commit 959e306)
- PUBBLICATO il 30/12/2026 alle 11:45 sul sito vero: wk299-r1030 (24a18587a1de), versione Cloudflare f5ef2c36. Parola di Maurizio: «Si», alla domanda di pubblicare questa sola correzione. Ritorno: versione 95052904 (wk299).
- Sito di prova: wk308t più correzione (553beb6b124f). Ritorno: versione b6819664.
- Non provato: telefono vero, app YouFive.
- Aperto: YouFive mostra `proposedTime` senza giorno; il bottone WhatsApp del cliente rimanda il testo scritto alla nascita dell'ordine.

# N-23 · la ruota nel carrello · COSTRUTTORE PAGINE (4) · 1/1/2027
Parte da qui chi riprende: ramo `c4-n23-ruota` (dentro ci sono il 341 e I-51). Il 338 è vecchio.
- Disegno di Maurizio, 1/1 11:57: `docs/lettura-sito/ruota-disegno-maurizio-2027-01-01.jpg` (YouFive, 9d5e59a9). Pezzi: `ruota.js`, `ruota.css`, `testi.py`.
- La gira il cliente (dito, tocco o tasto). Il prodotto lo manda il server: si ferma sempre lì. Un «tic» per piolino, la linguetta si piega e alla fine dondola. Nessun file audio.
- Il carrello resta in una videata: si stringe la ruota, poi le righe, poi la ruota diventa una striscia. Il posto è calcolato anche per la riga che nascerà, così non salta.
- Office, Numeri › Pizze: «Dove si ferma la ruota», fino a sette prodotti, uno al giorno a turno; niente alcolici; lista vuota = meno venduti.
- Con i punti veri la ricevuta legge lo stato da `site-pass` (`waiting`, `paid`, `stock`, `closed`).
- Sito di prova: server `wk/wk341t-n23.js` 9bf5a016018c, pagina `wk/wk342p-n23.js` a9baa48f563f. Ritorno: server e7803e0f297f, pagina `prova_js_bak_ruota`. Sito vero (`wk/wk341-n23.js` 5e461b60ecb6): NON pubblicato, chiuso nel codice.

# N-23 · offerta del momento nel carrello · COSTRUTTORE 4
## 1/1/2027 · collegata al contratto YouFive, sopra wk341
- Base: `wk341t` / `wk341` e `wk342p` (I-51) del COSTRUTTORE UNICO. File: `wk/wk341t-n23.js` e7803e0f297f, `wk/wk342p-n23.js` 5cb875de25ae; `wk/wk341-n23.js` cbc99dfdd098 è per il sito vero, NON pubblicato, funzione chiusa nel codice (`PD_LIVE=false`).
- Se YouFive manda `offer` in `site-menu` ({day,left,items:[{itemId,points}]}) valgono il suo prodotto, i suoi punti e i suoi posti. Oggi non lo manda: resta la scelta fatta qui.
- **Il posto si prenota prima di scrivere l'ordine**, con `/site-offer` `hold` / `release`, come già si fa per i punti usati con `/site-points`. Motivo: il sito scrive l'ordine e solo dopo lo manda a YouFive, quindi un 409 in `site-order` arriverebbe a ordine già confermato al cliente. `site-order` non cambia: YouFive riconosce la prenotazione dal riferimento `s-<id>`.
  - domanda: `{"action":"hold","orderRef":"s-<id>","itemId","points","items":[{"itemId","quantity"}],"phone","email"?,"test"?}` → 200 `{"held":<points>}` oppure 409 `OFFER_UNAVAILABLE`, sempre lo stesso motivo.
  - `{"action":"release","orderRef"}` se l'ordine non parte. Nessuna risposta = nessuna promessa.
- Dopo un rifiuto l'offerta non si ripropone in quella visita. Con YouFive la ricevuta non dice «sono arrivati»: lo dirà solo quando YouFive lo dice.
- Prove in locale, YouFive finto: five 9/9, n23 17/17, vero 1/1, ordina 6/6, n21 15/15, n22 9/9, i51 11/11 (sostituisce n24: senza consenso la sua prova 8 ora è rossa per scelta), interruttori 4/4, banda punti 3/3, n49 4/4.

## 31/12/2026 · N-23 · offerta del momento nel carrello · COSTRUTTORE 4, 31/12/2026
Regole: `docs/SPEC_PUNTI_IN_PIU.md`. Base: `wk338t` / `wk338` / `wk337p` del COSTRUTTORE UNICO.
- **Sul SITO DI PROVA dalle 20:55**, accesa: `wk/wk338t-n23.js` 493dff00fcf0, `wk/wk337p-n23.js` ad8872854349. Ritorno: `wk338t` c4950c50972c e `prova_js_bak_n23`.
- `wk/wk338-n23.js` 4e0d627f0bb5: sito vero, NON pubblicato, funzione chiusa nel codice.
- Dentro anche `ordina-prima/` (regola delle 17:16): nella scheda del prodotto prima «Aggiungi al mio ordine», poi il telefono; l'avviso in Home porta al menu.
- Costruzione: `build_server.py`, `build_client.py`, poi `ordina-prima/build_client.py`. Caricamento: `prove/ops.py` calcola i pezzi da applicare a ciò che è online, con impronta prima e dopo.
- Archivio: `pd_on`, `pd_cap`, `pd_day`, `pd_seen`, `pd_no`; tabella `site_plus`: nessun nome né telefono; dall'1/1 l'impronta del cliente è firmata (HMAC) con il segreto del server `FIVE_SITE_PASS_SECRET` e si cancella il giorno dopo. Prima era telefono + giorno senza segreto: si poteva risalire al numero.
## Prove
In locale: n23 17/17, vero 1/1, ordina 6/6, interruttori 4/4, banda punti 3/3, n49 4/4, n21 15/15, n22 9/9, n24 10/10. 360 e 320 px, 4 lingue. Online, sito di prova: rullo e banda visti nel browser.
NON provato: telefono vero, un ordine intero online, Office online.

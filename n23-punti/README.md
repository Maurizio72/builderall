# N-23 · offerta del momento nel carrello · COSTRUTTORE 4, 31/12/2026
Regole: `docs/SPEC_PUNTI_IN_PIU.md`. Base: `wk338t` / `wk338` / `wk337p` del COSTRUTTORE UNICO.
- **Sul SITO DI PROVA dalle 20:55**, accesa: `wk/wk338t-n23.js` 493dff00fcf0, `wk/wk337p-n23.js` ad8872854349. Ritorno: `wk338t` c4950c50972c e `prova_js_bak_n23`.
- `wk/wk338-n23.js` 4e0d627f0bb5: sito vero, NON pubblicato, funzione chiusa nel codice.
- Dentro anche `ordina-prima/` (regola delle 17:16): nella scheda del prodotto prima «Aggiungi al mio ordine», poi il telefono; l'avviso in Home porta al menu.
- Costruzione: `build_server.py`, `build_client.py`, poi `ordina-prima/build_client.py`. Caricamento: `prove/ops.py` calcola i pezzi da applicare a ciò che è online, con impronta prima e dopo.
- Archivio: `pd_on`, `pd_cap`, `pd_day`, `pd_seen`, `pd_no`; tabella `site_plus`, senza nomi né numeri.
## Prove
In locale: n23 17/17, vero 1/1, ordina 6/6, interruttori 4/4, banda punti 3/3, n49 4/4, n21 15/15, n22 9/9, n24 10/10. 360 e 320 px, 4 lingue. Online, sito di prova: rullo e banda visti nel browser.
NON provato: telefono vero, un ordine intero online, Office online.

# ROSSO-01 · sorgenti del sito e banco di prova

Ramo di lavoro, **non pubblicato**: il sito online resta quello di `rosso-media@8890e30` (`wk/worker_test.js`, `wk/v3.js`).
Nulla di questo ramo va in produzione senza la revisione di Codex (scheda Maurizio72/five#638) e il comando «invia» di Maurizio.

## Contenuto
- `sito/of/` — Worker: `srv.js` (server), `office.js`, `office.css`, `office_body.html` (ROSSO Office), `worker.new.js` (Worker completo), `build.py`.
- `sito/v3/` — client: `v3body.js`, `stage3.css`, `v2.js`, `home.html`, `build3.py` → `v3.js`, `t.html`.
- `banco/` — banco di prova locale (Miniflare 4.20260730.0, Node 22, Playwright): KV e D1 locali, rete in uscita chiusa, YouFive simulato o codice server vero in locale.

## Due commit
1. **Stato di partenza**: i sorgenti che ricostruiscono byte per byte il sito online (Worker `cbaf926c…`, client `079572cf…`).
2. **Candidato ROSSO-01**: correzioni della controrevisione (Worker `77a7080e…`, client `73d81a38…`). `git diff` tra i due = le modifiche.

## Ricostruire
    cd rosso-01/sito/of && python3 build.py     # worker.new.js
    cd rosso-01/sito/v3 && python3 build3.py    # v3.js, t.html

## Provare (solo locale)
    cd rosso-01/banco && npm i miniflare@4.20260730.0
    VARIANT=base node --test site.test.mjs ; VARIANT=cand node --test site.test.mjs
    VARIANT=cand node --test api.test.mjs
    node bench.mjs 8792 cand & python3 cart.py 8792 cand ; python3 slot.py 8792
`e2e.test.mjs` richiede il server locale di YouFive (`tests/local-pg/site-pass-server.ts`, nel repository privato di YouFive: vedi scheda #638).

Il banco legge `worker.js`/`v3.js` (partenza) e `worker.candidato.js`/`v3.candidato.js` (candidato) nella cartella `banco/`, e la pagina `../sito/v3/t.html`.

## Office in francese (terzo commit)
`sito/of/i18n/`: dizionario italiano → francese (`it.json` + `fr1.txt`, `fr2.txt`, `extra.txt`) e `build_fr.cjs`, che genera la versione francese
di `office.js` e del corpo sostituendo solo i testi del dizionario (i valori inviati al server restano quelli italiani).
Il Worker serve la versione scelta con il cookie `ol` (bottoni «Italiano / Français» in alto nell'Office).
Prova: `node bench.mjs 8793 cand & python3 office_fr.py 8793 staff fr` (anche `admin`, e `it` per il confronto).
Non tradotti: i testi di analisi calcolati dal server (consigli, report, Direttore AI).

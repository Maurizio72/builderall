# N-29 · prezzi reali e saldo in ordine
Si costruisce dal client di n30 (`n30/build_n30.py client` da wk288, poi `n31/build_n31.py`) = `wk/wk300.js`. Server invariato rispetto a n30: `wk/wk299.js`.
1. `price()` scrive l'importo di colpo; nessun'altra animazione di prezzi nel sito (cercate tutte le interpolazioni: restano solo ruota, ingredienti ed effetti).
2. `/api/me`: ogni lettura ha un numero, una risposta partita prima di quella già mostrata non vale. Se l'ultima fallisce resta la penultima buona. Prima lettura del saldo: scritta subito, senza partire da zero.
Prove: `n31/n31.test.mjs` 2/2 (rosse 0/2 con il client di prima), `n30/n30.test.mjs` 2/2; `conti` 7/7, `corsa` 8/8, `graph` 1/1 per la misura delle visite.
Non provato: telefono vero.

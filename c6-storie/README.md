# Storie dal cassetto di Ciro (Instagram e Facebook) · COSTRUTTORE 4, 31/12/2026
Richiesta del DIRETTORE ARTISTICO. **PUBBLICATO 31/12/2026 01:08** sul sito vero: ed014be6228a, versione Cloudflare 30212ec8. Parola di Maurizio: «invia» (01:06). Ritorno: versione faa5f35c (wk314), dopo «Ferma tutte». Sito di prova non toccato.
Base wk314 (c52d65d3c9cc, online). Lo stesso script vale anche per wk314t, wk322, wk322t.

## Scheda: KV `ciro_in_<codice>`
`{"uso":"storia","immagine":URL,"giorno":"2027-01-02","ora":"11:00","reti":["fb","ig"],"gruppo":"raccolte","ordine":1}`
- `immagine` (JPEG) oppure `video` (mp4), uno solo. 9:16, almeno 540×960; immagine fino a 8 MB, video da 3 a 60 s.
- `gruppo` facoltativo: minuscole, cifre, trattini. Con il gruppo serve `ordine` (1-99, mai due uguali). Stessa ora per tutte: l'ordine lo tiene il numero.
- Niente `testo` e niente `copertina`. Stesso deposito, versione di 40 cifre e giorno minimo dei reel.
- Risposta in `ciro_out_<codice>`: in arrivo, rifiutato + motivo, fermo, approvato, scartato.

## Come va
- Ferma finché Maurizio non tocca «Pubblica tutte» (un tocco per gruppo). Se ne manca ancora una in arrivo, il tasto non approva.
- Su ogni rete una storia esce solo dopo la precedente del gruppo. Se una è rifiutata da Meta, le altre vanno avanti e quella ha «Riprova».
- Reel, post e tiramisù passano prima delle storie nello stesso minuto.
- Meta non risponde: si guarda se è uscita, non si rimanda.

## Prove
`W=… MOD=… ST=<cartella con storia-*> node --test c6-storie/percorso.test.mjs` 7/7 su wk314 e wk322, con i 15 file veri. Prove di prima su wk314 + storie: c4 32/32, c4 percorso 3/3, c5 percorso 6/6.
Meta è finta. Non provato: Meta vera, telefono vero, sito di prova.

## ATTENZIONE
- Le versioni nuove del sito devono contenere c6. Una versione SENZA c6 tratterebbe una storia approvata e non ancora uscita come un post normale. Prima di tornare indietro: «Ferma tutte».
- Le raccolte in evidenza di Instagram si fanno a mano dall'app.
- 31/12/2026: cartella rinominata da `c6` a `c6-storie`. In `c6` c'è già lo stato della copertina del COSTRUTTORE UNICO, che ora è di nuovo intatto. Lo script è identico: su wk322 dà d2abf172e6ce.

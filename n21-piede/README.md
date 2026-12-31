# N-21 · piede unico, pagine di legge, allergeni, cookie, opinioni · COSTRUTTORE 4, 31/12/2026
Solo per il sito di prova. NON pubblicato, nemmeno lì: prima l'accordo col COSTRUTTORE UNICO (sito di prova condiviso).
Costruzione: `build_server.py wk/wk327t.js <uscita>` (si applica anche a wk327) e `build_client.py wk/wk309.js <uscita>`. Testi in `testi.py`, dati del locale in `LG_PV` (server.js): per il telaio diventano campi della scheda (avvisare COSTRUTTORE 3, blocco T3).
## Fatto
1. Stesso piede (9 voci e riga legale) in fondo a ogni pagina scritta dal server; nella pagina principale le stesse voci sono in «Altro», senza scorrere a 360×640.
2. `/info/conditions`, `/info/reglements`, `/info/accessibilite` in fr/it/en/nl, segnate BOZZA da far leggere all'avvocato.
3. Allergeni nella scheda del prodotto e in `/info/allergenes`, dal menu di YouFive.
4. Cookie: «Impostazioni» nella banda e `/info/cookies`: visite di ROSSO e Google/Meta separati. I due bottoni principali restano uguali.
5. `/info/avis` → tabella `site_opinion` → Office, Clienti, «Opinioni» (solo titolare). Cancellate dopo 12 mesi.
6. Pagina privacy: privacy@rossopizzeria.be al posto dell'indirizzo personale.
## Da completare (non inventato)
- **ALLERGENI: nel menu letto dal sito di prova tutti i 32 prodotti hanno il campo vuoto.** L'incarico diceva che il dato c'era: non c'è. Vanno scritti in YouFive dal locale; fino ad allora resta «chiamaci».
- Registro d'impresa, tribunale, annullamento a preparazione iniziata, durata e tetto dei punti, regole dell'invito, accesso alla sala e bagno, controllo di accessibilità.
- Copia dell'opinione a info@: il sito non ha un servizio per mandare email. Arriva solo nell'Office.
- La privacy va aggiornata con le opinioni (messaggio, contatto, 12 mesi) e la scelta separata dei cookie: testo per l'avvocato.
## Prove
`n21.test.mjs` 13/13 in locale, programma e archivio del sito di prova, YouFive finto, allergeni di prova inventati. NON provato: sito di prova online, telefono vero, Google e Meta veri, lettore di schermo.

# N-21 · piede unico, pagine di legge, allergeni, cookie, opinioni · COSTRUTTORE 4, 31/12/2026
Parola di Maurizio (31/12 ore 15:30, in chat): va sul sito vero, l'avvocato ha visto le pagine. Pubblica il COSTRUTTORE UNICO, prima sul sito di prova.
Costruzione: `build_server.py wk/wk330t.js <uscita>` (e wk330 per il sito vero) e `build_client.py wk/wk309.js <uscita>`. Testi in `testi.py`, dati del locale in `LG_PV` (server.js): per il telaio diventano campi della scheda (avvisare COSTRUTTORE 3, blocco T3).
## Fatto
1. Stesso piede (9 voci e riga legale) in fondo a ogni pagina scritta dal server; nella pagina principale le stesse voci sono in «Altro», senza scorrere a 360×640.
2. `/info/conditions`, `/info/reglements`, `/info/accessibilite` in fr/it/en/nl.
3. Allergeni nella scheda del prodotto e in `/info/allergenes`, dal menu di YouFive.
4. Cookie: «Impostazioni» nella banda e `/info/cookies`: visite di ROSSO e Google/Meta separati. I due bottoni principali restano uguali.
5. `/info/avis` → tabella `site_opinion` → Office, Clienti, «Opinioni» (solo titolare). Cancellate dopo 12 mesi.
6. Pagina privacy: privacy@rossopizzeria.be al posto dell'indirizzo personale.
7. Privacy, 4 lingue: opinioni (12 mesi), indirizzo mandato a OpenStreetMap, scelta separata dei cookie, data.
8. Allergeni: finché il menu non ne ha nessuno, una frase e il telefono; appena YouFive ha i dati, esce l'elenco da solo.
## Dati che mancano (frasi tolte, non inventate): li dà Maurizio
1. Annullamento dopo l'inizio della preparazione.
2. Accesso alla sala in sedia a rotelle e bagno.
3. Controllo di accessibilità: la pagina dice solo che non c'è ancora stato.
4. **Allergeni dei 32 prodotti**: il campo in YouFive è vuoto. Il registro di settembre NON è sul sito di oggi: cercato in pagina, archivio, programma e online; «Allergènes» oggi mostra solo il telefono. Non c'è niente a cui rimandare.
## Da far confermare all'avvocato (scritto dopo la sua lettura)
Foro (tribunali del Brabante Vallone, resta il domicilio del consumatore) e RPM Brabant wallon: testo dell'ispettore. Punti e invito: riassunto delle condizioni e dell'accordo di affiliazione di YouFive (che nel codice sono ancora segnati bozza). Le tre aggiunte alla privacy.
## Prove
`n21.test.mjs` 15/15 in locale, programma e archivio del sito di prova, YouFive finto, allergeni di prova inventati. NON provato: sito di prova online, telefono vero, Google e Meta veri, lettore di schermo.

# N-22 · comodità prima dell'ordine · COSTRUTTORE 4, 31/12/2026
Sopra N-21, solo per il sito di prova. NON pubblicato. `build_server.py` e `build_client.py` si applicano alle uscite di N-21. Testi in `testi.py`.
1. «Consegniamo da te?» nella Home, sotto Asporto e Consegna: risponde il server (`/api/consegna`), con costo e minimo; il tasto porta all'ordine con la consegna già scelta e l'indirizzo già scritto. L'indirizzo non si salva.
2. «Come si ordina»: tre tasti (menu, carrello, conferma).
3. Domande in cinque temi: ordine, consegna, pagamento, punti, tavolo. Le sette di prima ci sono tutte, aggiornate.
4. «Condividi questa pagina»: WhatsApp e Facebook.
5. YouFive in fondo: «100 punti = 1 €». Nessun bottone dei negozi. Non si vede per chi è già iscritto.
## Da sapere
- **La porta U-1 di YouFive non è in c01 (cercata oggi): la zona la calcola il server del sito con la stessa regola del carrello (12 km dal locale, OpenStreetMap).** Quando U-1 c'è, cambia solo la funzione `dvAsk`. Il carrello usa ancora il suo controllo nel telefono: va portato sulla stessa porta insieme a U-1.
- Se arriva il pagamento online (Mollie), aggiornare il tema «Pagamento».
## Prove
`n22.test.mjs` 8/8 e di nuovo `n21.test.mjs` 13/13 sopra N-22, in locale, 360 e 320 px. Indirizzi finti. NON provato: OpenStreetMap vero dal server, sito di prova online, telefono vero.
## OpenStreetMap (aggiunto il 31/12)
Al massimo una domanda ogni 1,1 secondi per tutto il sito (`so_gate`, chiave `osm`, serve wk330 o più nuovo); chi non trova il turno in circa 4 secondi legge «chiamaci». Nome del sito nell'intestazione, «© OpenStreetMap» accanto alla risposta. La loro regola chiede anche di non mandare dati personali: noi mandiamo solo l'indirizzo, senza nome né telefono. Per toglierlo del tutto serve la porta della consegna di YouFive (U-1).

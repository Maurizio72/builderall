# Riparazione degli 8 clienti · PREPARATA, NON ESEGUITA
Parte solo con l'«invia» di Maurizio dato per questa azione e dopo che wk351 è sul sito vero.
1. Strada del titolare `/api/banco/ripara8`: senza altro è la prova a secco (codici, punti, stato). Con `via:"INVIA"` chiede gli 8 Pass.
2. Elenco fisso, esattamente 8 righe, tutte consegnate e con email. Si ferma al primo errore e rimette la riga com'era. Ripetuta: nessun secondo Pass.
3. MANCA UN PEZZO IN YOUFIVE: il sito non spedisce email, le spedisce YouFive. L'ordine arriva con il campo nuovo `late` («AAAA-MM-GG», giorno dell'ordine). Oggi YouFive rifiuta i campi che non conosce (`validateSitePass`): va accettato `late` e, quando c'è, si scrive l'email di scuse al posto dell'invito di sempre. Senza quel pezzo la riparazione si ferma alla prima riga e non cambia niente.
   - Mittente ROSSO Pizzeria <info@rossopizzeria.be>; oggetto «Vos {p} points ROSSO vous attendent»; tasto «Récupérer mes points» = il link di sempre del Pass.
   - Testo: «Bonjour {prénom}, lors de votre commande du {date}, notre site vous a annoncé {p} points ({e}). Ils ne sont pas arrivés : l’erreur vient de notre site, pas de vous. Ces points sont à vous, touchez le bouton pour les récupérer. Merci et à bientôt, Maurizio, ROSSO Pizzeria.»
   - Chi ha già un account: punti subito e conferma di sempre.
Prove: `ripara.test.mjs`, 5 su 5, programma del sito vero in locale con YouFive finto.

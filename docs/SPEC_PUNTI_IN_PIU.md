# N-23 · Punti doppi nel carrello · specifica corta
COSTRUTTORE 4, 31/12/2026. Parole di Maurizio: «prendi anche questo e ci sono punti doppi» (17:24); «l'algoritmo deve scegliere le cose che si vendono meno» (17:26). Punti, mai sconti.

## Cosa vede il cliente
Nel primo passo del carrello, al posto di «aggiungi Coca-Cola», una banda gialla con un prodotto solo: foto, nome, prezzo, «+N punti in più (X €)», tasto «Aggiungi». Dopo il tocco: «Aggiunto» e «Togli». Se il prodotto è già nel carrello si passa al secondo, poi al terzo, poi niente.
Nessun popup, nessun conto alla rovescia, nessun prezzo barrato. Un lampo solo all'arrivo; niente con «meno movimento». «Completa il mio ordine» non si sposta. Al tavolo (QR) non c'è.
Banda spenta = il carrello di oggi, uguale.

## Come sceglie
1. Ordini veri del sito, ultimi 30 giorni, stati confermato, in preparazione, pronto, in consegna, chiuso.
2. Fuori: categoria principale (pizze), alcolici, voci esaurite o in pausa, voci nel menu da meno di 14 giorni, voci già nel carrello, voci escluse dal locale.
3. Vince la meno venduta. A parità, la più cara.
4. La classifica si fa una volta al giorno, alla prima visita. Nessun nome di prodotto nel codice.

Due scelte mie, da confermare:
- **Alcolici fuori.** Il cliente non dichiara l'età nel carrello, e premiare l'alcol con punti è delicato. L'alcolico si riconosce dalle parole di nome e descrizione (birra, bière, vino…): non è un dato del menu. Se una voce non contiene quelle parole, va esclusa a mano con «Non proporlo».
- **14 giorni.** Si contano da quando la funzione vede la voce per la prima volta. Le voci presenti alla prima lettura valgono come vecchie.

## Quanti punti
Vale su UN pezzo del prodotto proposto, solo per il cliente. I punti in più sono la stima che YouFive dà per il prezzo di quel pezzo (`/site-pass-quote`, la stessa del carrello). Il sito non calcola punti da solo. Se YouFive non risponde, la banda non compare.

## Sito vero: chiuso
`PD_LIVE=false` nel codice. Sul sito vero la banda non si accende, nemmeno dall'Office o cambiando l'archivio: prometterebbe punti che nessuno dà. Si apre solo quando YouFive li assegna davvero e Maurizio dice «invia».

## Dato per YouFive (proposta al COSTRUTTORE 2, che scrive la parte dei punti)
Nella comanda che il sito manda già, un campo in più, facoltativo:
`plus: { itemId, qty: 1, priceMinor, pointsShown }`
- `itemId`: codice YouFive del prodotto, non quello del sito.
- `pointsShown`: quello che il cliente ha letto. YouFive ricalcola e decide; se il suo numero è diverso lo dice nella risposta.
- YouFive verifica da solo che la voce sia nella comanda, che il locale abbia acceso i punti doppi e che ci sia scorta.
- Un `plus` per comanda. Comanda ripetuta = un movimento solo. Comanda annullata = tornano indietro nello stesso storno.
- La rete non raddoppia.
Oggi il sito NON manda questo campo.

## Office
Numeri, Pizze, «Punti doppi nel carrello»: accesi/spenti, prodotto di oggi e perché («Venduto 2 volte in 30 giorni»), quanto costa in punti ogni volta, «Non proporlo», esclusi da rimettere, i due successivi. Misure a 30 giorni: viste, aggiunte, percentuale; solo visite con consenso, senza nomi.

## Non fatto
- La seconda leva «ti mancano X € per…»: resta com'è la riga della consegna minima.
- I punti veri. Nel sito di prova si vedono e basta.
- La classifica conta solo gli ordini del sito, non quelli di cassa e tavoli.

## Domande per Maurizio (scheda sul tabellone, non in chat)
1. Alcolici fuori dalla proposta: sì / no?
2. Il doppio vale su un pezzo solo, anche se ne prende tre: sì / no?
3. Contare anche le vendite di cassa, quando YouFive le passa al sito: sì / no?

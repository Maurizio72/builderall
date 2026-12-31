# N-26 · «Com'è andata?» · specifica
COSTRUTTORE 4, 31/12/2026. **Solo documento: nessuna riga di codice, nessuna email, nessun dato toccato.** Si costruisce dopo la verifica dell'ISPETTORE e le decisioni di Maurizio (punto 9).
Letto: sito `rosso-media` (wk327t, client wk309), YouFive `astra/centralization-c01`. Non letto: il database vero.

## 1. Che cosa c'è già e che cosa manca
| Pezzo | Dove | Oggi | Per N-26 |
|---|---|---|---|
| Recensione in app | `apps/mobile/ReviewControl.tsx`, azione `submitNativeReview` | un voto 1–5 e un testo (max 2000) | si riusa: è l'unico registro dei voti |
| Premio | `reviewAdDomain.ts`, `reviewReward.ts`, evento `review_reward_awarded` | 50 punti per il testo (100 con foto, ma le foto sono chiuse); una campagna attiva può alzarlo; stesso premio con ogni voto | si riusa: stessa funzione, stesso importo |
| Interruttore del premio | tabella `review_reward_policy` (migrazione 0044) | **nasce spento** (`enabled=false`). Sul database vero: non controllato | va acceso, con la parola di Maurizio |
| Prova di storia | `review_reward_history_proof` | senza questa riga il premio è rifiutato (`REVIEW_HISTORY_PROOF_REQUIRED`) | per gli ordini del sito serve una regola: vedi 4 |
| Ordini del sito in YouFive | tabella `shop_site_order` | la recensione accetta solo `shop_order` (ordini dell'app): **un ordine del sito oggi non si può votare** | il buco principale |
| «Segui il tuo ordine» in app | `MySiteOrders.tsx` | nessun invito a votare | stesso invito del sito |
| Ordine completato sul sito | client `renderDone()`, `/api/order/st` | stati e orari, nessuna domanda | qui va la fascia |
| Google | `/recensioni` → pagina per scrivere (`ofRevGo`), tabella `rev_scan` | conta chi apre il QR; Office → «Cosa devo fare oggi» | si riusa con `?s=ordine` |
| Rimedio | `site_gift`, `gfOffice` | tiramisù, ma solo per ordini rifiutati o annullati | si apre anche ai voti bassi, stesso regalo e stessa tabella |
| Email | YouFive `/site-reminder` (new, back, pass, gift), `site_remind`, «basta» in `site_stop` | una volta sola per riferimento, rispetta chi ha detto basta | un tipo in più: `vote` |
| Chi ha consegnato, quando | `site_orders.ckv`, `hist`, `confts`, `slot`, `ptime` | già scritti | bastano per le misure |
| Opinione libera | `site_opinion` (N-21, non ancora pubblicata) | parole su sito e locale, senza ordine | resta a parte: non è un voto |

**Regola: un solo registro dei voti, in YouFive.** Il sito tiene solo una copia di lavoro per l'Office e per rimandare l'invio se YouFive non risponde.

## 2. Quando si chiede
- Dentro «Il tuo ordine», quando lo stato è `done` e l'ordine non risulta non consegnato (`cks` ≠ `not_delivered`). Mai per `cancelled` e `refused`. Mai finestra sopra la pagina.
- Compare 20 minuti dopo `done`: prima il cliente non ha mangiato. Se apre la pagina dopo, la trova già lì.
- Resta 7 giorni, poi non si chiede più.
- Vale per ritiro e consegna. I tavoli restano fuori: non hanno questa pagina.

## 3. La fascia (360 px)
Tre righe, ognuna con 5 stelle da toccare (almeno 44 px): **Cibo**, **Attesa**, **Consegna** (o **Ritiro**).
1. Tre tocchi e il tasto «Invia» si accende. Nessuna stella già accesa: il voto lo mette il cliente.
2. Sotto, facoltativo: «Vuoi dirci altro?», 300 caratteri.
3. Dopo l'invio la fascia diventa: «Grazie» · punti · tasto Google. Il voto non si cambia più; per aggiungere altro c'è WhatsApp.

Voto unico per YouFive (che ne accetta uno): media dei tre, arrotondata; i tre voti stanno accanto. Per gli avvisi conta **il più basso dei tre**, non la media.

| | fr | it | en | nl |
|---|---|---|---|---|
| titolo | Comment ça s'est passé ? | Com'è andata? | How was it? | Hoe was het? |
| righe | Le repas · L'attente · La livraison / Le retrait | Il cibo · L'attesa · La consegna / Il ritiro | The food · The wait · Delivery / Pickup | Het eten · De wachttijd · Levering / Afhalen |
| libero | Autre chose à nous dire ? | Vuoi dirci altro? | Anything else? | Nog iets te zeggen? |
| tasto | Envoyer | Invia | Send | Versturen |
| fatto | Merci, c'est noté. | Grazie, ricevuto. | Thank you, noted. | Bedankt, genoteerd. |
| Google | Donner aussi un avis sur Google | Lascia un parere anche su Google | Leave a review on Google too | Ook een review op Google |

L'app parla fr, it, en, es: lì si aggiunge lo spagnolo; il nederlandese resta del sito.

## 4. Punti a chi risponde
- Stesso importo e stessa regola dell'app: oggi **50 punti (0,50 €)**, qualunque voto, anche senza testo, una volta per ordine. Il numero lo dice YouFive: il sito non lo scrive mai nel codice.
- **Chi è entrato**: accredito subito.
- **Ospite con email**: i punti si aggiungono al suo Rosso Pass; li trova quando entra con quella email.
- **Ospite senza email**: può votare; la pagina dice che per i punti serve l'email e offre il campo, senza obbligo.
- In YouFive serve: (a) accettare come soggetto `shop_site_order` oltre a `shop_order`, stato `done`, non di prova; (b) unicità per ordine nel database, non solo nel codice; (c) per questi ordini la prova di storia non serve, perché il soggetto è l'ordine e l'unicità la dà (b): **da confermare dal COSTRUTTORE UNICO**, è una regola dei conti; (d) i tre voti nella stessa riga; (e) porta `/site-review` con la chiave del sito, come le altre `/site-*`.
- Finché l'interruttore è spento il voto si salva e la fascia non parla di punti: mai promettere punti che non arrivano.

## 5. Google
- Dopo l'invio **tutti** vedono lo stesso tasto, stesse parole, stesso posto, con 1 stella o con 5.
- Nessun premio per Google. I punti sono già dati prima e la riga dei punti non nomina Google.
- Motivo: Google vieta i vantaggi in cambio di recensioni e vieta di chiederle solo ai contenti (https://support.google.com/contributionpolicy/answer/7400114).
- Link: `/recensioni?s=ordine`, così l'Office conta le aperture.

## 6. Voto basso (un voto da 1 a 3)
- In Office → Ordini la scheda diventa rossa, in cima, con: tre voti, testo, piatti, ora promessa e ora vera, chi ha consegnato, telefono.
- Tasti: **Rispondi su WhatsApp** (testo già scritto nella lingua del cliente, lo invia una persona) · **Regala il tiramisù** (`site_gift`) · **Punti di scuse** · **Chiuso**.
- Punti di scuse: solo il titolare, importo scelto da Maurizio, una volta per ordine, con nome e ora.
- Niente parte da solo. Il testo non chiede mai di cambiare un voto o una recensione, e il regalo non dipende da questo.
- La scheda resta rossa finché non si tocca «Chiuso»: si vede chi e quando.

## 7. Email a chi non ha risposto (spenta)
- **Resta spenta finché Maurizio non approva testo e accensione.**
- Una sola, il giorno dopo l'ordine alle 15:00. Mai se: ha già risposto, ha detto «basta», l'ordine è annullato o rifiutato, ha avuto un'altra email del sito negli ultimi 7 giorni. Prima dell'invio si ricontrolla la risposta.
- Il link porta alla stessa fascia, con un codice personale: vale per quell'ordine e scade dopo 7 giorni.
- In fondo «Non scrivetemi più», come nelle altre. Va scritta nella pagina privacy prima di accenderla. Se serve un consenso a parte lo dice chi segue la privacy, non noi.
- Testo proposto (fr), oggetto «Comment était votre commande ?»: «Bonjour {prénom}, votre commande {code} est arrivée hier. Trois étoiles à toucher et nous savons quoi améliorer. Merci, l'équipe ROSSO». Tasto: «Donner mon avis».

## 8. Misure nell'Office (Numeri → Com'è andata)
- Media di cibo, attesa e consegna/ritiro a 7 e 30 giorni, con il numero delle risposte accanto. Sotto 5 risposte si scrive «poche risposte», non una media.
- Quanti rispondono: risposte su ordini completati.
- Per fascia oraria e per driver: solo la voce Consegna; lo vede solo il titolare.
- Attesa: voto accanto ai minuti veri tra ora promessa e `done`.
- Quanti voti bassi, quanti chiusi, in quanto tempo. Aperture Google da `rev_scan`.
- Ordini di prova sempre fuori. Telefono e nome si staccano dal voto dopo 12 mesi; restano i numeri.

## 9. Decisioni di Maurizio (per il tabellone)
1. Premio: 50 punti come nell'app, e accenderlo. *Consiglio: sì.*
2. Punti di scuse: quanti. *Consiglio: 200 (2 €), solo titolare.*
3. Tiramisù anche per un voto basso. *Consiglio: sì, scelto a mano ogni volta.*
4. Email: testo e accensione. *Consiglio: prima due settimane solo con la fascia, poi si guarda quanti rispondono.*

## 10. Come si costruisce
1. YouFive: soggetto `shop_site_order`, unicità, `/site-review`, tipo email `vote` spento. Migrazione del database: a parte, prova a vuoto, a locale chiuso, con la parola di Maurizio.
2. Sito: fascia, copia di lavoro `site_vote(ord,test,…, UNIQUE(ord,test))` con rinvio se YouFive non risponde, `rv` in `/api/order/st`.
3. Office: scheda rossa, rimedi, misure.
4. App: stessa fascia in `MySiteOrders`.

Il passo 2 funziona anche da solo sul sito di prova: voti salvati, nessun punto.

## 11. Prove da fare
1. Un ordine, un voto: secondo invio, doppio tocco e due telefoni insieme → una riga, un accredito.
2. Annullato, rifiutato, non consegnato → nessuna fascia e la porta rifiuta.
3. Codice dell'ordine sbagliato → 404, nessuna informazione.
4. Entrato, ospite con email, ospite senza email.
5. Voti 1/1/1 e 5/5/5: stessi punti e **blocco Google identico, carattere per carattere** (prova automatica).
6. YouFive giù: voto salvato, rimandato, un solo accredito.
7. Interruttore spento: nessuna parola sui punti.
8. Email: non parte se ha risposto un minuto prima, se ha detto basta, o una seconda volta.
9. Voto basso: scheda rossa, regalo una volta, resta l'autore.
10. Quattro lingue a 360 px: niente tagliato, niente finestre del telefono.
11. `<script>` ed emoji nel testo libero: si vedono come testo in Office.
12. Con i cookie rifiutati la fascia funziona e non parte nessuna misura.

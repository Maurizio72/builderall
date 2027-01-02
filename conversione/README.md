# Conversione «Acquisto» di Google Ads (2/1/2027, chiesta da COSTRUTTORE ADS)

**Il codice del sito non cambia.** A ordine registrato la pagina manda già a Tag Manager (`GTM-N5XT8KW4`, solo dopo «Accetta») l'evento `order_submit`:
`ecommerce.transaction_id` = numero d'ordine, `ecommerce.value` = totale in euro, `ecommerce.currency` = EUR. Nessun nome, telefono, email o indirizzo.
Manca solo un tag nel contenitore. Il contenitore pubblicato (versione 4) non ha nessun tag Google Ads.

## Il tag
| Campo | Valore |
|---|---|
| Tipo | Monitoraggio delle conversioni Google Ads |
| ID e etichetta | quelli della conversione (li dà ADS) |
| Valore | variabile del livello dati `ecommerce.value` (versione 2) |
| ID transazione | variabile del livello dati `ecommerce.transaction_id` (versione 2) |
| Valuta | EUR |
| Attivatore | evento personalizzato `order_submit` |
Più un tag «Linker conversioni» su tutte le pagine, se non c'è già.

## Attenzione
- **`order_submit`, non `purchase`.** `purchase` parte solo se il locale accetta mentre la pagina del cliente è ancora aperta: se ne perdono. Se `purchase` di Analytics viene importato in Ads, resta «secondario», altrimenti lo stesso ordine conta due volte.
- **Dati delle persone.** Nel contenitore pubblicato il riconoscimento automatico di email, telefono e indirizzo risulta acceso (`__ogt_1p_data_v2`, `isAutoEnabled: true`). Va spento prima di accendere il tag, e le conversioni avanzate restano spente.
- L'ordine inviato conta anche se poi il locale lo rifiuta.
- Sul sito di prova Tag Manager non si carica (scelta di sempre): il tag si prova con l'anteprima di Tag Manager.

## Prove
`KV=<copia delle pagine> node --test conversione.test.mjs` nel banco locale, con Google e WhatsApp finti.

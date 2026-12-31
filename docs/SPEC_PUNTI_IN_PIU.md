# N-23 · Offerta del momento nel carrello (la «roulette») · specifica corta
COSTRUTTORE 4, 31/12/2026. Parole di Maurizio: 17:24 «prendi anche questo»; 17:26 «le cose che si vendono meno»; 20:33 «un giochino che scorre tutti i prodotti e quando si ferma, se lui carica quel prodotto avrà l'equivalente in punti… lo facciamo a quelli che non vincono il tiramisù»; 20:39 tre al giorno, «tt il locale».

## Il cliente
Primo passo del carrello, dentro la banda gialla (mai un popup): i prodotti scorrono 2 secondi e si fermano su uno. Prodotto, prezzo, punti, quante offerte restano oggi (numero vero), «Aggiungi». Un tocco ferma il rullo; il tasto compare solo a rullo fermo. Una volta per visita; con «meno movimento» niente rullo. Dopo il tocco: «Aggiunto» e «Togli».
Nella ricevuta: «N punti a ordine concluso», poi «sono arrivati».

## Regole
1. **Non è un sorteggio**: il rullo si ferma sempre sul prodotto deciso dalla classifica, uguale per tutti quel giorno. Nei testi mai «vinto» o «fortuna». L'avvocato deve leggerlo prima del sito vero.
2. Classifica: meno venduto negli ordini del sito degli ultimi 30 giorni; a parità il più caro. Fuori pizze, alcolici, esauriti o in pausa, nel menu da meno di 14 giorni, esclusi dal locale. Se è già nel carrello si passa al secondo, poi al terzo. Cambia una volta al giorno.
3. Premio: prezzo base del prodotto in punti (1 punto = 1 centesimo), un pezzo solo.
4. Tre al giorno in tutto il locale (scelta dell'Office, 1–20). Il posto si prende quando l'ordine parte, con un comando solo: anche con ordini insieme non si supera. Ordine rifiutato o annullato = posto libero.
5. Una volta al giorno per cliente (impronta del telefono che cambia ogni giorno).
6. Mai due premi: chi prende l'offerta non partecipa al tiramisù, e la banda lo scrive.
7. Se finisce mentre il cliente ordina, l'ordine NON parte: lo legge e conferma di nuovo.
8. Finite le tre: la banda propone il prodotto senza premio.

## Sito vero: chiuso
`PD_LIVE=false`. Non si accende nemmeno dall'Office o forzando l'archivio. Prima servono: punti assegnati da YouFive, avvocato, «invia» di Maurizio.

## Dato con YouFive (forma del COSTRUTTORE 2, PR 813)
- `site-menu` → `double {itemId, points, …}`: il sito lo legge già; se c'è vale quello.
- `site-order` → `double {itemId}`: da collegare quando la porta esiste.
- Per la variante servono anche: tetto al giorno per locale, una volta al giorno per cliente, `points` = prezzo base. Il conteggio vero deve stare in YouFive; quello del sito (`site_plus`) serve alla prova.

## Office
Numeri, Pizze: accesa/spenta, quante al giorno (− +), costo massimo al giorno e in 30 giorni, prodotto di oggi e perché, «Non proporlo», misure (viste, aggiunte). È anche nella pagina «Interruttori».

## Non fatto
- I punti veri.
- L'invito all'app a ordine finito è il passo «Invito all'app» che esiste già: se è acceso compare, qui non cambia.
- La classifica conta solo gli ordini del sito.

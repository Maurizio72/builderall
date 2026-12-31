# Prove del sito ROSSO: un comando solo (I-36)
```
cd prove && npm install      # una volta sola
node tutte.mjs               # tutte le prove del sito
```
Alla fine scrive quante verdi, quante rosse e quante saltate, con il motivo. Esce con errore se c'è una rossa. Niente esce in rete: YouFive, Meta e Google sono finti; nessuna chiave, nessun dato di clienti.

Serve Node 22 e un Chrome (oppure `npx playwright install chromium`). `python3` serve per due versioni costruite al momento.

| Voglio | Comando |
|---|---|
| solo alcune | `node tutte.mjs n41 consenso` |
| vedere gli errori | `node tutte.mjs --dettagli n41` |
| anche quelle con YouFive vero in locale | `YOUFIVE=/cartella/five node tutte.mjs` (repository con la storia intera e `npm ci` fatto) |
| provare una versione nuova | `WK=/percorso/worker.js V3=/percorso/pagina.js node tutte.mjs n41` |
| un altro browser | `BROWSER_PROVE=/percorso/chrome` |
| tenere le fotografie | `FOTO=/cartella` |
| più o meno file insieme, minuti massimi per file | `INSIEME=2 MINUTI=12` |

## Come è fatto
- `banco/kit.mjs` e `banco/bench.mjs`: il sito in locale con archivio vuoto e YouFive finto. Prima il kit stava solo sul computer di un costruttore.
- `banco/versioni.json`: ogni prova si rifà sulla versione che collaudava. **Versione nuova = una riga qui.**
- `prove.json`: le eccezioni, file per file: variabili, server YouFive, giorno di YouFive, motivo se saltata, nota se è rossa e si sa perché.
- `banco/casa.html` e `banco/archivio/`: pagine pubbliche del sito al 31/12. `banco/finti/`: video e foto di un colore solo.
- Ogni `*.test.mjs` del repository parte da solo: il comando ne fa una copia in una cartella temporanea e mette i percorsi giusti. Chi scrive una prova nuova può continuare a usare `./kit.mjs`.
- Consenso: `consenso/consenso.test.mjs` (cookie rifiutati = nessuna richiesta di misura, su tutte le pagine) è dentro il giro.

## Ultimo giro (31/12/2026, copia scaricata da zero in una cartella nuova)
60 file. Senza YouFive: 44 provati, 293 verdi e 8 rosse. Le 8 rosse erano di quattro file (versione sbagliata o troppi file insieme): corretti e riprovati, tutti verdi (`a2` 6, `c6-storie` 7, `n43` 8, `consenso/porta` 8). Il giro intero dopo le correzioni non è stato rifatto.
Con YouFive vero in locale: 11 file, 64 verdi e 3 rosse. `n21` «Diventa sponsor» è rossa sempre: il finto YouFive salvato non è quello di quella prova. Una di `n41` (YouFive giù e poi torna) e una di `vendita` erano verdi nei giri prima: dipendono dal tempo, se sono rosse rilanciale da sole.
Non si possono rifare: `n10`, `n13/n13`, `n20`, `wk/n35`, `facce_c` (il loro finto YouFive non è mai stato salvato) e `prove/consenso` (superata).

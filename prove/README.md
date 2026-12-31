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

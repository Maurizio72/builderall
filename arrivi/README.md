# Arrivi senza cookie · due righe nel grafico Live (scheda 55, 2/1/2027) · COSTRUTTORE CAPO
Base: server vero wk344-ruota (bd0a69954fed). `python3 arrivi/build.py src dst` (vale anche per il sito di prova). Prova: copiare `arrivi.test.mjs` nel banco, variante `arr`.
- **Server:** tabella `site_arrivals(day,test,src,n)`, +1 dopo la risposta della sola pagina `/`. Provenienze: facebook, instagram, google, le stesse con `_ads`, diretto, altro. Le `_ads` servono alla fascia: i clic di Meta sono solo pubblicità.
- **Stessa misura:** la pagina chiede ogni volta (`no-cache`, prima 60 secondi); i passaggi interni e il ritorno da accounts.google.com sono contati a parte e tolti da tutte e due le parti (`sess.ref='interno'`); `_da` = momento di accensione.
- **Limiti:** i telefoni del locale con il sito aperto contano fra chi non ha accettato (dal server non si riconoscono); i robot che si fingono persone pure. Il verde non cambia.
- **Adesso / un giorno solo:** c'è il numero, non la riga, perché l'orario non si salva. Il tocco sul numero porta ai giorni.
- **Ritorno:** versione di prima del server. La tabella resta e non dà fastidio.
## Frase per la pagina privacy (bozza per l'avvocato, NON online)
- FR: Nous comptons combien de fois la page est ouverte et d’où vient la visite (Facebook, Instagram, Google…), sans cookie et sans savoir qui vous êtes.
- IT: Contiamo quante volte la pagina viene aperta e da dove arriva la visita (Facebook, Instagram, Google…), senza cookie e senza sapere chi sei.
- EN: We count how many times the page is opened and where the visit comes from (Facebook, Instagram, Google…), without cookies and without knowing who you are.
- NL: We tellen hoe vaak de pagina wordt geopend en waar het bezoek vandaan komt (Facebook, Instagram, Google…), zonder cookies en zonder te weten wie je bent.

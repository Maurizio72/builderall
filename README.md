# Deposito dei video di Ciro

Lo usa solo il cassetto di Ciro nell'Office di ROSSO («Pubblica sui social»). Non è codice e non si unisce mai agli altri rami.

1. Metti video e copertina nella cartella `ciro/` (nomi con lettere, cifre, punto, trattino) e spingi su questo ramo, `ciro-video`.
2. Prendi le 40 cifre del commit. Gli indirizzi nella scheda sono sempre di quel commit, mai del ramo:
   `https://raw.githubusercontent.com/Maurizio72/builderall/<40 cifre>/ciro/<nome>.mp4`
3. Scrivi la scheda in KV, chiave `ciro_in_<codice>` (minuscole, cifre, trattini):

```json
{"video":"…/ciro/x.mp4","copertina":"…/ciro/x.jpg","testo":"…","giorno":"2027-01-07","ora":"18:00","reti":["fb","ig"],"ia":true}
```

- `ia` è facoltativo: `true` mette su Facebook l'etichetta «creato con l'IA».
- Video: MP4, massimo 50 MB; per Facebook da 3 a 90 secondi, verticale, almeno 540×960. Copertina: JPEG, massimo 8 MB, 9:16.
- Niente indirizzi di siti nel testo se c'è Facebook. Giorni fino al 5 gennaio 2027: rifiutati, sono già programmati in Meta.
- La risposta arriva in `ciro_out_<codice>`: `in arrivo`, `fermo`, `rifiutato` (con il motivo), `approvato`, `scartato`.
- Il post nasce fermo. Esce solo quando Maurizio tocca «Pubblica» nell'Office.
- Con lo stesso codice si corregge la scheda finché Maurizio non l'ha approvata.

Il deposito è pubblico: chi ha l'indirizzo vede il file prima dell'uscita.

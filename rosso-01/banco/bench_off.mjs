// Banco con YouFive «spento» (nessuna chiave): il riquadro dei punti non deve comparire e l'ordine deve proseguire.
import {start} from './bench.mjs';const b=await start({variant:'cand',port:Number(process.argv[2]||8798),secret:''});await (await b.kv()).put('prize_live','1');console.log('banco senza YouFive su '+b.port);

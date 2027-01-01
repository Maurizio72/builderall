# Punti senza codice, parte del server del sito (1/1/2027). Uso: build_server.py src dst (dopo n23-punti)
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
# LK_LIVE resta falso: sul sito vero sarebbe un'email nuova ai clienti, e quella chiede la parola di Maurizio.
r("async function soMe(req,env,u){","const LK_LIVE=false;/* «Mandami il link»: email con il solo bottone (YouFive, PR 851). Sul sito vero spento: è un'email nuova ai clienti, serve la parola di Maurizio. */\nasync function soMe(req,env,u){")
r("const x=await taFive(env,'/site-points',{action:'start',email,language:lang,door:true});","const lk=b.link===true&&(LK_LIVE||u.hostname==='rosso-test.rosso-group.workers.dev'),q={action:'start',email,language:lang,door:true};let x=await taFive(env,'/site-points',lk?{...q,linkOnly:true}:q),lo=lk;/* YouFive non la conosce ancora (400, nessuna email partita): si manda quella di oggi, che ha lo stesso bottone */if(lk&&x.s===400){lo=false;x=await taFive(env,'/site-points',q);}")
r("return meJ({ok:true,minutes:10});}","return meJ({ok:true,minutes:lo?30:10});}")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)

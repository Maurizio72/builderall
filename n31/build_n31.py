# N-29 (Maurizio, 29/12/2026 18:30 «parti prezzi»): prezzo scritto di colpo, saldo che non torna indietro. Uso: build_n31.py src dst (da wk298)
import sys
src,dst=sys.argv[1:3];s=open(src,newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
i=s.index("var curPrice=0,raf;function price(to){");j=s.index("function upd(){var p=list[idx];",i)
s=s[:i]+"/* L'importo si scrive di colpo: mai un prezzo che non esiste. La barra e la misura si aggiornano subito dopo, come prima. */\nfunction price(to){$('sprice').textContent=gbp(to);if(window.__barUpd)setTimeout(__barUpd,0);}\n"+s[j:]
r("nmFit();cancelAnimationFrame(raf);clearTimeout(window.__prt);curPrice=unit(p);$('sprice').textContent=gbp(curPrice);","nmFit();$('sprice').textContent=gbp(unit(p));")
# saldo: vale la richiesta partita più tardi tra quelle arrivate
r("var MESQ=0;function meLoad(){var sq=MESQ;fetch('/api/me'","/* Ogni lettura ha un numero: una risposta partita prima di quella già mostrata non vale più. */\nvar MESQ=0,MEN=0,MEA=0;function meLoad(){var sq=MESQ,n=++MEN;fetch('/api/me'")
r("MEK=true;if(sq!==MESQ)return;ME=j&&j.ok?j:null;","MEK=true;if(sq!==MESQ||n<MEA)return;MEA=n;ME=j&&j.ok?j:null;")
r("then(function(j){ME=j&&j.ok?j:null;if(meIn()){MNEXT=null;","then(function(j){MESQ++;ME=j&&j.ok?j:null;if(meIn()){MNEXT=null;")
r("ogni cifra parte da dov'era (la prima volta da zero)","la prima volta il numero si legge subito, poi ogni cifra parte da dov'era")
r("calm=still||matchMedia(","calm=still||!P||matchMedia(")
for x in ('curPrice','__prt'):assert x not in s,x
open(dst,'w',newline='').write(s)

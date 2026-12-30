#!/usr/bin/env python3
"""«Perché gli incassi non sono gli stessi» (ispettore, 30/12/2026 19:33): stessa parola per la stessa cifra in Office e app.
Ordinato oggi = tutto ciò che è arrivato, senza annullati e rifiutati · Consegnato = chiuso (e incassato) · sotto, «in corso». Uso: python3 n30e/incassi.py <src> <dst>"""
import json,re,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:140]);return s.replace(a,b)
T={'it':{'o':'ordinato oggi','oh':'ordinato','d':'consegnato','w':'in corso','ro':'Ordinato oggi','rd':'Consegnato','rw':'In corso','g':'Ordinato','av':'media','pc':'% dell’ordinato','no':'nessun ordine','one':'ordine','many':'ordini'},
'fr':{'o':'commandé aujourd’hui','oh':'commandé','d':'livré','w':'en cours','ro':'Commandé aujourd’hui','rd':'Livré','rw':'En cours','g':'Commandé','av':'moy.','pc':'% du commandé','no':'aucune commande','one':'cde','many':'cdes'}}
def office(v,l,test):
    t=T[l];f=(' (finto)' if l=='it' else ' (fictif)') if test else ''
    # Live: banda
    i=v.index(" const L=k==='eur'?");e=v.index("\n",i);s=v[i:e]
    s,n=re.subn(r"const L=k==='eur'\?'[^']*':","const L=k==='eur'?(now?'%s'+(x?' · '+x.n:''):'%s')+'%s':"%(t['o'],t['oh'],f),s);assert n==1
    s,n=re.subn(r"else if\(k==='eur'\)s=.*?;else s=",lambda m:"else if(k==='eur')s=now&&D.now?'✓ %s '+eur(D.now.done)+'</small><small>⏳ %s: '+D.now.n+' · '+eur(D.now.open):(x?x.n+' '+(x.n===1?'%s':'%s'):'')+(x&&x.n?' · %s '+eur(v/x.n):'');else s="%(t['d'],t['w'],t['one'],t['many'],t['av']),s);assert n==1
    s,n=re.subn(r"\+'% [^']*':'[^']*'\);$","+'%s':'%s');"%(t['pc'],t['no']),s);assert n==1,s[-200:]
    v=v[:i]+s+v[e:]
    v,n=re.subn(r"(\['liveE','',\")[^\"]*(\"\])",r"\g<1>%s\2"%(t['ro']+f),v);assert n==1
    v,n=re.subn(r"row\('(Incassi|Encaissements)',eur\(","row('%s',eur("%t['g'],v);assert n==2,n
    # Riepilogo di oggi
    # come nel Live e nell'app: una richiesta ancora da accettare non è un ordine preso
    v=one(v,"ok=T.filter(o=>!['cancelled','refused'].includes(o.status)),dn=","ok=T.filter(o=>!['cancelled','refused','pending','proposed','new'].includes(o.status)),dn=")
    v=one(v,"dn=ok.filter(o=>o.status==='done')","dn=ok.filter(o=>o.status==='done'&&o.cks!=='waiting'),op=ok.filter(o=>!dn.includes(o))")
    v,n=re.subn(r"\+kp\(eur\(sum\(ok\)\),['\"][^'\"]*['\"]\)\+kp\(eur\(sum\(dn\)\),['\"][^'\"]*['\"]\+dn\.length\+'\)'\)","+kp(eur(sum(ok)),'%s')+kp(eur(sum(dn)),'✓ %s ('+dn.length+')')+kp(eur(sum(op)),'%s ('+op.length+')')"%(t['ro'],t['rd'],t['rw']),v);assert n==1
    v=one(v,"ko=T.length-ok.length","ko=T.filter(o=>['cancelled','refused'].includes(o.status)).length")
    v=one(v,"const cash=ok.filter(o=>o.pay!=='card'),card=ok.filter(o=>o.pay==='card')","const by=o=>o.ckm||o.pay,cash=ok.filter(o=>by(o)!=='card'),card=ok.filter(o=>by(o)==='card')")
    return v
def srv(s):
    test='const PR_TAG=' in s
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l,test),ensure_ascii=False)+s[i+n:]
    # sul sito di prova contano gli ordini di prova (prima il Live mostrava solo numeri finti)
    if test:s=one(s,"FROM site_orders WHERE test=0 AND mode IN ('delivery','pickup') AND status NOT IN ('pending','proposed','new')) ","FROM site_orders WHERE test=1 AND mode IN ('delivery','pickup') AND status NOT IN ('pending','proposed','new')) ")
    # il conto lo fa il server, con gli stessi ordini della cifra grande: consegnato + in corso = ordinato
    k="let pts,step,bud=null;const ev=[],who=[];"
    s=one(s,k,"let nowE=null;if(live&&one){const q=(await A(\"SELECT COALESCE(SUM(amount),0) s,COUNT(*) n FROM\"+OF_ORD+\"WHERE created BETWEEN ?1 AND ?2 AND status='Prête'\",t0,t1))[0]||{s:0,n:0},w=(await A(\"SELECT COALESCE(SUM(total),0) s,COUNT(*) n FROM site_orders WHERE status='done' AND cks='waiting' AND ts BETWEEN ?1 AND ?2 AND test=%d AND mode IN ('delivery','pickup')\",t0,t1))[0]||{s:0,n:0},all=ords.reduce((a,o)=>a+(+o.e||0),0);nowE={done:r2(q.s-w.s),open:r2(all-q.s+w.s),n:ords.length-q.n+w.n};}\n "%(1 if test else 0)+k)
    s=one(s,"...(live&&one?{bud,best:","...(nowE?{now:nowE}:{}),...(live&&one?{bud,best:")
    return s
if __name__=='__main__':open(sys.argv[2],'w').write(srv(open(sys.argv[1]).read()))

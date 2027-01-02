# Cassa: niente avvisi fuori dalla Cassa, «Concluso» e storico a tre colori. Uso: build.py src dst (vero o prova, con o senza arrivi/)
import sys,os,json,re
D=os.path.dirname(os.path.abspath(__file__));src,dst=sys.argv[1:3];R=lambda f:open(D+'/'+f,encoding='utf8').read()
s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r('async function kxOffice(env,u,b,role,req){',R('server.js')+'async function kxOffice(env,u,b,role,req){')
r("['sign','open','noopen','save','check','out','outx','foto'].includes(b.op)","['sign','open','noopen','save','done','undone','out','outx','foto'].includes(b.op)")
r(" if(b.op==='check'){if(role!=='admin')return bad('forbidden');await env.DB.prepare('UPDATE office_cash SET chk=COALESCE(chk,?3) WHERE id=?1 AND test=?2').bind(id,test,now).run();return SOJ({ok:true});}\n"," if(b.op==='done'||b.op==='undone'){const o=await kfDo(env,test,b,role,who,now);return SOJ(o.ok?{...o,mon:await kfMonths(env,test,await kfMarks(env,test),kxDay(now-370*864e5))}:o);}\n")
r(" return SOJ({ok:true,day,fix,sys:await kxSys(env,test,now),"," let M=null;if(role==='admin'){await kfTable(env);M=await kfMarks(env,test);}\n return SOJ({ok:true,day,fix,sys:await kxSys(env,test,now),")
r("rows:(await L('office_cash')).map(kxRow),...(role==='admin'?{signs:","rows:(await L('office_cash')).map(kxRow).map(x=>M?{...x,fin:kfState(kfFine(x),M.get(x.id),x.chk)}:x),...(M?{mon:await kfMonths(env,test,M,kxDay(now-370*864e5)),signs:")
r("opens:(await L('office_open')).map(koRow),","opens:(await L('office_open')).map(koRow).map(x=>({...x,fin:kfState(!koDif(x),M.get(x.id),0)})),")
# segni della cassa fuori dalla Cassa: via anche dallo stile
a=s.index('#kxNw[hidden]{display:none}');z=s.index('.dk-cz{',a);z=s.index('}',z)+1;old=s[a:z]
assert len(old)<900 and '.dk-b .dk-i{position:relative}' in old,old
s=s[:a]+'.dk-b .dk-i{position:relative}'+R('office.css').strip()+s[z:]
m=re.search(r"\.sb\.cz::after\{[^}]*\}",s);assert m;s=s.replace(m[0],'',1)
T={'it':dict(h='Da chiudere con una decisione',n='{n} differenze',nm='Nessun motivo scritto.',q='Cosa avete deciso?',c=['Resto sbagliato','Contato male','Reso','Altro'],ph='es. ne abbiamo parlato',y='Conferma',b='Concluso',v='Vedi',d='Concluso',old='Busta controllata prima del 2/1/2027.',x='Riapri',e='Scrivi in due parole cosa avete deciso.',ol='Il conto è stato rifatto: guarda quello nuovo.',s=dict(v='torna',g='concluso, non tornava',r='da concludere'),p=dict(v=['verde','verdi'],g=['gialla','gialle'],r=['aperta','aperte']),lo='mancano {e}',mo='{e} in più',z='Nessuna differenza',l='it-IT'),
 'fr':dict(h='À clore avec une décision',n='{n} écarts',nm='Aucune raison écrite.',q='Qu’avez-vous décidé ?',c=['Monnaie mal rendue','Mal compté','Remboursement','Autre'],ph='ex. on en a parlé',y='Confirmer',b='Conclu',v='Voir',d='Conclu',old='Enveloppe vérifiée avant le 2/1/2027.',x='Rouvrir',e='Écrivez en deux mots ce que vous avez décidé.',ol='Le compte a été refait : regardez le nouveau.',s=dict(v='c’est juste',g='conclu, il y avait un écart',r='à conclure'),p=dict(v=['verte','vertes'],g=['jaune','jaunes'],r=['ouverte','ouvertes']),lo='il manque {e}',mo='{e} en plus',z='Aucun écart',l='fr-BE')}
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    p=s.index('const '+k+'="');q=s.index('\n',p);m=json.loads(s[p+len('const '+k+'='):q].rstrip('\r').rstrip(';'))
    def z(a,b,n=1):
        global m
        assert m.count(a)==n,(k,m.count(a),a[:100]);m=m.replace(a,b)
    def taglia(a,b,c):
        global m
        assert m.count(a)==1,(k,m.count(a),a);i=m.index(a);j=m.index(b,i);m=m[:i]+c+m[j:]
    z("+(g[0]==='ord'&&DKS.cz?'<u class=\"dk-cz\"></u>':'')+","+")
    z("setTimeout(kxNwV,0);document.body.classList.toggle('sub-on'","document.body.classList.toggle('sub-on'")
    taglia("/* La banda della chiusura vive in Cassa","function ordSum(now)","")
    taglia("/* Titolare: la busta nuova si annuncia","const kxTo=id","")
    z("const kxTo=id=>{KX.his=1;KX.tg=id;","const kxTo=id=>{KX.his=1;KX.od='';KX.tg=id;")
    z("setTimeout(()=>kxTo(q[1]),60);}kxNews();if(!KX.nt)KX.nt=setInterval(kxNews,120000);}","setTimeout(()=>kxTo(q[1]),60);}}")
    taglia(" if(k==='check'){"," if(k==='oex')"," if(k[0]==='k'&&k[1]==='f')return kfGo(k,b);\n")
    i=m.index("'<p>📝 '+esc(r.note)+'</p>':'')+(ROLE==='admin'&&!old&&r.code?");j=m.index("+'</div>';",i);m=m[:i]+"'<p>📝 '+esc(r.note)+'</p>':'')+(old?'':kfFin(r,''))"+m[j:]
    z("function kxPaint(){","const KF_T="+json.dumps(T[l],ensure_ascii=False)+";\n"+R('office.js')+"function kxPaint(){")
    # in cima alla Cassa, mai dentro i passi di una chiusura
    z(" if(KX.his&&adm){const days="," if(adm&&!KX.his&&!KX.cm&&!(KX.v==='c'&&st<9))h+=kfTop();\n if(KX.his&&adm){if(KX.tg){const x=kfFind(KX.tg);if(x)KX.od=x.day;}const days=")
    z("'</small></div>';h+=days.length?days.map(d=>{","'</small></div>';h+=kfMon()+(KF.err?'<small class=\"of-nt\" role=\"alert\">'+KF.err+'</small>':'');h+=days.length?days.map(d=>{const c=kfDay(d),on=KX.od===d,w=D.rows.find(x=>x.day===d),top='<button type=\"button\" class=\"kf-t\" data-kb=\"kfd\" data-d=\"'+d+'\" aria-expanded=\"'+on+'\">'+(c?kfDot(c):'')+'<span><b>'+kxDt(d)+'</b>'+(w&&w.code?' · '+w.code:'')+'</span><em>'+(w?kxE(w.dr-w.fl+w.pos+kxPd(w)):'')+' '+(on?'⌃':'⌄')+'</em></button>';if(!on)return top;")
    z("return '<div class=\"kx-d\"><b>'+kxDt(d)+'</b>'+","return top+'<div class=\"kx-d\">'+")
    z("+(koD(x)||koMix(x)?koCut(x.left,x):'')).join('')","+(koD(x)||koMix(x)?koCut(x.left,x):'')+(i===o.length-1?kfFin(x,KT.op):'')).join('')")
    z("KX.st=0;KX.ro=0;KX.cm=1;KX.v='u';kxKeep();dvib(20);kxPaint();","KX.st=0;KX.ro=0;KX.cm=1;KX.v='u';kxKeep();dvib(20);kxPaint();kfPull();")
    z("KX.re=0;KX.v='u';KX.st=9;dvib(20);kxPaint();","KX.re=0;KX.v='u';KX.st=9;dvib(20);kxPaint();kfPull();")
    i=m.index("return top+'<div class=\"kx-d\">'");j=m.index('o.map(x=>',i);m=m[:j]+'o.map((x,i)=>'+m[j+len('o.map(x=>'):]
    for w in ('kxNews','kxNwV','DKS.cz','kx_ap','kxNw'):assert w not in m,(k,w)
    s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
assert 'dk-cz' not in s and 'kxNw' not in s
open(dst,'w',newline='',encoding='utf8').write(s)

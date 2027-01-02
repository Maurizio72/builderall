# «Prendi i punti», pagina del cliente. Uso: build_client.py src dst, sopra fasce/ (vero o prova)
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
T={'fr':dict(b='Prendre {p} points',w='{p} points ({e}) vous attendent',g='Les prendre',m='Votre e-mail',x='E-mail non valide.',r='Pas réussi : réessayez.'),
'it':dict(b='Prendi {p} punti',w='{p} punti ({e}) ti aspettano',g='Prendili',m='La tua email',x='Email non valida.',r='Non riuscito: riprova.'),
'en':dict(b='Get {p} points',w='{p} points ({e}) are waiting for you',g='Get them',m='Your email',x='Invalid email.',r='That didn’t work: try again.'),
'nl':dict(b='Neem {p} punten',w='{p} punten ({e}) wachten op je',g='Neem ze',m='Je e-mail',x='Ongeldig e-mailadres.',r='Niet gelukt: probeer opnieuw.')}
for a in ('PKT','PKE','PKB','PKX','PKC','pkT(','NOP'):assert a not in s,a
r("var AUT=true;","var AUT=false,NOP=false;")
r("PTS=PTC=JN=false;AUT=true;","PTS=PTC=JN=AUT=NOP=false;",4)
r("LK.at=0;AUT=true;","LK.at=0;AUT=NOP=false;")
r("if(PTS){PTS=false;AUT=true;PTC=true;}","NOP=AUT=false;if(PTS){PTS=false;PTC=true;}")
r("function rwSt(){return JN?'j':PTS?'p':AUT?'a':'n';}","function rwSt(){return JN?'j':PTS?'p':AUT?'a':NOP?'n':'';}")
r("PTS=JN=PTC=false;AUT=true;RWV='a';","PTS=JN=PTC=NOP=false;AUT=true;RWV='a';")
r("PTS=JN=AUT=false;PTC=true;RWV='';","PTS=JN=AUT=false;PTC=NOP=true;RWV='';")
r("if(f.email){PTS=PTC=true;JN=false;RWV='';}","if(f.email){PTS=PTC=true;JN=NOP=AUT=false;RWV='';}")
r("else{PTS=AUT=false;PTC=true;}rwPaint();return;}","else{PTS=AUT=false;PTC=NOP=true;}rwPaint();return;}")
r("if(t.closest('#v3rwb')){AUT=true;PTC=false;","if(t.closest('#v3rwb')){AUT=true;PTC=NOP=false;")
r("fm.email=em;window.__form=fm;PTS=PTC=true;JN=jb;","fm.email=em;window.__form=fm;PTS=PTC=true;NOP=AUT=false;JN=jb;")
# chi è iscritto ed è entrato resta riconosciuto dal conto, come prima
r("if(knOn()&&!PTC&&!PTS)PTS=true;","if(knOn()&&!PTC&&!PTS)PTS=true;if((TAV||pkMe())&&!PTS&&!NOP&&!JN)AUT=true;")
# il riquadro: nessuna casella accesa finché non tocca
r("v=RWV||(st==='a'?'j':st),","v=RWV||(st==='a'?'j':st||"+("(jnOk()?'j':'p')" if 'function qsPaint' in s else "'p'")+"),")
r("class=\"'+(k===v?'on':'')+(k===st?' st':'')+'\"","class=\"'+(k===v&&(st||RWV)?'on':'')+(k===st?' st':'')+'\"")
r("'<button type=\"button\" id=\"v3rwy\">⭐ '+esc(rwC().y2)+'</button>","'<button type=\"button\" id=\"v3rwy\">⭐ '+esc(pkQ()?pkT().b.replace('{p}',rtN(pkQ().p)):rwC().y2)+'</button>")
if 'function qsPaint' in s:
    r("<u aria-hidden=\"true\">▾</u>';if(r.__h!==h)","<u aria-hidden=\"true\">▾</u>';if(!mio&&st===''&&pkQ())h='<i aria-hidden=\"true\">⭐</i><span><b>+'+esc(v)+'</b></span><em class=\"pkb\" data-pkn=\"1\">'+esc(pkT().b.replace('{p}',rtN(pkQ().p)))+'</em><u aria-hidden=\"true\">▾</u>';if(r.__h!==h)")
# ordine: chi è iscritto nell'app riceve comunque i punti dal cellulare, ma la pagina non lo promette
r("auto:!PTS&&AUT&&RWQ&&RWQ.ok?true:undefined","auto:!PTS&&!NOP&&RWQ&&RWQ.ok?true:undefined")
r("recDone(j,j.again&&dif?'a':'',(body.pts||body.auto)&&RWQ&&RWQ.ok?","PKC=null;if(!body.pts&&!NOP&&!pkMe()&&!TAV&&!TM&&RWQ&&RWQ.ok){var pe0=Math.floor(RWQ.eur*100*(1-(sn.use||0)/Math.round(sn.sub*100))+1e-6)/100,pp0=Math.floor(RWQ.points*(1-(sn.use||0)/Math.round(sn.sub*100))+1e-6);if(pp0>0)PKC={p:pp0,e:pe0,m:body.email?1:0};}\n  recDone(j,j.again&&dif?'a':'',(body.pts||body.auto&&pkMe()||TAV&&body.auto)&&RWQ&&RWQ.ok?")
r("LAST={mode:j.mode||CMODE,note:note||'',","LAST={cl:!note&&PKC||null,mode:j.mode||CMODE,note:note||'',")
# dopo l'ordine
r("function doneDraw(){","function doneDraw(){if(LAST&&LAST.aut&&LAST.pts&&!LAST.cl&&!pkMe()&&!TAV&&LAST.ts>0&&!(LAST.pe&&LAST.pe.n>0)){LAST.cl={p:LAST.pn||Math.round(LAST.pts*100),e:LAST.pts,m:1};LAST.pts=0;LAST.aut=false;}")
r("(nvS(s)==='wait'?'':grBand(s)||apHtml(LAST,s))+(sgAt(s)?","pkBand(s)+(nvS(s)==='wait'?'':grBand(s)||apHtml(LAST,s))+(sgAt(s)?")
r("o.pe=j.pe||null;o.po=j.po||null;","o.pe=j.pe||null;o.po=j.po||null;if(o.cl&&o.pe&&o.pe.s===2&&o.pe.n>0){o.pts=o.cl.e;o.pn=o.cl.p;o.aut=false;o.cl=null;}")
js=open(D+'presi.js',encoding='utf8').read().replace('@@T@@',json.dumps(T,ensure_ascii=False))
r("function renderDone(){",js+"function renderDone(){")
css=''.join(open(D+'presi.css',encoding='utf8').read().splitlines());assert '"' not in css and '\\' not in css
e=s.rindex("document.head.appendChild(s);})();");e+=len("document.head.appendChild(s);})();")
s=s[:e]+"\n(function(){var s=document.createElement('style');s.id='v3pks';s.textContent=\""+css+"\";document.head.appendChild(s);})();"+s[e:]
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)

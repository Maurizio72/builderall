# N-15 (29/12/2026, brief dell'ispettore): percorso d'ingresso fino a condividere il proprio QR. Uso: build_n19.py client|worker src dst
import sys,json,os
k,src,dst=sys.argv[1:4];s=open(src,newline='').read();Q=os.path.dirname(os.path.abspath(__file__))
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
if k=='worker':
    r("const SITE_HOST=u=>",open(Q+'/worker.js').read()+"const SITE_HOST=u=>")
    r("'jn','me','cu','so_rk']","'jn','me','cu','rf','so_rk']");r("'cu TEXT'","'cu TEXT','rf TEXT'")
    r("origin_ca,jn,me) SELECT","origin_ca,jn,me,rf) SELECT");r('?30,?31,?32")','?30,?31,?32,?33")');r("jn,meh).run()","jn,meh,stRef(b.ref)||null).run()")
    r("pass,pts,used,jn,me FROM site_orders WHERE id=?1","pass,pts,used,jn,me,rf FROM site_orders WHERE id=?1")
    r("join:{phone:String(o.phone||''),...JSON.parse(o.jn)}}:{})})","join:{phone:String(o.phone||''),...JSON.parse(o.jn)}}:{}),...(o.rf?{ref:o.rf}:{})})")
    r("affiliation:V.affiliation});","affiliation:V.affiliation,ref:await stFriend(env,tt,email,b.ref)||undefined});")
    r("if(p==='/api/me/net')return meNet(env,req);","if(p==='/api/me/net')return meNet(env,req,u,tt);\n if(p==='/api/me/step')return meStep(env,req,u,b,tt);")
    r("async function meNet(env,req){","async function meNet(env,req,u,tt){")
    r("invite:/^https:\\/\\/[a-z0-9.-]+\\/ref\\/[\\w%.-]{1,80}$/i.test(j.invite||'')?j.invite:null","invite:stInv(u,j.invite),ms:stTxt(await stCfg(env,tt))")
    r("prep:st.rv.p,dprep:st.rv.d,","gs:await stCfg(env,u.hostname.endsWith('workers.dev')?1:0).then(c=>[c.points?1:0,c.invite?1:0,c.home?1:0]),prep:st.rv.p,dprep:st.rv.d,")
    r("if(u.pathname==='/api/banco/soapp'||","if(u.pathname==='/api/banco/sost'||u.pathname==='/api/banco/sostset'){if(role!=='admin')return PZJ({ok:false,reason:'forbidden'},403);return stOffice(env,u,u.pathname,b,u.hostname.endsWith('workers.dev')?1:0);}\nif(u.pathname==='/api/banco/soapp'||")
    e=lambda x:json.dumps(x,ensure_ascii=False)[1:-1]
    T=[{"t":"Percorso del cliente","s":"Un passo per volta, solo dopo un ordine riuscito.","p":"I tuoi punti","ps":"Primo ordine: «hai guadagnato N punti». Poi, nel carrello: «usali».","pd":"ordini pagati anche con i punti","i":"Invita un amico","is":"«Guadagni anche quando ordina lui» e il bottone per mandare il QR.","sh":"inviti mandati","fd":"ordini di amici completati","io":"Dopo quanti ordini","ip":"Oppure subito dopo quanti Pass riscossi (0 = mai)","m":"Messaggio per l’amico (vuoto = quello pronto)","sv":"Salva il messaggio","h":"Schermata Home","hs":"«Aggiungi alla schermata Home», con l’icona del locale.","fp":"amici che hanno ordinato"},
       {"t":"Parcours du client","s":"Une étape à la fois, seulement après une commande réussie.","p":"Vos points","ps":"Première commande : « N points gagnés ». Puis, dans le panier : « utilisez-les ».","pd":"commandes payées aussi en points","i":"Inviter un ami","is":"« Vous gagnez aussi quand il commande » et le bouton pour envoyer le QR.","sh":"invitations envoyées","fd":"commandes d’amis terminées","io":"Après combien de commandes","ip":"Ou dès combien de Pass récupérés (0 = jamais)","m":"Message pour l’ami (vide = celui prévu)","sv":"Enregistrer le message","h":"Écran d’accueil","hs":"« Ajouter à l’écran d’accueil », avec l’icône du restaurant.","fp":"amis qui ont commandé"}]
    def both(a,f):
        global s
        a=e(a);assert s.count(a)==2,(s.count(a),a[:90]);i=s.index(a);j=s.index(a,i+1);s=s[:i]+e(f(0))+s[i+len(a):j]+e(f(1))+s[j+len(a):]
    J=open(Q+'/office.js').read()
    both("const RM={a:null,",lambda i:J.replace('__STX__',json.dumps(T[i],ensure_ascii=False))+"const RM={s:null,sl:'fr',sk:0,a:null,")
    both("RM.a=x.ok?x:null;renderRem();}",lambda i:"RM.a=x.ok?x:null;renderRem();const y=await api('sost');RM.s=y.ok?y:null;renderRem();}")
    both("+apCard()+RMK",lambda i:"+RMK");both("el.innerHTML='<small class=\"rm-i\">'+(D.test?",lambda i:"el.innerHTML=stCard()+apCard()+'<small class=\"rm-i\">'+(D.test?")
    i=s.index(e("function renderRem(){"));
    assert s.count("apBind(el);")==2,s.count("apBind(el);");s=s.replace("apBind(el);","apBind(el);stBind(el);")
else:
    r("function doneDraw(){",open(Q+'/client.js').read()+"function doneDraw(){")
    r("'<small>'+esc(LAST.jn?rwC().jd","'<small>'+esc(LAST.jn?rwC().jd")
    r("body={use:sn.use||undefined,","body={ref:amRef(),use:sn.use||undefined,")
    r("privacy:true,terms:true,affiliation:true},function(j)","privacy:true,terms:true,affiliation:true,ref:amRef()},function(j)")
    r("apLoad(LAST);}\n","grLoad(LAST);}\n")
    r("if(!LAST.ap)apLoad(LAST);else if(!document.querySelector('.v3ap')&&apHtml(LAST,LAST.st))renderDone();","if(!LAST.g)grLoad(LAST);else if(!document.querySelector('.v3ap,.v3gr')&&(grBand(sgS(LAST))||apHtml(LAST,LAST.st)))renderDone();")
    r("function meSync(){v3mb();","function meSync(){v3mb();lkLoad();")
    r("+apHtml(LAST,s)+","+(grBand(s)||apHtml(LAST,s))+")
    r("(LAST.pts?'<p class=\"v3rwd\">","(grOne()&&s!=='refused'&&s!=='cancelled'?grOneH():LAST.pts?'<p class=\"v3rwd\">")
    r("ins=!instApp()&&!!window.__bip&&SGF<2;","ins=grHome()&&SGF<2&&!(LAST.g&&LAST.g.s>2&&meIn());")
    r("esc(t.ai)+'</button>'","'➕ '+esc(grT().g4k)+'</button>'")
    r("var q=new URLSearchParams(location.search);q.set('inst','1');","var q=new URLSearchParams(location.search),am=amRef();if(am)q.set('amico',am);q.set('inst','1');")
    r("function n7Share(tx,url,b){var ok=function(){","function n7Share(tx,url,b,fn){var ok=function(){if(fn)fn();")
    r("navigator.share({text:tx,url:url}).catch(","navigator.share({text:tx,url:url}).then(function(){if(fn)fn();},")
    r("cpRow()+(TM","cpRow()+g2Row()+(TM")
    r("csSync();cpPaint();cpLoad();}","csSync();cpPaint();cpLoad();g2Paint();g2Load();}")
    r("esc(d.tot)+' · '+cartN()+'</span><b>'+eur(T.sub)+' €</b>","esc(d.tot)+' · '+cartN()+'</span><b>'+eur(T.sub-g2Off())+' €</b>")
    r("esc(TM?TTL().next:d.fin)+' · '+eur(T.sub)+' €</button>","esc(TM?TTL().next:d.fin)+' · '+eur(T.sub-g2Off())+' €</button>")
    r("if(UP.sig===sig){upPaint();return;}UPO=false;UP={sig:sig,max:0};","if(UP.sig===sig){if(!g2Sync())upPaint();return;}UPO=false;UP={sig:sig,max:0};")
    r("need:!!j.need,min:j.min||0};upPaint();","need:!!j.need,min:j.min||0};if(!g2Sync())upPaint();")
    r("return;}UPO=!UPO;CHK=false;renderCart();}","return;}UPO=!UPO;UPW=UPO;CHK=false;renderCart();}")
    r("PTS=PTC=JN=MKT=UPO=false;AUT=true;UP.sig='';","PTS=PTC=JN=MKT=UPO=UPW=false;LK.at=0;AUT=true;UP.sig='';")
    r("r.ms+'\\n'+v.invite","ivMs(v)+'\\n'+v.invite");r("t.ms+'\\n'+v.invite","ivMs(v)+'\\n'+v.invite");r("n7Share(rtT().ms,v.invite,b)","n7Share(ivMs(v),v.invite,b,function(){grM('gr3_fatto');})")
    r("+strip+(no?","+frBand()+strip+(no?")
    r("</span></label>';}\nfunction jnBody","</span></label>'+(amRef()?'<small class=\"v3jr\">'+esc(grT().jn)+'</small>':'');}\nfunction jnBody")
    r(".v3ap{position:relative",".v3gr{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 10px;align-items:center;margin:0 0 8px;padding:8px 10px;border-radius:18px;border:1.5px solid #2ee59d;background:linear-gradient(135deg,rgba(46,229,157,.16),rgba(46,229,157,.04));text-align:left}.v3gr.h{border-color:#22d3ee;background:linear-gradient(135deg,rgba(34,211,238,.16),rgba(34,211,238,.04))}.v3gr i{font-style:normal;font-size:25px;line-height:1}.v3gr img{width:34px;height:34px;border-radius:11px}.v3gr>span{min-width:0;display:grid;gap:2px}.v3gr b{font-size:16px;line-height:1.2;font-weight:800}.v3gr small{font-size:12.5px;line-height:1.3;color:#cfe6dc}.v3gr>div{grid-column:1/-1;display:flex;gap:8px}.v3gr .v3b{flex:1;min-width:0;min-height:46px;margin:0;display:flex;align-items:center;justify-content:center;background:#2ee59d;color:#04261a;border-color:#2ee59d;font-weight:800}.v3gr .v3b u{text-decoration:none}.v3gr .v3b.q{flex:0 0 56px;font-size:22px;background:none;color:#2ee59d}.v3gr.h .v3b{background:#22d3ee;color:#04222a;border-color:#22d3ee;padding:0 13px;flex:none;width:auto;white-space:nowrap;font-size:15px}.v3gr.h{grid-template-columns:auto minmax(0,1fr) auto}.v3gr.h>div{grid-column:auto}.v3gr.h b{font-size:15px}.v3ok:has(.v3gr,.v3ap) .v3rwd span{display:none}@media(max-height:900px){.v3ok:has(.v3gr,.v3ap) .v3kp:not(.off){display:none}}@media(max-width:799px),(max-height:600px){.v3dn .v3cb.v3ok:has(.v3win) .v3rwd.v3g1{padding:3px 10px}.v3dn .v3cb.v3ok:has(.v3win) .v3rwd.v3g1 small{display:none}.v3dn .v3cb.v3ok:has(.v3win) .v3rwd.v3g1 b{font-size:1.15rem}}@media(max-height:600px){.v3dn .v3cb.v3ok:has(.v3win) .v3rwd.v3g1{padding:0 8px!important;border-width:1px;margin-block:-1px}.v3dn .v3cb.v3ok:has(.v3win) .v3kp{line-height:1.1}.v3dn .v3cb.v3ok:has(.v3win) .v3rwd.v3g1 b{font-size:.95rem}.v3dn .v3cb.v3ok:has(.v3win) .v3rwd.v3g1 span{font-size:.8rem;line-height:1}.v3ok:has(.v3win) .v3kp button{font-size:.74rem;padding:0 9px;min-height:34px}.v3dn .v3cb.v3ok .v3rwd.v3g1{padding:4px 10px}.v3dn .v3cb.v3ok:not(:has(.v3win)) .v3rwd.v3g1 b{font-size:1.4rem}.v3ok:has(.v3gr) .v3rwd{display:none}.v3gr small{font-size:11.5px;line-height:1.2}.v3gr{padding:6px 9px;margin-bottom:6px}.v3gr .v3b{min-height:44px}.v3dn .v3dh:has(~.v3gr) p,.v3dn .v3dh:has(~.v3ap) p{font-size:.72rem;line-height:1.2}}.v3dn .v3cb.v3ok .v3rwd.v3g1{display:flex;align-items:center;gap:10px;margin:0;padding:6px 12px;border-radius:16px;border:1.5px solid #2ee59d;background:rgba(46,229,157,.09);text-align:left}.v3dn .v3cb.v3ok .v3rwd.v3g1 b{flex:none;font:800 1.9rem/1 Inter,sans-serif;letter-spacing:-.03em;white-space:nowrap}.v3dn .v3cb.v3ok .v3rwd.v3g1 span{min-width:0;font:700 .9rem/1.2 Inter,sans-serif}.v3dn .v3cb.v3ok .v3rwd.v3g1 strong{color:#7ff0c0;white-space:nowrap}.v3dn .v3cb.v3ok .v3rwd.v3g1 small{display:block;margin-top:2px;font:500 .76rem/1.25 Inter,sans-serif;color:#b9c2cc}.v3g2{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:2px 0;padding:3px 3px 3px 11px;border-radius:14px;border:1px solid #2ee59d;background:rgba(46,229,157,.09);font:700 14px/1.2 Inter,sans-serif;color:#dffbee}.v3g2[hidden]{display:none}.v3g2 span{min-width:0}.v3g2 button{flex:none;min-height:44px;padding:0 14px;border-radius:11px;border:1px solid #2ee59d;background:#2ee59d;color:#04261a;font:800 14px/1 Inter,sans-serif;cursor:pointer}.v3g2.on button{background:none;color:#cdeedd}.v3jr{display:block;margin:2px 0 0;font:500 12px/1.3 Inter,sans-serif;color:#9fd8bf}.hs.fr{border-color:#2ee59d!important;color:#dffbee}.v3ap{position:relative")
open(dst,'w',newline='').write(s)

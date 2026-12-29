# N-19 (29/12/2026, brief dell'ispettore): voce «Prenotazioni» dell'Office, chi risponde, altra ora. Uso: build_n20.py client|worker src dst
import sys,json,os,re
k,src,dst=sys.argv[1:4];s=open(src,newline='').read();Q=os.path.dirname(os.path.abspath(__file__))
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
if k=='worker':
    r("const SITE_HOST=u=>",open(Q+'/worker.js').read()+"const SITE_HOST=u=>")
    r("PRODUCT_UNAVAILABLE:'price',TABLE_NOT_FOUND","PRODUCT_UNAVAILABLE:'price',STAFF_FORBIDDEN:'perm',SESSION_EXPIRED:'chi',RESERVATION_CLOSED:'bk_closed',TABLE_NOT_FOUND")
    r("if(u.pathname==='/api/banco/sala')return taOffice(env,u,b,role);","if(u.pathname==='/api/banco/chi')return chOffice(req,env,u,b,role,ip);\nif(u.pathname==='/api/banco/sala')return taOffice(env,u,b,role,req);")
    r("async function taOffice(env,u,b,role){","async function taOffice(env,u,b,role,req){")
    r("W={booking:['reservationId','status'],","W={booking:['reservationId','status'],propose:['reservationId','day','time'],")
    r("const body={action:op};for(const k of keys)body[k]=b[k];","const body={action:op};for(const k of keys)body[k]=b[k];if(W[op]&&op!=='bookingTimes'&&op!=='bill'){const ft=await chSess(env,req);if(ft)body.as=ft;else if(await chNeed(env,u.hostname.endsWith('workers.dev')?1:0))return SOJ({ok:false,reason:'chi'},403);}")
    r("if(r.s!==200)return SOJ({ok:false,reason:taWhy(r),","if(r.s!==200&&r.j&&r.j.error==='SESSION_EXPIRED')await chDrop(env,req);if(r.s!==200)return SOJ({ok:false,reason:taWhy(r),")
    r("u.pathname==='/api/book/no')return bkSite","u.pathname==='/api/book/no'||u.pathname==='/api/book/si')return bkSite")
    r("{action:u.pathname==='/api/book/no'?'cancel':'status',key:b.k});if(r.s===200&&u.pathname==='/api/book/no')","{action:u.pathname==='/api/book/no'?'cancel':u.pathname==='/api/book/si'?'accept':'status',key:b.k});if(r.s===200&&u.pathname!=='/api/book/st')")
    r("time:r.j.time,guests:r.j.guests,kind:r.j.kind}):SOJ","time:r.j.time,guests:r.j.guests,kind:r.j.kind,...(r.j.proposed&&/^\\d{4}-\\d\\d-\\d\\d$/.test(r.j.proposed.day)&&/^\\d\\d:\\d\\d$/.test(r.j.proposed.time)?{pr:{day:r.j.proposed.day,time:r.j.proposed.time}}:{})}):SOJ")
    e=lambda x:json.dumps(x,ensure_ascii=False)[1:-1]
    T=[{"lang":"it","loc":"it-IT","tp":"Prenotazioni","tc":"Comande del tavolo","td":"Oggi","tm":"Domani","by":"Risposta di {n}","bc":"Orario accettato dal cliente","pd":"Proposto {d} alle {t} · aspetta il cliente","pb":"Altra ora","pn":"Il cliente la vede sulla sua pagina e risponde lui. Nessun messaggio parte da solo: per avvisarlo usa WhatsApp.","ps":"Proponi {d} · {t}","pt":"Scegli un orario","pk":"Proposta fatta: il cliente la vede sul sito.","cl":"Chiudi","tb":"Tavolo {n}","cy":"Cliente YouFive","ok":"Accetta","no":"Rifiuta","sv":"Servito","nt":"Nessuna comanda da accettare o da portare.","un":"Senza account","wq":"Chi sei?","en":"Entra","nd":"Per rispondere entra una volta con la tua email YouFive: ogni risposta porta il tuo nome.","np":"Questo account non ha il permesso di accettare ordini. Lo dà il titolare nell’app YouFive.","yes":"Puoi accettare e rifiutare. Le risposte portano questo nome.","wi":"Scrivi l’email del tuo account YouFive. Ti mandiamo un codice di 6 cifre.","cs":"Codice mandato a {e}. Vale 10 minuti.","co":"Codice","sc":"Mandami il codice","ou":"Esci","ne":"Risponde solo chi è entrato con il suo nome:","on":"ACCESO","of":"SPENTO","su":"Sicuro? Tocca ancora","cx":"Annullata esce dal conto e dagli incassi, senza punti."},
       {"lang":"fr","loc":"fr-BE","tp":"Réservations","tc":"Commandes de table","td":"Aujourd’hui","tm":"Demain","by":"Réponse de {n}","bc":"Heure acceptée par le client","pd":"Proposé {d} à {t} · en attente du client","pb":"Autre heure","pn":"Le client la voit sur sa page et répond lui-même. Aucun message ne part tout seul : pour le prévenir, utilisez WhatsApp.","ps":"Proposer {d} · {t}","pt":"Choisissez une heure","pk":"Proposition faite : le client la voit sur le site.","cl":"Fermer","tb":"Table {n}","cy":"Client YouFive","ok":"Accepter","no":"Refuser","sv":"Servi","nt":"Aucune commande à accepter ou à servir.","un":"Sans compte","wq":"Qui êtes-vous ?","en":"Entrer","nd":"Pour répondre, entrez une fois avec votre e-mail YouFive : chaque réponse porte votre nom.","np":"Ce compte n’a pas l’autorisation d’accepter les commandes. Le titulaire la donne dans l’app YouFive.","yes":"Vous pouvez accepter et refuser. Les réponses portent ce nom.","wi":"Écrivez l’e-mail de votre compte YouFive. Nous vous envoyons un code à 6 chiffres.","cs":"Code envoyé à {e}. Valable 10 minutes.","co":"Code","sc":"M’envoyer le code","ou":"Sortir","ne":"Seules les personnes entrées avec leur nom répondent :","on":"ACTIVÉ","of":"DÉSACTIVÉ","su":"Sûr ? Touchez encore","cx":"Annulée, elle sort de l’addition et des recettes, sans points."}]
    E=[{"perm":"Il tuo account non ha il permesso. Lo dà il titolare nell’app YouFive.","chi":"Prima entra con la tua email YouFive: tocca «Chi sei?».","bk_closed":"Questo orario non è disponibile: scegline un altro.","ch_mail":"Controlla l’email.","ch_wait":"Troppi tentativi: aspetta qualche minuto.","ch_code":"Codice sbagliato: ricontrolla le 6 cifre.","ch_late":"Il codice è scaduto: fattene mandare un altro."},{"perm":"Votre compte n’a pas l’autorisation. Le titulaire la donne dans l’app YouFive.","chi":"Entrez d’abord avec votre e-mail YouFive : touchez « Qui êtes-vous ? ».","bk_closed":"Cette heure n’est pas disponible : choisissez-en une autre.","ch_mail":"Vérifiez l’e-mail.","ch_wait":"Trop d’essais : attendez quelques minutes.","ch_code":"Code incorrect : vérifiez les 6 chiffres.","ch_late":"Le code a expiré : demandez-en un autre."}]
    def both(a,f,n=1):
        global s
        a=e(a);assert s.count(a)==2*n,(s.count(a),a[:110])
        p=s.split(a);s=p[0]+''.join(e(f(0 if i<n else 1))+x for i,x in enumerate(p[1:]))
    J=open(Q+'/office.js').read()
    both("const saE=r=>SAE[",lambda i:"Object.assign(SAE,"+json.dumps(E[i],ensure_ascii=False)+");\n"+J.replace('__PTX__',json.dumps(T[i],ensure_ascii=False))+"const saE=r=>SAE[")
    both("function salaStart(){if(SA.t)return;salaPoll();SA.t=setInterval(()=>{if(TAB!=='sala'&&SA.none)return;",lambda i:"function salaStart(){if(SA.t)return;chLoad();salaPoll();SA.t=setInterval(()=>{if(!saOn()&&SA.none)return;")
    both("SA.err=saE(r.ok?null:r);if(TAB==='sala')salaR();return;}",lambda i:"SA.err=saE(r.ok?null:r);if(saOn())salaR();return;}")
    both("for(const x of bkList('new')){hot++;const k=",lambda i:"for(const x of bkList('new')){const k=")
    both("SA.seen=live;DKS.sala=hot;",lambda i:"SA.seen=live;DKS.sala=hot;DKS.pren=bkWait();")
    both("{if(TAB==='sala'){ordAudio();ordTone();dvib([30,40,30]);}else salaAlarm(nu);}if(!hot&&SA.ring)",lambda i:"{if(saOn()){ordAudio();ordTone();dvib([30,40,30]);}else salaAlarm(nu);}if(!hot&&!DKS.pren&&SA.ring)")
    both("SA.first=0;if(TAB==='sala')salaR();}",lambda i:"SA.first=0;if(saOn())salaR();}")
    both("(x.status==='pending'?'Nous avons bien reçu votre demande pour le ':'Votre réservation est confirmée pour le ')+w+",lambda i:"(x.status==='pending'?(x.proposed?'Nous vous proposons plutôt le ':'Nous avons bien reçu votre demande pour le '):'Votre réservation est confirmée pour le ')+w+")
    both("const w=new Date(x.at).toLocaleDateString('fr-BE',{weekday:'long',day:'numeric',month:'long',timeZone:'Europe/Brussels'})+' à '+bkHour(x);",lambda i:"const z=x.status==='pending'&&x.proposed?x.proposed:x.at,w=new Date(z).toLocaleDateString('fr-BE',{weekday:'long',day:'numeric',month:'long',timeZone:'Europe/Brussels'})+' à '+bkHour({at:z});")
    both("L=bkList(f),RO=ROLE==='analyst',b=",lambda i:"L=bkList(f),RO=saRO(),b=")
    both("if(SA.nb)return bkForm();return '<div class=\"card sa-bk\">",lambda i:"if(SA.nb)return bkForm();if(SA.pp)return ppForm();return '<div class=\"card sa-bk\">")
    both("(x.note?'<p>📝 '+esc(x.note)+'</p>':'')+",lambda i:"(x.note?'<p>📝 '+esc(x.note)+'</p>':'')+bkSaid(x)+")
    both(":x.status==='confirmed'?b(x,'seated',",lambda i:"+bkPro(x):x.status==='confirmed'?b(x,'seated',")
    both("if(t.bk){SA.bk=1;SA.bf='new';SA.sel='';}else{SA.bk=0;SA.sel=t.id;SA.room=t.room_id;}go('sala');",lambda i:"if(t.bk){SA.pv='b';SA.bf='new';go('pren');}else{SA.bk=0;SA.sel=t.id;SA.room=t.room_id;go('sala');}")
    both("SA.ko=r.ok?0:1;SA.msg=r.ok?(ok||''):saE(r);if(r.ok)SA.pay=0;",lambda i:"SA.ko=r.ok?0:1;SA.msg=r.ok?(ok||''):saE(r);chFail(r);if(r.ok)SA.pay=0;")
    both("function saPanel(t){const x=t.session,ro=ROLE==='analyst',",lambda i:"function saPanel(t){const x=t.session,ro=saRO(),")
    both("function salaR(f){const el=$('sala');if(!el)return;if(SA.nb&&!f&&el.querySelector('.bk-n'))return;",lambda i:"function salaR(f){if(TAB==='pren')return prenR(f);const el=$('sala');if(!el)return;if((SA.nb||SA.pp)&&!f&&el.querySelector('.bk-n'))return;")
    both(":saEmpty());\n if(h===SA.html",lambda i:":saEmpty())+'<!--'+SA.sq+'-->';\n if(h===SA.html")
    both("SA.html=h;el.innerHTML=h;",lambda i:"SA.html=h;el.innerHTML=h;saMark(el);")
    both("+(SA.err?'<div class=\"res ko\" style=\"display:block\">'+esc(SA.err)+'</div>':'')+\n (T.length||",lambda i:"+chBand()+(SA.err?'<div class=\"res ko\" style=\"display:block\">'+esc(SA.err)+'</div>':'')+\n (T.length||")
    both("e.target.closest('#sala button');",lambda i:"e.target.closest('#sala button,#pren button');")
    both("if(D.nb){bkNew(D.nb,D.v);return;}",lambda i:"if(D.wh){if(TAB!=='pren')go('pren');chDo(D.wh);return;}\n if(D.pv){SA.pv=D.pv;SA.nb=0;SA.pp=null;SA.wf=null;SA.msg='';dvib(8);salaR(1);return;}\n if(D.pp){ppDo(D.pp,D.v);return;}\n if(D.nb){SA.pp=null;bkNew(D.nb,D.v);return;}")
    both("if(D.bf){SA.nb=0;",lambda i:"if(D.bf){SA.nb=0;SA.pp=null;")
    # rifiuto e annullo della comanda: due tocchi, e la comanda si cerca in tutti i tavoli
    m=list(re.finditer(re.escape(e("if(D.sd==='reject'&&!confirm("))+r".*?"+re.escape(e(")return;const o=x&&x.orders.find(z=>z.id===D.so),r=")),s));assert len(m)==2
    for z in reversed(m):s=s[:z.start()]+e("if((D.sd==='reject'||D.sd==='cancel')&&!saTwice(D.sd+'|'+D.so))return;const tt=SA.d.tables.find(z=>z.session&&z.session.orders.some(q=>q.id===D.so)),o=tt&&tt.session.orders.find(z=>z.id===D.so),r=")+s[z.end():]
    both("localStorage.getItem('rosso_autoprint')==='1')saPrint(t,o);",lambda i:"localStorage.getItem('rosso_autoprint')==='1')saPrint(tt,o);")
    r(e("['sala','🍽 Sala'],"),e("['sala','🍽 Sala'],['pren','📅 Prenotazioni'],"),2);r(e("['sala',\"🍽 Salle\"],"),e("['sala',\"🍽 Salle\"],['pren','📅 Réservations'],"),2)
    both("\n['cli',\"",lambda i:"\n['pren',"+json.dumps(T[i]['tp'],ensure_ascii=False)+",'#ff8a3d','<rect x=\"3.5\" y=\"5\" width=\"17\" height=\"15\" rx=\"3\"/><path d=\"M3.5 10h17M8 3v4M16 3v4M9 15l2 2 4-4\"/>',[{l:"+json.dumps(T[i]['tp'],ensure_ascii=False)+",t:\"pren\",f:\"\"}]],\n['cli',\"")
    both("g[0]==='sala'?(DKS.sala||0):",lambda i:"g[0]==='sala'?(DKS.sala||0):g[0]==='pren'?(DKS.pren||0):")
    both("function bkKeep(){const q=()=>",lambda i:"function bkKeep(){const nz=document.querySelector('.bk-n .ns'),ny=nz?nz.scrollTop:0,q=()=>")
    both("x=q().map(e=>e.scrollLeft);salaR(1);",lambda i:"x=q().map(e=>e.scrollLeft);salaR(1);const nw=document.querySelector('.bk-n .ns');if(nw)nw.scrollTop=ny;")
    both("||TAB==='sala'||TAB==='live'",lambda i:"||saOn()||TAB==='live'")
    both("sala:loadSala,",lambda i:"sala:loadSala,pren:loadPren,")
    both("<div class=\"pane\" id=\"p_sala\" hidden><div id=\"sala\"></div></div>\n",lambda i:"<div class=\"pane\" id=\"p_sala\" hidden><div id=\"sala\"></div></div>\n<div class=\"pane\" id=\"p_pren\" hidden><div id=\"pren\"></div></div>\n")
    a=e("\n.bk-n .nd{display:flex");n=s.count(a);assert n in(1,2),n;s=s.replace(a,e("\n"+open(Q+'/office.css').read().strip()+"\n.bk-n .nd{display:flex"))
    for w in ['.bk-n','.bk-i','.sa-c']:s=s.replace('#sala '+w,':is(#sala,#pren) '+w)
else:
    r("function bkPaint(){if(CUR==='prenota')bookStep();}",open(Q+'/client.js').read()+"function bkPaint(){if(CUR==='prenota')bookStep();}")
    r("s=t.st[k]||t.st.pending,open=","of=bkOff(),oq=of?bkOffQ():'',bv=of?{day:of.day,time:of.time,guests:BK.guests,kind:BK.kind}:BK,ob=BKO[L()]||BKO.fr,s=of?['🕒',ob[0],ob[1].replace('{q}',oq)]:t.st[k]||t.st.pending,open=")
    r("'</small></div></div>'+(k==='pending'?'<div class=\"wa\">","'</small></div></div>'+(of?'<button type=\"button\" class=\"v3b bko\" data-bk=\"si\">'+esc(ob[2].replace('{q}',oq))+'</button>':k==='pending'?'<div class=\"wa\">")
    r("<div><b>'+esc(bkWhen(BK,{weekday:'short',day:'numeric',month:'short'}))+'</b><small>'+esc(bkWhen(BK,{year:'numeric'}))+'</small></div><div><b>'+esc(BK.time)+'","<div><b>'+esc(bkWhen(bv,{weekday:'short',day:'numeric',month:'short'}))+'</b><small>'+esc(bkWhen(bv,{year:'numeric'}))+'</small></div><div><b>'+esc(bv.time)+'")
    r("if(b.dataset.bk==='cal')return;","if(b.dataset.bk==='cal')return;if(b.dataset.bk==='si'){bkYes();return;}")
    r("if(!BK||BK.k!==k||!j.ok||j.st===BK.st)return;BK.st=j.st;bkSave(BK);","if(!BK||BK.k!==k||!j.ok||!bkGot(j))return;bkSave(BK);")
    r("kind:j.kind,name:BK&&BK.k===m[1]?BK.name:''}","kind:j.kind,pr:j.pr||null,name:BK&&BK.k===m[1]?BK.name:''}")
    r("'#v3book.f2 .bh h2{","'#v3book .bkc>*{flex-shrink:0}#v3book .bkc .dt{width:auto;height:auto;border-radius:0;background:none;animation:none}#v3book .bko{width:100%;min-height:58px;background:#2ee59d;border-color:#2ee59d;color:#04261a;font-weight:800;white-space:normal;line-height:1.2}#v3book.f2 .bh h2{")
open(dst,'w',newline='').write(s)

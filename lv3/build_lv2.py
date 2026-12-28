# Numeri › Live con bande, incassi, colori e storico. Uso: build_lv2.py <src> <dst>
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));src,dst=sys.argv[1:3];w=open(src).read();D=json.JSONDecoder()
def rr(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:150]);return s.replace(a,b)
def edit(name,fn):
    global w
    i=w.index('const '+name+'=')+len('const '+name+'=');s,n=D.raw_decode(w[i:]);w=w[:i]+json.dumps(fn(s),ensure_ascii=False)+w[i+n:]
def cut(s,a,b,new=''):
    i=s.index(a);j=s.index(b,i);return s[:i]+new+s[j:]
TX={'it':dict(LOC='it-IT',adesso='Adesso',ieri='Ieri',sett='Sett. scorsa',mese='Mese',daa='Da – a',incassi='incassi online',spesi='spesi oggi',spesa='spesi',riprovo='Non risponde: riprovo da solo',leggo='Leggo…',ordine1='ordine',ordini='ordini',migliore='record',medio='media',budget='di',nobudget='nessun budget acceso',clic='clic',sugli='degli incassi',noinc='nessun incasso',algiorno='media al giorno',giorno='tutta la giornata',visita='visita',visite='visite',contateda='contate dal',soloonline='chi ha accettato le statistiche',consegna='consegna',ritiro='ritiro',noord='Nessun ordine online.',notaeur='Solo gli ordini online accettati. La sala non passa da qui.',nospesa='Nessuna spesa.',notagg='Google aggiorna la spesa con qualche ora di ritardo.',notafb='Facebook e Instagram insieme, contati da Meta.',prima='Mese prima',dopo='Mese dopo',fine='Ora tocca l’ultimo giorno. Inizio:',inizio='Tocca il primo giorno, poi l’ultimo.',persone='persone online',visiteg='visite',media='media oggi'),
'fr':dict(LOC='fr-BE',adesso='Maintenant',ieri='Hier',sett='Sem. dernière',mese='Mois',daa='Du – au',incassi='encaissés en ligne',spesi='dépensés auj.',spesa='dépensés',riprovo='Pas de réponse : je réessaie',leggo='Lecture…',ordine1='cde',ordini='cdes',migliore='record',medio='moy.',budget='de',nobudget='aucun budget actif',clic='clics',sugli='des ventes',noinc='aucune vente',algiorno='moyenne par jour',giorno='toute la journée',visita='visite',visite='visites',contateda='comptées depuis le',soloonline='ceux qui ont accepté les statistiques',consegna='livraison',ritiro='à emporter',noord='Aucune commande en ligne.',notaeur='Seulement les commandes en ligne acceptées. La salle ne passe pas par ici.',nospesa='Aucune dépense.',notagg='Google met à jour la dépense avec quelques heures de retard.',notafb='Facebook et Instagram ensemble, comptés par Meta.',prima='Mois précédent',dopo='Mois suivant',fine='Touchez maintenant le dernier jour. Début :',inizio='Touchez le premier jour, puis le dernier.',persone='personnes en ligne',visiteg='visites',media='moyenne du jour')}
TX['it'].update({'clicfg': 'Clic da Facebook e Google', 'dal2': 'dal', 'prima2': 'prima', 'e_in': 'entra da', 'e_v': 'guarda', 'e_menu': 'apre il menu', 'e_cart': 'mette nel carrello', 'e_bag': 'apre il carrello', 'e_check': 'inizia l’ordine', 'e_data': 'scrive i dati', 'e_sum': 'è al riepilogo', 'e_send': 'invia l’ordine', 'e_tel': 'chiama il locale', 'e_dir': 'chiede le indicazioni', 'e_wa': 'apre WhatsApp', 'e_book': 'prenota un tavolo', 'e_app': 'installa l’app', 'l_fr': 'francese', 'l_it': 'italiano', 'l_en': 'inglese', 'l_nl': 'olandese', 'persona': 'Persona', 'telefono': 'telefono', 'computer': 'computer', 'ordine2': 'Ordine', 'vis2': 'Visite', 'inc2': 'Incassi', 'online2': 'Persone sul sito', 'online3': 'sul sito adesso', 'aprig': 'Due tocchi per aprire il giorno', 'niente': 'Nessuna azione in questo momento.', 'altre': 'altre azioni qui vicino: avvicina', 'grafico': 'Grafico: trascina, ingrandisci, tocca per gli eventi', 'indietro': 'Indietro', 'avanti': 'Avanti', 'allontana': 'Allontana', 'avvicina': 'Avvicina', 'schermo': 'Tutto schermo', 'pizze': 'Pizze', 'chiudi': 'Chiudi', 'h1': '1 ora', 'h3': '3 ore', 'h6': '6 ore', 'g1': '1 giorno', 'g7': '7 giorni', 'g30': '30 giorni'})
TX['fr'].update({'clicfg': 'Clics Facebook et Google', 'dal2': 'depuis le', 'prima2': 'avant', 'e_in': 'arrive de', 'e_v': 'regarde', 'e_menu': 'ouvre le menu', 'e_cart': 'met au panier', 'e_bag': 'ouvre le panier', 'e_check': 'commence la commande', 'e_data': 'écrit ses données', 'e_sum': 'est au récapitulatif', 'e_send': 'envoie la commande', 'e_tel': 'appelle le restaurant', 'e_dir': 'demande l’itinéraire', 'e_wa': 'ouvre WhatsApp', 'e_book': 'réserve une table', 'e_app': 'installe l’app', 'l_fr': 'français', 'l_it': 'italien', 'l_en': 'anglais', 'l_nl': 'néerlandais', 'persona': 'Personne', 'telefono': 'téléphone', 'computer': 'ordinateur', 'ordine2': 'Commande', 'vis2': 'Visites', 'inc2': 'Encaissements', 'online2': 'Personnes sur le site', 'online3': 'sur le site maintenant', 'aprig': 'Deux touches pour ouvrir le jour', 'niente': 'Aucune action à ce moment.', 'altre': 'autres actions tout près : zoomez', 'grafico': 'Graphique : glissez, zoomez, touchez pour les événements', 'indietro': 'Reculer', 'avanti': 'Avancer', 'allontana': 'Dézoomer', 'avvicina': 'Zoomer', 'schermo': 'Plein écran', 'pizze': 'Pizzas', 'chiudi': 'Fermer', 'h1': '1 heure', 'h3': '3 heures', 'h6': '6 heures', 'g1': '1 jour', 'g7': '7 jours', 'g30': '30 jours'})
UI=open(H+'/ui.js').read()
def js(lg):
    T=TX[lg]
    def sub(a):
        a=a.replace("'LOC'","'"+T['LOC']+"'")
        for k in sorted(T,key=len,reverse=True): a=a.replace('@'+k,T[k])
        assert not re.search(r'@[a-z]',a),re.search(r'.{30}@[a-z]+',a).group(0);return a
    def f(s):
        # vecchie righe della spesa: sostituite dalle bande
        s=cut(s,"function adsDraw(){","setInterval(adsLive,60000);",sub(UI)+'\n')
        s=rr(s,"adsDraw();if(LVW.ads)liveDraw();}","adsDraw();}")
        i=s.index("+(ROLE==='admin'?'<button type=\"button\" class=\"lva\" id=\"liveA\"");j=s.index("+'<div id=\"liveX\"></div>",i)
        s=s[:i]+"+(ROLE==='admin'?[['liveA','','Facebook'],['liveAG',' gg','Google'],['liveE','',"+json.dumps(T['incassi'],ensure_ascii=False)+"]].map(q=>'<button type=\"button\" class=\"lva'+q[1]+'\" id=\"'+q[0]+'\" aria-label=\"'+q[2]+'\"></button>').join('')+'<div id=\"liveP\" role=\"group\"></div>':'')"+s[j:]
        s=rr(s,"function lvBand(n,neu){const b=$('liveB');","function lvBand(n,neu){const b=H2.p==='now'&&$('liveB');")
        i=s.index("  $('liveW').onclick=()=>{LVW.ads=0;");j=s.index("$('liveS').onclick=",i)
        s=s[:i]+"  $('liveW').onclick=()=>{LVW.ads=LVW.ads==='who'?0:'who';if(H2.p!=='now')return hGo('now');hDraw();};[['liveA','fb'],['liveAG','gg'],['liveE','eur']].forEach(([id,k])=>{if($(id))$(id).onclick=()=>{LVW.ads=LVW.ads===k?0:k;dvib(8);hDraw();};});hDraw();hLoad();"+s[j:]
        s=rr(s,"if(!LIVE||TAB!=='live')return;if(!c)","if(!LIVE||TAB!=='live'||H2.cal)return;if(!c)")
        s=rr(s,"$('liveBS').innerHTML='<b>'+","if(H2.p!=='now')hTop();else{$('liveBM').lastChild.textContent="+json.dumps(T['media'],ensure_ascii=False)+";$('liveBS').innerHTML='<b>'+")
        i=s.index(" const x=$('liveX'),y=$('liveY');");assert s[i-2:i]==';\n' ,repr(s[i-9:i]);s=s[:i-1]+'}'+s[i-1:]
        i=s.index("if(!L.graph)x.innerHTML='';else if(!$('liveG'))");j=s.index("\n y.innerHTML=",i);s=s[:i]+"chStaff();if(!$('liveG'))chMount(x);"+s[j:]
        i=s.index("(ev.map(e=>'<div><b>'+esc(lbl(e))");j=s.index("+'</div>';if(st&&",i);s=s[:i]+"'</div><div class=\"lvl chl\" id=\"chL\">'"+s[j:]
        s=rr(s,"y.innerHTML=LVW.ads?adsList():'<div class","y.innerHTML=(LVW.ads&&LVW.ads!=='who')||H2.p!=='now'?hList():'<div class")
        s=rr(s," liveGraph();if(LGB)lgBig();}\n"," y.querySelectorAll('[data-day]').forEach(b=>b.onclick=()=>{H2.a=H2.b=b.dataset.day;hGo('da');});\n chList();chSize();}\n")
        # grafico nuovo al posto di tutto il vecchio
        s=cut(s,"/* Grafico delle persone online:","const lgHM=")
        s=cut(s,"function lgPaint(cv,G,V){","setInterval(()=>{if(TAB==='live'&&!document.hidden&&$('app')",sub(open(H+'/graph.js').read()))
        for k in ('LGB','lgBig','lgOpen','LGG(','lgPaint','liveGraph','__LGraf'): assert k not in s,(k,s[max(0,s.index(k)-80):s.index(k)+60])
        return s
    return f
edit('OFFICE_JS',js('it'));edit('OFFICE_JS_FR',js('fr'))
m=json.dumps('/* Ticket (27/12/2026):',ensure_ascii=False)[1:-1];assert m in w
w=w.replace(m,json.dumps(open(H+'/ui.css').read()+"\n",ensure_ascii=False)[1:-1]+m)
w=rr(w,"async function ofAdsSrc(env,",open(H+'/srv.js').read()+"async function ofAdsSrc(env,")
w=rr(w,"if(p==='/api/banco/adslive')return PZJ(await ofAdsLive(env));","if(p==='/api/banco/adslive')return PZJ(await ofAdsLive(env));\nif(p==='/api/banco/livehist')return PZJ(await ofLiveHist(env,h,b));")
open(dst,'w').write(w)

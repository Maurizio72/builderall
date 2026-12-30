#!/usr/bin/env python3
"""Prima chiusura vera (ispettore 30/12/2026 22:40): apertura alla cieca con i due nomi, fondo fisso del negozio, niente fondo inventato,
«scrivi il motivo e poi Salva», passi «Terminale POS» e «Cassa fiscale» con l'esempio dello scontrino, traccia del conto di prima.
Uso: python3 n30e/apertura.py <src> <dst> (sopra schede.py)"""
import json,re,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:170]);return s.replace(a,b)
def cut(s,a,z,b):
    assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);e=s.index(z,i);return s[:i]+b+s[e:]
SRV=r"""/* Apertura alla cieca (30/12/2026): chi apre conta senza vedere la cifra di ieri. Il confronto lo fa il server dopo il salvataggio; se non è uguale il titolare lo sa subito. */
const KO_COL='id,day,ts,who,via,fl,pz,lf,lw,ld,cs,no',koRow=r=>({day:r.day,ts:r.ts,who:r.who||'',via:r.via,fl:r.fl,pz:kxJ(r.pz),no:r.no||0,cs:r.cs||0,...(r.lf==null?{}:{left:{e:r.lf,who:r.lw||'',day:r.ld||''}})});
const koLast=async(env,test,day)=>{const l=await env.DB.prepare('SELECT day,who,fl,nf FROM office_cash WHERE test=?1 AND day<?2 ORDER BY day DESC,ts DESC LIMIT 1').bind(test,day).first();return l?{e:l.nf==null?l.fl:l.nf,who:l.who||'',day:l.day}:null;};
async function koOpen(env,test,day,now,id,who,via,p,no){const l=await koLast(env,test,day),y=await kxSys(env,test,now);
 const r=await env.DB.prepare('INSERT OR IGNORE INTO office_open (id,test,day,ts,who,via,fl,pz,lf,lw,ld,cs,no,snt) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14)').bind(id,test,day,now,who,via,no?(l?l.e:0):p.t,no?null:JSON.stringify(p.o),l?l.e:null,l?l.who:null,l?l.day:null,y.site.cash+(y.room?y.room.cash:0),no?(l?1:2):null,no||!l?1:0).run();
 if(!no&&l&&r.meta&&r.meta.changes)try{await koSend(env,await env.DB.prepare('SELECT * FROM office_open WHERE id=?1').bind(id).first());}catch(e){/* riprova il lavoro di ogni minuto */}}
async function koSend(env,r){const a=await env.DB.prepare('SELECT 1 k FROM office_open WHERE test=?1 AND day=?2 AND ts<?3 AND no IS NULL LIMIT 1').bind(r.test,r.day,r.ts).first();if(r.fl===r.lf&&!a)return void await env.DB.prepare('UPDATE office_open SET snt=1 WHERE id=?1').bind(r.id).run();
 const f=await taFive(env,'/site-room',{action:'cashOpen',id:r.id,who:r.who||'Office',leftBy:r.lw||'Office',leftMinor:r.lf,foundMinor:r.fl,again:!!a},6000);
 /* YouFive di prima non conosce l'avviso: non si insiste, la differenza resta scritta nell'Office. */await env.DB.prepare('UPDATE office_open SET snt=?2 WHERE id=?1').bind(r.id,f.s===200?1:f.s===400?-20:(r.snt||0)-1).run();}
const koList=async(env,test,day)=>((await env.DB.prepare('SELECT '+KO_COL+' FROM office_open WHERE test=?1 AND day=?2 ORDER BY ts DESC LIMIT 20').bind(test,day).all()).results||[]).map(koRow);
const koNow=async(env,test,day)=>{const l=await koList(env,test,day);return l[0]?{...l[0],prev:l.slice(1).filter(x=>!x.no).map(x=>({ts:x.ts,who:x.who,fl:x.fl}))}:null;};
const koFx=async(env,test)=>{const r=await env.DB.prepare("SELECT v FROM office_cfg WHERE test=?1 AND k='fondo'").bind(test).first(),n=r?Number(r.v):NaN;return Number.isInteger(n)?n:null;};
"""
def server(s):
    s=one(s,"'snt INTEGER','chk INTEGER','nf INTEGER'])try{await env.DB.prepare('ALTER TABLE office_cash ADD COLUMN '+c).run();}catch(e){}","'snt INTEGER','chk INTEGER','nf INTEGER','nw TEXT','no INTEGER'])try{await env.DB.prepare('ALTER TABLE office_cash ADD COLUMN '+c).run();}catch(e){}")
    s=one(s,"who TEXT,via TEXT,fl INTEGER,pz TEXT)').run();\n","who TEXT,via TEXT,fl INTEGER,pz TEXT)').run();\n for(const c of ['lf INTEGER','lw TEXT','ld TEXT','cs INTEGER','no INTEGER','snt INTEGER'])try{await env.DB.prepare('ALTER TABLE office_open ADD COLUMN '+c).run();}catch(e){}\n await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_cfg (test INTEGER,k TEXT,v TEXT,who TEXT,ts INTEGER,PRIMARY KEY(test,k))').run();\n")
    s=one(s,"code:r.code||'',chk:r.chk||0}),kxPaid","code:r.code||'',chk:r.chk||0,...(r.nw?{nw:r.nw}:{}),...(r.no?{no:r.no}:{})}),kxPaid")
    s=one(s,"/* Il codice da scrivere sulla busta",SRV+"/* Il codice da scrivere sulla busta")
    s=one(s,"diffMinor:x.dr+p-x.fl-x.tc+x.pos-x.tk,","diffMinor:(x.no===2?0:x.dr+p-x.fl-x.tc)+x.pos-x.tk,")
    s=one(s,"let f=null;for(const m of [{...al,...op,...ou},{...al,...op},al])","let f=null;const no=x.no?{noOpen:true}:{};for(const m of [...(x.no?[{...al,...op,...ou,...no}]:[]),{...al,...op,...ou},{...al,...op},al])")
    s=one(s,"for(const r of L)await kxSend(env,r);}catch(e){/* la tabella nasce alla prima chiusura */}","for(const r of L)await kxSend(env,r);}catch(e){/* la tabella nasce alla prima chiusura */}try{for(const r of (await env.DB.prepare('SELECT * FROM office_open WHERE snt<=0 AND snt>-20 AND ts>?1 ORDER BY ts LIMIT 3').bind(Date.now()-864e5).all()).results||[])await koSend(env,r);}catch(e){/* colonne nuove alla prima apertura */}")
    s=one(s,"if(['sign','open','save','check','out','outx','foto'].includes(b.op)&&","if(['sign','open','noopen','save','check','out','outx','foto'].includes(b.op)&&")
    s=one(s,"if(['open','save','out','outx'].includes(b.op)){if(!sg&&role","if(['open','noopen','save','out','outx'].includes(b.op)){if(!sg&&role")
    s=cut(s," if(b.op==='open'){const p=kxPz(b.pz);"," if(b.op==='out'||b.op==='outx'){",""" if(b.op==='open'||b.op==='noopen'){const no=b.op==='noopen',p=no?null:kxPz(b.pz);if(!no&&!p)return bad('num');if(await one('SELECT 1 k FROM office_cash WHERE test=?1 AND day=?2 LIMIT 1',test,day))return bad('u_shut');if(no&&await one('SELECT 1 k FROM office_open WHERE test=?1 AND day=?2 LIMIT 1',test,day))return SOJ({ok:true,open:await koNow(env,test,day),fx:await koFx(env,test)});
  await koOpen(env,test,day,now,id,who,via,p,no);return SOJ({ok:true,open:await koNow(env,test,day),fx:await koFx(env,test)});}
 /* Fondo fisso del negozio: lo decide il titolare; chi chiude ne lascia un altro solo scrivendo perché. */if(b.op==='fondo'){if(role!=='admin')return bad('forbidden');if(b.v===null)await env.DB.prepare("DELETE FROM office_cfg WHERE test=?1 AND k='fondo'").bind(test).run();else{if(!Number.isInteger(b.v)||b.v<0||b.v>1000000)return bad('num');await env.DB.prepare("INSERT INTO office_cfg (test,k,v,who,ts) VALUES (?1,'fondo',?2,?3,?4) ON CONFLICT(test,k) DO UPDATE SET v=?2,who=?3,ts=?4").bind(test,String(b.v),who,now).run();}return SOJ({ok:true,fx:await koFx(env,test)});}
""")
    s=one(s,"const op=await one('SELECT day,ts,who,via,fl,pz FROM office_open WHERE test=?1 AND day=?2 ORDER BY ts DESC LIMIT 1',test,day);","const op=await koNow(env,test,day),fx=await koFx(env,test);")
    s=one(s,"if(old)return SOJ({ok:true,row:kxRow(old)});","if(old)return SOJ({ok:true,row:kxRow(old)});/* senza apertura non c'è un fondo da cui partire: prima si conta, oppure si dichiara che non è stata fatta */if(!op)return bad('apri');")
    s=one(s,"fl=op?op.fl:b.fl,V=","fl=op.fl,V=")
    s=one(s,"b.nf>p.t)return bad('fondo');","b.nf>p.t)return bad('fondo');const nw=pzClean(b.nw,120);if(fx!==null&&b.nf!==fx&&nw.length<3)return bad('fondow');")
    s=one(s,"if((dr+kxPaid(pay)-fl!==tc||","if((op.no||dr+kxPaid(pay)-fl!==tc||")
    s=one(s,"note,pz,via,pay,code,nf) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14,?15,?16,?17,?18)').bind(","note,pz,via,pay,code,nf,nw,no) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14,?15,?16,?17,?18,?19,?20)').bind(")
    s=one(s,"await kxCode(env,test,day),b.nf).run();\n  const nw=await one(","await kxCode(env,test,day),b.nf,fx!==null&&b.nf!==fx?nw:null,op.no||null).run();\n  const nr=await one(")
    s=one(s,"try{await kxSend(env,nw);}catch(e){}return SOJ({ok:true,row:kxRow(nw)});","try{await kxSend(env,nr);}catch(e){}return SOJ({ok:true,row:kxRow(nr)});")
    s=cut(s," const lf=await one('SELECT day,who,fl,nf FROM office_cash"," return SOJ({ok:true,day,fix,","")
    s=one(s,"open:op,left:lf?{day:lf.day,who:lf.who,e:lf.nf==null?lf.fl:lf.nf}:null,","open:op,/* prima di aprire non si dice né il fondo di ieri né quello fisso */...(op||role==='admin'?{fx}:{}),")
    s=one(s,"opens:(await L('office_open')).map(x=>({day:x.day,ts:x.ts,who:x.who,via:x.via,fl:x.fl}))","opens:(await L('office_open')).map(koRow)")
    return s
T={'it':{'st':['Contanti','Terminale POS','Cassa fiscale','Fondo','Esito'],'pos':'Totale del terminale','posh':'scontrino di chiusura del POS','tch':'dalla chiusura Z','tkh':'dalla chiusura Z','e_note':'Scrivi il motivo e poi tocca «Salva».','opx':'Prima di aprire conta i soldi nel cassetto e scrivi quanti pezzi hai.','noteh':'es. resto sbagliato',
 'ky':{'no':'Non ho aperto stasera','noq':'Hai già incassato {e} in contanti: mettili da parte e conta solo il fondo.','bt':'Il fondo torna','bk':'Il fondo non torna','bl':'Ieri lasciati','bld':'Il {d} lasciati','bf':'Trovati','bd':'Differenza','bn':'Il titolare è stato avvisato.','rc':'Riconta','ok':'È giusto','pv':'Prima contati {e} · {w}','fa':'Fondo di apertura','na':'Apertura non fatta','nal':'conto sul fondo lasciato {l}','nv':'non verificato','na2':'senza apertura non si può dire','fst':'Primo conto: domani si confronta con quello di stasera.',
  'fw':'Perché non lasci {e}?','fwh':'es. mancano le monete','fq':'Fondo fisso del negozio','fqh':'quanto resta nel cassetto ogni sera','fs':'Salva','fsk':'Fondo fisso salvato. Chi chiude lo trova già scritto.','nt':'Qualcosa non torna','nx':'Scrivi il motivo e poi tocca «Salva».','ex':'Dove lo leggo?','ex1':['CHIUSURA TERMINALE','Bancontact','Visa / Mastercard','TOTALE'],'ex2':['CHIUSURA Z','IVA 12 %','CONTANTI','CARTA'],'exn':'Esempio: sul tuo le parole possono cambiare un po’.','rd':'Conto rifatto. Prima','lt':'aperta dopo {e} già incassati in contanti',
  'e':{'apri':'Prima conta il fondo di apertura.','fondow':'Scrivi perché lasci una cifra diversa dal fondo fisso.'}}},
'fr':{'st':['Espèces','Terminal de paiement','Caisse enregistreuse','Fond','Résultat'],'pos':'Total du terminal','posh':'ticket de clôture du terminal','tch':'sur la clôture Z','tkh':'sur la clôture Z','e_note':'Écrivez la raison, puis touchez « Enregistrer ».','opx':'Avant d’ouvrir, comptez l’argent du tiroir et écrivez le nombre de billets.','noteh':'ex. monnaie mal rendue',
 'ky':{'no':'Je n’ai pas ouvert ce soir','noq':'Vous avez déjà encaissé {e} en espèces : mettez-les de côté et comptez seulement le fond.','bt':'Le fond est juste','bk':'Le fond n’est pas juste','bl':'Hier, laissé','bld':'Le {d}, laissé','bf':'Trouvé','bd':'Écart','bn':'Le titulaire est prévenu.','rc':'Recompter','ok':'C’est juste','pv':'Compté avant : {e} · {w}','fa':'Fond d’ouverture','na':'Ouverture non faite','nal':'calculé sur le fond laissé {l}','nv':'non vérifié','na2':'sans ouverture, impossible à dire','fst':'Premier compte : demain, on le compare à celui de ce soir.',
  'fw':'Pourquoi ne pas laisser {e} ?','fwh':'ex. il manque des pièces','fq':'Fond fixe du commerce','fqh':'ce qui reste dans le tiroir chaque soir','fs':'Enregistrer','fsk':'Fond fixe enregistré. Il est déjà écrit à la clôture.','nt':'Il y a un écart','nx':'Écrivez la raison, puis touchez « Enregistrer ».','ex':'Où le lire ?','ex1':['CLÔTURE TERMINAL','Bancontact','Visa / Mastercard','TOTAL'],'ex2':['CLÔTURE Z','TVA 12 %','ESPÈCES','CARTE'],'exn':'Exemple : sur le vôtre, les mots peuvent changer un peu.','rd':'Compte refait. Avant :','lt':'ouverte après {e} déjà encaissés en espèces',
  'e':{'apri':'Comptez d’abord le fond d’ouverture.','fondow':'Écrivez pourquoi vous laissez un autre montant que le fond fixe.'}}}}
_nb=lambda x:{k:_nb(v) for k,v in x.items()} if isinstance(x,dict) else [_nb(v) for v in x] if isinstance(x,list) else x if isinstance(x,int) else re.sub(r' ([?!:;»%])','\u00a0\\1',x).replace('« ','«\u00a0')
T['fr']=_nb(T['fr'])
OFF=r"""
/* Dopo il conto si vede il confronto: quanto era stato lasciato, quanto si è trovato, i due nomi. Resta riapribile dalla Cassa. */
const koLd=l=>{const y=new Date(KX.d.day+'T12:00:00Z');y.setUTCDate(y.getUTCDate()-1);return l.day===y.toISOString().slice(0,10)?KY.bl:KY.bld.replace('{d}',kxDt(l.day));},koD=o=>o.left?o.fl-o.left.e:0,koS=v=>(v>0?'+':'')+kxE(v),koW=w=>esc(w||KT.own);
function koCmp(){const o=KX.d.open,l=o.left,d=koD(o),pv=(o.prev||[]).map(x=>'<small>🔁 '+KY.pv.replace('{e}',kxE(x.fl)).replace('{w}',koW(x.who)+' '+ordHm(x.ts))+'</small>').join('');
 return '<div class="ko-c'+(l?d?' ko':' ok':'')+'"><b>'+(l?d?'⚠️ '+KY.bk:'✓ '+KY.bt:'🔑 '+KY.fa)+'</b>'+(l?kxLn(koLd(l)+' <small>'+koW(l.who)+'</small>',kxE(l.e)):'')+kxLn(KY.bf+' <small>'+koW(o.who)+' '+ordHm(o.ts)+'</small>',kxE(o.fl))+(l?kxLn(KY.bd,koS(d)):'')+(o.cs?'<small>⏰ '+KY.lt.replace('{e}',kxE(o.cs))+'</small>':'')+pv+'<small>'+(l?d?KY.bn:'':KY.fst)+'</small><div class="os-a kx-a"><button type="button" class="b bk" data-kb="orc">🔁 '+KY.rc+'</button><button type="button" class="b bg" data-kb="ook">✓ '+KY.ok+'</button></div></div>';}
const koBar=()=>{const o=KX.d.open;if(!o)return '';const d=koD(o),bad=o.no||d;return '<button type="button" class="ku-go ko-b'+(bad?' ko':'')+'" data-kb="'+(o.no?'orc':'ocm')+'"><span>🔑 '+(o.no?KY.na:KY.fa)+(d&&!o.no?'<small>⚠️ '+koS(d)+'</small>':'')+'</span><b>'+(o.no?'':kxE(o.fl))+'</b><i>›</i></button>';};
/* Esempio dello scontrino: la riga da copiare è quella accesa. Aperto da solo se lo schermo lo permette. */
const koEx=(k,hot)=>{const L=KY['ex'+k],on=KX.ex==null?innerHeight>=760:KX.ex,v=k===1?['','312,00','174,50','486,50']:['','','268,00','486,50'];return '<button type="button" class="ko-x" data-kb="oex" aria-expanded="'+!!on+'">🧾 '+KY.ex+'<i>'+(on?'⌃':'⌄')+'</i></button>'+(on?'<div class="ko-r"><b>'+L[0]+'</b>'+L.slice(1).map((x,i)=>'<p'+(hot.includes(i+1)?' class="on"':'')+'><span>'+x+'</span><em>'+(v[i+1]||'···')+'</em></p>').join('')+'</div><small class="kx-q">'+KY.exn+'</small>':'');};
const koNeed=()=>{const x=KX.d.fx,n=kxNf();return x!=null&&!isNaN(n)&&n!==x;};
"""
def office(v,l):
    t=T[l]
    v,n=re.subn(r'"st": \[[^\]]*\]',lambda m:'"st": '+json.dumps(t['st'],ensure_ascii=False),v,count=1);assert n==1
    for k in ('pos','posh','tch','tkh','e_note','opx','noteh'):
        v,n=re.subn(r'"%s": "[^"]*"'%k,lambda m:'"%s": %s'%(k,json.dumps(t[k],ensure_ascii=False)),v,count=1);assert n==1,k
    # testi: le voci nuove entrano in KY, quelle che non servono più escono
    i=v.index('const KY=')+len('const KY=');ky,n=json.JSONDecoder().raw_decode(v[i:])
    for k in ('sk','lf','lfd','lk','ld'):ky.pop(k)
    e=ky['e'];e.update(t['ky']['e']);ky.update(t['ky']);ky['e']=e
    v=v[:i]+json.dumps(ky,ensure_ascii=False)+v[i+n:]
    v=cut(v,"const kxLeft=()=>{","/* Pezzi: vuoto vale zero,",OFF)
    # niente «Salta»: o si apre, o si dichiara che non è stata fatta
    v=one(v,"A=!D.open&&!T.length&&!KX.go,","A=!T.length&&(!D.open||KX.ro),cs=S.site.cash+(S.room?S.room.cash:0),")
    v=one(v,"+(D.left?'<p class=\"kx-e ku-lf\">🔑 '+kxLeft()+'</p>':'')+kxGrid()+er+'<div class=\"os-a kx-a\"><button type=\"button\" class=\"b bk\" data-kb=\"skip\">'+KY.sk+'</button>","+(cs?'<p class=\"kx-e ko-w\">⏰ '+KY.noq.replace('{e}',kxE(cs))+'</p>':'')+kxGrid()+er+'<div class=\"os-a kx-a\">'+(D.open?'<button type=\"button\" class=\"b bk\" data-kb=\"oba\">'+KT.back+'</button>':S.site.n||S.room&&S.room.n?'<button type=\"button\" class=\"b bk ko-n\" data-kb=\"ono\">'+KY.no+'</button>':'')+'")
    v=one(v,"else if(KX.v==='u')h+=kxHome();","else if(KX.cm&&D.open&&!D.open.no)h+=koCmp();\n else if(KX.v==='u')h+=kxHome();")
    v=one(v,":'<p class=\"kx-e\">'+KY.uz+'</p>')+'</div><div class=\"os-a kx-a\">",":'<p class=\"kx-e\">'+KY.uz+'</p>')+koBar()+'</div><div class=\"os-a kx-a\">")
    # passi 2 e 3 con l'esempio; il fondo di apertura non si scrive più a mano
    v=cut(v,"(D.open?'<div class=\"kx-y\"><span>🔑 '","+'<button type=\"button\" class=\"ku-go\" data-kb=\"uv\">","koEx(1,[3])+(D.open.no?'<div class=\"kx-y\"><span>⚠️ '+KY.na+'<em>'+(D.open.left?kxE(D.open.fl):'—')+'</em></span></div>':'<div class=\"kx-y\"><span>🔑 '+KT.fl+'<em>'+kxE(D.open.fl)+'</em></span><small>'+KT.opd.replace('{w}',kxN(D.open)).replace('{h}',ordHm(D.open.ts))+'</small></div>')")
    v=one(v,"kxIn('tk',KT.tk,KT.tkh)+'<div class=\"kx-y\"><b>'","kxIn('tk',KT.tk,KT.tkh)+koEx(2,[2,3])+'<div class=\"kx-y\"><b>'")
    # prima il fondo, poi l'esito: motivo e «Salva» stanno insieme
    v=cut(v,"if(st===4)h+=kxFund();if(st===3){","}\n  h+=er+","if(st===3)h+=kxFund();if(st===4){const r=kxVal(),ok=kxOut(r).every(x=>x[0]);h+=kxAll(r)+'<p class=\"kx-k ko-e\"><span>✉️ '+KY.inb+'</span><b>'+kxE(r.dr-kxNf())+'</b></p>'+(ok?'':'<label class=\"ko-m\"><b>⚠️ '+KY.nt+'</b><span>'+KY.nx+'</span><input class=\"kx-l\" data-kx=\"note\" autocomplete=\"off\" enterkeyhint=\"done\" maxlength=\"300\" aria-label=\"'+KT.note+'\" placeholder=\"'+KT.noteh+'\" value=\"'+esc(KX.f.note||'')+'\"></label>');")
    v=one(v,"<strong id=\"kxNb\">'+(isNaN(n)?'—':kxE(t-n))+'</strong></div>';}","<strong id=\"kxNb\">'+(isNaN(n)?'—':kxE(t-n))+'</strong></div>'+(KX.d.fx==null?'':'<label class=\"ko-m\" id=\"kxNw\"'+(koNeed()?'':' hidden')+'><b>'+KY.fw.replace('{e}',kxE(KX.d.fx))+'</b><input class=\"kx-l\" data-kx=\"nw\" autocomplete=\"off\" maxlength=\"120\" placeholder=\"'+KY.fwh+'\" value=\"'+esc(KX.f.nw||'')+'\"></label>');}")
    v=one(v,"fl=KX.d.open?KX.d.open.fl:kxC(KX.f.fl)||0,L=[...new Set([fl,5000,","fl=KX.d.fx!=null?KX.d.fx:KX.d.open.fl,L=[...new Set([fl,5000,")
    v=one(v,"if(nb){const p=kxPc(),n=kxNf();nb.textContent=isNaN(n)?'—':kxE(p.t-n);","if(nb){const p=kxPc(),n=kxNf();nb.textContent=isNaN(n)?'—':kxE(p.t-n);const w=$('kxNw');if(w)w.hidden=!koNeed();")
    # esito: senza apertura il conto dei contanti non «torna» mai da solo
    v=one(v,"return [[dc===0,'💶 '+KT.cash,(pd?KT.cp2.replace('{p}',kxE(pd)):KT.cs).replace('{a}',kxE(r.dr-r.fl)).replace('{b}',kxE(r.tc)),df(dc)],","return [r.no===2?[false,'💶 '+KT.cash,KY.na,KY.na2]:[dc===0&&!r.no,'💶 '+KT.cash,(r.no?KY.na+' · '+KY.nal.replace('{l}',kxE(r.fl))+' · ':'')+(pd?KT.cp2.replace('{p}',kxE(pd)):KT.cs).replace('{a}',kxE(r.dr-r.fl)).replace('{b}',kxE(r.tc)),r.no&&!dc?KY.nv:df(dc)],")
    v=one(v,"fl:KX.d.open?KX.d.open.fl:kxC(KX.f.fl),pos:","fl:KX.d.open?KX.d.open.fl:0,no:KX.d.open?KX.d.open.no:0,pos:")
    # resoconto: apertura non fatta, motivo del fondo, conto di prima
    v=one(v,"+kxLn(KT.inn,kxE(r.fl))+","+(old?'':KX.d.rows.filter(x=>x.day===r.day&&x.ts<r.ts).map(x=>'<p class=\"ko-p\">🔁 '+KY.rd+' '+kxN(x)+' '+ordHm(x.ts)+': '+KT.cntd.toLowerCase()+' '+kxE(x.dr)+' · '+(kxOut(x).filter(y=>!y[0]).map(y=>y[3]).join(', ')||KT.ng)+'</p>').join(''))+(r.no?kxLn('⚠️ '+KY.na,r.no===2?'—':kxE(r.fl)):kxLn(KT.inn,kxE(r.fl)))+")
    v=one(v,"kxLn('🔑 '+KY.nfl,kxE(r.nf))","kxLn('🔑 '+KY.nfl+(r.nw?' <small>'+esc(r.nw)+'</small>':''),kxE(r.nf))")
    # storico del titolare: ogni apertura con i due nomi, e il fondo fisso in testa
    v=one(v,"o=D.opens.find(x=>x.day===d),","o=D.opens.filter(x=>x.day===d).reverse(),")
    v=one(v,",pv=D.rows.find(x=>x.day<d),us=",",us=")
    v=cut(v,"(o?'<small>🔑 '+KT.fl+' '+kxE(o.fl)","+ux.map(x=>","o.map(x=>'<small>'+(x.no?'⚠️ '+KY.na+' · '+at(x):'🔑 '+KT.fl+' '+kxE(x.fl)+' · '+at(x)+(x.left?' · '+(koD(x)?'⚠️ '+koS(koD(x)):'✓')+' ('+KY.bl.toLowerCase()+' '+kxE(x.left.e)+' '+koW(x.left.who)+')':'')+(x.cs?' · ⏰ '+KY.lt.replace('{e}',kxE(x.cs)):''))+'</small>').join('')")
    v=one(v,"\n  h+=days.length?days.map(","\n  h+='<div class=\"of-f kx-f ko-f\">'+kxIn('fx','🔑 '+KY.fq,KY.fqh)+(KX.fe?'<small class=\"of-nt\" role=\"status\">'+esc(KX.fe)+'</small>':'')+'<div class=\"os-a kx-a\"><button type=\"button\" class=\"b bg\" data-kb=\"ofx\">'+KY.fs+'</button></div></div>';h+=days.length?days.map(")
    # gesti
    v=one(v,"if(k==='his'){KX.his=!KX.his;return kxPaint();}","if(k==='his'){KX.his=!KX.his;KX.fe='';if(KX.his)KX.f.fx=KX.d.fx==null?'':kuE(KX.d.fx);return kxPaint();}")
    v=one(v," if(k==='skip'){KX.go=1;KX.v='u';KX.st=0;KX.err='';kxKeep();return kxPaint();}\n",""" if(k==='oex'){KX.ex=b.getAttribute('aria-expanded')!=='true';return kxPaint();}if(k==='ocm'){KX.cm=1;kxPaint();return scrollTo(0,0);}if(k==='ook'){KX.cm=0;KX.v='u';return kxPaint();}if(k==='orc'){KX.ro=1;KX.cm=0;KX.f={};KX.err='';KX.id=kxNew();kxPaint();return scrollTo(0,0);}if(k==='oba'){KX.ro=0;KX.err='';return kxPaint();}
 if(k==='ofx'){const x=kxC(KX.f.fx);if(x!==null&&isNaN(x)){KX.fe=KT.bad;return kxPaint();}b.disabled=true;const r=await api0('cassa',{op:'fondo',v:x});if(r.ok)KX.d.fx=r.fx;KX.fe=r.ok?'✓ '+KY.fsk:KT.net;return kxPaint();}
 if(k==='ono'){if(!tw(b)||KX.busy)return;KX.busy=1;const r=await api0('cassa',{op:'noopen',id:KX.id,day:KX.d.day});KX.busy=0;if(!r.ok){KX.err=kuWhy(r);if(r.reason==='firma')fmAsk();return kxPaint();}KX.d.open=r.open;KX.d.fx=r.fx;KX.f={};KX.id=kxNew();KX.v='u';kxKeep();return kxPaint();}
""")
    v=one(v,"else if(KX.st===3&&!kxOut(v).every(x=>x[0])&&String(KX.f.note||'').trim().length<3){KX.err=KT.e_note;bad='note';}}","else if(KX.st===3){if(isNaN(kxNf())){KX.err=KY.nfx.replace('{e}',kxE(kxPc().t));bad='nf';}else if(koNeed()&&String(KX.f.nw||'').trim().length<3){KX.err=KY.e.fondow;bad='nw';}}}")
    v=one(v,"if(KX.st===4&&isNaN(kxNf()))KX.f.nf=kuE(Math.min(kxVal().fl||0,kxVal().dr||0));}","if(KX.st===3&&isNaN(kxNf()))KX.f.nf=kuE(Math.min(KX.d.fx!=null?KX.d.fx:kxVal().fl||0,kxVal().dr||0));}")
    v=one(v,"KX.d.open=r.open;KX.f={};KX.id=kxNew();KX.st=0;KX.go=0;KX.v='u';kxKeep();dvib(20);kxPaint();const t=document.querySelector('.ku-t');if(t)nt(t,KT.opok.replace('{e}',kxE(r.open.fl))+(KX.d.left?' '+kxLd(r.open.fl,KX.d.left.e):''),1);return;}","KX.d.open=r.open;KX.d.fx=r.fx;KX.f={};KX.id=kxNew();KX.st=0;KX.ro=0;KX.cm=1;KX.v='u';kxKeep();dvib(20);kxPaint();return scrollTo(0,0);}")
    v=one(v,"if(!r.ok){KX.err=KT['e_'+r.reason]||KT.net;if(r.reason==='firma')fmAsk();return kxPaint();}KX.d.open=","if(!r.ok){KX.err=kuWhy(r);if(r.reason==='firma')fmAsk();return kxPaint();}KX.d.open=")
    v=one(v,"if(isNaN(kxNf())){KX.err=KY.nfx.replace('{e}',kxE(kxPc().t));return kxPaint();}","if(isNaN(kxNf())){KX.st=3;KX.err=KY.nfx.replace('{e}',kxE(kxPc().t));return kxPaint();}/* il campo resta davanti agli occhi, con scritto cosa fare: mai un tasto che sembra fermo */if(!kxOut(kxVal()).every(x=>x[0])&&String(KX.f.note||'').trim().length<3){KX.err=KT.e_note;kxPaint();const i=document.querySelector('[data-kx=\"note\"]');if(i){i.closest('.ko-m').classList.add('go');i.focus();}return;}")
    v=one(v,"nf:kxNf(),fl:v.fl,","nf:kxNf(),...(koNeed()?{nw:KX.f.nw||''}:{}),")
    v=one(v,"if(['note','uscite'].includes(r.reason))KX.st=3;","if(['note','uscite'].includes(r.reason))KX.st=4;if(['fondo','fondow'].includes(r.reason))KX.st=3;if(r.reason==='apri')KX.d.open=null;")
    v=v.replace("KX.go=0;","").replace(",go:KX.go}","}").replace("KX.go=o.go||0;","").replace("id:'',go:0}","id:''}");assert 'KX.go' not in v,v[v.index('KX.go')-80:][:200]
    v=one(v,"for(const q of ['fl','pos','tc','tk','nf'])KX.f[q]","for(const q of ['pos','tc','tk','nf'])KX.f[q]");v=one(v,"kxE(f[q]).slice(0,-2);","kxE(f[q]).slice(0,-2);if(f.nw)KX.f.nw=f.nw;")
    v=one(v,"(KX.st===1?['pos','fl']:","(KX.st===1?['pos']:")
    # chi scrive vede sempre dove scrive
    v=one(v,"document.addEventListener('change',e=>{if(e.target.dataset&&e.target.dataset.kuf)","document.addEventListener('focusin',e=>{const x=e.target;if(x.matches&&x.matches('#cassa .kx-l'))setTimeout(()=>x.closest('.ko-m').scrollIntoView({block:'center'}),320);});\ndocument.addEventListener('change',e=>{if(e.target.dataset&&e.target.dataset.kuf)")
    # guida
    g=lambda a:re.escape(a).replace('\\ ','[ \u00a0\u202f]').replace("’","[’]")
    def sub(a,b):
        nonlocal v
        v,n=re.subn(g(a),lambda m:_nb(b),v);assert n==1,(n,a[:70])
    sub('"Le total se calcule tout seul.","Touchez <b>Enregistrer</b>."],858]','"Le montant d’hier n’est pas affiché : <b>comptez vraiment</b>, puis touchez <b>Enregistrer</b>.","L’Office vous dit tout de suite si c’est juste. Un écart ? <b>Recomptez</b> une fois. Le titulaire est prévenu."],920]')
    v=one(v,'["fond",','["fond2",')
    for i in range(1,4):sub('La fin de la soirée · %d sur 5'%i,'La fin de la soirée · %d sur 6'%i)
    sub('Copiez le <b>total du terminal</b> de cartes, sur son ticket de fin de journée.','Copiez le <b>total du terminal</b>, sur son ticket de clôture. <b>Où le lire ?</b> vous montre la ligne.')
    sub('Maintenant seulement, regardez la caisse enregistreuse et copiez les <b>espèces</b>.','Faites la <b>clôture Z</b> de la caisse enregistreuse et copiez les <b>espèces</b>.')
    a=v.index('["resultat2",');e=v.index('["regles",',a);nd=json.dumps(_nb([["demain","La fin de la soirée · 4 sur 6","Le fond pour demain",["Écrivez ce que vous <b>laissez dans le tiroir</b>. Le fond du commerce est déjà écrit.","Vous laissez un autre montant ? Écrivez pourquoi.","Le reste va dans l’enveloppe."],920],["resultat3","La fin de la soirée · 5 sur 6","Vert, c’est juste. Rouge, on explique",["L’Office compare tout seul et vous dit combien il manque, ou combien il y a en trop.","Rouge ? Écrivez <b>la raison</b>, simplement : « rendu 2 € de trop ».","Puis touchez <b>Enregistrer</b>."],920],["enveloppe3","La fin de la soirée · 6 sur 6","L’enveloppe et son code",["Écrivez le <b>code affiché</b> sur l’enveloppe et mettez dedans la somme indiquée.","Fermez-la et mettez-la dans le coffre. Le compte est déjà parti chez le titulaire."],920]]),ensure_ascii=False)
    v=v[:a]+nd[1:-1]+','+v[e:]
    v=one(v,'["terminal2",','["terminal3",');v=one(v,'["caisse","La fin','["caisse2","La fin');v,n=re.subn(r'(\["caisse2",.*?\],)784\]',lambda m:m.group(1)+'920]',v,count=1);assert n==1
    return v
CSS=r"""
/* Apertura alla cieca, esempio dello scontrino, motivo accanto a «Salva» */
.ko-c{padding:12px;border-radius:15px;border:1.5px solid #1c4a56;background:#0b1a20}.ko-c.ok{border-color:#18a957;background:rgba(24,169,87,.12)}.ko-c.ko{border-color:#e3262f;background:rgba(227,38,47,.13)}.ko-c>b{display:block;margin:0 0 6px;font-size:1.2rem}.ko-c .kx-k{display:flex;align-items:baseline;justify-content:space-between;gap:10px;margin:0;padding:7px 1px;border-bottom:1px solid #ffffff1f;font-size:1.02rem}.ko-c .kx-k b{font-size:1.15rem}.ko-c .kx-k small{color:#c5ccd6}.ko-c>small{display:block;margin-top:7px;color:#c5ccd6;line-height:1.35}.ko-c .kx-a{margin-top:11px}
.ko-b.ko{border-color:#e3262f;background:rgba(227,38,47,.13)}.ko-b.ko small{color:#ffc2c6}.ko-b.ko i{color:#fff}.ku-l .ko-b{margin:2px 0 0}.ko-w{color:#ffd23d}.ko-n{font-size:.92rem}
.ko-x{display:flex;align-items:center;gap:7px;min-height:44px;margin:0 0 3px;padding:0 4px;border:0;background:none;color:#7fe0f2;font:600 .94rem Inter,system-ui,sans-serif;cursor:pointer}.ko-x i{font-style:normal}
.ko-r{margin:0 0 6px;padding:9px 13px;border-radius:5px;background:#f3f4f6;color:#1b2028;font:500 .86rem/1.3 ui-monospace,Menlo,Consolas,monospace}.ko-r b{display:block;text-align:center;letter-spacing:.06em;margin-bottom:3px}.ko-r p{display:flex;justify-content:space-between;gap:10px;margin:0;padding:1px 6px;border-radius:5px}.ko-r em{font-style:normal}.ko-r .on{background:#2ee59d;color:#04140c;font-weight:800}
.of-f .ko-m{display:block;margin:0 0 8px;padding:9px 11px;border-radius:13px;border:1.5px solid #e3262f;background:rgba(227,38,47,.13)}.of-f .ko-m[hidden]{display:none}.ko-m b{display:block;font-size:.98rem}.ko-m span{display:block;margin:1px 0 0;color:#ffd9db;font-size:.88rem;font-weight:500}.kx-f .ko-m .kx-l{width:100%;margin:7px 0 0}.ko-m.go{animation:komgo .5s ease-in-out 2}@keyframes komgo{50%{box-shadow:0 0 0 4px #ff3b4488}}@media(prefers-reduced-motion:reduce){.ko-m.go{animation:none}}
.kx-f .ko-e{display:flex;justify-content:space-between;gap:10px;margin:0 0 7px;padding:2px 4px;font-size:.98rem}.kx-c .ko-p{padding:7px 10px;border-radius:11px;background:#0b1a20;border:1px solid #1c4a56;color:#c5ccd6;font-size:.88rem;line-height:1.35}.kx-k small{color:#aab3bf}.ko-f{margin-bottom:12px}
.kx-z b,.kx-r small{white-space:normal}.kx-z b{white-space:nowrap}@media(max-width:359px){.kx-s{gap:4px}.kx-s span{flex-basis:28px;padding:6px 3px;font-size:.8rem}}
@media(max-height:700px){#app:has(#p_cassa:not([hidden]) .kx-s) .fm-c,.kx-t.kx-2:has(+.kx-s),.kx-t.kx-2:not(:has(.b)){display:none}}
@media(max-height:620px){.kx-t.kx-2:has(.b):not(:has(+.kx-s)){display:flex;min-height:44px;margin:0 0 4px}.kx-a{margin-top:3px}.ko-x{margin:0}.of-f .ko-m{padding:6px 9px;margin-bottom:6px}.ko-m span{font-size:.8rem}.kx-f .ko-m .kx-l{margin-top:4px}.kx-f .ko-e{margin-bottom:3px;font-size:.9rem}}
"""
IERI=r"""/* Prova della cassa (30/12/2026): una chiusura FINTA di ieri con 150 € lasciati, così l'apertura ha qualcosa con cui confrontarsi. */
if(u.pathname==='/ieri'){if(req.method==='POST'){await kxTable({DB:env.PROVA});const now=Date.now(),D=kxDay(now),Y=kxDay(now-864e5),q=(s,...v)=>env.PROVA.prepare(s).bind(...v).run();for(const t of ['office_cash','office_open','office_out'])await q('DELETE FROM '+t+' WHERE test=1 AND day IN (?1,?2)',D,Y);
 await q("INSERT INTO office_cash(id,test,day,ts,who,via,fl,dr,pos,tc,tk,sys,note,pay,code,nf,snt) VALUES(?1,1,?2,?3,'Marco (finto)','mano',15000,41000,52000,26000,52000,'{\"site\":{\"cash\":26000,\"card\":52000,\"n\":14},\"room\":null}','','[]','01-01-PRV',15000,1)",meHex(12),Y,now-864e5);return new Response('{"ok":true}',{headers:{'content-type':'application/json'}});}
 return PG('<h1>🧪 Cassa di prova</h1><p>Mette una chiusura finta di ieri (150 € lasciati da Marco) e svuota la cassa di oggi, così puoi aprire da capo.</p><button id="g">Prepara la cassa</button><p id="m"></p><a class="b" href="/office">Apri l’Office di prova</a><script>document.getElementById("g").onclick=async e=>{e.target.disabled=true;const r=await fetch("/ieri",{method:"POST"}).catch(()=>null);document.getElementById("m").textContent=r&&r.ok?"✓ Pronta. Ora apri l’Office, reparto Servizio › Cassa.":"Non riuscito, riprova.";e.target.disabled=false;}</script>');}
"""
def srv(s):
    s=server(s)
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l),ensure_ascii=False)+s[i+n:]
    i=s.index('const OFFICE_CSS="')+len('const OFFICE_CSS=');c,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(c.rstrip('\n')+CSS,ensure_ascii=False)+s[i+n:]
    if 'const PR_TAG=' in s:
        s=one(s,"if(b.action==='cashLetter')return J({received:true,repeated:false});","if(b.action==='cashLetter'||b.action==='cashOpen')return J({received:true,repeated:false});")
        s=one(s,"if(u.pathname==='/venti'){",IERI+"if(u.pathname==='/venti'){")
    return s
if __name__=='__main__':open(sys.argv[2],'w').write(srv(open(sys.argv[1]).read()))

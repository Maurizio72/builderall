#!/usr/bin/env python3
"""Uscite dal cassetto e fondo per domani (Maurizio 30/12/2026 21:06, ispettore 21:15).
Spesa (fornitore, cifra, motivo, scontrino) · Driver (nome, consegne, cifra) · Paga. Si scrivono durante il turno; la busta è contato − fondo scelto.
Uso: python3 n30e/uscite.py <src> <dst>"""
import json,re,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:160]);return s.replace(a,b)
def cut(s,a,z,b):
    i=s.index(a);e=s.index(z,i);assert s.count(a)==1,a[:80];return s[:i]+b+s[e:]
SRV=r"""/* Uscite dal cassetto (30/12/2026): s spesa · d driver · p paga. Si scrivono quando succedono; chi sbaglia toglie, ma la riga tolta resta al titolare. */
const KU_COL='id,ts,who,via,t,n,a,q,w,ph',kuRow=r=>({id:r.id,ts:r.ts,who:r.who||'',via:r.via,t:r.t,n:r.n,a:r.a,...(r.q?{q:r.q}:{}),...(r.w?{w:r.w}:{}),ph:r.ph?1:0});
const kuList=async(env,test,day)=>((await env.DB.prepare('SELECT '+KU_COL+' FROM office_out WHERE test=?1 AND day=?2 AND x IS NULL ORDER BY ts,id').bind(test,day).all()).results||[]).map(kuRow);
const KU_PH=/^data:image\/jpeg;base64,\/9j\/[A-Za-z0-9+/]{100,}={0,2}$/;
/* Proposte: nomi già usati nei due mesi e, per i driver, quanto si è dato l'ultima volta a consegna. */
async function kuSug(env,test,now){const o={s:[],d:[],p:[]};for(const r of (await env.DB.prepare('SELECT t,n,a,q,MAX(ts) m FROM office_out WHERE test=?1 AND ts>?2 AND x IS NULL GROUP BY t,n ORDER BY m DESC LIMIT 60').bind(test,now-60*864e5).all()).results||[])if(o[r.t]&&o[r.t].length<8)o[r.t].push({n:r.n,...(r.t==='d'&&r.q?{r:Math.round(r.a/r.q)}:{})});return o;}
async function kuPut(env,test,day,now,b,who,via){const bad=x=>({ok:false,reason:x}),n=pzClean(b.n,40),w=pzClean(b.w,80),q=b.q===undefined?null:b.q;
 if(!['s','d','p'].includes(b.t)||n.length<2)return bad('u_n');if(!Number.isInteger(b.a)||b.a<1||b.a>1000000)return bad('u_a');if(b.t==='s'&&w.length<2)return bad('u_w');if(b.t==='d'&&!(Number.isInteger(q)&&q>0&&q<100))return bad('u_q');
 if(b.ph!==undefined&&!(b.t==='s'&&typeof b.ph==='string'&&b.ph.length<800000&&KU_PH.test(b.ph)))return bad('u_ph');
 const c=await env.DB.prepare('SELECT COUNT(*) k FROM office_out WHERE test=?1 AND day=?2').bind(test,day).first();if(c&&c.k>=60)return bad('u_max');
 await env.DB.batch([env.DB.prepare('INSERT OR IGNORE INTO office_out (id,test,day,ts,who,via,t,n,a,q,w,ph) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12)').bind(b.id,test,day,now,who,via,b.t,n,b.a,b.t==='d'?q:null,b.t==='d'?'':w,b.ph?1:0)].concat(b.ph?[env.DB.prepare('INSERT OR IGNORE INTO office_out_ph (id,test,day,j) VALUES (?1,?2,?3,?4)').bind(b.id,test,day,b.ph)]:[]));return null;}
"""
def server(s):
    s=one(s,"for(const c of ['pz TEXT','via TEXT','code TEXT','pay TEXT','snt INTEGER','chk INTEGER'])","for(const c of ['pz TEXT','via TEXT','code TEXT','pay TEXT','snt INTEGER','chk INTEGER','nf INTEGER'])")
    s=one(s,"who TEXT,via TEXT,fl INTEGER,pz TEXT)').run();KX_OK=true;}","who TEXT,via TEXT,fl INTEGER,pz TEXT)').run();\n await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_out (id TEXT PRIMARY KEY,test INTEGER,day TEXT,ts INTEGER,who TEXT,via TEXT,t TEXT,n TEXT,a INTEGER,q INTEGER,w TEXT,ph INTEGER,x INTEGER,xw TEXT)').run();\n await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_out_ph (id TEXT PRIMARY KEY,test INTEGER,day TEXT,j TEXT)').run();KX_OK=true;}")
    s=one(s,"room:null,open:0,ask:[]};\n","room:null,open:0,ask:[],dl:{n:0,by:{}}};\n")
    s=one(s,"pay,total,hist,day,mode,cks,ckm,cka FROM site_orders WHERE test=?1 AND ts>?2 AND mode<>'table'","pay,total,hist,day,mode,cks,ckm,cka,ckb,ckv FROM site_orders WHERE test=?1 AND ts>?2 AND mode<>'table'")
    s=one(s," for(const r of rows){/* pronta,"," for(const r of rows){/* consegne del turno, per pagare il driver: il nome c'è quando l'ha segnata lui */if(r.status==='done'&&r.mode==='delivery'&&!ckNo(r)){const d=ckAt(r);if(d&&kxDay(d)===day){o.dl.n++;if(r.ckv==='d'&&r.ckb)o.dl.by[r.ckb]=(o.dl.by[r.ckb]||0)+1;}}/* pronta,")
    s=one(s,"pay:kxJ(r.pay)||[],code:","pay:kxJ(r.pay)||[],nf:r.nf==null?r.fl:r.nf,code:")
    s=cut(s,"/* Paghe prese dal cassetto: nome e importo","/* Il codice da scrivere sulla busta",SRV)
    s=one(s,"cashMinor:Math.max(0,x.dr-x.fl),cardMinor","cashMinor:Math.max(0,x.dr-x.nf),cardMinor")
    s=cut(s,"let f=await taFive(env,'/site-room',ak.length?{...al,"," await env.DB.prepare('UPDATE office_cash SET snt=CASE",
"""const op=ak.length?{openCount:ak.length,openMinor:Math.round(ak.reduce((n,o)=>n+(Number(o.total)||0),0)*100)}:{},ou=x.pay.length?{outs:x.pay.slice(0,20).map(o=>({kind:o.t||'p',name:o.n,amountMinor:o.a,...(o.q?{count:o.q}:{})}))}:{};
 /* YouFive di prima non conosce le voci in più: si toglie una cosa per volta, la busta arriva comunque. */let f=null;for(const m of [{...al,...op,...ou},{...al,...op},al]){f=await taFive(env,'/site-room',m,6000);if(f.s!==400)break;}
""")
    s=one(s,"if(['sign','open','save','check'].includes(b.op)&&!KX_ID.test(id))return bad('bad');","if(['sign','open','save','check','out','outx','foto'].includes(b.op)&&!KX_ID.test(id))return bad('bad');\n if(b.op==='foto'){const f=await one('SELECT j FROM office_out_ph WHERE id=?1 AND test=?2 AND (day=?3 OR ?4=1)',id,test,day,role==='admin'?1:0);return f?SOJ({ok:true,j:f.j}):bad('nf');}")
    s=one(s,"if(['open','save'].includes(b.op)){if(!sg&&role","if(['open','save','out','outx'].includes(b.op)){if(!sg&&role")
    s=one(s," const op=await one('SELECT day,ts,who,via,fl,pz FROM office_open",""" if(b.op==='out'||b.op==='outx'){/* a cassa chiusa si passa da «Rifai il conto», altrimenti la busta non torna più */if(b.re!==true&&await one('SELECT 1 k FROM office_cash WHERE test=?1 AND day=?2 LIMIT 1',test,day))return bad('u_shut');
  if(b.op==='out'){const e=await kuPut(env,test,day,now,b,who,via);if(e)return SOJ(e);}else await env.DB.prepare('UPDATE office_out SET x=?4,xw=?5 WHERE id=?1 AND test=?2 AND day=?3 AND x IS NULL').bind(id,test,day,now,who).run();
  return SOJ({ok:true,outs:await kuList(env,test,day)});}
 const op=await one('SELECT day,ts,who,via,fl,pz FROM office_open""")
    s=one(s,"const p=kxPz(b.pz),pay=kxPay(b.pay),fl=op?op.fl:b.fl,V=[fl,b.pos,b.tc,b.tk];if(!p||!pay||!V.every(x=>Number.isInteger(x)&&x>=0&&x<=10000000))return bad('num');","const p=kxPz(b.pz),pay=await kuList(env,test,day),fl=op?op.fl:b.fl,V=[fl,b.pos,b.tc,b.tk];if(!p||!V.every(x=>Number.isInteger(x)&&x>=0&&x<=10000000))return bad('num');if(!Number.isInteger(b.nf)||b.nf<0||b.nf>p.t)return bad('fondo');\n  /* un altro telefono ha scritto o tolto un'uscita: prima si guarda */if(!Array.isArray(b.outs)||b.outs.length!==pay.length||!pay.every(x=>b.outs.includes(x.id)))return SOJ({ok:false,reason:'uscite',outs:pay});")
    s=one(s,"sys.ask=sys.ask.map(x=>({code:x.code,ts:x.ts,total:x.total}));","sys.ask=sys.ask.map(x=>({code:x.code,ts:x.ts,total:x.total}));delete sys.dl;")
    s=one(s,"(id,test,day,ts,who,ver,fl,dr,pos,tc,tk,sys,note,pz,via,pay,code) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14,?15,?16,?17)').bind(","(id,test,day,ts,who,ver,fl,dr,pos,tc,tk,sys,note,pz,via,pay,code,nf) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14,?15,?16,?17,?18)').bind(")
    s=one(s,"JSON.stringify(pay),await kxCode(env,test,day)).run();","JSON.stringify(pay),await kxCode(env,test,day),b.nf).run();")
    s=one(s,"return SOJ({ok:true,day,fix,sys:await kxSys(env,test,now),open:op,","const lf=await one('SELECT day,who,fl,nf FROM office_cash WHERE test=?1 AND day<?2 ORDER BY day DESC,ts DESC LIMIT 1',test,day);\n return SOJ({ok:true,day,fix,sys:await kxSys(env,test,now),open:op,left:lf?{day:lf.day,who:lf.who,e:lf.nf==null?lf.fl:lf.nf}:null,outs:await kuList(env,test,day),sug:await kuSug(env,test,now),")
    s=one(s,"via:x.via,fl:x.fl}))}:{})});}","via:x.via,fl:x.fl})),uall:(await L('office_out')).map(x=>({...kuRow(x),day:x.day,...(x.x?{x:x.x,xw:x.xw||''}:{})}))}:{})});}")
    s=one(s,"'/api/banco/socup':1500000,","'/api/banco/socup':1500000,'/api/banco/cassa':900000,")
    return s
T={'it':{'cp2':'contati {a} + uscite {p} · in cassa {b}','st5':'Busta','out':'Contati a fine serata',
 'k':{'s':['🧾','Spesa'],'d':['🛵','Driver'],'p':['👤','Paga']},'uh':'Uscite dal cassetto','uz':'Nessuna uscita. Quando prendi soldi dal cassetto, scrivilo subito qui.','ut':'Totale uscite','uc':'Chiudi la cassa','ub':'Torna alla chiusura',
 'sup':'Fornitore','suph':'es. Colruyt','why':'Per cosa','whyh':'es. acqua','sum':'Quanto','who':'Nome','del':'Consegne','ph':'Foto dello scontrino','pho':'Scontrino preso · rifai','phn':'senza scontrino','phw':'Un momento…','phx':'La foto non si apre. Riprova, oppure salva senza.',
 'us':'Salva uscita','ux':'Chiudi','ur':'Togli','uok':'Scritta','dn':'consegne','d1':'consegna','dt':'Stasera {n} consegne, {p} già pagate.','dr':'{e} a consegna, come l’ultima volta.','pd':'si è pagato','rm':'Tolta','sk':'Salta',
 'nf':'Fondo per domani','nfh':'quanto lasci nel cassetto','nfx':'Non può essere più di {e}.','nfl':'Lasciato nel cassetto','inb':'Nella busta','lf':'Ieri lasciati {e}','lfd':'Il {d} lasciati {e}','lk':'uguale a quanto lasciato','ld':'{e} rispetto a quanto lasciato ({l})',
 'e':{'u_n':'Scrivi il nome.','u_a':'Scrivi la cifra, per esempio 23,40.','u_w':'Scrivi per cosa, per esempio acqua.','u_q':'Scrivi quante consegne, per esempio 3.','u_ph':'La foto non va bene: rifalla.','u_max':'Troppe uscite oggi: chiama il titolare.','u_shut':'La cassa è già chiusa: tocca «Rifai il conto».','uscite':'Le uscite sono cambiate da un altro telefono: guarda e salva di nuovo.','fondo':'Il fondo per domani non va bene: ricontrolla.'}},
'fr':{'cp2':'compté {a} + sorties {p} · en caisse {b}','st5':'Enveloppe','out':'Compté en fin de soirée',
 'k':{'s':['🧾','Achat'],'d':['🛵','Livreur'],'p':['👤','Paie']},'uh':'Sorties du tiroir','uz':'Aucune sortie. Quand vous prenez de l’argent dans le tiroir, écrivez-le tout de suite ici.','ut':'Total des sorties','uc':'Fermer la caisse','ub':'Revenir à la fermeture',
 'sup':'Fournisseur','suph':'ex. Colruyt','why':'Pour quoi','whyh':'ex. eau','sum':'Montant','who':'Prénom','del':'Livraisons','ph':'Photo du ticket','pho':'Ticket pris · refaire','phn':'sans ticket','phw':'Un instant…','phx':'La photo ne s’ouvre pas. Réessayez, ou enregistrez sans.',
 'us':'Enregistrer','ux':'Fermer','ur':'Retirer','uok':'Écrit','dn':'livraisons','d1':'livraison','dt':'Ce soir {n} livraisons, {p} déjà payées.','dr':'{e} par livraison, comme la dernière fois.','pd':'s’est payé','rm':'Retiré','sk':'Passer',
 'nf':'Fond pour demain','nfh':'ce que vous laissez dans le tiroir','nfx':'Pas plus de {e}.','nfl':'Laissé dans le tiroir','inb':'Dans l’enveloppe','lf':'Hier, laissé {e}','lfd':'Le {d}, laissé {e}','lk':'égal à ce qui était laissé','ld':'{e} par rapport à ce qui était laissé ({l})',
 'e':{'u_n':'Écrivez le nom.','u_a':'Écrivez le montant, par exemple 23,40.','u_w':'Écrivez pour quoi, par exemple eau.','u_q':'Écrivez combien de livraisons, par exemple 3.','u_ph':'La photo ne convient pas : refaites-la.','u_max':'Trop de sorties aujourd’hui : appelez le titulaire.','u_shut':'La caisse est déjà fermée : touchez « Refaire le compte ».','uscite':'Les sorties ont changé sur un autre téléphone : regardez et enregistrez à nouveau.','fondo':'Le fond pour demain ne convient pas : vérifiez.'}}}
_nb=lambda x:{k:_nb(v) for k,v in x.items()} if isinstance(x,dict) else [_nb(v) for v in x] if isinstance(x,list) else re.sub(r' ([?!:;»])','\u00a0\\1',x).replace('« ','«\u00a0')
T['fr']=_nb(T['fr'])
_nb2=lambda x:re.sub(r' ([?!:;»])','\u00a0\\1',x).replace('« ','«\u00a0')
OFF=r"""
/* Uscite dal cassetto (30/12/2026, Maurizio): tre tasti, si scrive quando succede. Le proposte (nome, consegne, cifra) si possono sempre cambiare. */
const KU={t:'',f:{},ph:'',err:'',busy:0,id:'',op:'',ok:'',im:{},man:0},kuK=x=>KY.k[x.t||'p'],kuS=()=>KX.d.outs.reduce((a,x)=>a+x.a,0),kuQ=n=>n+' '+(n===1?KY.d1:KY.dn),kuE=v=>kxE(v).slice(0,-2);
const kuSub=x=>x.t==='s'?x.w:x.t==='d'?kuQ(x.q):[KY.pd,x.w].filter(Boolean).join(' · ');
/* Righe del resoconto: una per uscita, con la foto che si apre lì sotto. */
const kuPhoto=x=>KU.op===x.id?(KU.im[x.id]?'<img class="ku-im" alt="'+KY.ph+'" src="'+KU.im[x.id]+'">':'<small>'+KY.phw+'</small>'):'';
const kuLine=x=>'<p class="kx-k ku-k"><span>'+kuK(x)[0]+' '+esc(x.n)+' <small>'+esc(kuSub(x))+(x.t==='s'&&!x.ph?' · ⚠️ '+KY.phn:'')+'</small></span>'+(x.ph?'<button type="button" data-kb="uf" data-id="'+x.id+'" aria-expanded="'+(KU.op===x.id)+'" aria-label="'+KY.ph+'">📷</button>':'')+'<b>'+kxE(x.a)+'</b></p>'+(x.ph?kuPhoto(x):'');
/* Consegne ancora da pagare: per nome se le ha segnate il driver, altrimenti tutte quelle del turno. */
function kuDl(){const d=KX.d.sys.dl||{n:0,by:{}},pay={};let p=0;for(const x of KX.d.outs)if(x.t==='d'){pay[x.n]=(pay[x.n]||0)+x.q;p+=x.q;}const by={};for(const n in d.by)by[n]=Math.max(0,d.by[n]-(pay[n]||0));return {n:d.n,p:Math.min(p,d.n),by,left:Math.max(0,d.n-p)};}
const kuRate=n=>{const l=KX.d.sug.d;return ((l.find(x=>x.n===n)||l[0]||{}).r)||0;};
function kuNames(){const l=KX.d.sug[KU.t].map(x=>x.n),by=KU.t==='d'?kuDl().by:{};return [...new Set(Object.keys(by).filter(n=>by[n]).concat(l))].slice(0,8).map(n=>({n,q:by[n]||0}));}
/* La cifra proposta segue nome e consegne finché nessuno la scrive a mano. */
function kuAuto(pick){if(KU.t!=='d')return;const d=kuDl(),n=String(KU.f.n||'').trim();if(pick){const q=d.by[n]||(Object.keys(d.by).length?0:d.left);if(q)KU.f.q=String(q);}const q=+KU.f.q||0,r=kuRate(n);if(!KU.man)KU.f.a=q&&r?kuE(q*r):'';}
function kuForm(){const t=KU.t,F=KU.f,d=t==='d'?kuDl():null,r=t==='d'?kuRate(String(F.n||'').trim()):0,L=kuNames(),i=(k,l,h,m,x)=>'<label><span>'+l+'</span><input data-ku="'+k+'" autocomplete="off" placeholder="'+h+'" inputmode="'+m+'" maxlength="'+x+'" value="'+esc(F[k]||'')+'"></label>';
 return '<div class="of-f kx-f ku-f">'+(L.length?'<div class="ku-n">'+L.map(x=>'<button type="button" data-kb="un" data-n="'+esc(x.n)+'" aria-pressed="'+(F.n===x.n)+'">'+esc(x.n)+(x.q?' · '+x.q:'')+'</button>').join('')+'</div>':'')+
 '<div class="ku-g'+(t==='d'?' ku-2':'')+'">'+(t==='s'?i('n',KY.sup,KY.suph,'text',40)+i('a',KY.sum,'0,00 €','decimal',9)+'</div><div class="ku-g ku-1">'+i('w',KY.why,KY.whyh,'text',80):t==='d'?i('n',KY.who,'','text',40)+i('q',KY.del,'0','numeric',2)+'</div><div class="ku-g ku-1">'+i('a',KY.sum,'0,00 €','decimal',9):i('n',KY.who,'','text',40)+i('a',KY.sum,'0,00 €','decimal',9))+'</div>'+
 (t==='d'&&(d.n||r)?'<small class="kx-q">'+[d.n?KY.dt.replace('{n}',d.n).replace('{p}',d.p):'',r?KY.dr.replace('{e}',kxE(r)):''].filter(Boolean).join(' ')+'</small>':'')+
 (t==='s'?'<label class="ku-ph'+(KU.ph?' ok':'')+'">'+(KU.ph?'<img alt="" src="'+KU.ph+'">✓ '+KY.pho:'📷 '+KY.ph)+'<input type="file" accept="image/*" capture="environment" data-kuf="1"></label>':'')+
 (KU.err?'<small class="of-nt" role="alert">'+esc(KU.err)+'</small>':'')+'<div class="os-a kx-a"><button type="button" class="b bk" data-kb="uq">'+KY.ux+'</button><button type="button" class="b bg" data-kb="us"'+(KU.busy?' disabled':'')+'>'+(KU.busy?'…':KY.us)+'</button></div></div>';}
function kxHome(){const D=KX.d,O=D.outs;return '<div class="ku-t" role="group" aria-label="'+KY.uh+'">'+['s','d','p'].map(k=>'<button type="button" class="ku-'+k+'" data-kb="ut" data-k="'+k+'" aria-expanded="'+(KU.t===k)+'"><i>'+KY.k[k][0]+'</i>'+KY.k[k][1]+'</button>').join('')+'</div>'+
 (KU.t?kuForm():'<div class="ku-l"><div class="kx-z"><span>'+(O.length?KY.ut+' · '+O.length:KY.uh)+'</span><b>'+kxE(kuS())+'</b></div>'+(O.length?O.slice().reverse().map(x=>'<div class="ku-r'+(KU.ok===x.id?' ok':'')+'"><button type="button" data-kb="uo" data-id="'+x.id+'" aria-expanded="'+(KU.op===x.id)+'"><i>'+(KU.ok===x.id?'✓':kuK(x)[0])+'</i><span><b>'+esc(x.n)+'</b><small>'+esc(kuSub(x))+'</small></span><em>'+kxE(x.a)+'</em></button>'+(KU.op===x.id?'<div class="ku-d"><small>'+ordHm(x.ts)+' · '+kxN(x)+(x.t==='s'&&!x.ph?' · ⚠️ '+KY.phn:'')+'</small>'+(x.ph?kuPhoto(x):'')+(KU.err?'<small class="of-nt" role="alert">'+esc(KU.err)+'</small>':'')+'<button type="button" class="b bk" data-kb="ux" data-id="'+x.id+'">✕ '+KY.ur+'</button></div>':'')+'</div>').join(''):'<p class="kx-e">'+KY.uz+'</p>')+'</div><div class="os-a kx-a"><button type="button" class="b bg" data-kb="uc">🔒 '+(KX.st||KX.re?KY.ub:KY.uc)+'</button></div>');}
/* Scontrino: si rimpicciolisce sul telefono, poi parte solo con «Salva». */
async function kuShot(f){KU.err='';if(!f)return;const u=URL.createObjectURL(f);try{const i=new Image();i.src=u;await i.decode();const k=Math.min(1,1400/Math.max(i.naturalWidth,i.naturalHeight)),c=document.createElement('canvas');c.width=Math.round(i.naturalWidth*k);c.height=Math.round(i.naturalHeight*k);const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(i,0,0,c.width,c.height);let q=.72,j=c.toDataURL('image/jpeg',q);while(j.length>500000&&q>.3){q-=.12;j=c.toDataURL('image/jpeg',q);}if(!/^data:image\/jpeg;base64,\/9j\//.test(j)||j.length>790000)throw 0;KU.ph=j;}catch(e){KU.err=KY.phx;}finally{URL.revokeObjectURL(u);}kxPaint();}
async function kuGo(k,b){const id=b.dataset.id;
 if(k==='ut'){const t=b.dataset.k;if(KU.t===t)KU.t='';else{KU.t=t;KU.f={};KU.ph='';KU.man=0;KU.id=kxNew();if(t==='d'){const L=kuNames();if(L.length===1||(L[0]&&L[0].q)){KU.f.n=L[0].n;}kuAuto(1);}}KU.err='';KU.op='';KU.ok='';return kxPaint();}
 if(k==='uq'){KU.t='';KU.err='';return kxPaint();}
 if(k==='un'){KU.f.n=b.dataset.n;kuAuto(1);KU.err='';return kxPaint();}
 if(k==='uc'){KU.op='';KU.ok='';KX.v='c';KX.err='';kxKeep();kxPaint();return scrollTo(0,0);}
 if(k==='uo'||k==='uf'){KU.err='';KU.op=KU.op===id?'':id;kxPaint();const x=KU.op&&[].concat(KX.d.outs,...KX.d.rows.map(r=>r.pay)).find(y=>y.id===id);if(x&&x.ph&&!KU.im[id]){const r=await api0('cassa',{op:'foto',id});if(r.ok)KU.im[id]=r.j;else{KU.op='';return kxPaint();}if(KU.op===id)kxPaint();}return;}
 if(k==='ux'){if(!tw(b))return;b.disabled=true;const r=await api0('cassa',{op:'outx',id,day:KX.d.day,...(KX.re?{re:true}:{})});if(!r.ok){KU.err=kuWhy(r);return kxPaint();}KX.d.outs=r.outs;KU.op='';dvib(20);return kxPaint();}
 if(k==='us'){if(KU.busy)return;const F=KU.f,t=KU.t,n=String(F.n||'').trim(),w=String(F.w||'').trim(),a=kxC(F.a),q=/^\d{1,2}$/.test(F.q||'')?+F.q:0,e=n.length<2?['n','u_n']:t==='s'&&!(a>0)?['a','u_a']:t==='s'&&w.length<2?['w','u_w']:t==='d'&&!q?['q','u_q']:!(a>0)?['a','u_a']:null;
  if(e){KU.err=KY.e[e[1]];kxPaint();const i=document.querySelector('[data-ku="'+e[0]+'"]');if(i)i.focus();return;}
  KU.busy=1;KU.err='';kxPaint();const r=await api0('cassa',{op:'out',id:KU.id,day:KX.d.day,t,n,a,...(t==='s'?{w}:{}),...(t==='d'?{q}:{}),...(KU.ph?{ph:KU.ph}:{}),...(KX.re?{re:true}:{})});KU.busy=0;if(!r.ok){KU.err=kuWhy(r);if(r.reason==='firma')fmAsk();return kxPaint();}
  if(KU.ph)KU.im[KU.id]=KU.ph;KX.d.outs=r.outs;const l=KX.d.sug[t],z=l.findIndex(x=>x.n===n);if(z>=0)l.splice(z,1);l.unshift({n,...(t==='d'?{r:Math.round(a/q)}:{})});KU.ok=KU.id;KU.t='';KU.f={};KU.ph='';dvib(20);kxPaint();}}
const kuWhy=r=>KY.e[r.reason]||KT['e_'+r.reason]||KT.net;
document.addEventListener('input',e=>{const k=e.target.dataset&&e.target.dataset.ku;if(!k)return;KU.f[k]=e.target.value;if(k==='a')KU.man=e.target.value.trim()?1:0;else if(KU.t==='d'&&k!=='w'){kuAuto(0);const a=document.querySelector('[data-ku="a"]');if(a&&!KU.man)a.value=KU.f.a;}});
document.addEventListener('change',e=>{if(e.target.dataset&&e.target.dataset.kuf)kuShot(e.target.files&&e.target.files[0]);});
/* Fondo per domani: di partenza quello dell'apertura, si può cambiare; la busta è ciò che resta. */
const kxNf=()=>{const p=kxPc(),v=kxC(KX.f.nf);return !p||!p.o||v===null||isNaN(v)||v>p.t?NaN:v;};
function kxFund(){const p=kxPc(),t=p&&p.t||0,n=kxNf(),fl=KX.d.open?KX.d.open.fl:kxC(KX.f.fl)||0,L=[...new Set([fl,5000,10000,15000,20000])].filter(x=>x>0&&x<=t).slice(0,4);
 return '<div class="kx-z"><span>'+KY.out+'</span><b>'+kxE(t)+'</b></div>'+kxIn('nf','🔑 '+KY.nf,KY.nfh)+(L.length?'<div class="ku-m">'+L.map(x=>'<button type="button" data-kb="nf" data-n="'+x+'" aria-pressed="'+(n===x)+'">'+kxE(x).replace(',00','')+'</button>').join('')+'</div>':'')+'<div class="kx-b ku-b"><small>✉️ '+KY.inb+'</small><strong id="kxNb">'+(isNaN(n)?'—':kxE(t-n))+'</strong></div>';}
const kxLeft=()=>{const l=KX.d.left;if(!l)return '';const y=new Date(KX.d.day+'T12:00:00Z');y.setUTCDate(y.getUTCDate()-1);return (l.day===y.toISOString().slice(0,10)?KY.lf:KY.lfd.replace('{d}',kxDt(l.day))).replace('{e}',kxE(l.e));};
const kxLd=(f,l)=>f===l?'✓ '+KY.lk:'⚠️ '+KY.ld.replace('{e}',(f>l?'+':'')+kxE(f-l)).replace('{l}',kxE(l));
"""
def office(v,l):
    t=T[l]
    v=one(v,'"cp2": ','"cp2": '+json.dumps(t['cp2'],ensure_ascii=False)+', "cp0": ');v=re.sub(r', "cp0": "[^"]*"','',v,count=1)
    v,n=re.subn(r'("st": \[[^\]]*)\]',lambda m:m.group(1)+', '+json.dumps(t['st5'],ensure_ascii=False)+']',v);assert n>=1,n
    v,n=re.subn(r'"noteh": "[^"]*"',lambda m:'"noteh": '+json.dumps({'it':'es. resto sbagliato','fr':'ex. monnaie mal rendue'}[l],ensure_ascii=False),v);assert n==1
    for k in ('pq','pn','pa','pm','badw','took','skip','out'):
        v,n=re.subn(r', "%s": "[^"]*"'%k,'',v,count=1);assert n==1,k
    v=one(v,"KX={st:0,f:{},","KX={st:0,v:'u',f:{},")
    v=one(v,"st:KX.st,id:KX.id,go:KX.go}","st:KX.st,v:KX.v,id:KX.id,go:KX.go}")
    v=one(v,"KX.st=o.st||0;KX.id=o.id","KX.st=o.st||0;KX.v=o.v==='c'?'c':'u';KX.id=o.id")
    ky={k:t[k] for k in t if k not in('cp2','st5')}
    v=one(v,"/* Pezzi: vuoto vale zero,","const KY="+json.dumps(ky,ensure_ascii=False)+";"+OFF+"/* Pezzi: vuoto vale zero,")
    # resoconto
    v=one(v,"kxLn(KT.out,kxE(r.dr))+kxLn('✉️ '+KT.env,kxE(Math.max(0,r.dr-r.fl)))","kxLn(KY.out,kxE(r.dr))+kxLn('🔑 '+KY.nfl,kxE(r.nf))+kxLn('✉️ '+KT.env,kxE(Math.max(0,r.dr-r.nf)))")
    v=one(v,"(r.pay||[]).map(x=>kxLn('💶 '+KT.took.replace('{n}',esc(x.n)),kxE(x.a))).join('')","(r.pay||[]).map(kuLine).join('')")
    v=one(v,"KT.bi.replace('{e}','<b>'+kxE(Math.max(0,r.dr-r.fl))+'</b>')+(r.fl?' '+KT.bf.replace('{e}',kxE(r.fl)):'')","KT.bi.replace('{e}','<b>'+kxE(Math.max(0,r.dr-r.nf))+'</b>')+(r.nf?' '+KT.bf.replace('{e}',kxE(r.nf)):'')")
    # schermate
    v=one(v,"(A&&!KX.his?KT.op:KT.h)","(KX.his?KT.h:A?KT.op:st<9&&KX.v==='u'?KT.tab:KT.h)")
    v=one(v,"'<div class=\"of-f kx-f\"><p class=\"kx-e\">'+KT.opx+'</p>'","'<div class=\"of-f kx-f\"><p class=\"kx-e\">'+KT.opx+'</p>'+(D.left?'<p class=\"kx-e ku-lf\">🔑 '+kxLeft()+'</p>':'')")
    v=one(v,"KT.skip","KY.sk")
    v=one(v,"\n else{h+='<div class=\"kx-s\">'+KT.st.map","\n else if(KX.v==='u')h+=kxHome();\n else{h+='<div class=\"kx-s\">'+KT.st.map")
    v=cut(v,"+'<div class=\"kx-u\"><b>'+KT.pq+","\n  if(st===2)h+=","+'<button type=\"button\" class=\"ku-go\" data-kb=\"uv\"><span>💸 '+KY.uh+(D.outs.length?' · '+D.outs.length:'')+(D.outs.length?'<small>'+esc(D.outs.slice(-3).map(x=>x.n).join(', ')+(D.outs.length>3?' +'+(D.outs.length-3):''))+'</small>':'')+'</span><b>'+kxE(kuS())+'</b><i>›</i></button>';")
    v=one(v,"if(st>=2)h+=kxAsk();if(st===3){","if(st>=2)h+=kxAsk();if(st===4)h+=kxFund();if(st===3){")
    v=one(v,":T[0]||KX.go?'<button type=\"button\" class=\"b bk\" data-kb=\"stop\">'+KT.back+'</button>':'')",":'<button type=\"button\" class=\"b bk\" data-kb=\"stop\">'+KT.back+'</button>')")
    v=one(v,"(st===3?'save':'next')","(st===4?'save':'next')");v=one(v,"(st===3?(KX.busy","(st===4?(KX.busy");v=one(v,"(st===3&&(S.ask||[]).length?'<small","(st===4&&(S.ask||[]).length?'<small")
    # logica
    v=cut(v,"/* Righe vuote saltate; nome senza importo","const kxVal=()=>","")
    v=one(v,"pay:kxWs()||[],","pay:KX.d.outs,")
    v=cut(v," if(k==='pay'){"," if(k==='check'){"," if(k==='uv'){KX.v='u';KU.t='';kxKeep();kxPaint();return scrollTo(0,0);}if(k==='nf'){KX.f.nf=kuE(+b.dataset.n);KX.err='';kxKeep();return kxPaint();}if(k[0]==='u')return kuGo(k,b);\n")
    v=one(v,"if(k==='skip'){KX.go=1;KX.st=0;","if(k==='skip'){KX.go=1;KX.v='u';KX.st=0;")
    v=one(v,"if(k==='redo'){KX.re=1;","if(k==='redo'){KX.re=1;KX.v='c';")
    v=one(v,"for(const q of ['fl','pos','tc','tk'])KX.f[q]","for(const q of ['fl','pos','tc','tk','nf'])KX.f[q]")
    i=v.index("(f.pay||[]).forEach((x,i)=>{");e=v.index("KX.err='';return kxPaint();}",i);v=v[:i]+v[e:]
    v=one(v,"if(KX.go&&!KX.re)KX.go=0;else{KX.re=0;KX.st=9;}","if(KX.re){KX.re=0;KX.st=9;KX.v='u';}else KX.v='u';")
    v=one(v,"else if(KX.st===1&&!kxWs())KX.err=KT.badw;}if(!KX.err)KX.st++;","else if(KX.st===3&&!kxOut(v).every(x=>x[0])&&String(KX.f.note||'').trim().length<3){KX.err=KT.e_note;bad='note';}}if(!KX.err){KX.st++;if(KX.st===4&&isNaN(kxNf()))KX.f.nf=kuE(Math.min(v0(kxVal())));}")
    v=one(v,"bad=(KX.st===1?['pos','fl']:['tc','tk'])","bad=(KX.st===1?['pos','fl']:KX.st===2?['tc','tk']:[])")
    v=v.replace("v0(kxVal())","kxVal().fl||0,kxVal().dr||0")
    v=one(v,"KX.d.open=r.open;KX.f={};KX.id=kxNew();KX.st=0;KX.go=0;kxKeep();dvib(20);kxPaint();const t=document.querySelector('.kx-s');if(t)nt(t,KT.opok.replace('{e}',kxE(r.open.fl)),1);return;}","KX.d.open=r.open;KX.f={};KX.id=kxNew();KX.st=0;KX.go=0;KX.v='u';kxKeep();dvib(20);kxPaint();const t=document.querySelector('.ku-t');if(t)nt(t,KT.opok.replace('{e}',kxE(r.open.fl))+(KX.d.left?' '+kxLd(r.open.fl,KX.d.left.e):''),1);return;}")
    v=one(v,"if(k==='save'){if(KX.busy)return;const L=KX.d.sys.ask||[];","if(k==='save'){if(KX.busy)return;const L=KX.d.sys.ask||[];if(isNaN(kxNf())){KX.err=KY.nfx.replace('{e}',kxE(kxPc().t));return kxPaint();}")
    v=one(v,"pay:v.pay,fl:v.fl,","outs:v.pay.map(x=>x.id),nf:kxNf(),fl:v.fl,")
    v=one(v,"if(!r.ok){if(r.sys)KX.d.sys=r.sys;KX.err=r.reason==='aperte'?'':KT['e_'+r.reason]||KT.net;","if(!r.ok){if(r.sys)KX.d.sys=r.sys;if(r.outs)KX.d.outs=r.outs;if(['note','uscite'].includes(r.reason))KX.st=3;KX.err=r.reason==='aperte'?'':kuWhy(r);")
    v=one(v,"KX.re=0;KX.go=0;KX.st=9;","KX.re=0;KX.go=0;KX.v='u';KX.st=9;")
    v=one(v,"const z=$('kxZ');if(z){","const nb=$('kxNb');if(nb){const p=kxPc(),n=kxNf();nb.textContent=isNaN(n)?'—':kxE(p.t-n);document.querySelectorAll('[data-kb=\"nf\"]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.n===n));}const z=$('kxZ');if(z){")
    v=one(v,"if(e.key!=='Enter'||!e.target.dataset||!e.target.dataset.kx)return;const L=[...document.querySelectorAll('[data-kx]')]","if(e.key!=='Enter'||!e.target.dataset||!(e.target.dataset.kx||e.target.dataset.ku))return;const L=[...document.querySelectorAll('[data-kx],[data-ku]')]")
    # storico del titolare
    v=one(v,"[].concat(D.rows,D.signs,D.opens).map(x=>x.day)","[].concat(D.rows,D.signs,D.opens,D.uall).map(x=>x.day)")
    v=one(v,"r=D.rows.filter(x=>x.day===d);return","r=D.rows.filter(x=>x.day===d),pv=D.rows.find(x=>x.day<d),us=D.uall.filter(x=>x.day===d&&!x.x).reverse(),ux=D.uall.filter(x=>x.day===d&&x.x);return")
    v=one(v,"kxE(o.fl)+' · '+at(o)+'</small>':'')+'</div>'","kxE(o.fl)+' · '+at(o)+(pv?' · '+kxLd(o.fl,pv.nf):'')+'</small>':'')+ux.map(x=>'<small>✕ '+KY.rm+': '+esc(x.n)+' '+kxE(x.a)+' · '+esc(x.xw||KT.own)+' '+ordHm(x.x)+'</small>').join('')+'</div>'+(!r.length&&us.length?'<div class=\"kx-c\">'+us.map(kuLine).join('')+'</div>':'')")
    # guida
    G=[('Quelqu’un s’est payé dans le tiroir ? Écrivez <b>son nom et le montant</b>.','Vérifiez les <b>sorties du tiroir</b> : tout ce qui a été pris ce soir doit y être.'),
       ('"Écrivez ce <b>code en majuscules</b> sur l’enveloppe.","Mettez dedans la somme indiquée. Le fond reste dans le tiroir. Fermez l’enveloppe et mettez-la dans le coffre.","Le compte est déjà parti chez le titulaire."','"Écrivez le <b>fond pour demain</b> : ce que vous laissez dans le tiroir. Le reste va dans l’enveloppe.","Touchez <b>Enregistrer</b>, puis écrivez le <b>code affiché</b> sur l’enveloppe.","Fermez-la et mettez-la dans le coffre. Le compte est déjà parti chez le titulaire."'),
       ('Écrivez la raison, simplement : « eau achetée 12 € ».","Touchez <b>Enregistrer</b>."','Écrivez la raison, simplement : « rendu 2 € de trop ».","Touchez <b>Continuer</b>."')]
    for a,b in G:
        v,n=re.subn(re.escape(a).replace('\\ ','[ \u00a0\u202f]'),lambda m:_nb2(b),v);assert n==1,(n,a[:60])
    v=one(v,'["billets","La fin de la soirée · 1 sur 5"','["sortie","Pendant le service","De l’argent sort du tiroir",["Service, <b>Caisse</b>. Touchez <b>Achat</b>, <b>Livreur</b> ou <b>Paie</b>, au moment même.","Un achat : le magasin, le montant, pour quoi, et la <b>photo du ticket</b>.","Un livreur : son prénom et le nombre de livraisons. Le montant se propose tout seul."],920],["billets","La fin de la soirée · 1 sur 5"')
    # le due foto della guida che mostravano la schermata di prima, più quella nuova
    for a in ('terminal','resultat','enveloppe'):v=one(v,'["%s",'%a,'["%s2",'%a)
    v=re.sub(r'(\["(?:terminal2|resultat2|enveloppe2)",.*?\],)\d+\]',lambda m:m.group(1)+'920]',v)
    return v
CSS=r"""
/* Uscite dal cassetto e fondo per domani */
.ku-t{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:0 0 9px}.ku-t button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:66px;padding:6px 4px;border-radius:14px;border:1.5px solid var(--k);background:#0d1118;color:#fff;font:700 .98rem Inter,system-ui,sans-serif;box-shadow:0 0 12px -5px var(--k);cursor:pointer}.ku-t i{font-style:normal;font-size:1.3rem;line-height:1}.ku-t [aria-expanded=true]{background:color-mix(in srgb,var(--k) 26%,#0d1118)}.ku-s{--k:#22d3ee}.ku-d_,.ku-t .ku-d{--k:#8b7bff}.ku-p{--k:#2ee59d}
.ku-n{display:flex;gap:7px;overflow-x:auto;margin:0 0 9px;padding:1px;scrollbar-width:none}.ku-n::-webkit-scrollbar{display:none}.ku-n button{flex:0 0 auto;min-height:44px;padding:0 13px;border-radius:999px;border:1.5px solid #2a3240;background:#10151d;color:#fff;font:600 .94rem Inter,system-ui,sans-serif}.ku-m{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:7px;margin:0 0 9px}.ku-m button{min-height:44px;padding:0 2px;border-radius:12px;border:1.5px solid #2a3240;background:#10151d;color:#fff;font:700 .94rem Inter,system-ui,sans-serif;white-space:nowrap}.ku-m [aria-pressed=true],.ku-n [aria-pressed=true]{border-color:#22d3ee;background:#0b2b33}
.ku-g{display:grid;grid-template-columns:minmax(0,1fr) 116px;gap:9px;margin:0 0 9px}.ku-g.ku-1{grid-template-columns:1fr}.ku-g.ku-2{grid-template-columns:minmax(0,1fr) 84px}.kx-f .ku-g label{display:block;margin:0;min-width:0}.ku-g span{display:block;margin:0 0 4px;color:#aab3bf;font-size:.84rem}.kx-f .ku-g input{width:100%;margin:0;min-width:0;height:48px;padding:0 11px;font-size:17px}.kx-f .ku-g input[inputmode=decimal],.kx-f .ku-g input[inputmode=numeric]{font-weight:700;font-variant-numeric:tabular-nums}
.of-f .ku-ph{position:relative;display:flex;align-items:center;justify-content:center;gap:9px;min-height:50px;margin:0 0 9px;border-radius:13px;border:1.5px dashed #22d3ee;color:#fff;font-weight:700;cursor:pointer;overflow:hidden}.of-f .ku-ph.ok{border:1.5px solid #18a957;background:rgba(24,169,87,.12)}.ku-ph img{width:38px;height:38px;object-fit:cover;border-radius:8px}.of-f .ku-ph input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}
.ku-l{margin:0 0 9px}.ku-l .kx-z{margin:0 0 8px}.ku-l .kx-e{padding:6px 3px}.ku-r{margin:0 0 7px;border-radius:13px;border:1px solid #2a3240;background:#0d1118;overflow:hidden}.ku-r.ok{border-color:#18a957;background:rgba(24,169,87,.12)}.ku-r>button{display:grid;grid-template-columns:28px minmax(0,1fr) auto;align-items:center;gap:9px;width:100%;min-height:54px;padding:6px 12px;border:0;background:none;color:#fff;text-align:left;font:500 1rem Inter,system-ui,sans-serif;cursor:pointer}.ku-r i{font-style:normal;font-size:1.2rem;text-align:center}.ku-r b{display:block;overflow-wrap:anywhere}.ku-r span small{color:#aab3bf;font-size:.84rem;overflow-wrap:anywhere}.ku-r em{font-style:normal;font-weight:800;font-variant-numeric:tabular-nums;white-space:nowrap}
.ku-d>small{display:block;color:#aab3bf;font-size:.84rem}.ku-r .ku-d{padding:0 12px 11px}.ku-r .ku-d .b{margin:9px 0 0;min-height:46px;width:100%}.ku-im{display:block;max-width:100%;max-height:62vh;margin:7px auto;border-radius:10px;object-fit:contain}
.kx-c .ku-k{align-items:center}.ku-k span{min-width:0;margin-right:auto;overflow-wrap:anywhere}.ku-k small{color:#aab3bf}.ku-k button{flex:0 0 auto;width:46px;min-height:44px;margin:-4px 0;border-radius:11px;border:1px solid #22d3ee;background:#0b2b33;font-size:1.1rem;cursor:pointer}
.ku-go{display:grid;grid-template-columns:minmax(0,1fr) auto auto;align-items:center;gap:9px;width:100%;min-height:52px;margin:8px 0;padding:7px 12px;border-radius:13px;border:1.5px solid #22d3ee;background:#0b1a20;color:#fff;text-align:left;font:600 .98rem Inter,system-ui,sans-serif;cursor:pointer}.ku-go small{display:block;color:#aab3bf;font-weight:500;font-size:.82rem;overflow-wrap:anywhere}.ku-go b{font-variant-numeric:tabular-nums}.ku-go i{font-style:normal;color:#7fe0f2;font-size:1.3rem}
.ku-b{padding:9px 12px}.ku-b strong{margin:3px 0 0}.kx-f .kx-z+.kx-i{margin-top:10px}.ku-lf{color:#7fe0f2}
@media(max-height:620px){.ku-t button{min-height:52px;flex-direction:row;gap:6px;font-size:.9rem}.ku-t i{font-size:1.05rem}.ku-g{margin-bottom:6px}.kx-f .ku-g input{height:44px}.of-f .ku-ph{min-height:44px;margin-bottom:6px}.ku-n{margin-bottom:6px}.ku-b strong{font-size:1.7rem;margin:0}.ku-b{padding:5px 12px;margin-bottom:6px}.ku-m{margin-bottom:6px}.kx-f .kx-z+.kx-i{margin-top:6px}.ku-g span{margin-bottom:1px}}
"""
def srv(s):
    s=server(s)
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l),ensure_ascii=False)+s[i+n:]
    # lo stile vive dentro una stringa della pagina: vecchio blocco «paghe» via, nuovo dentro
    a=s.index("\\n.kx-u{");e=s.index("\\n.fm-c.ko{",a);s=s[:a]+json.dumps(CSS.replace('.ku-d_,',''),ensure_ascii=False)[1:-1].rstrip('\\n')+s[e:]
    s=one(s,"{.kx-u{margin:5px 0;padding:6px 8px}.kx-u>b{margin-bottom:4px;font-size:.84rem}.kx-u>div{margin-bottom:5px}.kx-f .kx-u input{height:44px}.kx-y{","{.kx-y{")
    s=one(s,"\\n@media(max-width:359px){.kx-u>div{grid-template-columns:minmax(0,1fr) 78px}.kx-f .kx-u input{font-size:15px;padding:0 7px}}","")
    assert '.kx-u' not in s and 'kxWs' not in s and 'kxPay=' not in s
    return s
if __name__=='__main__':open(sys.argv[2],'w').write(srv(open(sys.argv[1]).read()))

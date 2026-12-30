# Tiramisù di ogni giorno con la copertina (30/12/2026). Uso: build_c5.py src dst. Base wk313 o wk313t.
# Il direttore artistico mette in KV «ciro_in_<codice>» una scheda {"uso":"tiramisu","video":…,"copertina":…,"ia":true}: video e copertina arrivano in archivio
# e si fermano lì. Nell'Office, Tiramisù, Maurizio li vede e tocca «Usa»: da quel momento valgono per ogni post del tiramisù non ancora partito.
# Instagram riceve cover_url; Facebook pubblica come oggi (/videos) e la copertina si mette dopo l'uscita con soc_job «cop», la strada già provata sui reel usciti.
import sys,json
src,dst=sys.argv[1:3];s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
J=lambda x:json.dumps(x,ensure_ascii=False)[1:-1]
def o(a,b,n=2): r(J(a),J(b),n)
# scheda
r("if(!N.length||N.some(n=>!['fb','ig'].includes(n))","if(c.uso==='tiramisu')return c.ia!==undefined&&typeof c.ia!=='boolean'?'ia: true o false':'';if(c.uso!==undefined)return 'uso: solo \"tiramisu\", oppure toglilo';\n  if(!N.length||N.some(n=>!['fb','ig'].includes(n))")
r("card=JSON.stringify({video:c.video,","card=c.uso==='tiramisu'?JSON.stringify({uso:'tiramisu',video:c.video,copertina:c.copertina,ia:c.ia===true}):JSON.stringify({video:c.video,")
r("async function ciPost(env,tt,o){const c=JSON.parse(o.card),D=env.DB,","""/* Video per il post del tiramisù: arriva, si controlla e aspetta il tocco. Non crea nessun post. */
async function ciTira(env,o){const i=await mp4Info(env,o.vid,o.b);if(!socReel(i)){const e='serve un video verticale da 3 a 90 secondi, almeno 540×960'+(i?': questo è '+Math.round(i.d)+' s, '+Math.round(i.w)+'×'+Math.round(i.h):'');await env.DB.prepare("UPDATE soc_in SET st='err',err=?2 WHERE id=?1").bind(o.id,e).run();return ciOut(env,o.id,{stato:'rifiutato',motivo:e});}
 await env.DB.prepare("UPDATE soc_in SET st='ready',err=NULL WHERE id=?1 AND vid=?2").bind(o.id,o.vid).run();return ciOut(env,o.id,{stato:'fermo',nota:'aspetta il tocco di Maurizio nell’Office, Tiramisù',secondi:Math.round(i.d),misure:Math.round(i.w)+'×'+Math.round(i.h)});}
async function ciPost(env,tt,o){const c=JSON.parse(o.card);if(c.uso==='tiramisu')return ciTira(env,o);const D=env.DB,""")
# post di ogni giorno
r("INSERT OR IGNORE INTO soc_post(code,test,kind,day,at,text,media,mt,stop,cts) VALUES(?1,?2,'tira',?3,?4,'',?5,?6,0,?7)\").bind(code,tt,day,at,cfg.tira.media,cfg.tira.mt,now)","INSERT OR IGNORE INTO soc_post(code,test,kind,day,at,text,media,mt,stop,cts,cover) VALUES(?1,?2,'tira',?3,?4,'',?5,?6,0,?7,?8)\").bind(code,tt,day,at,cfg.tira.media,cfg.tira.mt,now,cfg.tira.cover||null)")
r("UPDATE soc_post SET at=?2,media=?3,mt=?4 WHERE code=?1 AND text=''","UPDATE soc_post SET at=?2,media=?3,mt=?4,cover=?5 WHERE code=?1 AND text=''")
r(".bind(code,at,cfg.tira.media,cfg.tira.mt).run();break;",".bind(code,at,cfg.tira.media,cfg.tira.mt,cfg.tira.cover||null).run();break;")
# Facebook: copertina 5 minuti dopo l'uscita; se non riesce, si legge accanto al post
r("if(r.j&&(r.j.post_id||r.j.id)){const e=String(r.j.post_id||r.j.id);return socSet(","if(r.j&&(r.j.post_id||r.j.id)){const e=String(r.j.post_id||r.j.id);if(p.kind==='tira'&&p.cover&&p.mt==='video/mp4'&&r.j.id)await env.DB.prepare(\"INSERT OR IGNORE INTO soc_job(id,test,kind,vid,img,ok,nx,ts) SELECT 'cop-'||?1,?2,'cop',?3,json_extract(card,'$.copertina'),'Maurizio, dall’Office',?4,?5 FROM soc_in WHERE cov=?6\").bind(p.code,tt,String(r.j.id),now+3e5,now,p.cover).run();return socSet(")
r("ko=m=>fine(j,j.try<3&&!/^!/.test(m)?'wait':'err',{err:m.replace(/^!/,''),nx:Date.now()+6e4});","ko=async m=>{const b=j.try<3&&!/^!/.test(m),e=m.replace(/^!/,'');await fine(j,b?'wait':'err',{err:e,nx:Date.now()+6e4});if(!b&&j.kind==='cop')await D.prepare(\"UPDATE soc_out SET err=?2 WHERE net='fb' AND st='done' AND ext=?1\").bind(j.vid,'Uscito, ma Facebook non ha preso la copertina: '+e).run();};")
# Office
r(".so-k2 figcaption{",".so-tv .so-k2 video,.so-tv .so-k2 img{height:clamp(110px,calc(100vh - 492px),330px)}.so-k2 figcaption{",s.count(".so-k2 figcaption{"))
r("T.media=b.media;T.mt=m.t;}","T.media=b.media;T.mt=m.t;T.cover='';}")
r(" else if(op==='yes'){",""" else if(op==='tiv'){const c=await env.DB.prepare("SELECT * FROM soc_in WHERE id=?1 AND vid=?2 AND test=?3 AND st='ready' AND json_extract(card,'$.uso')='tiramisu'").bind(String(b.id||''),String(b.vid||''),tt).first();if(!c)return no('chg');if(b.v===true){if(!await med(c.vid)||!await med(c.cov))return no('media');Object.assign(cfg.tira,{media:c.vid,mt:'video/mp4',cover:c.cov});await socPut(env,tt,cfg);if(cfg.tira.on)await socDaily(env,tt,cfg);await env.DB.prepare("INSERT INTO soc_log(ts,code,chi,cosa) SELECT ?1,code,'office','media,cover' FROM soc_post WHERE test=?2 AND kind='tira' AND at>?1 AND media=?3").bind(now,tt,c.vid).run();}
   await env.DB.prepare('UPDATE soc_in SET st=?2 WHERE id=?1').bind(c.id,b.v===true?'used':'no').run();await ciOut(env,c.id,{stato:b.v===true?'approvato':'scartato'});}
 else if(op==='yes'){""")
r("let W=null,pv='',we='';const td=pzDay(),","const TV=await env.DB.prepare(\"SELECT id,vid,cov FROM soc_in WHERE test=?1 AND st='ready' AND json_extract(card,'$.uso')='tiramisu' ORDER BY ts DESC LIMIT 1\").bind(tt).first();let W=null,pv='',we='';const td=pzDay(),")
r("ciro:CI,posts:","ciro:CI,tv:TV||null,posts:")
r(J('"cT": "da approvare",'),J('"cT": "da approvare", "tvT": "nuovo video del tiramisù", "tvP": "Ogni giorno alle {h}, da {d}", "tvG": "Usa questo",'))
r(J('"cT": "à approuver",'),J('"cT": "à approuver", "tvT": "nouvelle vidéo du tiramisù", "tvP": "Chaque jour à {h}, dès {d}", "tvG": "Utiliser",'))
o("function tira(){const t=D.tira,W=D.win;return '<div class=\"card so-c\"><div class=\"so-g\">'+pic(t.media,t.mt,'so-big')","""/* Video nuovo per il tiramisù: si vede con la sua copertina, vale solo dopo «Usa questo». */
function tnew(){const v=D.tv;if(!v)return '';const x=' data-c="'+esc(v.id)+'" data-f="'+esc(v.vid)+'"';return '<article class="so-k so-tv"><b>🎬 Ciro · '+T.tvT+'</b><div class="so-k2"><figure><video src="'+src(v.vid,'video/mp4')+'" poster="'+src(v.cov,'')+'" controls playsinline preload="none"></video><figcaption>'+T.cVid+'</figcaption></figure><figure><img src="'+src(v.cov,'')+'" alt=""><figcaption>'+T.cCov+'</figcaption></figure></div><p class="so-kw">🗓 '+esc(T.tvP.replace('{d}',dn(D.next)).replace('{h}',D.tira.h))+'</p><div class="so-r">'+btn('tvn',OP===v.id?T.cSure:T.cNo,'bk',x)+btn('tvy','✅ '+T.tvG,'bg big',x)+'</div></article>';}
function tira(){const t=D.tira,W=D.win;return tnew()+'<div class="card so-c"><div class="so-g">'+pic(t.cover||t.media,t.cover?'':t.mt,'so-big')""")
o("['t','🍰',T.tira,D.tira.on?'✓':'']","['t','🍰',T.tira,(D.tv?'🎬1 ':'')+(D.tira.on?'✓':'')]")
o("if(a!=='leave'&&a!=='kno')OP='';","if(a!=='leave'&&a!=='kno'&&a!=='tvn')OP='';")
o(" else if(a==='ton')"," else if(a==='tvy')call({op:'tiv',id:c,vid:b.dataset.f,v:true});else if(a==='tvn'){if(OP!==c){OP=c;draw();}else{OP='';call({op:'tiv',id:c,vid:b.dataset.f,v:false});}}\n else if(a==='ton')")
open(dst,'w',newline='',encoding='utf8').write(s)

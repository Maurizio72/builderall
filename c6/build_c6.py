# Accanto a «Facebook ✓ uscito» e «Instagram ✓ uscito»: la copertina è quella approvata o no (ispettore, 30/12/2026). COSTRUTTORE UNICO.
# Uso: build_c6.py src dst. Base: wk313-tira o wk313t-tira (COSTRUTTORE 4), o versioni più nuove.
# soc_out.cop: id della copertina presa dal canale · «ok» = messa dopo l'uscita con un lavoro approvato · «j» = arriva tra poco · «!» = rifiutata · «-» = nessuna mandata, l'ha scelta il canale.
import sys,json
src,dst=sys.argv[1:3];s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
J=lambda x:json.dumps(x,ensure_ascii=False)[1:-1]
def o(a,b,n=2): r(J(a),J(b),n)
r("await env.DB.prepare(SOC_TRG).run();","""if(!await env.DB.prepare("SELECT 1 AS n FROM pragma_table_info('soc_out') WHERE name='cop'").first())try{await env.DB.prepare('ALTER TABLE soc_out ADD COLUMN cop TEXT').run();await env.DB.prepare("UPDATE soc_out SET cop=CASE WHEN net='fb' AND ext IN (SELECT vid FROM soc_job WHERE kind='cop' AND st='done') THEN 'ok' ELSE '-' END WHERE st='done'").run();}catch(e){if(!/duplicate column/i.test(String(e)))throw e;}await env.DB.prepare(SOC_TRG).run();""")
r("const socSet=(env,o,st,x)=>","const socCop=(env,o,v)=>env.DB.prepare('UPDATE soc_out SET cop=?3 WHERE code=?1 AND net=?2').bind(o.code,o.net,v).run();\nconst socSet=(env,o,st,x)=>")
# Instagram: la copertina parte insieme al video; se Instagram prende il contenitore, ha preso anche quella
r("if(r.j&&r.j.id){await socSet(env,o,'prep',{cont:String(r.j.id),nx:p.mt==='video/mp4'?now+6e4:0});if(p.mt==='video/mp4')return;","if(r.j&&r.j.id){await socSet(env,o,'prep',{cont:String(r.j.id),nx:p.mt==='video/mp4'?now+6e4:0});if(p.mt==='video/mp4')return socCop(env,o,p.cover||'-');")
# Facebook: reel (prima di uscire) e video del tiramisù (dopo l'uscita)
r("const w=p.cover?await socCov(env,tok,id,p.cover):'';","const w=p.cover?await socCov(env,tok,id,p.cover):'';await socCop(env,o,w?'!':p.cover||'-');")
r("return socSet(env,o,'done',{ext:e,url:'https://www.facebook.com/'+e});}return r.err?socKo(env,o,'wait',r):socSet(env,o,'check',{nx:now+6e4,","if(p.mt==='video/mp4')await socCop(env,o,p.kind==='tira'&&p.cover&&r.j.id?'j':'-');return socSet(env,o,'done',{ext:e,url:'https://www.facebook.com/'+e});}if(p.mt==='video/mp4')await socCop(env,o,'-');return r.err?socKo(env,o,'wait',r):socSet(env,o,'check',{nx:now+6e4,")
r("UPDATE soc_out SET err=?2 WHERE net='fb' AND st='done' AND ext=?1","UPDATE soc_out SET err=?2,cop='!' WHERE net='fb' AND st='done' AND ext=?1")
r("quante:T.length,lette:!!v.j,img:id})});","quante:T.length,lette:!!v.j,img:id})});await D.prepare(\"UPDATE soc_out SET cop='ok',err=NULL WHERE net='fb' AND st='done' AND ext=?1\").bind(j.vid).run();")
r("SELECT code,net,st,url,err,nx,ts FROM soc_out","SELECT code,net,st,url,err,nx,ts,cop FROM soc_out")
# Office
o("p.out.map(ST).join('')","p.out.map(x=>ST(x,p)).join('')",s.count(J("p.out.map(ST).join('')")))
o("const ST=o=>{const s=T.st[o.st]||o.st;","const CP=(o,p)=>{if(!p||o.st!=='done'||p.mt!=='video/mp4')return '';const c=o.cop,y=c==='ok'||!!c&&c===p.cover,n=o.net==='fb'?'Facebook':'Instagram';return '<em class=\"so-cp '+(y?'y':c==='j'?'':'x')+'\">🖼 '+esc(y?T.cpY:c==='j'?T.cpJ:c==='!'?T.cpN:p.cover&&c&&c!=='-'?T.cpO:T.cpA.replace('{n}',n))+'</em>';};\nconst ST=(o,p)=>{const s=T.st[o.st]||o.st;")
o("T.see+' ›</a>':'')+'</span>';};","T.see+' ›</a>':'')+CP(o,p)+'</span>';};")
r(J('"cT": "da approvare",'),J('"cT": "da approvare", "cpY": "✓ copertina approvata", "cpN": "✗ copertina rifiutata: non è quella approvata", "cpJ": "copertina in arrivo, pochi minuti", "cpO": "✗ copertina di prima, non quella nuova", "cpA": "✗ copertina non approvata: l’ha scelta {n}",'))
r(J('"cT": "à approuver",'),J('"cT": "à approuver", "cpY": "✓ couverture approuvée", "cpN": "✗ couverture refusée : ce n’est pas celle approuvée", "cpJ": "couverture en route, quelques minutes", "cpO": "✗ ancienne couverture, pas la nouvelle", "cpA": "✗ couverture non approuvée : choisie par {n}",'))
r(".so-lg{display:block;",".so-cp{display:block;font-style:normal;font-size:.8rem;font-weight:700;line-height:1.3;color:#9aa4b2}.so-cp.y{color:#5fe3a1}.so-cp.x{color:#ffb4b9}.so-lg{display:block;")
open(dst,'w',newline='',encoding='utf8').write(s)

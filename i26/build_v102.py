# Pagina «Ordine inviato» in una sola videata, stile Cassa veloce (27/12/2026 20:36)
import json
R='/home/claude/rosso-media/wk/';B='/home/claude/rosso-local/bench/'
c=open(R+'wk208.js').read()
def r(a,b,n=1):
    global c
    assert c.count(a)==n,(c.count(a),a[:90]); c=c.replace(a,b)
r("x.classList.toggle('v3ck4',CS==='check');","x.classList.toggle('v3ck4',CS==='check');x.classList.toggle('v3dn',CS==='done');")
# totale grande in cima all'elenco
r("""var sum='<div class="v3rv">'+(LAST.items||[])""","""var sum='<div class="v3tt"><div class="n"><small>'+esc(d.tot)+'</small><b>'+eur(LAST.tot||0)+' €</b></div><div class="v3rv">'+(LAST.items||[])""")
r("""+'<div class="g"><span>'+esc(d.tot)+'</span><b>'+eur(LAST.tot||0)+' €</b></div></div>';var h='';""","""+'</div></div>';var h='';""")
# stato: icona accanto al titolo, detto una volta sola
r("""+pzh+h+(LAST.pts?""","""+'<div class="v3dh '+s+'">'+h+'</div>'+sum+pzh+(LAST.pts?""")
r("""+esc((LAST.aut?rwC().au:d.rwDone).replace('{e}',eur(LAST.pts)+' €'))+'<i class="v3ld" aria-hidden="true"></i>'+(LAST.jn?'<br><small>'+esc(rwC().jd)+'</small>':'')+'</p>':'')""","""+(LAST.aut?'':'<span>'+esc(LAST.jn?rwC().jd:d.rwDone.replace('{e}',eur(LAST.pts)+' €'))+'</span>')+'</p>':'')""")
r("""+'<div class="v3sb2"><b id="v3ost">'+esc(d.st[s]||s)+'</b></div>'+sum+'<a class="v3b wa\"""","""+'<a class="v3b wa\"""")
# 27/12 20:37-20:39 Maurizio: WhatsApp che lampeggia, poi le indicazioni; al ritorno la pagina dell'ordine resta
r("""+'<a class="v3b wa" href="'+LAST.wa+'" target="_blank" rel="noopener" data-c="wa_order">'+esc(d.wa)+'</a><small>'+esc(d.waS)+'</small></div>""","""+'</div>""")
r("""<div class="bf one"><button type="button" class="v3b" id="v3newo">""","""<div class="bf one">'+(s==='refused'||s==='cancelled'?'':'<div class="v3go"><a class="v3b wa'+(LAST.wo?'':' bl')+'" href="'+LAST.wa+'" target="_blank" rel="noopener" data-c="wa_order">'+esc(d.wa)+'</a>'+(LAST.mode==='pickup'?'<a class="v3b dir'+(LAST.wo?' bl':'')+'" href="'+MAPS+'" target="_blank" rel="noopener" data-c="maps_order">📍 '+esc({it:'Indicazioni per la pizzeria',fr:'Itinéraire vers la pizzeria',en:'Directions to the pizzeria',nl:'Route naar de pizzeria'}[L()]||'Itinéraire vers la pizzeria')+'</a>':'')+'</div>')+'<button type="button" class="v3b" id="v3newo">""")
r("function cAdd(id,d){","function cAdd(id,d){if(d>0&&CS==='done')CS='cart';")
r("if(LAST){LAST=null;try{localStorage.removeItem('rosso_last');}catch(_){}}\n","""/* L'ordine in corso si ritrova per tre ore, anche se il telefono ha chiuso la pagina mentre si era su WhatsApp. */
function lastSave(){try{localStorage.setItem('rosso_last',JSON.stringify(LAST));}catch(_){}}
if(LAST){var lOk=LAST.id&&LAST.k&&Date.now()-LAST.ts<108e5&&['done','refused','cancelled'].indexOf(LAST.st)<0&&!Object.keys(CART).length,lWa=false;try{lWa=!!sessionStorage.getItem('rosso_reset');}catch(_){}
 if(lOk){if(lWa)LAST.wo=1;LAST.party=1;lastSave();CS='done';if(lWa||/^#?\\/?$/.test(location.hash))location.hash='#/carrello';stPoll();}else{LAST=null;try{localStorage.removeItem('rosso_last');}catch(_){}}}
""")
r("CART={};localStorage.setItem('rosso_cart','{}');if(/carrello/.test(location.hash))location.hash='#/menu';}}catch(_){}","CART={};localStorage.setItem('rosso_cart','{}');}}catch(_){}")
r("if(e.persisted&&(f||WAOUT))resetAll();});","if(e.persisted&&(f||WAOUT))waBack();});")
r("function resetAll(){coEnd();","/* Tornato da WhatsApp: resta la pagina dell'ordine, con le indicazioni in evidenza. */\nfunction waBack(){WAOUT=false;if(!LAST)return;LAST.wo=1;lastSave();CS='done';if(CUR==='carrello')renderDone();else go3('carrello');}\nfunction resetAll(){coEnd();")
r("setTimeout(resetAll,400);}});","setTimeout(waBack,400);}});")
css=r"""
.v3dn .v3ok{padding:6px 14px 6px;gap:8px;display:flex;flex-direction:column;align-items:stretch;width:100%;max-width:640px;margin:0 auto;box-sizing:border-box}.v3dn .v3ok>*{flex:none;margin:0}
.v3dh{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:12px;row-gap:0;align-items:center;text-align:left;padding:10px 12px;border-radius:18px;border:1px solid #2a3240;background:#171c26}.v3dh.pending,.v3dh.proposed{border-color:#fb923c;box-shadow:0 0 16px rgba(251,146,60,.22)}.v3dh.confirmed,.v3dh.preparing,.v3dh.ready,.v3dh.delivering,.v3dh.done{border-color:#2ee59d;box-shadow:0 0 16px rgba(46,229,157,.22)}.v3dh.refused,.v3dh.cancelled{border-color:#ff3b44}
.v3dn .v3dh .ck{grid-row:1/5;width:52px;height:52px;margin:0;font-size:1.6rem;align-self:center}.v3dn .v3dh h2{grid-column:2;margin:0!important;font:800 1.2rem/1.2 Inter,sans-serif!important;letter-spacing:-.01em;color:#fff;text-align:left!important}.v3dn .v3dh p{grid-column:2;margin:0;font-size:.84rem;line-height:1.3;text-align:left}.v3dn .v3dh .big{font-size:1rem}.v3dn .v3dh .two{grid-column:1/-1;margin-top:5px}
.v3dn .v3ok>.v3tt{flex:0 1 auto!important}.v3dn .v3tt .v3rv{display:flex;flex-direction:column;gap:3px;flex:0 1 auto;min-height:20px;max-height:120px;overflow-y:auto;padding:0;border:0;background:none;border-radius:0;margin:0;width:100%}.v3dn .v3tt .v3rv>div{display:flex;justify-content:space-between;gap:12px;width:100%;flex:none;text-align:left;font-size:.86rem;line-height:1.3}
.v3dn .v3rwd{padding:8px 12px;font-size:12.5px;line-height:1.3}.v3dn .v3rwd b{display:block;font-size:.95rem}.v3dn .v3rwd span{color:#cfd5db;font-weight:500}
.v3dn .v3win,.v3dn .v3lose{padding:8px 12px!important;gap:2px}.v3dn .v3win b,.v3dn .v3lose b{font-size:1rem}.v3dn .v3af{display:block;padding:0;border:0;background:none;font-size:.86rem}.v3dn .v3dh.proposed~:is(.v3rwd,.v3af,#v3bnd,.v3lose){display:none}.v3dn .v3af span{display:none}.v3dn .v3bnd{margin:0}
.v3dn .v3go{display:grid;gap:8px;width:100%}.v3dn .v3go .v3b{display:flex;align-items:center;justify-content:center;width:100%;min-height:52px;margin:0;padding:0 10px;font-size:1rem;font-weight:800;text-align:center;box-sizing:border-box;line-height:1.15}.v3dn .v3go .dir{background:#1d4ed8;border-color:#4d92ff;color:#fff}.v3dn .v3go .bl{animation:v3bl 1.1s ease-in-out infinite}.v3dn .v3go .wa{--b:46,229,157}.v3dn .v3go .dir{--b:77,146,255}@keyframes v3bl{0%,100%{box-shadow:0 0 0 0 rgba(var(--b),0);filter:brightness(1)}50%{box-shadow:0 0 0 4px rgba(var(--b),.85),0 0 30px rgba(var(--b),.9);filter:brightness(1.35)}}@media(prefers-reduced-motion:reduce){.v3dn .v3go .bl{animation:none;box-shadow:0 0 0 4px rgba(var(--b),.85)}}.v3dn .v3bnd>span:not(.ok){display:none}.v3dn .v3bnd>button{flex:1}.v3dn .v3lose small{display:none}.v3dn .bf.one{display:grid;grid-template-columns:minmax(0,1fr);gap:7px;padding-top:6px}.v3dn .bf #v3newo{min-height:40px;height:40px;padding-top:0;padding-bottom:0;font-size:.9rem}@media(min-width:800px){.v3dn .bf.one{max-width:640px;margin:0 auto;width:100%;box-sizing:border-box}.v3dn .v3go:has(.dir){grid-template-columns:1fr 1fr}}
@media(max-width:799px) and (max-height:700px){.v3dn .v3ok{gap:5px;padding:3px 12px}.v3dn .v3dh{padding:6px 10px}.v3dn .v3dh .ck{width:42px;height:42px;font-size:1.3rem}.v3dn .v3dh h2{font-size:1.05rem!important}.v3dn .v3dh p{font-size:12px;line-height:1.22}.v3dn .v3tt{min-height:66px;padding:5px 12px 6px;gap:2px}.v3dn .v3tt .n b{font-size:2rem}.v3dn .v3rwd{padding:5px 10px;font-size:11.5px;line-height:1.22}.v3dn .v3go{gap:6px}.v3dn .v3go:has(.dir){grid-template-columns:1fr 1fr}.v3dn .v3go .v3b{min-height:46px;font-size:13px}.v3dn .bf .v3b{min-height:40px;height:40px;padding-top:0;padding-bottom:0}}
@media(min-width:800px) and (max-height:620px){.v3dn .v3ok{display:grid;grid-template-columns:1fr 1fr;max-width:1040px;gap:6px 14px;align-items:start}}
"""
c=c.rstrip()+"\n/* Ordine inviato in una videata (27/12/2026). */\n(function(){var s=document.createElement('style');s.id='v3dnc';s.textContent="+json.dumps(css)+";document.head.appendChild(s);})();\n"
import re
c=re.sub(r"\.v3ld(?:::after)?\{[^}]*\}","",c);c=re.sub(r"@keyframes v3ld\{(?:[^{}]*\{[^}]*\})*\}","",c);c=re.sub(r"\.v3sb2(?: b| span)?\{[^}]*\}","",c)
assert 'v3sb2' not in c,c[c.index('v3sb2')-80:][:200]
print('v3ld' in c)
open(R+'wk209.js','w').write(c);open(B+'v3.chiaro.js','w').write(c)

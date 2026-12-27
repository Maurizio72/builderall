# Verifica in stile Cassa veloce (Maurizio, 27/12/2026 19:12): totale grande in alto con i punti, dati, clausole, invio.
import json,re
R='/home/claude/rosso-media/wk/';B='/home/claude/rosso-local/bench/'
c=open(R+'wk207.js').read()
def r(a,b,n=1):
    global c
    assert c.count(a)==n,(c.count(a),a[:90]); c=c.replace(a,b)
# totale, prodotti e punti in un solo riquadro
r("""+'<div class="v3rv">'+ids.map(function(id){var c=cItem(id);return '<div><span>'+CART[id]""","""+'<div class="v3tt"><div class="n"><small>'+esc(d.tot)+'</small><b id="v3ttn">'+eur(T.tot)+' €</b></div><div class="v3rv">'+ids.map(function(id){var c=cItem(id);return '<div><span>'+CART[id]""")
r("""+'<div class="g"><span>'+esc(d.tot)+'</span><b>'+eur(T.tot)+' €</b></div></div><div class="v3rw up" id="v3up" hidden></div><div id="v3bnd"></div>'+
  '<div class="v3rv k">""","""+'</div><div class="v3ub" id="v3up" hidden></div></div><div id="v3bnd"></div>'+
  '<div class="v3rv k">""")
r("""</div><div class="v3dub" id="v3dub"></div>'+""","""</div>'+""")
i=c.index("/* barra fissa: quanto si paga adesso");j=c.index("function upTap(){",i)
c=c[:i]+"""/* Il totale grande e un solo bottone per i punti, nello stesso riquadro. */
function tbPaint(){var b=$3('v3ttn');if(b)b.textContent=eur(totals().tot)+' €';}
function upPaint(){tbPaint();rwPaint();var b=$3('v3up');if(!b)return;var t=upC(),e=meEur(UP.max/100),low=!UP.need&&!UP.max&&UP.min>Math.round(totals().sub*100);b.hidden=!(UP.need||UP.max>0||low);if(b.hidden)return;
 b.innerHTML=low?'<p>⭐ '+esc(t.min.replace('{m}',eur(UP.min/100)))+'</p>':(UP.need?'<p class="nd">'+esc(t.needS)+'</p>':'')+'<button type="button" id="v3upb" class="'+(UPO?'on':'')+'" aria-pressed="'+UPO+'"><span>'+(UPO?'✓ '+esc(t.row)+' −'+esc(e):'⭐ '+esc(t.t))+'</span><b>'+(UP.need?'›':UPO?esc(t.o):'−'+esc(e))+'</b></button>';}
"""+c[j:]
r("if(t.closest('#v3upb')||t.closest('#v3dubb')){","if(t.closest('#v3upb')){")
c=re.sub(r"\.v3dub[^{}]*\{[^}]*\}","",c);c=re.sub(r"\.v3ck4 \.v3dub[^{}]*\{[^}]*\}","",c);c=re.sub(r"\.v3rw\.up[^{}]*\{[^}]*\}","",c);c=c.replace(".v3ck4 .v3rv .g{display:none}","")
c=re.sub(r"\.v3ck4 (?=\.v3ck4|@|\\n|})","",c)
r("""+(T.use?'<div class="us"><span>⭐ '+esc(upC().row)+'</span><b>−'+eur(T.use/100)+' €</b></div>':'')""",'')
c=re.sub(r"\.v3rv \.us b,\.v3rv \.us span\{[^}]*\}","",c)
# chi è già iscritto: una riga sola
r("""(PTS?'<div class="v3rwa"><i>'+esc(d.rwOn.replace('{e}',e))+'</i><button type="button" id="v3rwx">'+esc(d.rwOff)+'</button></div><p class="v3jd">'+esc(f.email===ME.email?rwC().tn:rwC().pv2)+'</p>'""","""(PTS?'<div class="v3rwa"><i>'+esc(d.rwOn.replace('{e}',e))+'</i><button type="button" id="v3rwx">'+esc(d.rwOff)+'</button></div>'+(f.email===ME.email&&ME.cust&&ME.cust.phone?'':'<p class="v3jd">'+esc(f.email===ME.email?rwC().tn:rwC().pv2)+'</p>')""")
r("""+esc(rwC().y)+'</button>')+'<p class="v3opt">'+esc(nvC().opt)+'</p>')+""","""+esc(rwC().y)+'</button>')+(PTS?'':'<p class="v3opt">'+esc(nvC().opt)+'</p>'))+""")
r("""b.className='v3rw'+(PTS?' on':'')+""","""b.className='v3rw'+(PTS?' on':'')+(PTS&&meIn()&&ME.member?' mb':'')+""")
r("!(upMine()&&UP.max>0)?'<span class=\"v3rwh\">'","!(upMine()&&(UP.max>0||UP.need))?'<span class=\"v3rwh\">'")
# il bottone risponde sempre: senza la conferma mostra dove manca
r("""id="v3cs"'+(CHK?'':' disabled')+'>'""","""id="v3cs">'""")
r("if(s2)s2.disabled=!CHK;if(CHK)cGo('#v3cs');return;}","if(s2)s2.classList.toggle('ok',CHK);if(CHK){cErr('');cGo('#v3cs');}return;}")
r("if(!CHK)return cErr(d.er.chk);if(!SNAP","if(!CHK){var kl=$3('v3chk').closest('label');kl.classList.remove('ko');void kl.offsetWidth;kl.classList.add('ko');kl.scrollIntoView({block:'nearest',behavior:'smooth'});vib(20);return;}if(!SNAP")
css=r"""
.v3tt{display:flex;flex-direction:column;align-items:stretch;gap:6px;width:100%;flex:0 1 auto!important;min-height:96px;padding:10px 14px 12px;border:1px solid #2a3240;border-radius:18px;background:#171c26;box-sizing:border-box}
.v3tt .n{display:flex;align-items:center;justify-content:space-between;gap:10px;flex:none;line-height:1}.v3tt .n small{color:#cfd5db;font:700 1rem/1 Inter,sans-serif}.v3tt .n b{color:#fff;font:900 clamp(2.5rem,12.5vw,3.4rem)/1 Inter,sans-serif;letter-spacing:-.03em;white-space:nowrap;font-variant-numeric:tabular-nums}
.v3ck4 .v3tt .v3rv{display:flex!important;flex-direction:column;gap:3px!important;flex:0 1 auto;min-height:20px;max-height:120px;overflow-y:auto;padding:0!important;border:0!important;background:none!important;border-radius:0}
.v3ck4 .v3tt .v3rv>div{display:flex;justify-content:space-between;gap:12px;width:100%;flex:none;text-align:left}.v3tt:has(.v3ub:not([hidden])){min-height:152px}.v3ub:not([hidden]){display:grid;grid-template-columns:minmax(0,1fr);justify-items:stretch;gap:5px;flex:none;width:100%}.v3ub p{margin:0;color:#cfd5db;font-size:.78rem;line-height:1.3;text-align:center}
.v3ub button{display:flex;align-items:center;justify-content:space-between;gap:10px;width:100%;min-height:50px;padding:0 14px;border-radius:14px;border:1px solid #a78bfa;background:rgba(139,92,246,.2);box-shadow:0 0 16px rgba(139,92,246,.28);color:#fff;font:800 1rem/1.15 Inter,sans-serif;text-align:left;cursor:pointer}.v3ub button b{font-size:1.25rem;white-space:nowrap}
.v3ub button.on{border-color:#2ee59d;background:rgba(46,229,157,.14);box-shadow:0 0 16px rgba(46,229,157,.25)}.v3ub button.on b{padding:8px 12px;border-radius:10px;background:#2a3240;font-size:.86rem}
.v3ck4 .v3rw.mb>b,.v3ck4 .v3rw.mb>span:not(.v3rwh){display:none}.v3ck4 .v3rw.mb .v3rwa{display:flex;align-items:center;justify-content:space-between;gap:10px;width:100%;margin:0}.v3ck4 .v3rw.mb .v3rwa i{flex:1;text-align:left;font-size:.92rem}.v3ck4 .v3rw.mb .v3rwa button{min-height:40px;margin:0;padding:0 14px;width:auto}
.v3ck4 .v3ck.ko{border-color:#ff3b44!important;box-shadow:0 0 0 2px #ff3b44;animation:v3ko .35s}@keyframes v3ko{25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
#v3cs:not(.ok):not(.go){filter:none}
@media(max-width:799px){.v3ck4 .v3rv.k{display:grid;grid-template-columns:repeat(6,1fr)!important;gap:1px 10px}.v3ck4 .v3rv.k div,.v3ck4 .v3rv.k div:nth-child(even) b{text-align:left!important}.v3ck4 .v3rv.k div{grid-column:span 2;order:2}.v3ck4 .v3rv.k div.h{grid-column:span 3;order:1}.v3ck4 .v3rv.k div.w{grid-column:1/-1;order:3}}
@media(max-width:799px) and (min-height:761px) and (max-height:830px){.v3ck4 .v3ch{display:none}}
@media(max-width:799px) and (max-height:760px){.v3tt{padding:8px 14px;gap:4px;min-height:84px}.v3ub .nd{display:none}.v3ck4 .v3rw.mb .v3jd{font-size:11.5px;line-height:1.2}}
@media(max-width:799px) and (max-height:620px){.v3tt{padding:6px 12px 8px;gap:3px}.v3tt .n b{font-size:2.3rem}.v3ck4 .v3tt .v3rv{max-height:70px}.v3tt{min-height:76px}.v3tt:has(.v3ub:not([hidden])){min-height:122px}.v3ub button{min-height:42px}}
@media(min-width:800px){.v3ck4 .v3cb{display:grid!important;align-content:start}.v3ck4 .v3cb>*{grid-column:2}.v3ck4 .v3cb>.v3tt{grid-column:1;grid-row:1/7;align-self:start;max-height:100%}.v3ck4 .v3cb>.v3rw#v3rw{grid-column:2;grid-row:auto}.v3ck4 .v3tt .v3rv{max-height:none}}
@media(min-width:800px) and (max-height:620px){.v3ck4 .v3cb{gap:4px 14px}.v3ck4 .v3tt .v3rv{max-height:104px}.v3ck4 .v3cb>.v3tt{grid-row:1/3}.v3ck4 .v3cb>.v3rv.k{grid-column:1;grid-row:3/8;align-self:start}}
"""
css=css.replace("#v3cs:not(.ok):not(.go){filter:none}\n","")
c=c.rstrip()+"\n/* Verifica stile Cassa veloce (27/12/2026). */\n(function(){var s=document.createElement('style');s.id='v3cv';s.textContent="+json.dumps(css)+";document.head.appendChild(s);})();\n"
c=c.replace("if(s2)s2.classList.toggle('ok',CHK);if(CHK)","if(CHK)").replace("CHK=$3('v3chk').checked;var s2=$3('v3cs');","CHK=$3('v3chk').checked;$3('v3chk').closest('label').classList.remove('ko');")
assert 'v3dub' not in c
open(R+'wk208.js','w').write(c);open(B+'v3.chiaro.js','w').write(c)

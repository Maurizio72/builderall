# Office (Maurizio 27/12/2026 20:37-20:54): Ordini solo ordini, Live primo in Numeri, ticket raffinato con consegna/ritiro, pagamento e banda dell'orario
import json,re,sys
src,dst=sys.argv[1:3];w=open(src).read();D=json.JSONDecoder()
def edit(name,fn):
    global w
    i=w.index('const '+name+'=')+len('const '+name+'=');s,n=D.raw_decode(w[i:]);w=w[:i]+json.dumps(fn(s),ensure_ascii=False)+w[i+n:]
def rr(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110]);return s.replace(a,b)
TX={'it':dict(live='Live',asap='PRIMA POSSIBILE',per='PER LE',late='IN RITARDO',da='tra',by='entro le',start='da iniziare',cons='CONSEGNA',rit='RITIRO',tav='TAVOLO',card='CARTA',cash='CONTANTI',pz='pezzi',pz1='pezzo'),
'fr':dict(live='Live',asap='DÈS QUE POSSIBLE',per='POUR',late='EN RETARD',da='dans',by='avant',start='à commencer',cons='LIVRAISON',rit='À EMPORTER',tav='TABLE',card='CARTE',cash='ESPÈCES',pz='articles',pz1='article')}
def js(lg):
    T=TX[lg]
    def f(s):
        # --- Live: una pagina sua, la prima di Numeri
        s=rr(s,"['corsa','🏁 ","['live','📡 %s'],['corsa','🏁 "%T['live'])
        s=re.sub(r"(\['serv',[^\]]*\],)(\['dash','👥 Live'\]\])",lambda m:m.group(1)+"['live','📡 Live'],"+m.group(2),s,1);assert "['live','📡 Live'],['dash','👥 Live']]" in s
        s=rr(s,"[{l:\"%s\",t:\"corsa\",f:\"\"},"%('Corsa' if lg=='it' else 'Course'),"[{l:\"%s\",t:\"live\",f:\"\"},{l:\"%s\",t:\"corsa\",f:\"\"},"%(T['live'],'Corsa' if lg=='it' else 'Course'))
        s=rr(s,"dash:loadDash,corsa:loadCorsa,","dash:loadDash,live:loadLive,corsa:loadCorsa,")
        s=rr(s,"_go(t);if(t==='ord')loadLive();","_go(t);")
        s=rr(s,"ROLE!=='admin'||TAB!=='ord'||document.hidden","ROLE!=='admin'||TAB!=='live'||document.hidden")
        s=rr(s,"adsLive();if(TAB!=='ord'||(ROLE","adsLive();if(TAB!=='live'||(ROLE")
        s=rr(s,"if(!LIVE||TAB!=='ord')return;","if(!LIVE||TAB!=='live')return;")
        s=rr(s,"document.body.appendChild(c);if(!LVS.first)lvTick();new ResizeObserver(()=>document.body.style.setProperty('--lvh',c.offsetHeight+'px')).observe(c);","$('live').appendChild(c);if(!LVS.first)lvTick();")
        s=rr(s,"if(TAB==='ord'&&!document.hidden&&$('app')&&!$('app').hidden)loadLive();","if(TAB==='live'&&!document.hidden&&$('app')&&!$('app').hidden)loadLive();")
        s=rr(s,"free=TAB==='ord'||TAB==='cli'||TAB==='sala'","free=TAB==='ord'||TAB==='cli'||TAB==='sala'||TAB==='live'")
        s=rr(s,"if(pane.id==='p_corsa')return [];","if(pane.id==='p_corsa'||pane.id==='p_live')return [];")
        # il grafico resta sempre, sotto c'è l'elenco (azioni o spesa): niente più freccia
        i=s.index("<button type=\"button\" class=\"lv-t\" id=\"liveT\"");j=s.index("</button>",i)+9;s=s[:i]+s[j:]
        s=rr(s,"<div id=\"liveX\"></div>'","<div id=\"liveX\"></div><div id=\"liveY\"></div>'")
        i=s.index("$('liveT').onclick=");j=s.index("$('liveS').onclick=",i);s=s[:i]+s[j:]
        s=rr(s,"LVW.who=LVW.who?0:1;LVW.ads=0;adsDraw();liveDraw();","LVW.ads=0;adsDraw();liveDraw();")
        s=rr(s,"LVW.ads=LVW.ads===k?0:k;LVW.who=0;","LVW.ads=LVW.ads===k?0:k;")
        s=rr(s,"$('liveW').setAttribute('aria-expanded',!!LVW.who);$('liveT').classList.toggle('up',!LVW.min);","")
        s=rr(s,"LVW={min:0,who:0,snd:1}","LVW={ads:0,snd:1}");s=rr(s,"LVW.min=o.min?1:0;","");s=rr(s,"{min:LVW.min,snd:LVW.snd}","{snd:LVW.snd}")
        i=s.index(" const x=$('liveX'),k=LVW.who?");j=s.index(" liveGraph();if(LGB)lgBig();}",i);b=s[i:j]
        who=re.search(r"x\.innerHTML=('<div class=\"lvl\" id=\"liveF\">'.*?\+'</div>');if\(st\)",b).group(1)
        gr=re.search(r"else if\(!\$\('liveG'\)\)\{(.*)\}\n",b).group(1)
        s=s[:i]+" const x=$('liveX'),y=$('liveY');if(!L.graph)x.innerHTML='';else if(!$('liveG')){"+gr+"}\n y.innerHTML=LVW.ads?adsList():"+who+";if(st&&$('liveF'))$('liveF').scrollTop=st;\n"+s[j:]
        s=re.sub(r"/\* Il Live sta fermo in fondo alla pagina Ordini.*?\*/","/* Il Live è la prima pagina di Numeri: banda, spesa, grafico e sotto chi c'è. In Ordini restano solo le comande. */",s,1)
        assert 'LVW.min' not in s and 'LVW.who' not in s and "$('liveT')" not in s
        # --- ticket
        i=s.index("function tkRow(o,now){");j=s.index("\nfunction renderOrd(){",i);old=s[i:j];loc=re.search(r"toLocaleDateString\('([a-zA-Z-]+)'",old).group(1)
        s=s[:i]+("""/* Banda dell'orario: quando la vuole il cliente e quanto manca. «Prima possibile» e i ritardi lampeggiano. */
const tkMin=m=>m<60?m+' min':Math.floor(m/60)+' h'+(m%60?' '+m%60+' min':'');
function tkBand(o,d,now){if(!OPEN.includes(o.status))return '';const left=Math.round((d.t-now)/60000),lt=ordLate(o,now),far=d.t-now>432e5,pc=Math.min(100,Math.max(0,Math.round((now-n0(o.ts))/Math.max(60000,d.t-n0(o.ts))*100))),k=lt?'l':d.asap?'a':left<=20?'s':'w';
 return '<div class="tk-w '+k+'"><i style="width:'+(lt?100:far?0:pc)+'%"></i><b>'+(lt?'⏰ @late':d.asap?'⚡ @asap':'🕒 @per '+(far?new Date(d.t).toLocaleDateString('LOC',{day:'2-digit',month:'2-digit'})+' ':'')+ordHm(d.t))+'</b><span>'+(lt?'+'+tkMin(lt):d.asap?'@by '+ordHm(d.t):far?'':left<=20?'@start · '+Math.max(0,left)+' min':'@da '+tkMin(left))+'</span></div>';}
function tkRow(o,now){const c=(TKC[o.status]||['#9aa4b2'])[0],d=ordDue(o),lt=ordLate(o,now),on=OS.openId===o.id,open=OPEN.includes(o.status),tt=o.status==='done'&&n0(o.upd)?ordHm(o.upd):ordHm(d.t),q=ordItems(o).reduce((a,x)=>a+n0(x.q),0),dl=o.mode==='delivery',tb=o.mode==='table';
 return '<div class="tk'+(on?' on':'')+(TKNEW(o)?' nw':'')+(open?'':' cl')+(lt?' late':'')+'" id="osc_'+esc(o.id)+'" style="--k:'+c+'"><button type="button" class="tk-b" data-tk="'+esc(o.id)+'" aria-expanded="'+on+'"><span class="tk-1"><b class="tk-h">'+tt+'</b><span class="tk-m"><b>'+esc(o.name)+'</b><small>#'+esc(o.code||o.num)+' <u>'+tkLbl(o)+'</u></small></span><b class="tk-e">'+eur(o.total)+'</b></span><span class="tk-c"><i class="'+(dl?'dl':tb?'tb':'pk')+'">'+(dl?'🛵 @cons':tb?'🍽 @tav '+esc(o.tbl||''):'🛍 @rit')+'</i><i class="'+(o.pay==='card'?'cd':'ca')+'">'+(o.pay==='card'?'💳 @card':'💶 @cash')+'</i><i>'+q+' '+(q===1?'@pz1':'@pz')+'</i></span>'+(dl&&o.addr&&open?'<span class="tk-ad">📍 '+esc(o.addr)+'</span>':'')+'</button>'+tkBand(o,d,now)+(on?tkBody(o):'')+'</div>';}""".replace('LOC',loc))+s[j:]
        for k in sorted(T,key=len,reverse=True): s=s.replace("@"+k,T[k]) if k!='live' else s
        # una comanda più urgente sale al suo posto, e si vede salire
        s=rr(s," if(el._h===h)return;el._h=h;el.innerHTML=h;ordBind(el);}\n/* Servizio"," if(el._h===h)return;el._h=h;const was={};el.querySelectorAll('.tk').forEach(x=>was[x.id]=x.getBoundingClientRect().top);el.innerHTML=h;ordBind(el);\n if(!matchMedia('(prefers-reduced-motion:reduce)').matches)el.querySelectorAll('.tk').forEach(x=>{const a=was[x.id],b=x.getBoundingClientRect().top;if(a!==undefined&&Math.abs(a-b)>8&&x.animate)x.animate([{transform:'translateY('+(a-b)+'px)'},{transform:'none'}],{duration:420,easing:'cubic-bezier(.2,.8,.2,1)'});});}\n/* Servizio")
        return s
    return f
def body(s): return rr(s,'<div class="pane" id="p_corsa" hidden>','<div class="pane" id="p_live" hidden><div id="live"></div></div><div class="pane" id="p_corsa" hidden>')
CSS="""
/* Live in Numeri: pagina intera (27/12/2026) */
#liveCard{display:flex!important;flex-direction:column;position:static;padding:0;background:none;border:0;box-shadow:none;height:calc(100dvh - 176px - env(safe-area-inset-bottom));min-height:300px;overflow:hidden}
#liveCard>*{width:100%;flex:none}#liveCard>#liveY{flex:1 1 0;min-height:0;display:flex;flex-direction:column;margin-top:8px;padding:6px 12px;border-radius:14px;background:#0d1410;border:1px solid rgba(34,197,94,.3);box-sizing:border-box}#liveCard #liveY .lvl{flex:1;max-height:none;min-height:0;margin:0}#liveCard .lvl b{font-size:.92rem}#liveCard .lvl span{font-size:.78rem}
#p_ord{padding-bottom:0!important}
/* Ticket (27/12/2026): fondo scuro, lo stato è una riga di colore e un'etichetta; consegna, pagamento e orario sempre in vista */
.tk{margin:0 0 10px;border:1px solid #2a3240;border-left:5px solid var(--k);border-radius:16px;background:#151a23}
.tk .tk-b,.tk.nw .tk-b,.tk.cl .tk-b{display:grid;gap:8px;min-height:0;padding:11px 12px 10px;background:none;color:#fff}
.tk-1{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:3px 12px;min-width:0}.tk .tk-h{grid-row:1/3}.tk .tk-m{display:contents}.tk .tk-m small{grid-column:2/4;grid-row:2}.tk .tk-e{grid-column:3;grid-row:1}.tk .os-t b{white-space:nowrap}.tk .tk-h{min-width:0;font-size:1.75rem;font-variant-numeric:tabular-nums;color:#fff}.tk .tk-m>b{font-size:1.02rem;color:#fff}.tk .tk-m small{display:flex;align-items:center;gap:6px;font-size:.78rem;font-weight:700;color:#9aa4b2;letter-spacing:0}
.tk .tk-m u{flex:none;margin:0;padding:3px 8px;border-radius:999px;background:color-mix(in srgb,var(--k) 18%,#151a23);color:var(--k);font-size:.68rem;font-weight:800;letter-spacing:.03em}.tk .tk-e{font-size:1.25rem;color:#fff;font-variant-numeric:tabular-nums}
.tk-c{display:flex;gap:6px;min-width:0}.tk-c i{display:flex;align-items:center;justify-content:center;gap:4px;min-height:32px;padding:0 9px;border-radius:10px;border:1px solid #2a3240;background:#0d1118;color:#cfd5db;font:800 .8rem/1 Inter,system-ui,sans-serif;white-space:nowrap}.tk-c i:nth-child(-n+2){flex:1 1 auto}
.tk-c .dl{background:rgba(77,163,255,.18);border-color:#4da3ff;color:#a9d1ff}.tk-c .pk{background:rgba(183,139,255,.18);border-color:#b78bff;color:#dcc8ff}.tk-c .tb{background:rgba(34,211,238,.16);border-color:#22d3ee;color:#a5f3fc}.tk-c .cd{background:rgba(34,211,238,.14);border-color:#22d3ee;color:#a5f3fc}.tk-c .ca{background:rgba(46,229,157,.14);border-color:#2ee59d;color:#a7f7d6}
.tk-ad{font:600 .86rem/1.3 Inter,system-ui,sans-serif;color:#cfe4ff;overflow-wrap:anywhere}
.tk-w{position:relative;display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:38px;padding:0 12px;overflow:hidden;background:#0d1118;border-top:1px solid #2a3240;color:#fff;font-family:Inter,system-ui,sans-serif;--w:#4da3ff}.tk-w i{position:absolute;left:0;top:0;bottom:0;background:color-mix(in srgb,var(--w) 34%,transparent);border-right:2px solid var(--w)}.tk-w b,.tk-w span{position:relative;white-space:nowrap}.tk-w b{font-size:.98rem;font-weight:800}.tk-w span{font-size:.84rem;font-weight:700;color:#e6edf5}
.tk-w.a{--w:#ff8a3d}.tk-w.s{--w:#ffd23d}.tk-w.l{--w:#ff3b44}.tk-w.a b,.tk-w.l b,.tk-w.s b{animation:tkbl 1s steps(1) infinite}.tk-w.a b{color:#ffc79e}.tk-w.s b{color:#ffe68a}.tk-w.l b{color:#ff9ea3}@keyframes tkbl{0%,60%{opacity:1}61%,100%{opacity:.25}}
.tk.nw{border-color:#ff3b44;border-left-color:#ff3b44;box-shadow:0 0 0 1px #ff3b44,0 0 24px rgba(255,59,68,.4)}.tk.late{border-color:#ff3b44}
.tk.cl{border-width:1px 1px 1px 4px;border-left-color:var(--k)}.tk.cl .tk-b{padding:8px 12px;gap:6px}.tk.cl .tk-c i{min-height:26px;font-size:.72rem}.tk.cl .tk-h{font-size:1.2rem}.tk.cl .tk-e{font-size:1rem}
.tk-in{border-top:1px solid #2a3240}
@media(max-width:400px){.tk-c i{padding:0 7px;font-size:.76rem}}
@media(max-width:350px){.tk-1{gap:3px 8px}.tk-c{gap:4px}.tk .tk-h{font-size:1.45rem}.tk .tk-e{font-size:1.05rem}.tk-c i{padding:0 6px;font-size:.7rem}.tk-w b{font-size:.84rem}.tk-w span{font-size:.74rem}}
@media(prefers-reduced-motion:reduce){.tk-w b{animation:none!important}}
"""
edit('OFFICE_CSS',lambda s:s+CSS);edit('OFFICE_JS',js('it'));edit('OFFICE_JS_FR',js('fr'));edit('OFFICE_BODY',body);edit('OFFICE_BODY_FR',body)
open(dst,'w').write(w)

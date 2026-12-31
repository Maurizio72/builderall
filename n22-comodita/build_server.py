# N-22 lato server, sopra N-21. Uso: build_server.py src dst
import sys
src,dst=sys.argv[1:3];s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
V="""/* ===== N-22 (31/12/2026) «Consegniamo da te?»: decide il server. Stessa regola del carrello (DV_PV: punto del locale e 12 km). Quando YouFive avrà la porta della consegna (U-1) cambia solo dvAsk. L'indirizzo non si salva e non finisce nei registri. ===== */
const DV_PV={lat:50.5983,lon:4.3243,km:12,cp:'1400 Nivelles'};
async function dvAsk(q){const ac=new AbortController(),tm=setTimeout(()=>ac.abort(),5000);try{const only=/^\\d{4}$/.test(q),x=only?'postalcode='+q:'q='+encodeURIComponent(/\\b\\d{4}\\b|nivelles|nijvel/i.test(q)?q:q+', '+DV_PV.cp),r=await fetch('https://nominatim.openstreetmap.org/search?format=jsonv2&addressdetails=1&countrycodes=be&limit=1&accept-language=fr&'+x,{signal:ac.signal,headers:{'user-agent':'rossopizzeria.be (info@rossopizzeria.be)'}});if(!r.ok)return {reason:'net'};const a=(await r.json())[0];if(!a||!Number.isFinite(+a.lat)||!Number.isFinite(+a.lon))return {reason:'nf'};
 const R=Math.PI/180,A=a.address||{},y=(+a.lat-DV_PV.lat)*R,z=(+a.lon-DV_PV.lon)*R*Math.cos((+a.lat+DV_PV.lat)/2*R),km=Math.sqrt(y*y+z*z)*6371,exact=!!(A.road&&A.house_number);return {ok:true,in:km<=DV_PV.km,km:Math.round(km*10)/10,exact,...(exact?{line:A.road+' '+A.house_number+', '+(A.postcode||'')+' '+(A.city||A.town||A.village||A.municipality||'')}:{})};}catch(e){return {reason:'net'};}finally{clearTimeout(tm);}}
async function dvCheck(req,env,test){if(req.method!=='POST')return SOJ({ok:false},405);let q='';try{const t=await req.text();if(t.length<600)q=String(JSON.parse(t).q||'').replace(/[\\u0000-\\u001f]/g,' ').trim().slice(0,120);}catch(e){}if(q.length<4)return SOJ({ok:false,reason:'short'},400);if(!await pzRate(env,'dv_',(await pzSha('dv'+(req.headers.get('cf-connecting-ip')||'x')+pzDay())).slice(0,16),20,900))return SOJ({ok:false,reason:'rate'},429);
 const v=await dvAsk(q);if(!v.ok)return SOJ({ok:false,reason:v.reason});const st=await soState(env,test?1:0);return SOJ({...v,fee:SO_FEE,min:SO_MIN,pause:!!st.dpause});}

"""
r("/* ===== ROSSO OFFICE v2 — server ===== */",V+"/* ===== ROSSO OFFICE v2 — server ===== */")
r("if(u.pathname==='/api/opinione'&&!OFH)","if(u.pathname==='/api/consegna'&&!OFH)return dvCheck(req,env,test);if(u.pathname==='/api/opinione'&&!OFH)")
open(dst,'w',newline='',encoding='utf8').write(s)

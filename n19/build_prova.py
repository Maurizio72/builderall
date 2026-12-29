# Aggiunte SOLO del sito di prova (YouFive finto) per N-15. Uso: build_prova.py src dst, dopo build_n19.py worker
import sys
src,dst=sys.argv[1:3];s=open(src,newline='').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
r("site-pass|site-points|site-account|site-balance|site-mine|site-profile|site-network|site-prize|site-qr|site-app|site-room)$/","site-pass|site-points|site-account|site-balance|site-mine|site-profile|site-network|site-prize|site-qr|site-app|site-room|site-step)$/")
r("if(q)s+=+q[2];}return {member:m,","if(q)s+=+q[2];}const us=await PR_DB.prepare(\"SELECT SUM(used) u FROM site_orders WHERE lower(email)=?1 AND used>0 AND status NOT IN ('refused','cancelled')\").bind(em).first().catch(()=>null);s=Math.max(0,s-(us&&us.u||0));return {member:m,")
r("n=Math.floor(b.grossMinor*.03);return J(m?","n=Math.floor(b.grossMinor*.03);if(b.ref==='PROVA-LUCA'&&em!==SIM_E&&m)await kvS('sim_fr',JSON.stringify({points:Math.max(1,Math.round(n*.4)),at:new Date().toISOString()}));return J(m?")
r("https://invito.fivex5.app/ref/PROVA-FINTA","https://invito.fivex5.app/ref/PROVA-LUCA")
r(" if(p==='site-app'){if(b.action==='count')",""" /* Percorso d'ingresso FINTO (N-15): stesse regole di YouFive sugli ordini mandati qui; il codice d'invito è inventato. */
 if(p==='site-step'){const e=await kvG('sim_t_'+b.token);if(!e)return J(b.action==='look'?{step:0,friend:null}:{step:1});const m=(await kvG('sim_m_'+e))==='1',n=(await PR_DB.prepare("SELECT COUNT(*) n FROM site_orders WHERE lower(email)=?1 AND ts>?2 AND status NOT IN ('refused','cancelled')").bind(e,+(await kvG('sim_n0')||0)).first()).n,R=b.rule,ps=n>=6?1:0;
  if(b.action==='look')return J({step:R.points&&m&&n>0?2:0,friend:m?JSON.parse(await kvG('sim_fr')||'null'):null});if(n<2)return J({step:1});const o=[];if(R.invite&&m&&(n>=R.invite||R.passes>0&&ps>=R.passes))o.push(3);if(R.home&&b.home)o.push(4);if(R.app&&ps>=R.app)o.push(5);if(!o.length)return J({step:1});const s=o[Math.max(0,n-(R.invite||2))%o.length];
  return J(s===3?{step:3,invite:'PROVA-LUCA',needsProfile:false}:s===5?{step:5,hasApp:false,store:'https://play.google.com/store/apps/details?id=app.fivex5.android&referrer='+encodeURIComponent('utm_source=prova')}:{step:4});}
 /* Punti FINTI da spendere: come YouFive, al massimo il 30 % dei prodotti e da 15 € in su. */
 if(p==='site-points'&&(b.action==='terms'||b.action==='hold')){const e=await kvG('sim_t_'+b.token);if(!e)return J({error:'SESSION_EXPIRED'},409);const B=await simBal(e),mx=b.goodsMinor<1500?0:Math.min(B.points,Math.floor(b.goodsMinor*.3));if(b.action==='terms')return J({points:mx,minimumMinor:1500});return b.points>0&&b.points<=mx?J({held:b.points}):J({error:'INSUFFICIENT_WALLET'},409);}
 if(p==='site-points'&&b.action==='release')return J({released:true});
 if(p==='site-app'){if(b.action==='count')""")
r("if(tt)return meJ({ok:true,max:0});if(!s.ft)","if(!s.ft)");r("if(use<0||(use&&test))","if(use<0)")
r("if(u.pathname==='/nuovo'){if(req.method==='POST'){","if(u.pathname==='/nuovo'){if(req.method==='POST'){await kvS('sim_fr','null');await kvS('sim_n0',String(Date.now()));")
open(dst,'w',newline='').write(s)

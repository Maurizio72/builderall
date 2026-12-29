import {createServer} from 'node:http';import * as H from '/home/claude/fiveWA/src/server/orders/sitePassHandler.ts';import {siteNetwork} from '/home/claude/fiveWA/src/server/orders/siteNetwork.ts';import {siteOrderSync} from '/home/claude/fiveWA/src/server/orders/siteOrderBoard.ts';import {siteBalance} from '/home/claude/fiveWA/src/server/orders/siteAccount.ts';import {siteCustomerEmail} from '/home/claude/fiveWA/src/server/orders/siteAccount.ts';import {sitePoints} from '/home/claude/fiveWA/src/server/orders/sitePoints.ts';import {siteQuote} from '/home/claude/fiveWA/src/server/orders/sitePass.ts';
import {readFileSync,readdirSync} from 'node:fs';
import {PGlite} from '/home/claude/fiveWA/node_modules/@electric-sql/pglite/dist/index.js';
import {pgcrypto} from '/home/claude/fiveWA/node_modules/@electric-sql/pglite/dist/contrib/pgcrypto.js';
import {sitePass,validateSitePass} from '/home/claude/fiveWA/src/server/orders/sitePass.ts';
import {siteAccount,validateSiteAccount,type SiteAccountResult} from '/home/claude/fiveWA/src/server/orders/siteJoin.ts';
import {siteOrder,validateSiteOrder} from '/home/claude/fiveWA/src/server/orders/siteOrder.ts';
import {siteStep,validateSiteStep} from '/home/claude/fiveWA/src/server/orders/siteStep.ts';
import {accountHasPhone} from '/home/claude/fiveWA/src/server/orders/siteInvite.ts';
import {siteStepHandler} from '/home/claude/fiveWA/src/server/orders/sitePassHandler.ts';
import {siteTokenHash} from '/home/claude/fiveWA/src/server/orders/siteAccount.ts';
import {myInvite} from '/home/claude/fiveWA/src/server/network/enrollment.ts';
import {projectNotificationInbox} from '/home/claude/fiveWA/src/server/notifications/projector.ts';
import {permissionSql} from '/home/claude/fiveWA/src/server/database/permissions.ts';
import {cashPermissionSql} from '/home/claude/fiveWA/src/server/orders/cashPermissions.ts';
import {siteAccountPermissionSql,siteOrderPermissionSql,sitePhonePermissionSql,sitePointsPermissionSql} from '/home/claude/fiveWA/src/server/shop/permissions.ts';
import {checkEnrollmentPermissions,enrollmentPermissionSql} from '/home/claude/fiveWA/src/server/network/permissions.ts';
import {personalProfileReadPermissionSql} from '/home/claude/fiveWA/scripts/personal-profile-permissions.ts';
import {AFFILIATION_VERSION} from '/home/claude/fiveWA/src/domain/legal/youfive/index.ts';
// N-15 (29/12/2026): il percorso d'ingresso, un gradino per volta, e l'amico che resta di chi l'ha invitato. Schema e ruoli VERI.
const O='11111111-1111-4111-8111-111111111111',mO='aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa',M='dddddddd-dddd-4ddd-8ddd-dddddddddddd',Z='eeeeeeee-eeee-4eee-8eee-eeeeeeeeeeee';
const cfg={merchantId:M,source:'rossopizzeria.be'},zero={merchantId:Z,source:'zero.be'};
const as=(pg:PGlite,role:string)=>({sessionAffinity:'pinned',connect:async()=>({query:async(s:string,v?:unknown[])=>{await pg.exec('SET ROLE '+role);try{return await pg.query(s,v);}finally{await pg.exec('RESET ROLE');}},release(){}})}) as never;
async function seeded(doors=true){
 const pg=new PGlite({extensions:{pgcrypto}});for(const f of readdirSync('database/migrations').filter(f=>f.endsWith('.sql')).sort())await pg.exec(readFileSync('database/migrations/'+f,'utf8'));
 await pg.exec('CREATE ROLE five_web NOLOGIN;CREATE ROLE five_accounting NOLOGIN;CREATE ROLE five_network NOLOGIN;CREATE ROLE five_profile NOLOGIN;');
 await pg.exec(permissionSql('public','five_web','five_accounting'));await pg.exec(cashPermissionSql('public','five_accounting'));await pg.exec(siteAccountPermissionSql('public','five_accounting'));if(doors)await pg.exec(sitePointsPermissionSql('public','five_accounting')+sitePhonePermissionSql('public','five_accounting')+siteOrderPermissionSql('public','five_accounting'));await pg.exec(enrollmentPermissionSql('public','five_network'));
 await pg.exec('GRANT USAGE ON SCHEMA public TO five_profile;GRANT EXECUTE ON FUNCTION command_member_phone(uuid,jsonb) TO five_profile;GRANT SELECT(user_id,verified) ON member_phone TO five_network;');
 await pg.exec(personalProfileReadPermissionSql('public','five_web'));await pg.exec('GRANT SELECT ON network_member,member_contact,wallet,ledger_entry,network_invite,network_referral_alias TO five_web');
 await pg.exec(`INSERT INTO app_user(id,email,display_name) VALUES('${O}','owner@x.be','Titolare');
  INSERT INTO network_member(id,user_id,depth,status) VALUES('${mO}','${O}',0,'active');INSERT INTO wallet(member_id) VALUES('${mO}');
  INSERT INTO merchant(id,owner_member_id,legal_name,public_name,country_code,points_stock) VALUES('${M}','${mO}','Rosso Group','Pizzeria ROSSO','BE',100000),('${Z}','${mO}','Zero','Zero','BE',100000);
  INSERT INTO merchant_cash_policy(merchant_id,issuance_rate_bps,minimum_spend_minor,maximum_spend_bps,campaigns_reviewed,version) VALUES('${M}',2000,1500,3000,true,1),('${Z}',2000,1500,3000,true,1);
  INSERT INTO user_role(user_id,role,merchant_id) VALUES('${O}','merchant_owner','${M}'),('${O}','merchant_owner','${Z}');
  INSERT INTO network_invite(member_id,code) VALUES('${mO}','OWNERCODE000000000000001');
  INSERT INTO network_enrollment_policy(organic_sponsor_id,privacy_version,terms_version,privacy_url,terms_url,enabled) VALUES('${mO}','3.3','4.0','https://x.test/legale/privacy','https://x.test/legale/termini',true);`);
 const mails:{key:string;to:string;text:string;html:string}[]=[],fail={next:''};
 const pass={inviteOrigin:'https://invito.fivex5.app',gateway:{scope:'resend:test1234',from:'p@five.test',send:async(key:string,m:{to:string[];text:string;html:string})=>{if(fail.next){const e=fail.next;fail.next='';throw new Error(e);}mails.push({key,to:m.to[0],text:m.text,html:m.html});return 'id';}}} as never;
 const network=async()=>{const p=as(pg,'five_network') as never as {connect():Promise<never>};await checkEnrollmentPermissions(await p.connect());return p as never;};
 const claimPhone=async(u:string,phone:string)=>{const c=await (as(pg,'five_profile') as never as {connect():Promise<{query(s:string,v:unknown[]):Promise<unknown>}>}).connect();try{await c.query('SELECT command_member_phone($1,$2::jsonb)',[u,JSON.stringify({phone,verified:false})]);}catch(e){throw new Error(/PHONE_ALREADY_USED/.test((e as Error).message)?'PHONE_ALREADY_USED':'SERVICE_UNAVAILABLE');}};
 const cash=as(pg,'five_accounting'),identity=as(pg,'five_web'),join={cash,network,claimPhone,gate:'claimed' as const};
 const raw=(b:Record<string,unknown>)=>sitePass(cfg,validateSitePass(b),{cash,identity,pass,join});
 const buy=(ref:string,email:string,o:object={},site=cfg)=>sitePass(site,validateSitePass({orderRef:ref,name:'Florine Prova',email,grossMinor:5000,language:'fr',...o}),{cash,identity,pass,join});
 const account=(b:unknown)=>siteAccount(cfg,validateSiteAccount(b),{cash,identity,network,claimPhone,gate:'claimed',legalOrigin:'https://x.test'}) as Promise<SiteAccountResult>;
 const member=async(email:string)=>(await pg.query<{status:string;balance:string;last:string|null;sponsor:string}>("SELECT n.status::text,w.balance::text,n.last_purchase_on::text AS last,n.requested_sponsor_id AS sponsor FROM app_user u JOIN network_member n ON n.user_id=u.id JOIN wallet w ON w.member_id=n.id WHERE u.email=$1",[email])).rows[0];
 const root=as(pg,'postgres'),session=async(token:string,email:string,site=cfg)=>{await pg.query("INSERT INTO site_customer_session(token_hash,merchant_id,source,email,expires_at) VALUES($1,$2,$3,$4,now()+interval '1 day')",[siteTokenHash(token),site.merchantId,site.source,email]);};
 const place=(id:string,token?:string,site=cfg)=>siteOrder(site,validateSiteOrder({id,code:'R'+id.slice(-4),mode:'delivery',name:'Ana',slot:'19:30',pay:'card',totalMinor:5000,items:[{name:'Margherita',quantity:1}],phone:'0470123456',address:'Rue 1',language:'fr',...(token?{session:token}:{})}),{cash:root,identity:root} as never);
 const step=(b:unknown,site=cfg)=>siteStep(site,validateSiteStep(b),{cash,identity,ensureInvite:async u=>myInvite(await network(),u,{email:true}),hasPhone:async u=>accountHasPhone(await network(),u)}) as Promise<Record<string,any>>;
 return {network,claimPhone,pass,join,cash,root,pg,mails,fail,buy,raw,account,member,session,place,step,identity};
}
const yes={phone:'0470 12 34 56',privacy:'3.3',terms:'4.0',affiliation:AFFILIATION_VERSION},T=(c:string)=>c.repeat(64),rule={invite:3,passes:1,home:true,app:0,points:true};
const after=(token:string,order:string,o:object={},home=true)=>({action:'after',token,order,home,rule:{...rule,...o}}),look=(token:string,o:object={})=>({action:'look',token,rule:{...rule,...o}});

// YouFive vero in locale per I-35-b (da N-15): stesse porte e stessi ruoli del server, archivio inventato. Solo per il banco del sito.

import {phoneProofPermissionSql,startPhoneProof,whatsappSettings,whatsappWebhook} from '/home/claude/fiveWA/src/server/member/phoneWhatsapp.ts';import {sitePhone} from '/home/claude/fiveWA/src/server/orders/sitePhone.ts';import {createHmac} from 'node:crypto';
let aperta=false,passi=0;process.chdir('/home/claude/fiveWA');const s=await seeded(),d={cash:s.cash,identity:s.identity} as any,g={enabled:()=>true,site:async(a:string|null)=>a?.startsWith('Bearer ')?cfg:null},inv={get phoneOpen(){return aperta;},ensureInvite:async(u:string)=>myInvite(await s.network(),u,{email:true}),hasPhone:async(u:string)=>accountHasPhone(await s.network(),u)},R:any={cash:s.root,identity:s.root};
const W=whatsappSettings({FIVE_WHATSAPP_NUMBER:'32470000000',FIVE_WHATSAPP_PHONE_ID:'106540352242922',FIVE_WHATSAPP_TOKEN:'t'.repeat(40),FIVE_WHATSAPP_APP_SECRET:'s'.repeat(32),FIVE_WHATSAPP_VERIFY_TOKEN:'v'.repeat(32)})!,prof={connect:async()=>({query:async(q:string,v?:unknown[])=>{if(q==='ROLLBACK'){const r=await s.pg.query(q);await s.pg.exec('RESET ROLE');return r;}await s.pg.exec('SET ROLE five_profile');try{return await s.pg.query(q,v);}finally{await s.pg.exec('RESET ROLE').catch(()=>{});}},release(){}})} as any,risposte:any[]=[],hook=whatsappWebhook({settings:()=>W,pool:()=>prof,send:async(_,r)=>{risposte.push(r);}});
await s.pg.exec(phoneProofPermissionSql('public','five_profile'));let telGiu=false;
const P:any={'site-phone':H.sitePhoneHandler({...g,phone:(x:any,i:any)=>{if(telGiu)throw new Error('SERVICE_UNAVAILABLE');return sitePhone(x,i,{...d,network:s.network,start:(u,l)=>startPhoneProof(prof,W,u,l)});}}),'site-pass':H.sitePassHandler({...g,run:(x:any,i:any)=>sitePass(x,i,{...d,pass:s.pass,join:s.join})}),'site-pass-quote':H.siteQuoteHandler({...g,quote:(x:any,m:any)=>siteQuote(x,m,{cash:s.cash} as any)}),'site-account':H.siteAccountHandler({...g,account:(x:any,i:any)=>siteAccount(x,i,{...d,network:s.network,claimPhone:s.claimPhone,gate:'claimed',legalOrigin:'https://x.test'} as any)}),'site-balance':H.siteBalanceHandler({...g,balance:async(x:any,i:any)=>siteBalance(x,{email:await siteCustomerEmail(x,i,s.cash)} as any,d)}),'site-points':H.sitePointsHandler({...g,points:(x:any,i:any)=>sitePoints(x,i,{...d,pass:s.pass})} as any),'site-network':H.siteNetworkHandler({...g,network:(x:any,i:any)=>siteNetwork(x,i,{...d,...inv,phoneOpen:aperta,inviteOrigin:'https://invito.fivex5.app'} as any)}),'site-step':H.siteStepHandler({...g,step:(x:any,i:any)=>{passi++;return siteStep(x,i,{...d,...inv,phoneOpen:aperta});}}),'site-order':H.siteOrderHandler({...g,order:(x:any,i:any)=>siteOrder(x,i,R)}),'site-order-sync':H.siteOrderSyncHandler({...g,sync:(x:any,i:any)=>siteOrderSync(x,i,{cash:s.root} as any)})};
let last:Promise<unknown>=Promise.resolve();
createServer((q,r)=>{const c:Buffer[]=[];q.on('data',x=>c.push(x));q.on('end',()=>{last=last.then(async()=>{try{const u=q.url!.split('/').pop()!,b=Buffer.concat(c).toString();
 if(u==='passi')return r.end(String(passi));if(u==='aperta'){aperta=b==='1';return r.end('{}');}
 if(u==='telgiu'){telGiu=b==='1';return r.end('{}');}if(u==='wa'){const x=JSON.parse(b),raw=JSON.stringify({entry:[{changes:[{field:'messages',value:{metadata:{phone_number_id:W.phoneId},messages:[{type:'text',from:x.from,from_user_id:'BE.1',text:{body:x.text}}]}}]}]});const z=await hook.POST(new Request('http://x/w',{method:'POST',headers:{'x-hub-signature-256':'sha256='+createHmac('sha256',W.appSecret).update(raw).digest('hex')},body:raw}));return r.end(JSON.stringify({s:z.status,last:risposte.at(-1)??null}));}
 if(u==='conferma'){await s.pg.query('UPDATE member_phone SET verified=true,verified_at=now() WHERE user_id=(SELECT id FROM app_user WHERE email=$1)',[b]);return r.end('{}');}
 if(u==='sql')return r.end(JSON.stringify((await s.pg.query(b)).rows));
 if(u==='session'){const x=JSON.parse(b);await s.session(x.token,x.email);return r.end('{}');}
 if(u==='avvisi'){await projectNotificationInbox(s.root as any);return r.end(JSON.stringify((await s.pg.query('SELECT i.title,i.message FROM notification_inbox i JOIN app_user u ON u.id=i.recipient_id WHERE u.email=$1 ORDER BY i.created_at',[b])).rows));}
 if(u==='membro')return r.end(JSON.stringify(await s.member(b)??null));
 const h=P[u];if(!h){r.writeHead(404);return r.end('{}');}const z:Response=await h(new Request('http://x/'+u,{method:'POST',headers:{authorization:q.headers.authorization||'','content-type':'application/json'},body:b}));const o=await z.text();if(z.status>=400)console.log(u,z.status,o,b.slice(0,300));r.writeHead(z.status,{'content-type':'application/json'});r.end(o);}catch(e){console.error(e);r.writeHead(500);r.end(String(e));}});});}).listen(8989,'127.0.0.1',()=>console.log('N29 pronto'));

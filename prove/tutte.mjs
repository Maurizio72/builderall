// I-36 · Un comando solo per tutte le prove del sito, dal solo repository. Uso e regole: prove/README.md
import {spawn,execFileSync} from 'node:child_process';import {cpSync,existsSync,mkdirSync,mkdtempSync,readdirSync,readFileSync,rmSync,symlinkSync,unlinkSync,writeFileSync} from 'node:fs';
import {tmpdir} from 'node:os';import {basename,dirname,join,resolve} from 'node:path';import {fileURLToPath} from 'node:url';
const QUI=dirname(fileURLToPath(import.meta.url)),REPO=dirname(QUI),arg=process.argv.slice(2),voglio=arg.filter(a=>!a.startsWith('-')),dice=arg.includes('--dettagli');
const FIVE=process.env.YOUFIVE?resolve(process.env.YOUFIVE):'',INSIEME=Math.max(1,Number(process.env.INSIEME)||2),MAX=(Number(process.env.MINUTI)||12)*6e4;
if(!existsSync(QUI+'/node_modules/miniflare')){console.error('Prima, una volta sola:  cd prove && npm install');process.exit(2);}
const chrome=process.env.BROWSER_PROVE||['/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find(existsSync)||'';
const conf=JSON.parse(readFileSync(QUI+'/prove.json','utf8')),versioni=JSON.parse(readFileSync(QUI+'/banco/versioni.json','utf8'));

// ---- cartella di lavoro: una copia con i percorsi giusti per questo computer; il repository non si tocca
const LAV=mkdtempSync(join(tmpdir(),'prove-rosso-')),BANCO=LAV+'/banco',FOTO=process.env.FOTO?resolve(process.env.FOTO):LAV+'/foto';mkdirSync(FOTO,{recursive:true});
const conProve=d=>readdirSync(d,{withFileTypes:true}).some(e=>e.name.endsWith('.test.mjs')||e.isDirectory()&&e.name!=='node_modules'&&!e.name.startsWith('.')&&conProve(d+'/'+e.name));
const specchio=(a,b)=>{mkdirSync(b,{recursive:true});for(const e of readdirSync(a,{withFileTypes:true})){if(e.name.startsWith('.')||e.name==='node_modules')continue;if(e.isDirectory()&&conProve(a+'/'+e.name))specchio(a+'/'+e.name,b+'/'+e.name);else symlinkSync(a+'/'+e.name,b+'/'+e.name);}};
specchio(REPO,LAV);mkdirSync(BANCO);symlinkSync(QUI+'/node_modules',LAV+'/node_modules');
const giusto=t=>t.replaceAll("'/tmp/jq/'","'"+QUI+"/package.json'").replace(/'\/tmp(?=['/])/g,"'"+FOTO).replace(/`\/tmp(?=\/)/g,'`'+FOTO).replaceAll('file:///tmp/','file://'+FOTO+'/').replaceAll('/opt/npm-tools/node_modules/playwright/index.mjs',BANCO+'/browser.mjs').replaceAll('../m638/ui.mjs','./browser.mjs').replaceAll('/home/claude/rosso-local/bench',BANCO).replaceAll('../../rosso-media/',REPO+'/').replaceAll('/home/claude/rosso-local/shots',FOTO).replaceAll('/home/claude/rosso-local',LAV).replaceAll('/home/claude/rosso-media',REPO).replaceAll('/home/claude/v3/t.html',BANCO+'/casa.html').replace(/\/home\/claude\/five[A-Za-z0-9_]*/g,FIVE||'/manca-youfive');
writeFileSync(BANCO+'/browser.mjs',`import {chromium as c} from '${QUI}/node_modules/playwright/index.mjs';\nconst o=${JSON.stringify(chrome?{executablePath:chrome}:{})};\nexport const chromium={...c,launch:(x={})=>c.launch({...o,...x,args:['--no-sandbox',...(x.args||[])]})},browser=()=>chromium.launch();\n`);
for(const f of ['bench.mjs','kit.mjs','versioni.json','casa.html'])cpSync(QUI+'/banco/'+f,BANCO+'/'+f);
for(const [k,v] of Object.entries(versioni))for(const [nome,che] of [['worker.'+k,v.server],['v3.'+k,v.pagina],['worker.'+k+'t',v.prova||v.server.replace(/\.js$/,'t.js')]]){
 if(Array.isArray(che))execFileSync('python3',[...che,BANCO+'/'+nome+'.js'],{cwd:REPO});else if(existsSync(REPO+'/'+che))cpSync(REPO+'/'+che,BANCO+'/'+nome+'.js');}

// ---- file finti: video e foto di un solo colore, allungati quando serve un file pesante (scatola «free»: un lettore MP4 la salta)
const F=n=>readFileSync(QUI+'/banco/finti/'+n),libera=(n,k)=>{const x=Buffer.alloc(n,k);x.writeUInt32BE(n);x.write('free',4);return x;};mkdirSync(FOTO+'/ciro',{recursive:true});mkdirSync(FOTO+'/storie',{recursive:true});
for(const n of ['a.mp4','oriz.mp4','lungo.mp4','cop.jpg'])writeFileSync(FOTO+'/ciro/'+n,F(n));writeFileSync(FOTO+'/ciro/big.mp4',Buffer.concat([F('a.mp4'),libera(conf.pesante,7)]));writeFileSync(FOTO+'/scontrino.jpg',F('cop.jpg'));
conf.storie.forEach((n,i)=>writeFileSync(FOTO+'/storie/'+n,n.endsWith('mp4')?Buffer.concat([F('a.mp4'),libera(15e5+i*2e5,i)]):Buffer.concat([F('cop.jpg'),Buffer.alloc(9+i,i)])));
// ---- le prove: tutti i *.test.mjs del repository
const trova=d=>readdirSync(d,{withFileTypes:true}).flatMap(e=>e.name.startsWith('.')||e.name==='node_modules'?[]:e.isDirectory()?trova(d+'/'+e.name):[d+'/'+e.name]);
const file=trova(REPO).map(f=>f.slice(REPO.length+1)),test=file.filter(f=>f.endsWith('.test.mjs')&&(!voglio.length||voglio.some(v=>f.includes(v)))).sort();
for(const f of file)if(/kit\.mjs$/.test(f)&&!f.startsWith('prove/banco/'))writeFileSync(BANCO+'/'+basename(f),giusto(readFileSync(REPO+'/'+f,'utf8')));
// ---- YouFive com'era quel giorno: una prova vecchia vale con le regole di allora. Copia in cartella, il repository di YouFive non si tocca
const giorni=new Map(),fiveDi=c=>{if(!c)return FIVE;if(!giorni.has(c)){const d=LAV+'/youfive-'+c;try{mkdirSync(d);execFileSync('sh',['-c','git -C "$1" archive "$2" | tar -x -C "$3"','x',FIVE,c,d],{stdio:['ignore','ignore','pipe']});if(!existsSync(d+'/package.json'))throw 0;symlinkSync(FIVE+'/node_modules',d+'/node_modules');giorni.set(c,d);}catch{giorni.set(c,'');}}return giorni.get(c);};
const vivi=new Set(),chiudi=()=>{for(const p of vivi)try{process.kill(-p.pid,'SIGKILL');}catch{}};for(const x of ['SIGINT','SIGTERM'])process.on(x,()=>{chiudi();process.exit(130);});
const lancia=(cmd,a,o,pronto)=>new Promise(ok=>{const p=spawn(cmd,a,{detached:true,...o});vivi.add(p);let t='';const g=x=>{t+=x;if(pronto&&pronto.test(t))ok({p,t});};p.stdout.on('data',g);p.stderr.on('data',g);const s=setTimeout(()=>{t+='\nFERMATA: oltre il tempo massimo';try{process.kill(-p.pid,'SIGKILL');}catch{}},MAX);p.on('close',c=>{clearTimeout(s);vivi.delete(p);try{process.kill(-p.pid,'SIGKILL');}catch{}ok({p,t,c});});});
async function una(f){const c=conf.file[f]||{},t0=Date.now();let five;
 if(c.salta)return {f,salta:c.salta};const ora=new Date().toLocaleTimeString('it-IT',{timeZone:'Europe/Brussels',hour:'2-digit',minute:'2-digit'});if(c.prima&&ora>=c.prima&&!process.env.LOSTESSO)return {f,salta:'usa l’orologio vero di stasera: va lanciata prima delle '+c.prima+' (ora '+ora+')'};if((c.youfive||c.five)&&!FIVE)return {f,salta:'serve YouFive: YOUFIVE=<cartella>'};const casa=c.youfive?fiveDi(c.giorno):'';if(c.youfive&&!casa)return {f,salta:'in YouFive manca il commit '+c.giorno+' (serve la storia intera)'};
 let testo=giusto(readFileSync(REPO+'/'+f,'utf8'));for(const [a,z] of c.cambia||[]){if(!testo.includes(a))return {f,si:0,no:1,t:'prove.json: non trovo «'+a.slice(0,80)+'»'};testo=testo.replaceAll(a,()=>z);}const banco=/kit\.mjs'|'\.\/worker\./.test(testo),dove=banco?BANCO+'/'+f.replaceAll('/','__'):LAV+'/'+f;if(!banco)unlinkSync(dove);writeFileSync(dove,testo);
 const env={...process.env,PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD:'1',BANCO:QUI+'/package.json',MOD:QUI,OUT:FOTO,FOTO,...(c.five?{FIVE}:{})};for(const [k,v] of Object.entries(c.env||{}))env[k]=/^(wk|n30e|prove|tuto|c6|c5|c4)\//.test(v)?LAV+'/'+v:v.replace('FOTO',FOTO).replace('BROWSER',chrome);
 try{if(c.youfive){const s=BANCO+'/'+basename(c.youfive);writeFileSync(s,giusto(readFileSync(REPO+'/'+c.youfive,'utf8')).replaceAll(FIVE+'/',casa+'/').replaceAll("'"+FIVE+"'","'"+casa+"'"));five=await lancia('node',['--experimental-strip-types','--no-warnings',s],{cwd:casa,env},/pronto/i);if(five.c!==undefined)return {f,si:0,no:1,t:'    not ok · YouFive locale non parte\n'+five.t.slice(-1500).replace(/^/gm,'      ')};}
  const r=await lancia('node',['--no-warnings','--test','--test-reporter=tap',dove],{cwd:banco?BANCO:LAV,env}),n=k=>+(r.t.match(new RegExp('^# '+k+' (\\d+)','m'))||[])[1]||0;let si=n('pass'),no=n('fail')+n('cancelled');if(!si&&!no||r.c&&!no)no=no||1;
  return {f,si,no,sk:n('skipped'),t:r.t,s:Math.round((Date.now()-t0)/1000)};}finally{if(five)try{process.kill(-five.p.pid,'SIGKILL');}catch{}}}
const esito=[],porta=new Map(),coda=[...test];
const riga=r=>{esito.push(r);console.log(r.salta?`– ${r.f} · saltata: ${r.salta}`:`${r.no?'✗':'✓'} ${r.f} · ${r.si} verdi${r.no?', '+r.no+' ROSSE':''} · ${r.s||0} s`);if(r.no){const nt=conf.file[r.f]?.nota;if(nt)console.log('    già nota: '+nt);for(const l of r.t.split('\n').filter(l=>/^\s*not ok/.test(l)))console.log('    '+l.trim().slice(0,170));if(dice)console.log(r.t.split('\n').filter(l=>/^\s+(error:|expected:|actual:|name:|stack:)|^\s{4,}\S|FERMATA|# .*Error/.test(l)&&!/duration_ms|type:|location:|node:internal|\.\.\./.test(l)).slice(0,70).map(l=>'      '+l.trim().slice(0,300)).join('\n'));}};
const giro=async()=>{for(;;){const f=coda.shift();if(!f)return;const p=conf.file[f]?.youfive;if(p&&FIVE){const prima=porta.get('five')||Promise.resolve();let via;porta.set('five',new Promise(r=>via=r));await prima;riga(await una(f));via();}else riga(await una(f));}};
console.log(`${test.length} file di prova · browser: ${chrome||'quello di Playwright'} · YouFive: ${FIVE||'no'}\n`);
await Promise.all(Array.from({length:INSIEME},giro));chiudi();
const S=k=>esito.reduce((a,r)=>a+(r[k]||0),0),salt=esito.filter(r=>r.salta);
console.log(`\nVERDI ${S('si')} · ROSSE ${S('no')} · file ${esito.length-salt.length} provati, ${salt.length} saltati`+(S('sk')?` · ${S('sk')} prove saltate dentro i file`:''));
if(process.env.FOTO)console.log('Fotografie: '+FOTO);if(!process.env.TIENI)rmSync(LAV,{recursive:true,force:true});else console.log('Cartella di lavoro: '+LAV);
process.exit(S('no')?1:0);

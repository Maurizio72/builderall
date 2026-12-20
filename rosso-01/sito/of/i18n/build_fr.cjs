// Genera la versione francese dell'Office (office.js + corpo) sostituendo SOLO i testi presenti nel dizionario it→fr.
// Uso: node i18n/build_fr.cjs  (da of/) → scrive i18n/office.fr.js e i18n/office_body.fr.html
const fs=require('fs'),path=require('path');let ts;try{ts=require('typescript');}catch(e){ts=require(require('path').join(__dirname,'../../../banco/node_modules/typescript'));}
const D=__dirname,it=JSON.parse(fs.readFileSync(path.join(D,'it.json'),'utf8')),dict=new Map();
for(const f of ['fr1.txt','fr2.txt','fr3.txt'])if(fs.existsSync(path.join(D,f)))for(const l of fs.readFileSync(path.join(D,f),'utf8').split('\n')){const m=l.match(/^(\d+)\|(.*)$/);if(!m)continue;const k=it[+m[1]];if(k==null)throw new Error('indice '+m[1]);dict.set(k.trim(),m[2].trim());}
for(const l of (fs.existsSync(path.join(D,'extra.txt'))?fs.readFileSync(path.join(D,'extra.txt'),'utf8'):'').split('\n')){const i=l.indexOf('=>');if(i>0)dict.set(l.slice(0,i).trim(),l.slice(i+2).trim());}
const norm=t=>t.replace(/&nbsp;/g,' ').replace(/\s+/g,' ');
let used=new Set();
function one(p){const n=norm(p),k=n.trim();if(!k||!dict.has(k))return p;used.add(k);const lead=p.match(/^\s*/)[0],trail=p.match(/\s*$/)[0];return (lead||(n.startsWith(' ')?' ':''))+dict.get(k)+(trail||(n.endsWith(' ')?' ':''));}
function tr(s){ // testo con eventuale HTML: traduce i tratti di testo e gli attributi visibili
 s=s.replace(/<option((?:\s+selected)?)>([^<]+)<\/option>/g,(m,sel,t)=>dict.has(norm(t).trim())?'<option value="'+t.trim().replace(/"/g,'&quot;')+'"'+sel+'>'+t+'</option>':m); // il valore inviato resta quello italiano
 s=s.replace(/((?:placeholder|title|aria-label|alt)=")([^"]*)(")/g,(m,a,v,b)=>a+one(v)+b);
 let out='',i=0;const re=/<style[\s\S]*?<\/style>|<[^>]*>?/g;let m;
 const first=s.indexOf('>'),lt=s.indexOf('<');
 if(first>=0&&(lt<0||first<lt)){out=s.slice(0,first+1);i=first+1;re.lastIndex=i;} // frammento che inizia dentro un tag
 while((m=re.exec(s))){out+=one(s.slice(i,m.index))+m[0];i=m.index+m[0].length;}
 return out+one(s.slice(i));}
function js(src){const sf=ts.createSourceFile('o.js',src,ts.ScriptTarget.Latest,true),ed=[];
 const tpl=t=>t.replace(/\\/g,'\\\\').replace(/`/g,'\\`').replace(/\$\{/g,'\\${');
 (function w(n){
  if(ts.isStringLiteral(n)){const t=tr(n.text);if(t!==n.text)ed.push([n.getStart(sf),n.end,JSON.stringify(t)]);}
  else if(ts.isNoSubstitutionTemplateLiteral(n)){const t=tr(n.text);if(t!==n.text)ed.push([n.getStart(sf)+1,n.end-1,tpl(t)]);}
  else if(ts.isTemplateExpression(n)){const h=tr(n.head.text);if(h!==n.head.text)ed.push([n.head.getStart(sf)+1,n.head.end-2,tpl(h)]);
   n.templateSpans.forEach(s=>{const l=s.literal,t=tr(l.text);if(t!==l.text)ed.push([l.getStart(sf)+1,l.end-(l.kind===ts.SyntaxKind.TemplateTail?1:2),tpl(t)]);});}
  ts.forEachChild(n,w);})(sf);
 ed.sort((a,b)=>b[0]-a[0]);for(const [a,b,t] of ed)src=src.slice(0,a)+t+src.slice(b);return src;}
const root=path.join(D,'..');
let o=js(fs.readFileSync(path.join(root,'office.js'),'utf8')).split("'it-BE'").join("'fr-BE'");
fs.writeFileSync(path.join(D,'office.fr.js'),o);
fs.writeFileSync(path.join(D,'office_body.fr.html'),tr(fs.readFileSync(path.join(root,'office_body.html'),'utf8')));
const unused=[...dict.keys()].filter(k=>!used.has(k));console.log('voci',dict.size,'usate',used.size,'non usate',unused.length);if(process.argv[2]==='-v')console.log(unused.join('\n'));

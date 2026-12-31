// Anteprime delle email per il SITO DI PROVA, fatte con il codice vero di YouFive. Uso: node n32/anteprime.ts <cartella di five> > n32/anteprime.json
const {reminderEmail}=await import(process.argv[2]+'/src/server/orders/siteReminderEmail.ts');
const o:Record<string,unknown>={};for(const l of ['fr','it','en','nl'])for(const k of ['new','back','pass'])for(const step of k==='new'?[1]:[1,2])for(const b of k==='pass'?[0]:[210,0]){const m=reminderEmail(l,k,{store:'ROSSO',brand:'ROSSO',points:210,days:step===1?27:16,step,firstName:'Marie',link:'#',stop:'#',legal:'ROSSO',balance:b});o[[k,step,l,b?1:0].join('|')]={subject:m.subject,html:m.html};}
console.log(JSON.stringify(o));
export {};

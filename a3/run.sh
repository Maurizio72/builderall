set -e
cd /home/claude/rosso-local/a3; M=/home/claude/rosso-media/wk
python3 build_a3.py $M/wk232.js ../bench/v3.a3.js $M/wk230.js ../bench/worker.a3.js; python3 build_a3.py $M/wk232.js /tmp/xa.js $M/wk231t.js ../bench/worker.a3t.js
cd ../bench; for f in v3.a3 worker.a3 worker.a3t; do cp $f.js /tmp/$f.mjs; node --check /tmp/$f.mjs; done
grep -q "a3:{" bench.mjs || sed -i "s/^const F={/const F={a3:{w:'worker.a3.js',v:'v3.a3.js'},/;s#^   if(u.pathname.endsWith('/site-mine'))#   if(u.pathname.endsWith('/site-profile')){(stub.profLog||(stub.profLog=[])).push(body);if(!stub.prof||stub.prof==='giu')return new MfResponse('',{status:503});const r=stub.prof(body);return MfResponse.json(r,{status:r.error?(r.error==='INVALID_REQUEST'?400:409):200});}\n&#" bench.mjs; echo ok

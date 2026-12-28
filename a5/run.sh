set -e
cd /home/claude/rosso-local/a5; M=/home/claude/rosso-media/wk
python3 build_a5.py $M/wk237.js ../bench/v3.a5.js $M/wk238.js ../bench/worker.a5.js; python3 build_a5.py $M/wk237.js /tmp/xa.js $M/wk239t.js ../bench/worker.a5t.js
cd ../bench; for f in v3.a5 worker.a5 worker.a5t; do cp $f.js /tmp/$f.mjs; node --check /tmp/$f.mjs; done
grep -q "a5:{" bench.mjs || sed -i "s/^const F={/const F={a5:{w:'worker.a5.js',v:'v3.a5.js'},/;s#^   if(u.pathname.endsWith('/site-mine'))#   if(u.pathname.endsWith('/site-prize')){if(!stub.prize||stub.prize==='giu')return new MfResponse('',{status:503});const r=stub.prize(body);return MfResponse.json(r,{status:r.error?409:200});}\n&#" bench.mjs; echo ok

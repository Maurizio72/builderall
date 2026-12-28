set -e
cd /home/claude/rosso-local/a4; M=/home/claude/rosso-media/wk
python3 build_a4.py $M/wk236.js ../bench/v3.a4.js $M/wk234.js ../bench/worker.a4.js; python3 build_a4.py $M/wk236.js /tmp/xa.js $M/wk235t.js ../bench/worker.a4t.js
cd ../bench; for f in v3.a4 worker.a4 worker.a4t; do cp $f.js /tmp/$f.mjs; node --check /tmp/$f.mjs; done
grep -q "a4:{" bench.mjs || sed -i "s/^const F={/const F={a4:{w:'worker.a4.js',v:'v3.a4.js'},/;s#^   if(u.pathname.endsWith('/site-mine'))#   if(u.pathname.endsWith('/site-network')){if(!stub.net||stub.net==='giu')return new MfResponse('',{status:503});const r=stub.net(body);return MfResponse.json(r,{status:r.error?409:200});}\n&#" bench.mjs; echo ok

set -e
cd /home/claude/rosso-local/n7; M=/home/claude/rosso-media/wk
python3 build_n7.py $M/wk240.js ../bench/v3.n7.js $M/wk241.js ../bench/worker.n7.js; python3 build_n7.py $M/wk240.js /tmp/xa.js $M/wk242t.js ../bench/worker.n7t.js
cd ../bench; for f in v3.n7 worker.n7 worker.n7t; do cp $f.js /tmp/$f.mjs; node --check /tmp/$f.mjs; done
grep -q "n7:{" bench.mjs || sed -i "s/^const F={/const F={n7:{w:'worker.n7.js',v:'v3.n7.js'},/;s#^   if(u.pathname.endsWith('/site-mine'))#   if(u.pathname.endsWith('/site-qr')){if(!stub.qr||stub.qr==='giu')return new MfResponse('',{status:503});const r=stub.qr(body);return MfResponse.json(r,{status:r.error?409:200});}\n&#" bench.mjs; echo ok

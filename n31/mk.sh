set -e; cd /home/claude/rosso-media/n31; B=/home/claude/rosso-local/bench
python3 build_n31.py $B/v3.n30.js $B/v3.n31.js; node --check $B/v3.n31.js; grep -q "n31:" $B/bench.mjs || sed -i "7s/const F={/const F={n31:{w:'worker.n30.js',v:'v3.n31.js'},/" $B/bench.mjs; sha256sum $B/v3.n31.js | cut -c1-12

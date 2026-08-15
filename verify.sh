#!/usr/bin/env bash
# verify.sh — run every fixture through the checker and assert it discriminates.
# CI runs this exact file; so can you.
set -uo pipefail
fail=0; acc=0; rej=0
echo "== fixtures =="
for f in examples/*.json; do
  b=$(basename "$f"); [ "$b" = "expected.json" ] && continue
  want=$(python3 -c "import json;print(json.load(open('examples/expected.json')).get('$b','?'))")
  python3 check.py "$f" >/dev/null 2>&1; got=$?
  [ "$got" = 0 ] && acc=$((acc+1)) || rej=$((rej+1))
  if [ "$want" = "$got" ]; then printf "  ok    %-34s %s\n" "$b" "$got"
  else printf "  FAIL  %-34s expected %s got %s\n" "$b" "$want" "$got"; fail=1; fi
done
# A checker that only ever rejects passes every rejection fixture and is useless.
[ "$acc" = 0 ] && { echo "FAIL: no fixture accepted — the accept path is unreachable"; fail=1; }
[ "$rej" = 0 ] && { echo "FAIL: no fixture rejected — the checker cannot discriminate"; fail=1; }
[ "$fail" = 0 ] && echo "PASS — $acc accepted, $rej rejected" || echo "FAIL"
exit $fail

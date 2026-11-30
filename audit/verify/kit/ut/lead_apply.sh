#!/bin/bash
# usage: SCRATCH=<scratchpad> lead_apply.sh SLUG "commit summary" "resume line"
set -e
cd "$(dirname "$0")/../../../.."
: "${SCRATCH:?set SCRATCH to the session scratchpad dir}"
python3 -I audit/verify/leads/add_results.py --apply | tail -2
timeout 500 python3 -m unittest tests.test_campground_schema tests.test_closures tests.test_season_filter tests.test_link_labels tests.test_campground_store 2>&1 | tail -1
python3 -I - "$3" <<'PY'
import sys,re
p='audit/verify/kit/ut/RESUME_UT.md'; s=open(p).read().rstrip('\n')+'\n'+sys.argv[1]+'\n'
m=re.search(r'next id (\d+)', sys.argv[1], re.I)
if m: s=re.sub(r'Next id \d+\.', f'Next id {m.group(1)}.', s, count=1)
open(p,'w').write(s)
PY
git add campgrounds.json campgrounds_audit.json audit/verify/leads/results/$1.json audit/verify/leads/verdicts.jsonl audit/verify/asks.md audit/verify/kit/ut/RESUME_UT.md audit/verify/kit/ca/RESUME_CA.md
git commit -q -m "$2

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Enq74rtCsaKtBVaTPjYxPp"
git log --oneline -1
rm -rf $SCRATCH/lead-$1 $SCRATCH/lead-$1_prompt.txt

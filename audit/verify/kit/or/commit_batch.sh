#!/bin/bash
# usage: SCRATCH=<scratchpad> [CLAUDE_SESSION_URL=...] commit_batch.sh p3-NNN "resume line" "commit subject"
# Runs the schema tests, copies the verifier's notes, appends the RESUME_OR.md line, bumps NEXT, commits explicit paths, cleans scratch.
set -eo pipefail
cd "$(dirname "$0")/../../../.."
: "${SCRATCH:?set SCRATCH to the session scratchpad dir}"; S=$SCRATCH; N=$1
timeout 500 ~/.virtualenvs/ekko/bin/python -m unittest tests.test_campground_schema tests.test_closures tests.test_season_filter tests.test_link_labels 2>&1 | tail -1
cp $S/$N/OR_NOTES_$N.md audit/verify/kit/or/ 2>/dev/null || echo "no notes file"
NX="p3-$(( $(ls audit/verify/batches/ | grep -o "^p3-[0-9]*" | cut -d- -f2 | sort -n | tail -1) + 1 ))"
python3 -I - "$N" "$2" "$NX" "$(date +%F)" <<'PY'
import sys,re
N,line,NX,D=sys.argv[1:]
p='audit/verify/kit/or/RESUME_OR.md'; t=open(p).read().rstrip('\n')+'\n'+f'- {N} ({D}): {line}\n'
t=re.sub(r'NEXT: p3-\d+\.', f'NEXT: {NX}.', t, count=1); open(p,'w').write(t)
PY
git add campgrounds.json campgrounds_audit.json audit/verify/criteria_drops.py audit/verify/removals.json audit/verify/results/applied audit/verify/criteria_followups.md audit/verify/waterfront_leads.md audit/verify/asks.md audit/verify/kit/or audit/verify/leads/or_leads.txt
git commit -q -m "$3

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>${CLAUDE_SESSION_URL:+
Claude-Session: $CLAUDE_SESSION_URL}"
git log --oneline -1
cd "$S" && find . -maxdepth 1 \( -name "$N" -o -name "${N}_*" -o -name "post_$N.py" \) -exec rm -r -- {} +

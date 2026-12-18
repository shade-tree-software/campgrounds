#!/bin/bash
# usage: SCRATCH=<session scratchpad> build_batch.sh p3-NNN  -> builds AL batch (11) + agent brief, prints the ids
set -eo pipefail
cd "$(dirname "$0")/../../../.."
: "${SCRATCH:?set SCRATCH to the session scratchpad dir}"; S=$SCRATCH; N=$1
python3 -I audit/verify/queue.py --batch $N --state AL --limit 11 >/dev/null && python3 -I audit/verify/kit/al/mkpara_al.py $S $N >/dev/null && python3 -I audit/verify/kit/mkbrief_mo.py $S $N $S/${N}_para.txt >/dev/null && mkdir -p $S/$N && cp -r audit/verify/kit/il/tools $S/$N/tools
IDS=$(python3 -I -c "import json;print(', '.join(str(x['entry']['id']) for x in json.load(open('audit/verify/batches/$N.json'))))")
sed -i "s/(12 entries)/(11 entries)/" $S/${N}_prompt.txt
sed -e "s#SCRATCH#$S#g" -e "s/p3-NNN/$N/g" -e "s/: IDS\./: $IDS./" audit/verify/kit/al/agent_prompt_template.txt > $S/${N}_agent.txt
printf '\n' >> $S/${N}_agent.txt; cat audit/verify/kit/al/lessons.txt >> $S/${N}_agent.txt; echo "$IDS"

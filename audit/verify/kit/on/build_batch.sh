#!/bin/bash
# usage: SCRATCH=<session scratchpad> build_batch.sh p3-NNN  -> builds OR batch (11) + agent brief, prints the ids
set -eo pipefail
cd "$(dirname "$0")/../../../.."
: "${SCRATCH:?set SCRATCH to the session scratchpad dir}"; S=$SCRATCH; N=$1
python3 -I audit/verify/queue.py --batch $N --state ON --limit 11 >/dev/null && python3 -I audit/verify/kit/on/mkpara_on.py $S $N >/dev/null && python3 -I audit/verify/kit/mkbrief_mo.py $S $N $S/${N}_para.txt >/dev/null && mkdir -p $S/$N && cp -r audit/verify/kit/il/tools $S/$N/tools
sed -i "s/(12 entries)/(11 entries)/" $S/${N}_prompt.txt
IDS=$(python3 -I -c "import json;print(', '.join(str(x['entry']['id']) for x in json.load(open('audit/verify/batches/$N.json'))))")
sed -e "s#SCRATCH#$S#g" -e "s/p3-NNN/$N/g" -e "s/: IDS\./: $IDS./" audit/verify/kit/on/agent_prompt_template.txt > $S/${N}_agent.txt
printf '\n' >> $S/${N}_agent.txt; cat audit/verify/kit/on/lessons.txt >> $S/${N}_agent.txt; echo "$IDS"

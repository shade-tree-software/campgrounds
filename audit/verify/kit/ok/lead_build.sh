#!/bin/bash
# usage: SCRATCH=<your session scratchpad> lead_build.sh NUM SLUG
#   -> writes $SCRATCH/lead-SLUG_prompt.txt (agent prompt for lead NUM of audit/verify/leads/ok_leads.txt)
set -e
: "${SCRATCH:?set SCRATCH to the session scratchpad dir}"
K="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$SCRATCH/lead-$2"
sed -e "s/{NUM}/$1/g" -e "s/{SLUG}/$2/g" -e "s#{SCRATCH}#$SCRATCH#g" "$K/lead_template.txt" > "$SCRATCH/lead-$2_prompt.txt"
grep -c "$2" "$SCRATCH/lead-$2_prompt.txt"

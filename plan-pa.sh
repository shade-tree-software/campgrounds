#!/usr/bin/env bash
# Move trip plans between this machine and the live PythonAnywhere app.
#
# Plans live in gitignored trip_data/trip_plans/ (they carry future dates and
# start from home; the repo is public), so git can't carry them. This is the
# round trip instead:
#
#   ./plan-pa.sh status              # every plan, here and on PA, and which side changed
#   ./plan-pa.sh pull [slug ...]     # PA -> here (no slug = every plan PA has)
#   ./plan-pa.sh push slug [...]     # here -> PA
#   ./plan-pa.sh pull --force slug   # take PA's copy over unpushed local edits
#
# Down uses the read-only sync key (~/.ssh/pa_sync_ed25519, rrsync -ro); up uses
# the deploy key's `put-plan` command (~/.ssh/pa_deploy_ed25519, forced command
# pa-deploy-remote.sh), which writes only <slug>.json in PA's plans folder.
#
# Neither side can silently overwrite the other. trip_data/trip_plans/.pa_synced.json
# records the sha256 of PA's copy as of the last pull or push. A push sends that
# hash and PA refuses if its copy has changed since (someone uploaded from
# elsewhere); a pull refuses to replace a local file edited since then.
# Only <slug>.json moves; a readable .md beside it stays local.
set -euo pipefail

PA_HOST=shadetreesoftware@ssh.pythonanywhere.com
SYNC_KEY="$HOME/.ssh/pa_sync_ed25519"
DEPLOY_KEY="$HOME/.ssh/pa_deploy_ed25519"
HERE="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
DIR="$HERE/trip_data/trip_plans"
STATE="$DIR/.pa_synced.json"
SLUG_RE='^[A-Za-z0-9][A-Za-z0-9_-]{0,80}$'
SSH_OPTS=(-o StrictHostKeyChecking=accept-new -o IdentitiesOnly=yes
          -o PasswordAuthentication=no -o BatchMode=yes)

die() { echo "plan-pa: $*" >&2; exit 1; }
sha() { sha256sum "$1" | cut -d' ' -f1; }

mkdir -p "$DIR"
[ -f "$STATE" ] || echo '{}' >"$STATE"

recorded() {   # the PA hash we last saw for a slug, or "new"
  python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1])).get(sys.argv[2], "new"))' "$STATE" "$1"
}
record() {     # remember PA's hash for a slug
  python3 -I -c '
import json, os, sys
p, slug, h = sys.argv[1:]
d = json.load(open(p)); d[slug] = h
tmp = p + ".tmp"
with open(tmp, "w") as f:
    json.dump(d, f, indent=1, sort_keys=True); f.write("\n")
os.replace(tmp, p)' "$STATE" "$1" "$2"
}

# Fetch PA's plans into a temp dir (small: a plan is ~20 KB).
fetch_remote() {
  [ -f "$SYNC_KEY" ] || die "sync key $SYNC_KEY not found"
  REMOTE="$(mktemp -d)"
  trap 'rm -rf "$REMOTE"' EXIT
  # A PA with no plans folder yet is normal, not an error.
  rsync -rt --exclude='.*' --include='*.json' --exclude='*' \
    -e "ssh ${SSH_OPTS[*]} -i $SYNC_KEY" \
    "$PA_HOST:/trip_data/trip_plans/" "$REMOTE/" 2>/dev/null || true
}

cmd="${1:-status}"; shift || true
FORCE=0
ARGS=()
for a in "$@"; do
  case "$a" in
    --force) FORCE=1 ;;
    -*) die "unknown option $a" ;;
    *) [[ "$a" =~ $SLUG_RE ]] || die "bad plan name '$a'"; ARGS+=("${a%.json}") ;;
  esac
done

case "$cmd" in
  status)
    fetch_remote
    slugs="$(for f in "$DIR"/*.json "$REMOTE"/*.json; do
               if [ -e "$f" ]; then basename "$f" .json; fi; done | sort -u)"
    [ -n "$slugs" ] || { echo "no plans here or on PA"; exit 0; }
    for s in $slugs; do
      l="$DIR/$s.json"; r="$REMOTE/$s.json"; rec="$(recorded "$s")"
      if [ -f "$l" ] && [ -f "$r" ]; then
        lh="$(sha "$l")"; rh="$(sha "$r")"
        if [ "$lh" = "$rh" ]; then st="in sync"
        elif [ "$rh" = "$rec" ]; then st="edited here - push to upload"
        elif [ "$lh" = "$rec" ]; then st="changed on PA - pull to update"
        else st="CHANGED ON BOTH SIDES - pull --force or push after pulling"; fi
      elif [ -f "$l" ]; then st="here only - push to upload"
      else st="on PA only - pull to fetch"; fi
      printf '  %-40s %s\n' "$s" "$st"
    done
    ;;
  pull)
    fetch_remote
    if [ ${#ARGS[@]} -eq 0 ]; then
      for f in "$REMOTE"/*.json; do [ -e "$f" ] && ARGS+=("$(basename "$f" .json)"); done
      [ ${#ARGS[@]} -gt 0 ] || { echo "PA has no plans"; exit 0; }
    fi
    rc=0
    for s in "${ARGS[@]}"; do
      r="$REMOTE/$s.json"; l="$DIR/$s.json"
      [ -f "$r" ] || { echo "  $s: not on PA" >&2; rc=1; continue; }
      rh="$(sha "$r")"
      if [ -f "$l" ] && [ "$(sha "$l")" != "$rh" ] && [ "$(sha "$l")" != "$(recorded "$s")" ] \
         && [ $FORCE -eq 0 ]; then
        echo "  $s: SKIPPED - edited here since the last pull/push (push it, or pull --force to discard)" >&2
        rc=1; continue
      fi
      cp "$r" "$l.tmp" && mv -f "$l.tmp" "$l"
      record "$s" "$rh"
      echo "  $s: pulled"
    done
    exit $rc
    ;;
  push)
    [ ${#ARGS[@]} -gt 0 ] || die "push needs a plan name"
    [ -f "$DEPLOY_KEY" ] || die "deploy key $DEPLOY_KEY not found"
    rc=0
    for s in "${ARGS[@]}"; do
      l="$DIR/$s.json"
      [ -f "$l" ] || { echo "  $s: no such plan here" >&2; rc=1; continue; }
      # Same shape check as the app and PA, before spending the round trip.
      python3 -I -c '
import json, sys
p = json.load(open(sys.argv[1], encoding="utf-8"))
assert isinstance(p, dict) and isinstance(p.get("stops"), list)' "$l" 2>/dev/null \
        || { echo "  $s: not a plan (JSON object with a stops list)" >&2; rc=1; continue; }
      if out="$(ssh "${SSH_OPTS[@]}" -i "$DEPLOY_KEY" "$PA_HOST" \
                  "put-plan $s $(recorded "$s")" <"$l" 2>&1 | grep -v '^<<<<<<:>~')"; then
        record "$s" "$(sha "$l")"
        echo "  $s: $out"
      else
        echo "  $s: $out" >&2; rc=1
      fi
    done
    exit $rc
    ;;
  -h|--help|help) sed -n '2,21p' "$0" ;;
  *) die "unknown command '$cmd' (status, pull, push)" ;;
esac

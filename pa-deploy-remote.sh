#!/usr/bin/env bash
# Forced command for the deploy key. Lives on PythonAnywhere; runs THERE.
#
# ~/.ssh/authorized_keys pins this script to the deploy key:
#
#   command="/home/shadetreesoftware/campgrounds/pa-deploy-remote.sh",restrict ssh-ed25519 AAAA… deploy
#
# With command= set, sshd ignores whatever the client asked to run and executes
# this instead, handing the client's request over in $SSH_ORIGINAL_COMMAND. So
# the key cannot run arbitrary commands: `ssh -i deploy_key pa 'rm -rf ~/photo_uploads'`
# lands here, matches nothing in the case below, and is refused. That is the whole
# point of the key — it can redeploy and upload a trip plan (put-plan, below),
# and it can do nothing else. `restrict` adds
# no port/agent/X11 forwarding and no PTY.
#
# Keep this allowlist SMALL and keep every branch free of client-supplied data:
# anything interpolated from $SSH_ORIGINAL_COMMAND into a shell command would
# hand back exactly the arbitrary execution the forced command took away.
set -euo pipefail

REPO=/home/shadetreesoftware/campgrounds
# This host also runs the timeline app; only ever reload ekko's worker.
WSGI=/var/www/ekko-shadetreesoftware_pythonanywhere_com_wsgi.py
# Tracked in git AND written by the live admin UI — the files a pull can fight
# with. Reported by `status` so the client can refuse before pulling.
DATA_FILES="campgrounds.json roadside.json"

case "${SSH_ORIGINAL_COMMAND:-deploy}" in
  status)
    # Read-only: fetch and report. Never modifies the working tree.
    cd "$REPO"
    git fetch --quiet
    echo "HEAD=$(git log --oneline -1)"
    echo "COUNT=$(git rev-list --count HEAD..@{u})"
    echo "DIRTY=$(git status --porcelain -- $DATA_FILES | awk '{print $2}' | tr '\n' ' ')"
    echo "TOUCHED=$(git diff --name-only HEAD..@{u} -- $DATA_FILES | tr '\n' ' ')"
    git log --oneline HEAD..@{u} | sed 's/^/INCOMING=/'
    ;;
  reconcile)
    # Called by capture-pa-edits.sh AFTER it has committed and pushed the live
    # UI edits. PA's working copy is then byte-for-byte what the new upstream
    # commit contains, but git still sees the file as locally modified, so the
    # next `git pull` would refuse. Drop the working copy so the pull can land.
    #
    # This is the ONE place that discards live edits, so it is guarded by
    # content: the working file's blob hash must equal the blob in the upstream
    # commit. If they differ by so much as a byte — someone saved another edit
    # in the meantime — it refuses and leaves the file alone, and the next
    # capture picks the edit up. So it can only ever discard data that is
    # already committed and pushed.
    cd "$REPO"
    git fetch --quiet
    for f in $DATA_FILES; do
      git diff --quiet -- "$f" && continue
      live="$(git hash-object "$f")"
      want="$(git rev-parse "@{u}:$f" 2>/dev/null || echo none)"
      if [ "$live" = "$want" ]; then
        git checkout -- "$f"
        echo "reconciled: $f (byte-identical to the pushed commit)"
      else
        echo "SKIPPED: $f differs from the pushed commit — left untouched" >&2
      fi
    done
    ;;
  deploy|deploy-no-reload)
    cd "$REPO"
    # --ff-only so a diverged or conflicting live tree fails loudly rather than
    # merging on the host nobody watches.
    git pull --ff-only
    if [ "${SSH_ORIGINAL_COMMAND:-deploy}" = "deploy" ]; then
      touch "$WSGI"
    fi
    git log --oneline -1
    ;;
  put-plan\ *)
    # Upload one trip plan (AWH 2026-11-30): `put-plan <slug> <expect>` with the
    # plan's JSON on stdin, written to trip_data/trip_plans/<slug>.json. Driven
    # by plan-pa.sh. This widens the key from "redeploy" to "redeploy, and write
    # plan files in that one gitignored folder" — nothing else.
    #
    # Client data reaches only three places, none of them a shell: `read`
    # splits the words (no eval, no globbing), both words must match strict
    # patterns before use, and the body is bytes on stdin that python only
    # parses as JSON. The slug pattern is the app's own (trip_plans.SLUG_RE),
    # so it can hold no '/', no '..' and no leading dot.
    #
    # <expect> guards against overwriting an edit made on PA since the client
    # last pulled: the sha256 of the copy the client started from, or `new` for
    # a plan PA must not already have. Anything else, or a mismatch, refuses.
    read -r _cmd slug expect extra <<<"$SSH_ORIGINAL_COMMAND"
    if [ -n "${extra:-}" ] \
       || ! [[ "${slug:-}" =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,80}$ ]] \
       || ! [[ "${expect:-}" =~ ^([0-9a-f]{64}|new)$ ]]; then
      echo "refused: usage put-plan <slug> <sha256|new>" >&2
      exit 2
    fi
    dir="$REPO/trip_data/trip_plans"
    mkdir -p "$dir"
    target="$dir/$slug.json"
    if [ -e "$target" ]; then
      have="$(sha256sum "$target" | cut -d' ' -f1)"
    else
      have=new
    fi
    if [ "$have" != "$expect" ]; then
      echo "refused: PA's copy of $slug changed since your last pull (PA has ${have:0:12}, you started from ${expect:0:12}); pull it again" >&2
      exit 3
    fi
    tmp="$(mktemp "$dir/.upload.XXXXXX")"
    trap 'rm -f "$tmp"' EXIT
    # 2 MB cap: a 28-day plan is ~20 KB. One byte over the cap means truncated.
    head -c 2000001 >"$tmp"
    if [ "$(stat -c %s "$tmp")" -gt 2000000 ]; then
      echo "refused: plan larger than 2 MB" >&2
      exit 2
    fi
    if ! python3 -I -c '
import json, sys
plan = json.load(open(sys.argv[1], encoding="utf-8"))
assert isinstance(plan, dict) and isinstance(plan.get("stops"), list)
' "$tmp" 2>/dev/null; then
      echo "refused: not a plan (JSON object with a stops list)" >&2
      exit 2
    fi
    chmod 644 "$tmp"
    mv -f "$tmp" "$target"
    trap - EXIT
    echo "uploaded: $slug.json sha256=$(sha256sum "$target" | cut -d' ' -f1)"
    ;;
  *)
    echo "refused: this key may only run 'status', 'reconcile', 'deploy', 'deploy-no-reload' or 'put-plan'" >&2
    exit 2
    ;;
esac

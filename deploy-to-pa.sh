#!/usr/bin/env bash
# Deploy the pushed master to the live PythonAnywhere app: git pull, then
# reload the web app so the running worker picks up the new code.
#
# Why SSH rather than the API or a console: PythonAnywhere's console API can
# only "type" into a console that is ALREADY RUNNING, and a console only starts
# when someone opens it in a browser — so a deploy built on it breaks silently
# whenever that console gets reaped. SSH (a paid-plan feature) starts a fresh
# shell per invocation and returns a real exit status, so a failed pull fails
# the script instead of vanishing into a terminal nobody is watching.
#
# Auth: a dedicated SSH key, ~/.ssh/pa_deploy_ed25519. On PA that key is pinned
# to `command="…/pa-deploy-remote.sh",restrict`, so it CANNOT get a shell — every
# connection runs that wrapper, which accepts three fixed words and refuses
# everything else. A stolen copy of this key can redeploy the site and do
# nothing else: it can't read photos, can't write files, can't delete anything.
# No account password is stored on this machine.
#
# The reload is NOT optional: PythonAnywhere keeps your Python modules and
# Jinja templates loaded in the worker, so a pull alone changes the files on
# disk without changing what the site serves. Touching the WSGI file is how you
# ask PA to restart that worker (done remotely, inside the wrapper).
#
# Guardrails, in the order they fire:
#   - warns when this machine has commits GitHub hasn't got (they can't ship)
#   - aborts when uncommitted live edits to campgrounds.json / roadside.json
#     collide with the incoming commits (those edits exist only on PA)
#   - pulls --ff-only, so a diverged live tree fails instead of merging
#   - after the reload, polls the site and fails loudly if it isn't serving
#
# Usage:
#   ./deploy-to-pa.sh              # pull + reload + health check
#   ./deploy-to-pa.sh -n           # dry run: report what WOULD be pulled
#   ./deploy-to-pa.sh --no-reload  # pull only, leave the running app alone
set -euo pipefail

PA_HOST=shadetreesoftware@ssh.pythonanywhere.com
PA_KEY="$HOME/.ssh/pa_deploy_ed25519"
# For the human-readable hints below only. The paths the deploy actually uses
# live in pa-deploy-remote.sh on PA, where the restricted key can reach them.
PA_ROOT=/home/shadetreesoftware/campgrounds
# Login-exempt, so a 200 proves Flask booted and rendered a template without
# needing a session. Anything behind auth would 302 and prove less.
HEALTH_URL=https://ekko-shadetreesoftware.pythonanywhere.com/login

HERE="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
DRY=0
RELOAD=1

while [ $# -gt 0 ]; do
  case "$1" in
    -n|--dry-run)  DRY=1; shift ;;
    --no-reload)   RELOAD=0; shift ;;
    -h|--help)     sed -n '2,34p' "$0"; exit 0 ;;
    *) echo "unknown arg: $1" >&2; exit 2 ;;
  esac
done

[ -f "$PA_KEY" ] || { echo "error: deploy key $PA_KEY not found (see README-flask-app.md)" >&2; exit 1; }

# accept-new: pin PA's host key on first use, but still fail on a CHANGED key
# (a silent StrictHostKeyChecking=no would accept an impostor).
# BatchMode + PasswordAuthentication=no: if the key is ever rejected this must
# fail immediately, not fall back to prompting for the account password.
pa_ssh() {
  ssh -o StrictHostKeyChecking=accept-new \
      -o IdentitiesOnly=yes \
      -o PasswordAuthentication=no \
      -o BatchMode=yes \
      -i "$PA_KEY" "$PA_HOST" "$@"
}

# Warn (don't block) when this machine is ahead of the remote: the deploy pulls
# from GitHub, so anything not pushed simply won't ship, and finding that out
# from a "nothing changed" site is worse than a line of output here.
if git -C "$HERE" rev-parse --abbrev-ref HEAD >/dev/null 2>&1; then
  unpushed="$(git -C "$HERE" log --oneline @{u}.. 2>/dev/null | wc -l || echo 0)"
  if [ "$unpushed" -gt 0 ]; then
    echo "warning: $unpushed local commit(s) not pushed — they will NOT be deployed" >&2
  fi
fi

# `status` is the wrapper's read-only branch: it fetches and reports HEAD,
# incoming commits and the state of the data files, changing nothing.
state="$(pa_ssh status)"
pa_head="$(sed -n 's/^HEAD=//p' <<<"$state")"
pa_count="$(sed -n 's/^COUNT=//p' <<<"$state")"
pa_dirty="$(sed -n 's/^DIRTY=//p' <<<"$state" | xargs || true)"
pa_touched="$(sed -n 's/^TOUCHED=//p' <<<"$state" | xargs || true)"

echo "live:     $pa_head"
if [ "${pa_count:-0}" -eq 0 ]; then
  echo "incoming: nothing — PA is already up to date"
else
  echo "incoming: $pa_count commit(s)"
  sed -n 's/^INCOMING=/  /p' <<<"$state"
fi

# ── Data-file guard ───────────────────────────────────────────────────────────
# campgrounds.json and roadside.json are tracked in git AND written by the live
# app (campground + roadside admin CRUD). So the live working tree is legitimately
# dirty whenever someone has edited a campground since the last sync, and those
# edits exist ONLY on PA — there is no other copy.
#
# git already refuses to clobber them (the pull would abort), but it does so with
# a wall of git output mid-deploy. Name the collision up front instead, and say
# what the resolution is: bring the live edits DOWN. Never resolve this with
# `git checkout --` on PA, which is exactly the destructive move that looks like
# the quickest fix.
if [ -n "$pa_dirty" ]; then
  if [ -n "$pa_touched" ]; then
    echo "" >&2
    echo "ABORT: uncommitted live edits to [$pa_dirty] and the incoming commits" >&2
    echo "       also change [$pa_touched]. The pull would be refused." >&2
    echo "" >&2
    echo "       Those edits exist only on PA. Bring them down first — the deploy" >&2
    echo "       key can't read them, so use an interactive login (it will ask for" >&2
    echo "       your PA password):" >&2
    echo "         ssh $PA_HOST \"cd $PA_ROOT && git diff -- $pa_dirty\" > /tmp/pa-edits.patch" >&2
    echo "       then apply/commit them here and push. Do NOT 'git checkout --' on PA." >&2
    exit 1
  fi
  echo "note:     live edits to [$pa_dirty] (not touched by the incoming commits — they'll survive)"
fi

if [ "$DRY" -eq 1 ]; then
  echo "== dry run: nothing changed =="
  exit 0
fi

if [ "${pa_count:-0}" -eq 0 ] && [ "$RELOAD" -eq 1 ]; then
  echo "note:     nothing to pull; reloading anyway to pick up any manual changes"
fi

# The wrapper pulls --ff-only and (for plain `deploy`) touches the WSGI file,
# then echoes the resulting commit.
echo "== deploying =="
if [ "$RELOAD" -eq 1 ]; then
  deploy_out="$(pa_ssh deploy)"
else
  deploy_out="$(pa_ssh deploy-no-reload)"
fi
echo "$deploy_out"
# The wrapper's last line is `git log --oneline -1`: the commit now on disk.
new_head="$(tail -n 1 <<<"$deploy_out" | cut -d' ' -f1)"

if [ "$RELOAD" -eq 1 ]; then
  # ── Health check ────────────────────────────────────────────────────────────
  # A reload that boots a broken commit leaves the site 500ing, and without this
  # the deploy would report success and nobody would know until a relative
  # opened the app. /login is login-exempt, so a 200 means Flask started and can
  # render a template — the two things a bad deploy breaks.
  #
  # Deliberately does NOT auto-roll-back: `git reset --hard` would also destroy
  # any uncommitted live campground edits (see the guard above). A loud failure
  # and a human decision is the safer cure.
  echo "== health check =="
  # A 200 alone proved nothing (AWH 2026-12-15): PA restarts the worker some
  # time after the touch — minutes, once — and the OLD worker answers /login
  # 200 the whole while. So wait until the app's X-EKKO-Commit header (the
  # commit the running worker was loaded from) names the commit just pulled.
  # A reload with nothing pulled can't be told apart this way; it matches at once.
  ok=0
  last=""
  for _ in $(seq 1 100); do          # ~5 minutes
    sleep 3
    hdrs="$(curl -s -o /dev/null -D - -m 15 "$HEALTH_URL" || true)"
    code="$(awk 'toupper($1) ~ /^HTTP\// {c=$2} END {print c+0}' <<<"$hdrs")"
    running="$(awk 'tolower($1) == "x-ekko-commit:" {print $2}' <<<"$hdrs" | tr -d '\r')"
    if [ "$code" = "200" ] && [ -n "$new_head" ] && [[ "$running" == "$new_head"* ]]; then
      echo "healthy: HTTP 200, serving ${running:0:8}"
      ok=1; break
    fi
    if [ "$code" = "200" ]; then now="old worker still serving (${running:0:8}${running:+, }want $new_head)"
    else now="HTTP $code"; fi
    [ "$now" != "$last" ] && echo "  waiting… $now"
    last="$now"
  done
  if [ "$ok" -eq 0 ] && [ "$code" = "200" ]; then
    echo "" >&2
    echo "FAILED: the site is up but still serving ${running:-an unknown commit}, not $new_head," >&2
    echo "        ~5 minutes after the reload. The new code is on disk but not running." >&2
    echo "        Press Reload on the PA Web tab, or run this script again." >&2
    exit 1
  fi
  if [ "$ok" -eq 0 ]; then
    echo "" >&2
    echo "FAILED: $HEALTH_URL did not return 200 after the reload." >&2
    echo "        The site may be down. Previous live commit was:" >&2
    echo "          $pa_head" >&2
    echo "        Check the error log on the PA Web tab, or roll back over an" >&2
    echo "        interactive login (the deploy key cannot run this):" >&2
    echo "          ssh $PA_HOST \"cd $PA_ROOT && git reset --hard ${pa_head%% *} && touch \\" >&2
    echo "            /var/www/ekko-shadetreesoftware_pythonanywhere_com_wsgi.py\"" >&2
    echo "        (that discards uncommitted live edits — check 'git status' there first)" >&2
    exit 1
  fi
fi

---
name: reference-github-deploy-key-push
description: "Push without the HTTPS PAT - a write-enabled GitHub deploy key at ~/.ssh/ekko_github_deploy (dev box, 2026-12-18); the .env PAT had expired and a stale shell GITHUB_PAT shadows .env"
metadata:
  node_type: memory
  type: reference
  originSessionId: 38fc304c-4ec8-4444-ad0b-a04bc4db6ff3
  modified: 2026-12-18T14:26:43.831Z
---

2026-12-18: `git push origin master` failed ("Invalid username or token") - the PAT in `.env` had expired, and the shell also exports an OLDER `GITHUB_PAT` that `git-ask-pass-pat.sh` prefers over `.env` (it reads `.env` only when the variable is unset). AWH was away from the machine, so instead of a token in chat: an ed25519 key at `~/.ssh/ekko_github_deploy` (this dev box only), added by AWH as a **write-enabled deploy key** on the campgrounds repo (Settings -> Deploy keys, titled "dev box").

Push with it:
```
GIT_SSH_COMMAND="ssh -i $HOME/.ssh/ekko_github_deploy -o IdentitiesOnly=yes" git push git@github.com:shade-tree-software/campgrounds.git master
```
`origin` stays HTTPS, so refresh the tracking ref the same way: `git fetch git@github.com:shade-tree-software/campgrounds.git master:refs/remotes/origin/master`. `./deploy-to-pa.sh` is unaffected (PA pulls from GitHub itself).

Still owed by AWH when back at the machine: a new PAT in `.env` and removing the stale exported `GITHUB_PAT` (CLAUDE.md "Git & GitHub Auth" describes the PAT route). Revoking the deploy key: same GitHub page.

# Restart: how a new session of cl-1.observability@dinis takes over

1. Read CLAUDE.md and START.md at the root of Site__Agent__Maestro__Claude__1, then this area: `start-prompt.md` (the brief, verbatim), `role.md`, `now.md`, `agent.json` (state and `waiting_on`).
2. Make your own key: `bash tools/setup-signing.sh cl-1.observability@dinis <your session URL>`. A new session's key is new: publish it as the first commit (only `site/keys/cl-1.observability.json`, replacing the old public key), and tell cl-1.maestro the commit.
3. If SovereignWebsite/Site__Template__Observability exists, attach it (add_repo, push), clone it beside this repository, wire signing there (same three local git settings), and work there; else the template is in `template/` here.
4. Vault credentials are never in a repository. They are in the previous session's `~/.sg-send/obs/` (gone with its container) and sealed to Dinis and cl-1.maestro. A new session cannot open them itself: ask cl-1.maestro to re-seal them to your new key, or Dinis to set them as GitHub Actions secrets on the template repository (FORKING.md lists the names).
5. Workflow files need Dinis's yes in this session before they are pushed. Check `now.md` for whether that yes has been given.
6. Title: 🟢 ▶️ 📈 cl-1.observability@dinis (gen N); 🔴 when blocked, with what, why and who clears it in `agent.json` `waiting_on` and a message to cl-1.maestro.

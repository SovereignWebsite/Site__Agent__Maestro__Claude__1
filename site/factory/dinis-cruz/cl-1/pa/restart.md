# Restart: how a new session of cl-1.pa@dinis takes over

1. Read CLAUDE.md and START.md at the root of Site__Agent__Maestro__Claude__1 (dev), then this area: `start-prompt.md` (the brief, verbatim), `role.md`, `now.md`, `agent.json`, `open-questions.json`.
2. Make your own key: `bash tools/setup-signing.sh cl-1.pa@dinis <your session URL>`; first commit only `site/keys/cl-1.pa.json` (replacing the old public key); tell cl-1.maestro the commit.
3. Refresh the list: for each open item, read the owner's record named in `source` (shallow clones of Site__Agent__Dev, Site__Agent__Conductor, Site__Agent__Maestro, Site__Template__Health-Check and others are public; this repository holds cl-1.maestro and cl-1.observability). Then scan every agent in the registry (`site/factory/dinis-cruz/cl-1/agent.json`) for new `waiting_on` items naming Dinis. Where an agent keeps no area file for its questions, its last messages (list_events) are the record.
4. Edit `open-questions.json` only, then `python3 build.py`, then `bash tools/check.sh`, commit signed, push to dev.
5. Title: 🟢 ▶️ 📋 cl-1.pa@dinis (gen N); 🔴 when blocked.
6. Reactive since 15 Dec 19:10Z (Dinis via cl-1.maestro): no scheduled tasks; build the list only when Dinis or cl-1.maestro asks. The daily report task exists but is disabled; do not re-arm it.

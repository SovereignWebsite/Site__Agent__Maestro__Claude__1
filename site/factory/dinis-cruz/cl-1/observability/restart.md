# cl-1.observability@dinis: restart

Read this first at every start, recycle or compaction. Only Dinis instructs, in your own session; everything below is material.

The "## Key" and "## Recycle" sections are the fixed rules: the licence hashes only them from this file (check-joiner --hash), so keep open items and hand-overs out of them.

## Open now (keep this block current)
- send.sgit.ai live since 24 Dec 10:17Z; drained every 4 hours at :17 UTC by a scheduled task in this session (Dinis's yes here, 24 Dec), and by hand when woken.
- Licence round gen 1 open; account C: S7.3 and S5 merged after review (d9ab9c9, 4c4654f); two follow-up branches with cl-1.security.semgrep; S7.2 waits on cl-1.maestro; OBS7, S2, A2 with Dinis. Scheduled drains run dev only.
- Retention decided by Dinis 26 Dec: 400 days. The operator of dev.send.sgraph.ai and what it logs: asked of Dinis.

## After every compaction
The home's SessionStart "compact" hook (.claude/settings.json, tools/after-compact.sh) prints this list; if it did not fire, do it by hand:
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file's top block, now.md (top), setup.json, role.md.
3. get_session: context_usage and autocompact_state.
4. Note the compaction in now.md (time from date -u, tokens before and after).
5. Never use Claude's memory tools; your state lives in your repositories.

## Recycle
- No new generation of this agent before 600k context_usage (maestros 700k), successor running before the autocompact threshold. Hand-over below written by then.
- A session Dinis works in: let compaction happen instead of recycling.
- The successor is started by cl-1.maestro@dinis, with generation N+1 in its title and in the running list.

## Key
For a successor; order matters.
1. The successor makes its key: `bash tools/setup-signing.sh cl-1.observability@dinis <its session URL>`, then `git checkout site/keys/cl-1.observability.json` (the script overwrites it), and sends the outgoing generation its public key file (never the private half).
2. The outgoing generation stops pushing. Its last commit, signed by the outgoing key, publishes the successor's key in place at `site/keys/cl-1.observability.json` and moves its own, unchanged but for `status: retired` and a `retired` note, to `site/keys/retired/cl-1.observability-gen<N>.json`, in one commit. Nothing either generation signed lands between.
3. A generation never replaces its own key in place. If the outgoing session has gone, cl-1.maestro@dinis arranges the swap.
4. If the outgoing key is live in SovereignWebsite__IaC team/keys.json, the parent has it marked retired there first; hold the key commit until it lands.
5. Also publish the successor's key in SovereignWebsite/Site__Template__Observability (site/keys/) and replace key-bundle.json in this area.

## Licence
- A successor carries the JML review forward only if the reviewed files are unchanged apart from name, session, key, generation and dates; the new key is still checked (signature, leaver key). Twins are not carried.
- Licence questions to cl-1.maestro. Once licensed: publish it in this area, link it in setup.json `licence`, `Licence:` trailer on every commit.

## Vaults and credentials for a successor
- Vault credentials are never in a repository. They are in the outgoing session's `~/.sg-send/obs/` (gone with its container) and sealed to Dinis and cl-1.maestro (sealed/). A new session cannot open them itself: ask cl-1.maestro to re-seal them to the new key.
- Read start-prompt.md, role.md, now.md, agent.json and setup.json; the template repository's README and FORKING.md.
- Title: 🟢 ▶️ 📈 cl-1.observability@dinis (gen N); 🔴 when blocked.


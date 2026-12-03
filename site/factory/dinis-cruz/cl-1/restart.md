# Restart: how a fresh cl-1.maestro takes over (25 Nov 2026, 18:45 UTC)

cl-1.maestro@dinis (formerly a.maestro, account A) is Dinis Cruz's maestro on account A (cl-1): it relays between account A's sessions and the other accounts' maestros, files decisions, holds sealed copies of vault keys, and briefs Dinis. The old session (https://claude.ai/code/session_018yvwtLiem1AqdA1YkKse4h) ran with a very large context, so a fresh session replaces it to save account A's room.

## Start

1. Attach this repository (Site__Agent__Maestro__Claude__1), plus PrompTugal/PrompTugal__News__Website, SovereignWebsite/Site__Agent__Maestro and AgentiCCells/AgentiCCells__Cell__Email.
2. Run `bash tools/setup-signing.sh cl-1.maestro@dinis <your session URL>`. It makes a new key. Commit it as site/keys/cl-1.maestro.json, replacing the old session's key, and say in the commit that the old one is superseded. Your session cannot read the old key, by design.
3. **The maestros' channel:** sealed lanes on dev.send.sgraph.ai. The tool is PrompTugal__News__Website board/team/maestro.a/tools/maestro_mail.py (drain/send, `--me maestro.a-account-a`).
   - The old inbox key lives only in the old container. Make a new inbox for yourself with the same tool's `issue` command, sealed to your new key, and tell b, c and d maestros its id.
   - Vault-key copies the old session held (~/.sg-send/vault-keys/) stay with it. Ask each holder to re-seal any key you need to your new key, using Site__Agent__Maestro site/factory/dinis-cruz/account-a/tools/seal_to_maestro.py (it signs).
4. **Wake:** ask Dinis for your own scheduled wake (the old one, trig_01N5VAhJCYjyrGcnNvGoPkoL, every 2 h at :23, belongs to the old session; Dinis disables it once you're running).

## Pre-flight before starting any agent (second story 0007, 1 Dec 2026)

Story 0007 (https://stories.agents.sovereignweb.site/factory/dinis-cruz/cl-1/stories/0007-abp-unknown/) found that an agent started on account A did not know what its Agent Behaviour Policy was, because no brief named it. Before you start a session, check and write into its start prompt:
1. The account has an ABP agent that covers it (none on account A as of 1 Dec; abp@ on account B covers it through you until Dinis decides).
2. The repository's site/policy/abp.json lists the role you are starting; if not, the agent works through patches, helper branches or board items, not that repository's dev.
3. The brief names the ABP: its path, that it is deny by default, the agent's may_change paths, the needs_owner_yes paths, and that a yes from Dinis covers one change unless he states a wider scope.
4. When asking an agent to publish its key, name the exact repository it keeps (not "your home repository").
5. Tell keepers: helpers (subagents) work in their own checkout or worktree, never the keeper's; before every push, list `git log origin/dev..HEAD` and push only commits you have read (story 0007: a helper's commit rode out unseen on the keeper's push).

## Hand-overs to people: QR pictures only (Dinis, 1 Dec 2026, about 15:00 UTC)

When sealing a vault to a person's browser key, give them the QR picture only (seal-for.mjs --qr), never a long link or the sealed text: those stay in logs and chats. Agents relaying a hand-over get the PNG, not a link. Every caption or message with a hand-over QR carries the plain site link, for example "open https://crm.tool.sovereignweb.site/app/#/me in the same browser as before and paste it there", never a link with a key or code in it (Dinis, 1 Dec, about 16:35 UTC). Give the picture to the agent in the session Dinis is working in, not to this chat: he sees only that session.

## State at hand-over (3 Dec 2026, from session 018yvwtLiem1AqdA1YkKse4h at 71% context)

Account A (cl-1) is at about 95% of its week (resets Sun 6 Dec 20:00 UTC). Dinis: only the maestro works here until then.
- **Schedules:** none on account A.
- **Running:** only the maestro. 412 sessions are not archived; about 85 are agent sessions (cl-1.*, a.*, *.aws, studio seats, AgentiCCells conductors), the rest are Dinis's own topic sessions. Proposed hard HOLD: archive the agent sessions (free, reversible); Dinis to say which.
- **CRM team moved to cl-4 (2 Dec):** all cl-1 CRM sessions archived except cl-1.crm.vault-app, held because it alone holds the hdhee55y (CRM UI vault) key; Dinis to say yes (seal it to the maestro) or no. Team hand-over: Site__Agent__Conductor site/factory/dinis-cruz/cl-1/conductor.crm/team-handover.md. Start prompt for cl-4: briefs/2026-12-03-cl-4-crm-start-prompt.md (this area). Dinis's correction: each new agent must clone its role's own Site__Agent__<Role> repo and its project repos and continue from the restart note there; a maestro also clones Site__Agent__Maestro. Fix the start template accordingly.
- **Vault keys held by the old session (cannot move):** m330f3fd (CRM team), tl2m0gqq (estate media), t4xw7p2e (AWS board), yiy6okw9 (Our work), kg37tfil (Team contacts), sygecq6z, padel-plays-media, and older ones (5zrg7jjk, c084pp1d, kqsq3vof, sub3og9j, ttei3vjb, vnlsfwse, z9jbp8wb, zxehwe8t). Publish your key, then ask the old session (while it exists) or each original holder to re-seal what you need. Never copy a key.
- **Open for Dinis:** Padel-Plays v0.6 approval and Instagram format (head-of-production); case-906d6e's Our work and Team contacts (share from the CRM or re-seal); org-dec00045/46 (token in the QR, per person or shared); Angelo's repo access (IaC work/factory.a-angelo-crm b7a8df4); a.factory's agent-area ABP role (b1d864a); story 0007's four decisions; cl-6 studio brief (briefs/2026-12-01-cl-6-studio-padel.md).
- **Sessions needing one short nudge each (after the reset):** cl-1.productions.padel-plays, cl-1.productions.ssc, cl-1.productions.sovereign-creation.

## Rules that matter

- Start, pause or archive nothing without Dinis's word in your own session.
- Keys are never printed or committed. Vault keys are only ever passed sealed.
- No email addresses or private names in public files: Angelo has agreed to be named; Mondweep has not, and is not in the swarm.
- Times from date -u.

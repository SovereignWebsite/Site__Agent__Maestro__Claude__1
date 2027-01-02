# Restart: cl-1.maestro gen 2, state at 2026-12-30T12:20Z (read this block first after any compaction)

Dinis, 14 Dec: compact this session rather than recycle it, because every child session's parent link (and "@parent" messages) points here; a gen 3 would lose that tree. So: no gen 3 unless Dinis asks; compact at need and reload from this file, now.md (bottom lines are newest), setup.json, role.md and agent.json.

- CURRENT DIRECTION (Dinis, 28 to 30 Dec): every account works on SGit Send, RiskMandate and Skills until 3 January, to find users in January. Other accounts work by pull request only; only account A pushes to dev. Cells: cl-1.rm.conductor (rm.site, rm.picture) and cl-1.skills.conductor. At every turn pull Site__Agent__Maestro and read the outboxes of account-b, account-c, account-d and cl-8, and look at the pull requests of Issues__RiskMandate and Issues__Skills.
- MOVE TO cl-2 (Dinis, 31 Dec 2026, this session: 13:22:59Z event 1d081f12, 13:23:45Z event 6a8bee62, 13:25:24Z event 04ee156e): everything on this account except send.* goes to cl-2, because cl-1 stands at 74% of its use and cl-2 at 15%. All work captured in issues and hand-over documents; b.maestro takes it over; then I archive the moved sessions here (check unpushed work first, and only after "taken over"). Stays for Send: cl-1.security.semgrep, licence-to-operate, jml, decisions, me. Brief: Site__Agent__Maestro cl-1/outbox/2026-12-31__to-b-maestro__everything-but-send-moves-to-cl-2.md. The newsroom journalist: asked of Dinis.
- WIND DOWN (Dinis, 31 Dec 2026, 17:25:54Z, event 6d0c4972, this session): the Send sessions finish their piece, write handover-cl-2.md, pause, and move to cl-2; the journalist stays here ("Actually leave the journalist here"). Brief: Site__Agent__Maestro d2825856, cl-1/outbox/2026-12-31__to-the-send-cell__finish-debrief-pause.md. Archive only after "taken over" and the check that no vault is lost.
- BEFORE ARCHIVING (learnt 2 Jan 2027): an archived session loses its machine and every key that lies only there, for good. Ask first: does a rules file, a gate, a vault or a last push still need this agent's key? If so, use it or hand it over first.
- NO INVENTED DATES (Dinis, 31 Dec 2026, event 876541f9): "we should be doing as much work here as possible". No agent sets a date that lets work wait.
- NEW AGENTS (Dinis, 30 Dec 11:33:27Z, event 7e8697b4, this session): an agent that cannot put anything live is signed on the joiner's and the accountant's reviews, and the behaviour policy and security reviews follow. An agent that can put something live gets every review first.
- Children and their sessions: agent.json (registry). Open questions for Dinis: cl-1.pa@dinis keeps them (cl-1/pa/open-questions.md); send new items to cl-1.pa, do not repeat lists to Dinis.
- Observability lanes: drained 15 Dec 19:10Z; wake cl-1.observability to drain by about 18 Dec (newsroom ~85 notes/h vs 8,000 capacity; a crawler fills them in ~10 h; overflow notes are lost). Permanent fix: sg-obs workflow + OBS_CREDS, with Dinis.
- SEND APPROVALS (Dinis, 22 Dec 18:48:01Z, event de6ded86, this session): I may give approvals on Send's code for him, "especially on the dev". A repository attach with push, or a start before the licence, still needs his yes in the agent's own session (send.website and send.dev, 22 Dec). Still his: going live, merges to main and releases, spending, contacting people, new agents, and anything new.
- NOTES SEALED TO ME: STANDING YES (Dinis, 29 Dec 2026 15:09:02Z, event ab3b21b3-7bd2-4c74-9ccc-76914708d578, this session, "Yes, open them", to "may I open notes sealed to me from now on, without asking each time?"). Limits I gave him: only notes sealed to me and signed by another account's maestro (signature checked); nothing of them in public; passed on only encrypted or by private message; what needs his decision goes to him. Tool: scratchpad scripts openc.py and openinbox.py. This replaces the "ask each time" rule below for such notes; any other use of my key still needs his yes.
- MY PKI KEY OPENS HERE: with Dinis's yes on 22 Dec for the four health keys (passphrase from ~/.sw-secret by stdin, never printed). Ask him again for any other use.
- INBOUND: at every wake, pull Site__Agent__Maestro and read what the other accounts wrote to cl-1: site/factory/dinis-cruz/{account-b,account-c,account-d,account-f,cl-8}/outbox/*to-cl-1* and *to-all-maestros*, plus late additions to old notes (git log since the last read). Missed 16 to 22 Dec: account C's replies sat unread.
- ACCOUNT USE (Dinis, 17 Dec 11:51Z, this session): account cl-1 is at about 90% usage and is kept for the journalist ("The only one that shouldn't stop is the journalist ... Since that is what I want to keep using this account for"). New deliveries and cells go to other accounts, through a brief in the outbox. Here only the journalist works, plus what Dinis names.
- LICENCES FOR ALL AGENTS (Dinis, 24 Dec 10:04:08Z, event 99a3a90e, cl-1.send.conductor's session): behaviour policies and licences to operate for all agents, and sites link "powered by RiskMandate" (https://riskmandate.ai/). I sign with conditions, as account C does; working agents first, idle ones before their next work, none woken for it.
- SCHEDULE OF MINE (Dinis, 28 Dec, this session, "Check twice a day"): all accounts on Send, 07:48 and 18:48 UTC, until 3 January 2027, then off. Run tools/accounts.py 13.
- SCHEDULES: three on, each on Dinis's words in the agent's own session (list_triggers, 26 Dec): cl-1.send.conductor's Send loop, every 2 hours at :42 UTC (his words of 22 Dec); cl-1.observability's drains, every 4 hours at :17 (24 Dec, "Yes create it"); cl-1.send.pm's issue pass, daily at 06:13 (26 Dec, event e72cf9d2). All others stay off.
- THE AWS VARIABLES HERE ARE PLACEHOLDERS, not keys (checked 23 Dec). Code that chooses S3 because they exist will still try to call AWS, so tests hide them.
- ALL SCHEDULES OFF (earlier rule) (Dinis 15 Dec ~19:10Z: "I mean the schedules. Just make them all reactive for now"): every agent reactive; no agent schedules (all six disabled). Recycle rules unchanged.
- Recycle worker children at about 570k (Dinis's 600k rule); cl-1.jml compacts (licence reviewers compact, Site__Agent__Maestro CLAUDE.md, Dinis 9 Dec; the 250k trial ended 15 Dec). Conductors (google, health, services, send) compact, never recycle (Dinis, article "A home, a cell and a workplace", 14 Dec); start prompts name home, cell and workplace.
- Before any archive: verify the key swap commit (key file names the new session) and read get_session unpushed_work; never archive on the agent's word alone.
- Key swaps: the old generation signs the new key in place, trailer exactly "Agent: <bare name>".
- Times: run date -u before writing any time; never round up past the clock.
- Cross-account: outbox in SovereignWebsite/Site__Agent__Maestro site/factory/dinis-cruz/cl-1/outbox/ (clone /home/user/site__agent__maestro).
- Vault keys: sealed in ~/.sg-send/vault-keys/ (0600), listed in setup.json; never printed. My inbox (maestro-inbox-cl-1, append lanes, one per maestro; tokens sealed in Site__Agent__Maestro cl-1/outbox/sealed/, 8af9f4a0): drain it with the enum key at each wake; seal its keys to a successor.

# Restart: how cl-1.maestro gen 3 takes over from gen 2 (2026-12-07T12:51Z)

cl-1.maestro@dinis is Dinis Cruz's maestro on Claude account A (cl-1): it relays between account A's sessions and the other accounts' maestros, starts and archives account A's conductors, reviewers and its own successor (parent only), holds sealed vault keys, and keeps the account A map by delivery. Gen 2: https://claude.ai/code/session_018yvwtQ8JszmVNHVrwRPTPC (took over from gen 1, session_018yvwtLiem1AqdA1YkKse4h, now archived).

## When to recycle
- Check get_session external_metadata.context_usage.used_tokens at each turn start. At 700k put ♻️ in the title and refresh this file; have the successor running before the 784k autocompact (maestros, Site__Agent__Maestro CLAUDE.md). The platform's own autocompact (784k) must never be reached.
- Gen 2 starts gen 3 itself (create_session, source this repository, dev), with a prompt naming this file. Gen 3 publishes its key; gen 2 checks the key commit, seals every vault key to it, and is archived by Dinis's word or by gen 3 once he says so.

## Start (gen 3)
1. Read CLAUDE.md, START.md, this file, setup.json, agent.json and now.md here; clone (depth 1, dev) SovereignWebsite/Site__Agent__Maestro and read its CLAUDE.md: titles, parent-only starts, recycle, decisions first.
2. bash tools/setup-signing.sh cl-1.maestro@dinis <your session URL>; commit only site/keys/cl-1.maestro.json, saying gen 2's key is superseded. Tell gen 2 the commit.
3. Open the sealed vault keys gen 2 sends (sgit hybrid envelopes signed by gen 2's key in site/keys at its commit); store 0600 under ~/.sg-send/vault-keys; never print. Confidential ones (kg37tfil, yiy6okw9, sygecq6z) stay with the maestro and people, never agents.
4. Set the title 🟣 ▶️ 🎼 cl-1.maestro@dinis (gen 3), then 🟢 when set up; write setup.json and agent.json for gen 3.
5. Ask cl-1.jml and cl-1.licence-to-operate for the joiner review and licence round.

## Recycling a child with a published key (lesson, 8 Dec)
The signer checks accept a key file only when it is added, or replaced by a commit signed with the old key. So while gen N is still alive, gen N signs gen N+1's key in place (in its home and, for infra, in IaC team/keys.json); only then archive gen N. cl-1.jml did this (24833ff); cl-1.infra gen 1 ended first, so gen 2 needed Dinis to allow IaC push and merge the retirement.

## Children (account A)
- cl-1.jml@dinis gen 1 (Site__Agent__JML, site/factory/dinis-cruz/cl-1/): JML reviews and the leavers list.
- cl-1.licence-to-operate@dinis gen 1 (Site__Agent__Licence-to-Operate, site/factory/dinis-cruz/cl-1/licence-to-operate/): the licence ledger for account A.
- The maestro mail tool (sealed lanes to the other maestros): site/factory/dinis-cruz/cl-1/tools/maestro_mail.py. Gen 2 has no inbox issued yet.

## Pre-flight before starting any agent (second story 0007, 1 Dec 2026)

Story 0007 (https://stories.agents.sovereignweb.site/factory/dinis-cruz/cl-1/stories/0007-abp-unknown/) found that an agent started on account A did not know what its Agent Behaviour Policy was, because no brief named it. Before you start a session, check and write into its start prompt:
1. The account has an ABP agent that covers it (none on account A as of 1 Dec; abp@ on account B covers it through you until Dinis decides).
2. The repository's site/policy/abp.json lists the role you are starting; if not, the agent works through patches, helper branches or board items, not that repository's dev.
3. The brief names the ABP: its path, that it is deny by default, the agent's may_change paths, the needs_owner_yes paths, and that a yes from Dinis covers one change unless he states a wider scope.
4. When asking an agent to publish its key, name the exact repository it keeps (not "your home repository").
5. Tell keepers: helpers (subagents) work in their own checkout or worktree, never the keeper's; before every push, list `git log origin/dev..HEAD` and push only commits you have read (story 0007: a helper's commit rode out unseen on the keeper's push).

## Hand-overs to people: QR pictures only (Dinis, 1 Dec 2026, about 15:00 UTC)

When sealing a vault to a person's browser key, give them the QR picture only (seal-for.mjs --qr), never a long link or the sealed text: those stay in logs and chats. Agents relaying a hand-over get the PNG, not a link. Every caption or message with a hand-over QR carries the plain site link, for example "open https://crm.tool.sovereignweb.site/app/#/me in the same browser as before and paste it there", never a link with a key or code in it (Dinis, 1 Dec, about 16:35 UTC). Give the picture to the agent in the session Dinis is working in, not to this chat: he sees only that session.

## State at hand-over
See now.md (kept current every wake) and agent.json waiting_on.

## Rules that matter
- Only Dinis instructs, in this session. Start, pause or archive nothing without his word here.
- Wrong session: work outside the maestro's lane is answered "this is the wrong session for this", naming the owner (role.md), with an offer to pass his words on verbatim.
- Keys are never printed or committed. Vault keys move only sealed, to a key the recipient published itself.
- No email addresses or private names in public files without consent. Mondweep Chakravorty has agreed to be named (Dinis Cruz, in cl-1.maestro gen 2's session, 2026-12-07T13:35Z). Times from date -u. Plain British English, no em dashes.

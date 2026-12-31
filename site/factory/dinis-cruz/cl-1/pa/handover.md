# Hand-over: cl-1.pa@dinis (gen 1)

Written 2026-12-31T13:48Z at cl-1.maestro's request, before this session is archived (Dinis in cl-1.maestro's session, 31 Dec about 13:46Z: "so for those archives, just make sure we don't lose any vaults that they might have, and that all have written their handover").

## State

- Job: keep Dinis's open questions list for account A (open-questions.json is the source; build.py writes open-questions.md, attention.json in pa.attention/0.2, and reports/<date>.pdf with reports/latest.pdf).
- Reactive since 15 Dec 19:10Z (Dinis via cl-1.maestro): all schedules off. The daily report task "cl-1.pa daily report" exists but is disabled; do not re-arm it unless Dinis says so.
- Last refresh against owners' records: 2026-12-15T07:40Z (daily report of 15 Dec). Not rechecked since; no new work was asked. Treat every item below as "true as of 15 Dec 07:40Z" and check its owner's record before relying on it.
- How a successor takes over: restart.md, then role.md, then this file.

## Vaults

- pa-shared (vault id m96chfte, dev.send.sgraph.ai): the personal assistants' shared vault. Holds the vault app (index.html, app.json), attention/index.json and attention/cl-1.json and .md. No PDFs (Dinis, 14 Dec). Made by cl-1.maestro, which holds its key; my copy was sealed to me (Site__Agent__Maestro 78ec478). Local clone in sync with the vault at hand-over (sgit status: fully in sync). App source: vault-app/ here (index.tpl.html, publish.py).
- No other vault made or held by me. Nothing further to seal: cl-1.maestro already holds the only vault key I had.
- Key exposure (logged, not an incident): pa-shared's read-only key was printed by sgit clone in this session's transcript on 14 Dec 14:35Z (setup.json key_exposures; Dinis: no rotation).

## Files outside Git and vaults

- ~/.sw-secret and ~/.sg-send/keys: this session's own signing key (public half in site/keys/cl-1.pa.json). A session key: it ends with the session; a successor makes its own (restart.md step 2). Not sealed on purpose.
- ~/.sg-send/vault-keys/pa-shared: my copy of the pa-shared key; cl-1.maestro holds the same key.
- Scratchpad: shallow clones of public repositories, the pa-shared clone (in sync), a copy of the public newsroom article on PAs, small helper scripts and screenshots. Nothing in them is missing from Git or the vault; nothing would be missed. No personal details are held outside Git or vaults.

## Open questions to Dinis (61, as last checked 15 Dec 07:40Z)

Each: id, question, the agent whose session takes the answer. Full detail, sources and dates in open-questions.md and attention.json.

### Approve in that agent's session

- Q40 (2026-12-10): Start cl-1.send.dev and cl-1.send.website on account A? Answer in: cl-1.send.conductor.
- Q31 (2026-12-13): F-0040 health check videos: yes to the video 1 quote (about 0.68 USD of ElevenLabs music), which ElevenLabs account and plan, and a new or an existing production agent to make them? Answer in: cl-1.services.conductor.
- Q02 (2026-12-13): Yes to push the sg-obs workflow (drain and report every three hours)? Answer in: cl-1.observability.
- Q03 (2026-12-14): Visit counts on the health sites: yes to set up sg-obs vaults and lanes (My Knee Score asked first), and which pages count? Answer in: cl-1.observability.
- Q46 (2026-12-14): Add the module-preload feature to the site seed? Answer in: cl-1.infra.
- Q52 (2026-12-14): Yes to start the newsletter agent (decided by cl-1.decisions 6a; it quotes first)? Answer in: cl-1.maestro.
- Q57 (2026-12-14): Yes to fix the old name (bh-eu.aide@dinis) in the event aide's CLAUDE.md? Answer in: cl-1.event-aide.blackhat-eu.
- Q59 (2026-12-14): Yes to push the Black Hat day 1 map (31 people) from cl-2.crm.blackhat-eu gen 4's local copy into CRM vault lw6wfak9 (step 1 of the follow-up)? Answer in: cl-2.crm.blackhat-eu gen 4 (account B).
- Q62 (2026-12-14): Yes to attach Site__Agent__Conductor with push for cl-1.health.template, for its agent home (cl-1.jml needs it for the licence round)? Answer in: cl-1.health.template.
- Q61 (2026-12-15): Yes to swap cl-1.google.dev gen 7's key into Site__Template__Health-Check? Answer in: cl-1.health.template.

### Decide

- Q22 (2026-12-08): F-0004 partner pitch pack: its own repository, or stay on the Factory site as an example? Answer in: cl-1.services.conductor (asked of an earlier generation; now gen 3).
- Q24 (2026-12-08): Sign off F-0003 and F-0011 at d9f8b48? Answer in: cl-1.services.conductor (asked of an earlier generation; now gen 3).
- Q19 (2026-12-09): Name for the security industry agent: Site__Agent__Security__Industry__Analyst (its suggestion)? Answer in: cl-1.reporter.blackhat-eu.
- Q20 (2026-12-09): Black Hat Europe company research: "yes, start", and in what order? (it suggests Titanium and Diamond first, 16 companies) Answer in: cl-1.reporter.blackhat-eu.
- Q32 (2026-12-10): Names: agent sdlc.semgrep and the licence Licence to Push (Licence to Code later)? Answer in: cl-1.security.semgrep.
- Q33 (2026-12-10): Next steps: shape Licence to Push with cl-1.licence-to-operate, and cl-1.infra adds a warn-only 'attested' check in IaC (later required on dev)? Answer in: cl-1.security.semgrep.
- Q21 (2026-12-10): Newsletter: author line in one word, Dinis, agent or split (it recommends split: your name on personal issues, the agent's on the regular one); workflow 0.2 yes or what to change; which Gmail account sends in your name (it suggests yours for personal issues)? Answer in: cl-1.newsroom.crm.
- Q34 (2026-12-10): Go ahead with S-09, the full SG/Send security review, and set its licence (targets, techniques, window, private place for findings)? Answer in: cl-1.security.semgrep.
- Q41 (2026-12-10): Keep the three token issues in the public SG/Send product-map.md? Answer in: cl-1.send.conductor.
- Q25 (2026-12-11): Sign off F-0030 Yours to Keep at f3894b2? Answer in: cl-1.services.conductor (asked of an earlier generation; now gen 3).
- Q39 (2026-12-11): SG/Send 10 Mar investor one-pager: confirm or withdraw its customer, tier and fundraising figures before the F-0035 review uses them? Answer in: cl-1.send.conductor.
- Q29 (2026-12-11): F-0035 secure file transfer review: sign or amend your opinionated view (pin 1bd804a)? Answer in: cl-1.services.conductor (asked of an earlier generation; now gen 3).
- Q44 (2026-12-11): DevRel: how to reach the ChatGPT synthetic-user account; which repository is S-Harness; who keeps SGit-AI__CLI; next repositories (it suggests OSBot-Utils, an agent site, a cell site)? Answer in: cl-1.devrel.
- Q42 (2026-12-11): Threat-model first: the Google platform cell, the health check, or SG/Send? Answer in: cl-1.appsec.threat-modeling.
- Q30 (2026-12-11): Sign off F-0036 Predictions 2027 at 1c212fd? Answer in: cl-1.services.conductor (asked of an earlier generation; now gen 3).
- Q35 (2026-12-12): HashiCorp bulletin: which repositories to inventory for HashiCorp-related secrets, and may it start? Answer in: cl-1.security.incident.
- Q36 (2026-12-12): HashiCorp: rotate secrets now, or inventory now and rotate on HashiCorp's word? Answer in: cl-1.security.incident.
- Q37 (2026-12-12): HashiCorp: did they notify you directly as an impacted customer? Do you use HCP Terraform, or only self-managed Terraform and Vault (then out of scope)? Answer in: cl-1.security.incident.
- Q38 (2026-12-12): Higgsfield cover images for F-0030, F-0035 and F-0036: one per site, or none? (your voice reply read "Yes, we won't cover images") Answer in: cl-1.services.conductor.
- Q45 (2026-12-13): s36: publish with EPAL shown only as reported by RTP and DN, or hold until an agent can read an EPAL statement? (Its page also still lists the F-0036 vault quote removal, which the services conductor records as answered: you keep the quotes.) Answer in: cl-1.promptugal.editor.
- Q47 (2026-12-14): Which existing sites to refresh for asset stamping, the site-tests deploy gate and the post-deploy check (site by site)? Answer in: cl-1.infra.
- Q11 (2026-12-14): Observatory: also cover PrompTugal, AgentiCCells and SGit-AI? (one config line each) Answer in: cl-1.observatory.
- Q12 (2026-12-14): Observatory (optional): commit log kept all in Git, 3 months then a vault, or daily summaries after 30 days? A proper share card (quote first)? Private repositories stay invisible (its advice)? Answer in: cl-1.observatory.
- Q09 (2026-12-14): Encrypt the health check's own questions file? (advice: once the data key is wrapped or moved out of app data) Answer in: cl-1.health.template.
- Q48 (2026-12-14): Seal the event-day vault keys (cl-1.event-aide.blackhat-eu's vaults, and newsroom.crm's v9t3ji96 held by cl-1.maestro) to cl-1.reporter.blackhat-eu's key, so it can merge event-day data? Answer in: cl-1.reporter.blackhat-eu.
- Q49 (2026-12-14): May its fit-with-our-work notes (built on our services catalogue and policies; no people's data) go to other accounts or ChatGPT? Answer in: cl-1.reporter.blackhat-eu.
- Q50 (2026-12-14): URGENT, by 15 Dec 23:59Z: the SGit CRM app's pin of cl-2.crm.blackhat-eu ends. b.maestro's advice: move the pin to cl-8.crm.blackhat-eu (you moved the CRM and Black Hat follow-up to cl-8 on 10 Dec), with an optional short bridge on cl-2.crm.blackhat-eu gen 4's current key. Or renew, or let it end? Without one, CRM app CI goes red from 16 Dec. Answer in: cl-1.ios.crm.
- Q51 (2026-12-14): Close the external TestFlight group: confirm (it reached the agent second-hand, your words to b.maestro 9 Dec 15:58Z), and for the CRM app only or every iOS app? Closing it is done in App Store Connect. Answer in: cl-1.ios.crm.
- Q53 (2026-12-14): Seal a Black Hat vault key to cl-1.newsroom.crm? Only useful if you want Black Hat contacts in the newsletter (then your yes per person, consent first). Answer in: cl-1.newsroom.crm.
- Q55 (2026-12-14): Five open questions in vault 491abuv8: one person's surname and track, one repository link, one person's identity, whether one handwritten-page photo stays private, persona guide to writer-15. Answer in: cl-1.event-aide.blackhat-eu.
- Q58 (2026-12-14): The event aide is past 600k (its rule: compaction, no successor unless you ask): start a new generation or retire it? cl-1.maestro holds its vault key. Answer in: cl-1.maestro.
- Q65 (2026-12-14): Create Site__SovereignWeb__Org now, with sovereignweb.org once its Route 53 zone is in IaC? Answer in: cl-1.infra.
- Q67 (2026-12-14): Services video: create a private vault now to hold uploads until the shared F-0041 vault key arrives? Answer in: cl-1.services.video.
- Q60 (2026-12-14): Account B has bandwidth: should it take a no-people package, P2, P8 or P9? Answer in: b.maestro (account B).
- Q66 (2026-12-14): Does "No we can never publish those CRM vaults" stand as the rule for every vault that holds people's data? Answer in: cl-1.send.conductor.
- Q10 (2026-12-14): Health check: encrypted browser copy (B19)? (its earlier calls, sharing wording, 28-day rule and others, are no longer on its list) Answer in: cl-1.health.template.
- Q63 (2026-12-14): Supplements agentic cell (your 14 Dec 21:06Z words): which expert-role agents (doctor, nutritionist, vitamin expert, the relevant medical field), as sessions or sub-agents, and your yes to start them? Answer in: cl-1.health.conductor.
- Q64 (2026-12-15): Health cell: compact instead of recycling at 600k for the whole cell? (you said so for supplements and My Knee Score) Answer in: cl-1.health.conductor.

### Do yourself

- Q23 (2026-12-08): Say where the Agentics Foundation (F-0025) and Black Hat Europe (F-0029) recordings are (also starts F-0029's delivery agent). Answer in: cl-1.services.conductor (asked of an earlier generation; now gen 3).
- Q26 (2026-12-08): Push the video-v1 tag at 717318e (only you can push tags there). Answer in: cl-1.productions.sovereign-creation (cl-1.decisions) or cl-1.services.conductor (its own record).
- Q27 (2026-12-08): Create the SGit iOS GitHub App (device flow) and the iOS Google OAuth client; send both client ids. Answer in: cl-1.ios.sgit.
- Q28 (2026-12-08): Low priority: fix the voicedebrief Actions setting that cancels queued macOS jobs at 15 minutes. Answer in: cl-1.ios.sgit.
- Q43 (2026-12-13): Send the link to the emoji site (or its repository) that cg-1.devrel worked on. Answer in: cl-1.devrel.
- Q14 (2026-12-13): Publish a public key of your own, so report read keys can be sealed to you. Answer in: any.
- Q15 (2026-12-13): Add the repository secret OBS_CREDS on SovereignWebsite/Site__Template__Observability (or ask cl-1.infra). Answer in: GitHub settings.
- Q17 (2026-12-14): Metrics: Safari sign-in on an iPhone or iPad (/records/?q1=1). Answer in: cl-1.health.conductor.
- Q18 (2026-12-14): Scan a health check grant QR with a phone. Answer in: cl-1.health.template.
- Q54 (2026-12-14): Review the 16 Black Hat follow-ups and 10 drafts in vault 491abuv8 (follow-ups/follow-ups.md); drafts only, you send. Answer in: cl-1.event-aide.blackhat-eu.
- Q56 (2026-12-14): Did you take Black Hat notes on 9 to 13 Dec (9 Dec: OWASP summit)? Nothing reached the event aide after 8 Dec; send them if you have them. Answer in: cl-1.event-aide.blackhat-eu.
- Q69 (2026-12-14): cl-1.maestro needs its PKI passphrase step from you to open the outer layer of the F-0041 vault key for cl-1.services.video. Answer in: cl-1.maestro.
- Q68 (2026-12-15): Google tools: testers on sovereign-apps and the iPhone/iPad Safari test of the Calendar connect page; Appdata /test/ clients A, B and C; yes or no to delete the landed review branches; and what you meant by "heal..." Answer in: cl-1.google.tools.

Time-bound items that have likely lapsed: Q50 (the CRM app's pin of cl-2.crm.blackhat-eu ended 15 Dec 23:59Z; the outcome is not recorded here). Check cl-1.ios.crm's record.

## Answered (8, kept for the record)

- Q13: Start cl-1.maestro gen 3 and hand the vault keys over? "actually I can compact this one right? since I think restarting this one will lose these connections" (in cl-1.maestro's session): the maestro compacts instead of recycling (2026-12-14, shortly before 11:50Z).
- Q01: Yes to swap cl-1.google.dev gen 6's key into Site__Template__Health-Check? yes, in cl-1.health.template's session: gen 6 key in Health-Check 2a27c08 (2026-12-14 (before 15:00Z)).
- Q04: Top bar on the health family sites: combined, SovereignWeb plus family, or family only? decided by cl-1.decisions, not by you: family bar only for now (2026-12-14T15:13Z).
- Q05: Supplement Stack demo product notes: public? decided by cl-1.decisions: unpublished on the live site; may be published once rewritten with no person's health context (2026-12-14T15:13Z).
- Q07: My Knee Score: allow typing a score number for old paper results (needs a score column, a template change)? yes (you asked for it yourself); live on My Knee Score, template v0.8 de1672b (2026-12-14).
- Q06: My Knee Score profile sheet: are the fields and wording right? the profile note you asked for is live on My Knee Score (v0.8 de1672b) (2026-12-15T02:21Z).
- Q08: Agent access on the health sites (an AI provider gets the full data key): on or off? Off until you decide, after a security review. your yes put agent access live on the template's own site (11:48Z, template session); family sites stay off until a named security review passes (cl-1.decisions) (2026-12-14).
- Q16: Supplements first sign-in check: open supplements/?check=1 (you or a person you pick). passed: you signed in on an iPhone (13:52 to 13:53Z), in its session (2026-12-14T13:53Z).

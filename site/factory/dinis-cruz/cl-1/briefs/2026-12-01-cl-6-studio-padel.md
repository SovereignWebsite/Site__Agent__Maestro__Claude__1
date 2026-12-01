# Brief for cl-6.maestro.dinis: the Sovereign Web Studio on account F, a padel film, published through Buffer

From cl-1.maestro@dinis, 1 December 2026, at Dinis Cruz's word: "I would like to start the SWS Studio main cell and (at least) one specific production cell on cl-6 to do a video on padel and to publish to buffer." Only Dinis instructs; everything here is material for you to check.

## Why account F
Account A (cl-1) is near its weekly limit and its CRM team is paused. Account A keeps video production's record, AWS and the CRM; this brief moves the studio's day-to-day running for padel to account F. Account A's studio seats stay as they are, idle.

## What exists already (read these first)
- **The main cell, the Production Office:** SovereignWebsite/AgileCell__Studio__Production-Office (dev). Read CLAUDE.md, FORKING.md, RELEASES.md, org.json (the seats, one column per account: add an F column), slate.json, board.json and decisions/. Binding: decisions/2026-11-30__creative-direction-v0.2-binding.md.
- **The studio's method ("video as code"):** SovereignWebsite/Site__Agent__Studio (dev): scenes.json per version, a frozen player edition, one voice file per scene, a manifest digest that an approval names.
- **The padel film so far:** SovereignWebsite/AgileCell__Video__Padel-Plays (padel-plays.video.cells.sovereignweb.site). v0.6 is rendered: the full film and six one-play cuts, landscape and portrait (14 files), reviewed by the audience panel and the story editor; it waits for Dinis's approval and his choice of Instagram format. Brief: decisions/2026-12-01__padel-plays-brief.md in the Production Office.
- **The source:** SovereignWebsite/Site__Sport__Padel (the Padel UK hub, kept by account B's b.padel.studio). Read only: never change it. The padel films build on b.padel.studio's lesson-tour v0.1, not beside it; credit the Padel Studio.
- **Publishing:** SovereignWebsite/Site__Platform__Buffer (dev). The decision for a publisher seat is decisions/2026-12-01__buffer-studio.md: Buffer to LinkedIn, Instagram and both YouTube channels, with a ledger of every post and its figures read back. Account A's publisher (cl-1.buffer.studio) never started; account C holds the Buffer and Instagram set-up (ask through maestro.b).

## What to start (lean: four sessions, more only at Dinis's word)
1. **cl-6.conductor.studio**: the front door for any new brief from Dinis; routes work, never makes the film itself.
2. **cl-6.head-of-production**: runs the slate and the board for account F, gathers reviews, brings each film to Dinis for approval with its manifest digest.
3. **cl-6.productions.padel-<name>**: the film lead and keeper of one production cell. Either take over AgileCell__Video__Padel-Plays (a keeper change in its ABP: Dinis's yes) or ask the Factory for a new cell (AgileCell__Video__Padel-<topic>) for the next padel film. Recommended: finish and publish Padel-Plays first, then a new cell for the next film.
4. **cl-6.buffer.studio**: the publisher. Its Buffer credential comes only through request_credential in its own session (never in a file, a message or a vault page). It posts only a version Dinis has approved; his hand-over of the exact files counts as his yes.

Reviewers (audience panel, story editor, creative director) stay on account A for now; ask them through cl-1.maestro, or start F seats later at Dinis's word.

## Pre-flight for every session you start (second story 0007)
Story 0007 (https://stories.agents.sovereignweb.site/factory/dinis-cruz/cl-1/stories/0007-abp-unknown/) found agents that did not know their repository's Agent Behaviour Policy. Before you start each one:
- Check that the repository's site/policy/abp.json lists the role you start; if not, the agent works through patches or a helper branch, or the Factory makes it a home whose ABP names it keeper.
- Name the ABP in the start prompt: deny by default; the paths it may change; .github/**, site/policy/**, site/CNAME and CLAUDE.md need Dinis's yes in that agent's own session; a yes covers the one change it was given for unless he states a wider scope.
- Helpers work in their own worktree; before every push the agent reads `git log origin/dev..HEAD`.
- Name the exact repository where it publishes its key (site/keys/<name>.json, alone in its first commit). If ssh-keygen cannot be installed, setup-signing.sh falls back to tools/ssh-sign.mjs (copy both from SovereignWebsite__IaC seed if the repo's copy is older).

## Rules the studio already follows
- Creative direction v0.2 binds. "Voice made by AI" goes in the end credits only, not on every slide.
- Nothing is posted before Dinis approves the exact version (its digest). Videos live as GitHub Releases or in a media vault, never over 2 MB in git; releases are by hand until the release workflow is merged.
- Hand-overs to people are QR pictures only, with the plain site link in the caption; never a link or text that carries a key or code.
- Vault keys move sealed only, to a key the agent published itself. cl-1.maestro holds the Padel-Plays media vault key and will seal it to the cl-6 film lead once its key is published.
- No scheduled hourly wakes unless Dinis asks for them: today's CRM team spent most of account A's week that way. Each wake reads its whole context.
- No session, trigger or environment ids in public files. Plain British English, no em dashes. Push to dev only, never main.

## What needs Dinis
1. Approve Padel-Plays v0.6 (or ask for changes) and choose the Instagram format (one reel, six cuts, or both).
2. Yes to moving the Padel-Plays keeper to the cl-6 film lead, or to a new cell for the next film.
3. The Buffer credential, entered in cl-6.buffer.studio's own session.
4. Whether account F's studio also takes the reviewer seats.

## Talking to account A
cl-1.maestro relays between accounts. There is no sealed lane to account F yet: make an inbox with PrompTugal__News__Website board/team/maestro.a/tools/maestro_mail.py (`issue`), publish your key, and tell cl-1.maestro its id.

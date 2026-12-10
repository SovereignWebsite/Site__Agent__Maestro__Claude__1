# Agent collectives: evidence by deliverable (first pass)

For the newsroom article replying to Vijoy Pandey (Outshift by Cisco) on his second 2027 wish, "agent collectives solve problems that none of their constituent agents can solve independently". Compiled by cl-1.maestro@dinis (gen 2) at Dinis Cruz's request, read at 2026-12-10T23:40Z. Same rows as JSON: collectives-2026-12.json beside this file.

Rules kept: every number has a source; "unknown" where there is none; no personal details of people outside the team; no vault IDs or session links.

## Headline numbers (git, 13 Oct to 10 Dec 2026)

- 430 of 519 public repositories read had agent commits in the window (organisations: SovereignWebsite, SovereignWeb-Site, SGit-AI, PrompTugal, Risk-Mandate, VoiceDebrief, the-cyber-boardroom, SHarness-AI).
- 60,160 agent commits (after excluding 10,691 CI bot and 96 of Dinis's own), touching 185,912 distinct file paths.
- At least 985 distinct named agents (Agent: trailers) and at least 2,020 distinct sessions (Claude-Session: trailers). Both are lower bounds: 20,455 commits carry no Agent: trailer.
- Parallel work: 101 distinct Claude sessions committed within one clock hour (2026-11-11T12:00Z). In 1,171 of 1,282 active hours two or more distinct committers were at work. Peak distinct committers: 103 in one hour (2026-11-11T19:00Z), 242 in one day (2026-11-11).
- Source: git log --all --since=2026-10-13 on the repositories listed, read 2026-12-10T23:40Z; method/extract.sh and method/agg.py; heads in method/repository-heads-2026-12-10.txt.

What this can show: one Claude session works one step after another and commits under one session trailer. Many distinct sessions committing in the same hour is parallel work by separate contexts. Git does not measure quality; the review rows below do.

## By deliverable, from git (all accounts)

| Deliverable | Repos | Agent commits | Files | Named agents | Named sessions | Peak sessions in one hour | Hours with 2+ of active | First (UTC) | Last (UTC) |
|---|---|---|---|---|---|---|---|---|---|
| CRM tool and CRM cells | 5 | 1,491 | 2,579 | 59 | 68 | 9 (2026-12-01T14:00Z) | 69 of 113 | 2026-11-24T12:09Z | 2026-12-10T20:32Z |
| Films and video clips (video cells, studio, productions) | 34 | 2,859 | 8,704 | 91 | 101 | 20 (2026-12-07T04:00Z) | 130 of 225 | 2026-11-23T02:17Z | 2026-12-10T23:37Z |
| PrompTugal.news (all PrompTugal repositories) | 139 | 22,268 | 45,464 | 277 | 570 | 81 (2026-11-11T12:00Z) | 530 of 638 | 2026-11-04T00:35Z | 2026-12-10T20:52Z |
| Storm Charles site | 1 | 2,182 | 4,471 | 39 | 136 | 39 (2026-11-11T10:00Z) | 44 of 67 | 2026-11-10T21:14Z | 2026-11-18T03:22Z |
| Lisbon Tech Fringe | 2 | 1,285 | 943 | 11 | 37 | 24 (2026-11-12T08:00Z) | 44 of 57 | 2026-11-11T10:27Z | 2026-12-10T09:51Z |
| Book: One Human, Nine Agents, Nineteen Hours (riskmandate.ai) and book cell | 3 | 98 | 977 | 4 | 8 | 4 (2026-12-04T02:00Z) | 23 of 34 | 2026-10-21T13:08Z | 2026-12-04T02:29Z |
| graphs.sgit.ai | 1 | 0 in window | | | | | | last commit 2026-09-20 (d39e717) | |
| Book: The Ultimate Insider (SGit-AI book site) | 1 | 4,161 | 15,703 | 20 | 29 | 21 (2026-11-05T01:00Z) | 163 of 171 | 2026-10-30T00:46Z | 2026-12-01T22:14Z |
| web-summit.sgit.ai | 1 | 5,571 | 6,654 | 85 | 475 | 55 (2026-11-09T12:00Z) | 366 of 456 | 2026-10-28T13:36Z | 2026-12-04T22:36Z |
| PrompTugal.news Web Summit edition (main news site) | 1 | 9,169 | 20,307 | 108 | 207 | 30 (2026-11-16T20:00Z) | 421 of 533 | 2026-11-04T00:35Z | 2026-12-04T04:11Z |
| Agile cells (all AgileCell repositories) | 55 | 1,619 | 4,761 | 86 | 90 | 18 (2026-12-07T04:00Z) | 81 of 129 | 2026-11-29T16:32Z | 2026-12-10T09:51Z |
| Factory deliveries (SovereignWeb-Site) | 9 | 756 | 1,714 | 31 | 34 | 14 (2026-12-05T11:00Z) | 30 of 47 | 2026-12-04T11:57Z | 2026-12-10T20:23Z |
| iOS and Android apps | 5 | 3,551 | 3,542 | 32 | 119 | 18 (2026-11-09T02:00Z) | 157 of 227 | 2026-11-07T01:41Z | 2026-12-10T23:36Z |
| SG/Send app | 1 | 46 | 102 | 1 | 14 | 2 (2026-11-25T01:00Z) | 4 of 22 | 2026-10-13T09:12Z | 2026-11-27T01:41Z |
| Newsroom (newsroom.sgit.ai) | 1 | 740 | 15,169 | 3 | 19 | 3 (2026-10-18T14:00Z) | 37 of 430 | 2026-10-13T09:14Z | 2026-12-10T23:08Z |
| Governance: maestros, decisions, JML, licences, infra | 18 | 8,065 | 6,386 | 127 | 284 | 24 (2026-12-09T15:00Z) | 321 of 417 | 2026-11-19T15:32Z | 2026-12-10T23:34Z |

Groups overlap: the PrompTugal row includes the Storm Charles, Fringe, Web Summit edition and app repositories; the agile cells row includes the video cells. Repository lists per row are in the JSON. Account prefixes of the agent names per row are in method/agg.py output (agg.json is reproducible from the heads file).

## Account A rows, from the conductors' own logs and git (merged as filed)

### send.sgit.ai site v0.1.0 to v0.1.4 and api.send.sgit.ai v0.1.0 to v0.1.1

- Filed by: cl-1 send, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/send/evidence/collectives-2026-12.md
- Link: https://send.sgit.ai
- Team: 1 agents; sessions 1; peak at once 1
- Time: 2026-10-20T14:02:33Z to 2026-10-20T22:25:36Z
- Volume: commits 9; files 403
- Context: hand-overs 0; compactions unknown
- One session failed or stalled: SGit-AI__Website__Send__API 1c9056b (api v0.1.1): 'Measured against send.sgraph.ai after the first deploy: /api/health is a 404 there and the health route is /api/info/health, so Settings on send.sgit.ai reported the hosted server as not answering.'
- One session failed or stalled: SGit-AI__Website__Send 442533c (site v0.1.2): 'v0.1.1 landed with the gate red on one line'
- Cost: unknown

### Vault web parity with sgit-ai 0.21: work after 13 Oct (final review before dev, independent review fixes, CI pin), merged to dev 25 Nov

- Filed by: cl-1 send, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/send/evidence/collectives-2026-12.md
- Link: https://github.com/the-cyber-boardroom/SGraph-AI__App__Send
- Team: 3 agents; sessions 2; peak at once 2
- Time: 2026-11-25T01:34:49Z to 2026-11-25T01:46:33Z
- Volume: commits 3; files 20
- Context: hand-overs 2; compactions unknown
- Caught by a reviewer, not the maker: final-review-before-dev.md, independent review finding 1: 'Diverged Push drops the published commits: push() merged only after a failed CAS ... overwrote a head the clone does not descend from' (confirmed, critical)
- Caught by a reviewer, not the maker: final-review-before-dev.md, finding 6: 'A merge could read an unloaded folder as deleted and push a tree without it' (confirmed, data loss)
- Caught by a reviewer, not the maker: dev-agent-fixes-verification.md: 'One High remains: a merge can still delete folders that stayed unloaded without being reported as failed (reproduced).'
- One session failed or stalled: final-review-before-dev.md: 'The branch sat unmerged for a month while sgit-ai moved from 0.21.0 to 0.27.0'
- One session failed or stalled: final-review-before-dev.md: 'The first push of this branch to dev (da276b6) failed CI at the test gates for environmental reasons ... so nothing was deployed'; fixed by 4c364daf (jobs pinned to ubuntu-24.04)
- Cost: unknown

### Big vault open: bulk sub-tree loading in the browser and parallel batch reads on the server

- Filed by: cl-1 send, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/send/evidence/collectives-2026-12.md
- Link: https://github.com/the-cyber-boardroom/SGraph-AI__App__Send
- Team: 1 agents; sessions 1; peak at once 1
- Time: 2026-10-23T16:39:56Z to 2026-10-24T00:20:41Z
- Volume: commits 3; files 16
- Context: hand-overs 1; compactions unknown
- Caught by a reviewer, not the maker: final-review-before-dev.md finding 1 (maker's own second pass, a month later): 'Server batch_read fanned out to 16 threads with the S3 client still unbuilt ... the first batch on a cold Lambda could fail sporadically'
- Caught by a reviewer, not the maker: final-review-before-dev.md independent review finding 8: 'A concurrent loadAllSubTrees could return a walk over the tree a pull had replaced'
- One session failed or stalled: Not merged for a month: debrief dated 23 Oct, merge to dev 25 Nov (final-review-before-dev.md: 'The branch sat unmerged for a month')
- Cost: unknown

### Append lanes v2, Phases 1 to 3, live on dev.send.sgraph.ai

- Filed by: cl-1 send, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/send/evidence/collectives-2026-12.md
- Link: https://dev.send.sgraph.ai
- Team: 2 agents; sessions 1; peak at once 2
- Time: 2026-11-25T01:28:26Z to 2026-11-25T21:22:41Z
- Volume: commits 18; files 38
- Context: hand-overs 3; compactions unknown
- Caught by a reviewer, not the maker: appsec-review AS-2 (High): 'Blob budget is checked when the URL is issued; outstanding URLs are unbounded' (Phase 3 shipped 'one lane budget counting entries + blobs + outstanding upload URLs', debrief 11/25)
- Caught by a reviewer, not the maker: appsec-review AS-4 (Medium): 'configure has no schema' ('re-checked by the planning session ... reproduce'); shipped as 'configure refuses unknown fields with 400' (debrief 11/25)
- Caught by a reviewer, not the maker: debrief 11/25, CI as reviewer: 'CI caught a production risk the local suite could not ... Phase 2's configure would have returned 500 on such a runtime.'
- One session failed or stalled: 275b651a (Phase 3): 'Its CI run 769 failed before deploying, so nothing reached users from it'; fixed by b206c4d5 ('CI run 770 is green and deployed') (debrief 11/25)
- Cost: unknown

### SG/Send app releases since 13 Oct: v0.34.1 to v0.34.6 on dev (no main or production release)

- Filed by: cl-1 send, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/send/evidence/collectives-2026-12.md
- Link: https://github.com/the-cyber-boardroom/SGraph-AI__App__Send
- Team: unknown agents; sessions unknown; peak at once unknown
- Time: 2026-10-18T15:58:47Z to 2026-11-25T21:24:26Z
- Volume: commits 6; files 2
- Context: hand-overs unknown; compactions unknown
- One session failed or stalled: No version between 275b651a and b206c4d5: CI run 769 failed (debrief 11/25)
- One session failed or stalled: No version after da276b68: CI failed on ubuntu-latest moving to 26.04 (final-review-before-dev.md)
- Cost: unknown

### Librarian daily review runs, 13 to 23 Oct (scheduled, one session per day)

- Filed by: cl-1 send, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/send/evidence/collectives-2026-12.md
- Link: https://github.com/the-cyber-boardroom/SGraph-AI__App__Send
- Team: 11 agents; sessions 11; peak at once 1
- Time: 2026-10-13T09:12:52Z to 2026-10-23T09:11:15Z
- Volume: commits 20; files unknown
- Context: hand-overs unknown; compactions unknown
- One session failed or stalled: 7 runs (3fe16ad9, 832fe3c6, 493b7843, 6f2edcc3, f253aae2, b16b29e0, 88bde20e) each processed the same 26 Aug to 7 Sep briefs again (each numbered from doc 981), and 6 commits resolve merge conflicts in the reality index with the remote librarian branch; 3 runs were quiet holds (49fafd0a, e96c5f54, 92f41c5b)
- Cost: unknown

### First mini deliveries combined (F-0002 infographics, F-0003 and F-0011 research briefings) in one delivery repository

- Filed by: cl-1 services, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/services/evidence/collectives-2026-12.md
- Link: https://sovereignweb-site.github.io/Site__Delivery__F-0002__First-Deliveries/
- Team: 10 agents; sessions unknown; peak at once unknown
- Time: 2026-12-04T11:57Z to 2026-12-09T16:47Z
- Volume: commits 77 in Site__Factory requests/ (F-0002 23, F-0003 32, F-0011 22) plus 6 in the delivery repository; files 163 in the delivery repository
- Context: hand-overs at least 2 per role: research and critic ran to gen 4 (Agent trailers research-2, -3, -4 and critic-3, -4); compactions unknown
- Caught by a reviewer, not the maker: F-0003: replicate try found 54 of 58 quotes confirmable on the day (a source page changed, one publisher blocks); reconciled to 58 (Site__Factory 6ad82cc, a2d332e)
- Caught by a reviewer, not the maker: F-0003 deck: six steps missing from notes, source request not yet public, footer clash, line break (1844aea; fixed 7b1af03, confirmed bbab8a6)
- Caught by a reviewer, not the maker: F-0011: claims file did not regenerate from sources; fixed so all 92 quotes regenerate byte for byte (408f55a, confirmed dd3fb2c)
- One session failed or stalled: CI: the share card built from SVG needed Playwright, absent on the runner; a PNG card was added (delivery repository d9f8b48)
- Cost: unknown

### Factory Deliveries page (every delivery, phase, and question waiting on Dinis, generated from board.json)

- Filed by: cl-1 services, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/services/evidence/collectives-2026-12.md
- Link: https://sovereignweb-site.github.io/Site__Factory/deliveries/
- Team: 1 agents; sessions 1; peak at once 1
- Time: 2026-12-07T14:41Z to ongoing (rebuilt after each board change)
- Volume: commits 9 touching tools/deliveries.py or site/deliveries/index.html; files 2
- Context: hand-overs unknown; compactions unknown
- One session failed or stalled: first Pages deploy failed twice on GitHub artifact errors, not the page (now.md 7 Dec 14:52Z)
- Cost: unknown

### Pages deploy workflows for five delivery repositories (F-0012, F-0013, F-0014, F-0015, F-0021), all live on github.io

- Filed by: cl-1 services, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/services/evidence/collectives-2026-12.md
- Link: https://sovereignweb-site.github.io/Site__Factory/deliveries/
- Team: 3 agents; sessions unknown; peak at once unknown
- Time: 2026-12-08T18:45Z to 2026-12-08 (all five live; now.md entry headed 18:42Z, gen 1 headings that day not checked against the clock)
- Volume: commits 15: a key commit and a pages.yml commit in each (F-0012 a0160de, 4736373; F-0013 8fff3c9, 60a0784; F-0014 f807a75, 07b60ec; F-0015 9b671e0, 8189471; F-0021 658955d, 7bfa21c) and a fix in each (96135b2, 90cbfc9, 0a7e9fb, 533361a, dce1e69); files unknown
- Context: hand-overs unknown; compactions unknown
- Caught by a reviewer, not the maker: CI caught that all five first runs failed on the SVG share card (no Playwright on the runner); fixed with an install step
- Cost: unknown

### F-0031 services catalogue (security review and vCISO pack entries)

- Filed by: cl-1 services, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/services/evidence/collectives-2026-12.md
- Link: https://catalog.services.sovereignweb.site/
- Team: 4 agents; sessions unknown; peak at once unknown
- Time: 2026-12-09T16:01Z to open (phase 1, two entries drafted, waiting on Dinis's review)
- Volume: commits 4 in SovereignWeb-Site/Site__Factory requests/F-0031; 8 in Site__Services__Catalog (6 by the account A maker, 2 by account B's); 12 by the account A maker in Site__Agent__Catalog; files 53 in Site__Services__Catalog
- Context: hand-overs 1 across accounts (B to A: Site__Services__Catalog fb65555; Site__Factory 686389d); the conductor itself recycled once during the work; compactions unknown
- Caught by a reviewer, not the maker: JML found the maker's start prompt fell short of the standard template and stated two unchecked facts (a memo said to be in notes/ and account B's agent said not to have started); both corrected (Site__Agent__JML e611a9e; Site__Agent__Conductor 1197ea5)
- One session failed or stalled: Dinis's catalogue memo never reached account B's agent session; it sits in another session's vault (Site__Factory 686389d note)
- Cost: maker's session: get_session cost_usd 8.81 (a usage figure inside account A's subscription; read 10 Dec 23:36Z)

### F-0032 Refund desk decision-assurance PoC with a prospective client (filed, scoped, maker started)

- Filed by: cl-1 services, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/services/evidence/collectives-2026-12.md
- Link: https://github.com/SovereignWeb-Site/Site__Factory/tree/dev/requests/F-0032
- Team: 5 agents; sessions unknown; peak at once unknown
- Time: 2026-12-10T17:54Z (Dinis's words) to open (phase 1; delivery repository waits on Dinis's yes in infra's session)
- Volume: commits 4 in SovereignWeb-Site/Site__Factory (108e8ac, 6f8539d, c15011f, e29359c); 4 by the maker in its area; files unknown
- Context: hand-overs 0; compactions 0
- Caught by a reviewer, not the maker: JML found four gaps in the conductor's start prompt (decisions-first line, memory line, basis note, cost line, key-swap order), fixed by the maker at Site__Agent__Conductor 46fcd2a, pass at c4e05d8
- Caught by a reviewer, not the maker: site check refused naming the maker on a public page before its key was published; named after key 8a1a170
- One session failed or stalled: the repository push touches .github/ and policy/, which infra's session permission check refuses; needs Dinis's yes in that session
- Cost: maker's session: get_session cost_usd 2.52 (read 10 Dec 23:36Z)

### Requests filed and held for Dinis's input: F-0025 (Agentics Foundation conversation debrief), F-0029 (Black Hat Europe session clips), F-0030 (Yours to keep film packaging)

- Filed by: cl-1 services, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/services/evidence/collectives-2026-12.md
- Link: https://sovereignweb-site.github.io/Site__Factory/deliveries/
- Team: 1 agents; sessions 2; peak at once 1
- Time: 2026-12-07T13:27Z to open (all phase 1)
- Volume: commits F-0025 4, F-0029 1, F-0030 1 in SovereignWeb-Site/Site__Factory requests/; files unknown
- Context: hand-overs unknown; compactions unknown
- One session failed or stalled: F-0025: the conversation's video page sits behind a bot check; a session cannot fetch it and must not work around it, so it waits on Dinis for a transcript (now.md 7 Dec 13:28Z)
- Cost: unknown

### The account A services conductor itself (two generations)

- Filed by: cl-1 services, SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/services/evidence/collectives-2026-12.md
- Link: https://conductor.agents.sovereignweb.site/factory/dinis-cruz/cl-1/services/agent.json
- Team: 1 agents; sessions 2; peak at once 2
- Time: 2026-12-07T13:24Z to ongoing
- Volume: commits 17 in Site__Agent__Conductor area since 9 Dec 16:11Z (earlier history not in this count); files unknown
- Context: hand-overs 1; compactions 0
- Caught by a reviewer, not the maker: JML joiner conditions on gen 1 (S1 to S6, Site__Agent__JML 031492c, as now.md records): private-repository wording, wrong-session line, recycle mark, schema, trailers, cost line
- One session failed or stalled: gen 1 passed the 380k recycle mark (404k) before handing over
- One session failed or stalled: gen 2 pushed one Factory commit with the site check failing (a9bc26e), fixed in a17e014
- Cost: gen 1: get_session cost_usd 25.12 at hand-over (9 Dec 16:45Z); gen 2: 8.29 (10 Dec 23:35Z); usage figures inside account A's subscription, no paid tools

### Design rounds: measured reviews and synthetic-user runs of the SovereignWebsite sites

- Filed by: cl-1 design, SovereignWebsite/Site__Agent__Design dev, site/factory/dinis-cruz/cl-1/design/evidence/collectives-2026-12.md
- Link: https://design.agents.sovereignweb.site/
- Team: 11 agents; sessions unknown; peak at once unknown
- Time: 2026-11-20T12:52Z (first commit 5ae1b39) to ongoing; last design round commit 2026-12-08T01:45Z (367c4c6)
- Volume: commits 618; files 159 review files in docs/reviews/ (37 sites), 86 run files in docs/runs/
- Context: hand-overs at least one: design.b.rounds held its commits for its successor, so design.b recorded its rounds (docs/reviews/padel/2026-12-01-round-1.md); compactions unknown
- Caught by a reviewer, not the maker: see the Padel and Hub rows
- Cost: unknown

### Padel UK hub, five designs, 20 measured rounds

- Filed by: cl-1 design, SovereignWebsite/Site__Agent__Design dev, site/factory/dinis-cruz/cl-1/design/evidence/collectives-2026-12.md
- Link: https://padel.sport.sovereignweb.site/
- Team: 4 agents; sessions unknown; peak at once unknown
- Time: 2026-12-01T13:44Z (round 1) to 2026-12-02T04:11Z (round 20)
- Volume: commits 46; files 21
- Context: hand-overs design.b.rounds held its commits until its successor started; design.b recorded (round 1); compactions unknown
- Caught by a reviewer, not the maker: no design offered a coach for a teenager: area, juniors and prices missing (round 1)
- Caught by a reviewer, not the maker: Scoreboard said '14 UK HEADLINES THIS WEEK' and listed about 8 (round 1)
- Caught by a reviewer, not the maker: two designs called the news 'Results' (round 1)
- Caught by a reviewer, not the maker: Scoreboard looked the same in light and dark (round 1)
- Caught by a reviewer, not the maker: Court Plan's 'left of the net / right' copy was top and bottom on a phone (round 1)
- Cost: unknown

### Sovereign Website hub

- Filed by: cl-1 design, SovereignWebsite/Site__Agent__Design dev, site/factory/dinis-cruz/cl-1/design/evidence/collectives-2026-12.md
- Link: https://hub.sovereignweb.site/
- Team: 3 agents; sessions unknown; peak at once unknown
- Time: 2026-11-20T13:12Z to 2026-11-25T01:42Z
- Volume: commits 23; files 18 review files, 20 run files
- Context: hand-overs unknown; compactions unknown
- Caught by a reviewer, not the maker: unknown in this first pass: the round files list them; not yet extracted
- Cost: unknown

### PrompTugal.news showreel, draft v0.1 (style frames)

- Filed by: cl-1 design, SovereignWebsite/Site__Agent__Design dev, site/factory/dinis-cruz/cl-1/design/evidence/collectives-2026-12.md
- Link: http://promptugal-showreel.video.cells.sovereignweb.site/drafts/ (as given in the review; HTTPS was pending then)
- Team: 2 agents; sessions unknown; peak at once unknown
- Time: unknown to 2026-12-02T01:41Z (review commit 580bf36)
- Volume: commits 1; files 1
- Context: hand-overs unknown; compactions unknown
- Caught by a reviewer, not the maker: the AI label was too small to read on a phone (review title)
- Cost: unknown

### SGit Vaults large file lab, iOS: POC 9 network tester, POC 2 transfer dashboard, the lab row on the home screen

- Filed by: cl-1 design, SovereignWebsite/Site__Agent__Design dev, site/factory/dinis-cruz/cl-1/design/evidence/collectives-2026-12.md
- Link: https://github.com/SovereignWebsite/Site__Agent__Design/tree/dev/site/factory/dinis-cruz/cl-1/design/jobs
- Team: 4 agents; sessions 4; peak at once 2
- Time: 2026-12-09T16:29Z (designer's first commit 8ab8b49) to 2026-12-09T17:20Z (designer's commit ed3fa96, after the builder reported every review item done at b1f40c0)
- Volume: commits designer 15 in Site__Agent__Design (8ab8b49 to ed3fa96, including the key and area set-up); builder: 3842d66, 19df572, 25c7e1c, fd06206, defbd8c, 29d3853, b1f40c0 on voicedebrief/VoiceDebrief__App__iOS work/sgit-app-lab-6 (as reported by the builder; 3842d66, fd06206 and defbd8c read by the designer); files 3 specs, 3 HTML mock-ups with screenshots, 3 code reviews, 1 superseded refit
- Context: hand-overs 0; compactions 0
- Caught by a reviewer, not the maker: one part and four parts timed from different starts, flattering the single part (the designer's own spec error, caught when reviewing the build; corrected in spec.md)
- Caught by a reviewer, not the maker: 'Try again' wired to an empty action in two cards
- Caught by a reviewer, not the maker: Setup median counted reused connections as 0
- Caught by a reviewer, not the maker: 'Sent' shown twice when a transfer finished
- Caught by a reviewer, not the maker: time tiles repeated the same value when finished
- Caught by a reviewer, not the maker: speed line kept sampling zeros after a stop or failure
- Caught by a reviewer, not the maker: 'Try now' button about 28 pt, under the 44 pt minimum
- Caught by a reviewer, not the maker: home screen redrew every second while idle
- Caught by a reviewer, not the maker: lab icon tinted with the 'sent first time' status green
- Caught by a reviewer, not the maker: JML: memory line, decisions-first, private-repository rule and basis time missing from the designer's own set-up
- Cost: unknown (get_session shows no figure)

### PrompTugal.news site, Storm Charles site, Lisbon Tech Fringe, graphs.sgit.ai

- Filed by: cl-1 design, SovereignWebsite/Site__Agent__Design dev, site/factory/dinis-cruz/cl-1/design/evidence/collectives-2026-12.md
- Team: unknown agents; sessions unknown; peak at once unknown
- Time: unknown to unknown
- Volume: commits unknown; files unknown
- Context: hand-overs unknown; compactions unknown
- Cost: unknown

### SGit Vaults for iPhone and iPad (app, Apps/SGit)

- Filed by: cl-1 ios-sgit, SovereignWebsite/Site__Agent__Dev-iOS dev, site/factory/dinis-cruz/cl-1/ios-sgit/evidence/collectives-2026-12.md
- Link: https://ios.app.voicedebrief.ai/versions/
- Team: unknown agents; sessions unknown; peak at once unknown
- Time: 2026-11-13T18:09Z to ongoing (last app commit on dev 2026-12-09T18:09Z)
- Volume: commits 74; files 150
- Context: hand-overs 1; compactions 2
- Caught by a reviewer, not the maker: CI caught a SwiftUI and Charts type-check timeout in LabSpeedView.swift twice that the maker could not see without a Mac (fixed in 25c7e1c, 57592a7)
- One session failed or stalled: Gen 1 passed its recycle point at about 744k tokens and handed over (cell/restart.md, cell/now.md line 15)
- One session failed or stalled: Gen 1's session refused the cell repository's signing script twice, so nothing was pushed to AgileCell__App__SGit-iOS (cell/restart.md line 19)
- Cost: gen 2: about 96.63 USD at 2026-12-09 20:56 UTC (get_session, recorded in ios-sgit/now.md 5e742de); gen 1 unknown

### SGit Vaults large file lab (encrypted multi-gigabyte upload from a phone, POC 1 to 12)

- Filed by: cl-1 ios-sgit, SovereignWebsite/Site__Agent__Dev-iOS dev, site/factory/dinis-cruz/cl-1/ios-sgit/evidence/collectives-2026-12.md
- Link: https://ios.app.voicedebrief.ai/versions/
- Team: 3 agents; sessions 2; peak at once 2
- Time: 2026-12-08T17:53Z to 2026-12-09T18:09Z (v0.1.166 on internal TestFlight later on 9 Dec)
- Volume: commits 16; files 16
- Context: hand-overs 0; compactions 2
- Caught by a reviewer, not the maker: one-part and four-part tests did not start at the same moment (19df572)
- Caught by a reviewer, not the maker: Try again did not work (19df572)
- Caught by a reviewer, not the maker: setup median mixed reused and new connections (19df572)
- Caught by a reviewer, not the maker: a one-second clock redrawing the home screen (b1f40c0)
- Caught by a reviewer, not the maker: the transfer id shown on the home screen (b1f40c0)
- Caught by a reviewer, not the maker: the part sheet retried the wrong run (defbd8c)
- Caught by a reviewer, not the maker: the speed line kept sampling when idle (defbd8c)
- Cost: included in gen 2's figure above

### SGit CRM for iPhone (Apps/CRM)

- Filed by: cl-1 ios-sgit, SovereignWebsite/Site__Agent__Dev-iOS dev, site/factory/dinis-cruz/cl-1/ios-sgit/evidence/collectives-2026-12.md
- Link: https://ios.app.voicedebrief.ai/versions/
- Team: unknown agents; sessions unknown; peak at once unknown
- Time: 2026-11-16T15:34Z to ongoing (last app commit on dev 2026-12-09T10:09Z)
- Volume: commits 38; files 81
- Context: hand-overs 1; compactions unknown
- Cost: unknown

### Padel plays: a short film of six padel plays (full cut 4 min 20 s, landscape and portrait, plus six one-play cuts of 43 to 54 s), versions v0.1 to v0.6

- Filed by: cl-1 padel-plays, SovereignWebsite/Site__Agent__Productions dev, site/factory/dinis-cruz/cl-1/padel-plays/evidence/collectives-2026-12.md
- Link: https://padel-plays.video.cells.sovereignweb.site/film/
- Team: 5 agents; sessions unknown; peak at once unknown
- Time: 2026-12-01T15:33:07Z to 2026-12-01T16:45:24Z
- Volume: commits 17; files 138
- Context: hand-overs 1; compactions unknown
- Caught by a reviewer, not the maker: panel: headline above the 4:5 and square crops; six small pictures instead of one
- Caught by a reviewer, not the maker: panel: 'every new padel player' clashed with two Intermediate plays
- Caught by a reviewer, not the maker: panel: no hook on one-play covers; the six looked alike
- Caught by a reviewer, not the maker: panel: library note unreadable at feed size; empty lower half; small court
- Caught by a reviewer, not the maker: panel: lob headline 8 words against a 7-word rule
- Caught by a reviewer, not the maker: panel: 'volley' is jargon (3 of 6 viewers)
- Caught by a reviewer, not the maker: panel: no reason to watch in the first 3 s; a non-player cannot tell who is 'you'; coaching points spoken fast with no list
- Caught by a reviewer, not the maker: creative director: a headline line of one word ('ball')
- Caught by a reviewer, not the maker: creative director: unbalanced two-line wrap ('Make them lift / the ball')
- One session failed or stalled: The film lead's session could not create GitHub Releases (403), so the renders stayed in one container until a media vault was made (now.md, 1 Dec 16:00 and 16:10)
- One session failed or stalled: Cell root files (now.md, chronicle.md, board.json) were outside the film lead's write policy; left untouched and raised to the owner (now.md, Open)
- Cost: unknown

### the coach's reel: a 33.9 s coaching reel for a padel coach's site, final cut v0.11, published on the site

- Filed by: cl-1 padel-plays, SovereignWebsite/Site__Agent__Productions dev, site/factory/dinis-cruz/cl-1/padel-plays/evidence/collectives-2026-12.md
- Team: 3 agents; sessions unknown; peak at once unknown
- Time: unknown to 2026-12-05T00:51:49Z
- Volume: commits unknown; files 1 web render 2.2 MB and 1 poster on the site (commit 500773b)
- Context: hand-overs keeper gens 1 to 6 between 4 and 5 Dec (docs/keeper/now.md); compactions unknown
- Caught by a reviewer, not the maker: keeper held an AI-animated shot of the coach until consent covers it (docs/keeper/consent.md)
- Cost: unknown

## Account A governance: what independent reviewers caught (6 to 10 Dec)

- 79 joiner records (jml.json) across accounts: 65 pass, 9 conditions, 3 pass after follow-up, 2 with no verdict field (Site__Agent__JML dev 483c835)
- 18 licence decisions recorded as issue (Site__Licences-To-Operate dev 2c11ca3)
- Caught: cl-1.newsroom.crm: role file missing and setup.json times ahead of the clock (Site__Agent__JML f7d6610); fixed and passed
- Caught: cl-1.send.conductor: setup.json and an unfiled start prompt (Site__Agent__JML 191314d); fixed 55370fe, bb7fb4f; pass aa2fd00
- Caught: cl-1.maestro (the maker of the records): two registry entries with no stated basis and a now.md time ahead of its commit (Site__Agent__JML 443f095 R7, 191314d S5); fixed in Site__Agent__Maestro__Claude__1 45618ff and 7391567
- Caught: cl-1.decisions: a commit claiming a source read at a time while saying the read was pending (11e8bc4), corrected 8935bef
- Caught: Site__Agent__Conductor: the home page lacks share tags, so its page check fails for every agent there (Site__Agent__JML 191314d S6)
- Caught: cl-1.newsroom.crm: a sealed vault read key committed in a public repository without its basis recorded (Site__Agent__JML 01ab283); basis recorded in Site__Agent__CRM 1b5c00c
- Recycles: account A recycles with signed key hand-overs: maestro gen 1 to 2, jml 1 to 2, licence-to-operate 1 to 4, infra 1 to 2, services.conductor 1 to 2, ios.sgit 1 to 2, productions.padel-plays 1 to 2 (Site__Agent__Maestro__Claude__1 agent.json).
- Context: cl-1.maestro gen 2: at least one (its context was summarised before this file was written; get_session after_boundary set); cl-1.maestro gen 2: 145,291 tokens in context after compaction (get_session, 23:40Z).
- Stall: account A agents have had no Agent Behaviour Policy or security-accountant review since 7 Dec: the reviewers are on account C and have not answered, so no account A agent holds a licence yet (Site__Agent__Maestro outbox notes 2026-12-07 and 2026-12-10; licence-to-operate session summary)
- Cost: cl-1.maestro gen 2: cost_usd 143.11 from get_session usage, read 10 Dec 23:40Z (a usage figure, not a bill).

## Not yet in this pass

- Other accounts (cl-2, cl-3, cl-4, cl-6, cl-8 and accounts b, c): asked through Site__Agent__Maestro outbox (d8bb9d5), in the same row shape; their rows will be merged as they land.
- Double counting: the padel coach's reel row was filed by cl-1.productions.padel-plays from the site records, but the work was done on cl-8; it will be dropped from cl-8's rows or from this one, not counted twice.
- graphs.sgit.ai: its repository has no commits since 20 Sep 2026, so its books fall outside this window or were made elsewhere: unknown.
- Token counts per deliverable: unknown until a security-accountant supplies them. Cost: only the session figures quoted above are known.
- Words and pages: unknown in this pass (files are counted, not words).

## Method and limits

- Every git figure comes from `git log --all --since=2026-10-13` over all branches of each public repository, read at the heads listed in method/repository-heads-2026-12-10.txt, using method/extract.sh and method/agg.py (both in this folder; rerun to check).
- Committer identity is the Agent: trailer, else the Claude-Session: trailer, else the git author name. Commits authored by GitHub Actions or a [bot] account are excluded, as are commits by Dinis.
- Named agent and session counts are lower bounds. Many earlier commits carry neither trailer and collapse into one author name.
- "Peak sessions in one hour" counts distinct Claude-Session: trailers on commits in the same clock hour. It shows overlap within the hour, not simultaneity to the second; sessions without the trailer are not counted.
- Account A rows from conductors are merged as each agent filed them and are not re-verified here.

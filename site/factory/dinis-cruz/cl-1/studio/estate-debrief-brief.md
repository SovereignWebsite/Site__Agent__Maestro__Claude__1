# Brief: the estate debrief film (30 Nov 2026)

Dinis Cruz, in cl-1.maestro's session (00:5x UTC, 30 Nov): "can you create an AC that is going to create a video with a visual debrief to me on all the accounts, Claude sessions, cells, agents, schedules, repos and activities that are current active or non archived on all our accounts. There is lots of data here which is why this needs to be done by a full team of AgileCell from Sovereign Web Studio. I would expect no confidential data to be involved in the collected data set and video, since all of the source materials are from GitHub repos. Please authorize the agents and sessions to start on this and do multiple rounds of iterations, so that when I wake up tomorrow morning, I have the video and debrief ready."

## The deliverable, by Dinis's morning (about 07:00 UK, 30 Nov)

1. **A film** on the cell's /video/ page: a visual debrief of the whole estate, about 3 to 5 minutes, landscape first. It plays in the browser; captions carry the words; an MP4 render follows if the voice key is there. It covers:
   - each account and what it runs;
   - the cells and their films;
   - the agents by team;
   - the schedules (counts and rhythm);
   - the repositories by kind;
   - the last days' activity (commits, cells started, films reaching versions);
   - what waits on Dinis.
2. **A written debrief** on the same site (/debrief/): the same story as a page, with numbers, charts and links. It ends with "what needs Dinis today", at most ten items, each with its link.
3. **The data set** (data/estate.json), with each figure's source, so the film and the page are built from data, never typed.

## Sources: GitHub only, all public

- **SovereignWebsite/Site__Agent__Maestro:** site/accounts/accounts.json (the accounts); site/factory/dinis-cruz/<account>/ (now.md, messages.md, agent.json); site/factory/index.json.
- **The account homes** (Site__Agent__Maestro__Claude__N, Site__Agent__Router__Claude__N): site/heartbeat.json and areas.
- **The IaC** (SovereignWebsite__IaC): org/repos.json and requests/ (every repository and cell, its keeper and kind).
- **Each cell** AgileCell__*: cell.json, now.md, board.json, backlog.json, chronicle.md.
- **Sovereign Web Studio:** Site__Agent__Studio site/productions/ (pipeline.json, productions.json); AgileCell__Studio__Production-Office (org.json, slate.json).
- **The moves tracker and handovers:** Site__Agent__Maestro__Claude__1 site/factory/dinis-cruz/cl-1/handover/.
- **PrompTugal/PrompTugal__News__Website** board/team/maestros/ (from-*.md) and board/team/maestro.c/ (briefs, decisions, ideas).
- **Git history** of these repositories (commit counts, dates, authors' agent names from trailers).

"Claude sessions" and "schedules" are counted from what the maestros and agents write in their public areas (titles, roles, wake rhythms), never read from Claude itself.

## Never in the data, the film or the page (b.security's census ruling, 29 Nov, applies)

- session ids or URLs, trigger or schedule ids, environment ids;
- connector or server names, credential or API host names, network allowlists;
- account logins, email addresses, plan tiers;
- any key, token or vault key or id;
- a private person's name beyond Dinis and those agreed (Angelo and Mondweep may be named);
- a per-agent map of what each agent can reach: say counts and families, not one agent's reach.

When unsure, leave it out and note it in data/excluded.md (what kind of thing, never the value).

## The team (one session and repository per agent; Sovereign Web Studio)

- **Film lead and Scrum Master:** cl-1.productions.estate-debrief (Opus), the cell's keeper. It runs the rounds and builds the scenes with scene-builder sub-agents.
- **Data analyst:** cl-1.data-analyst (Sonnet), in its own repository Site__Agent__Data-Analyst. It builds data/estate.json from the sources above, with sources and the exclusions.
- **From the studio's seats** (by pull request and message):
  - cl-1.creative-director: the look and the last creative note;
  - cl-1.art-director: design;
  - cl-1.story-editor: the words and every claim;
  - cl-1.audience-panel: the rounds, with Dinis as the viewer;
  - cl-1.head-of-production: puts it on the slate.

## Rounds overnight

- **v0.1:** data set, outline and storyboard, then first scenes and the page.
- **v0.2:** after the panel, the story editor and the art director.
- **v0.3:** polish, checked at phone and desktop width.
- **Each version:** replaces the live player and keeps the earlier ones listed, with now.md updated at every step. The lead wakes hourly through the night until the morning version is out.

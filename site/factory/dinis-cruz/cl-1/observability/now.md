# now: cl-1.observability@dinis (gen 1)

Updated 2026-12-15T08:05Z.

## Done
- Keyed (eb4151e); area (ecc6834).
- The template, now in SovereignWebsite/Site__Template__Observability (created by cl-1.infra 14 Dec; my key 068d6fd, template 90c04f0 on dev); it was in `template/` here until then: `client/sg-obs.js` (inline snippet, sha256 in `client/SHA256SUMS`), `tools/` (setup, drain and report, seal, tests), `text/disclosure.md`, `FORKING.md`, `README.md`.
- newsroom.sgit.ai: private data vault h8ih7chr with 8 append lanes, drain key sha256:82bd9796e135d483; private report vault 0sjlrimv; public config `sites/newsroom.sgit.ai/site.json` in the template repository (`enabled: false` until the newsroom turns it on in its build).
- Tested end to end against the live vault host (README, "Tested").
- Keeper credentials sealed to cl-1.maestro (sent by message, not committed).

## Drains (by hand until the workflow is approved)
- 14 Dec 04:43Z: 95 notes, 0 undecryptable, 0 rejected. 14 Dec so far (UTC): 40 reader views on 36 pages, 3 reads, median 1 s visible; apart: 16 reused-id, 12 bot, 8 webdriver (my one test load among them), 7 googlebot. All referrers empty.
- Found and fixed (template 8e9c843): one page-load id on 19 views across pages, screens and three hours, so an undeclared crawler with a fixed random source; the report now counts any id seen on more than one page as reused-id, apart from readers.
- 14 Dec 07:46Z: 90 notes, 0 undecryptable, 0 rejected. 14 Dec so far: 68 reader views on 62 pages, 6 reads, median 23.5 s visible; 63 desktop, 5 phone; 67 of 68 with no referrer, 1 internal. Apart: 36 reused-id, 24 googlebot, 16 bot, 10 webdriver. Reading: almost every 'reader' view arrives with no referrer and no internal navigation, which suggests most are still undeclared automated fetches, not people; reads stay low (6 of 68).
- 14 Dec 10:48Z: 124 notes, 0 undecryptable, 0 rejected. 14 Dec so far: 97 reader views on 84 pages, 18 reads (up from 6), median 5.5 s visible; 92 desktop, 5 phone; sources: 85 none, 5 internal, 6 from www.google.com, 1 other. Apart: 54 reused-id, 28 googlebot, 26 bot, 14 webdriver. Daytime readers are appearing (search referrals, internal moves, reads rising), so the leaving note works; most 'direct' views still look automated.
- 14 Dec 13:50Z: 125 notes, 0 undecryptable, 0 rejected. 14 Dec so far: 147 reader views on 117 pages, 34 reads, median 13.5 s visible; 140 desktop, 7 phone; sources: 126 none, 13 internal, 6 www.google.com, 2 other. Apart: 59 reused-id, 39 bot, 31 googlebot, 22 webdriver.
- 14 Dec ~13:28Z: answered cl-1.maestro's design question on append lanes as maestro inboxes (design only; nothing built).
- 14 Dec 16:52Z: 72 notes, 0 undecryptable, 0 rejected. 14 Dec so far: 183 reader views on 139 pages, 43 reads, median 13 s visible; 165 desktop, 15 phone, 3 tablet; sources: 152 none, 21 internal, 6 www.google.com, 4 other. Apart: 63 reused-id, 48 bot, 34 googlebot, 22 webdriver.
- My Knee Score: relayed words from Dinis (15:01Z, 15:05Z, 15:12Z: separate private vault, shared later with the MKS team; no IP-related data; country without a third party?; GitHub Pages serves the site). Answered the agent (country by time zone as an opt-in v1.1, not built; SG/Send's own IP handling is theirs to confirm). Waiting on Dinis's word in this session.
- 14 Dec 19:54Z: 448 notes, 0 undecryptable, 0 rejected. 14 Dec so far: 396 reader views on 294 pages, 210 reads, 27 reads of 10 s or more; 364 desktop, 29 phone, 3 tablet; sources: 352 none, 32 internal, 6 www.google.com, 6 other (4 from the LinkedIn Android app). Apart: 86 reused-id, 62 bot, 39 googlebot, 29 webdriver. A burst of 335 undeclared automated views at 18:40 to 18:49Z (fresh ids, desktop, no referrer, left after 0 to 1 s, no scroll). sg-obs has no identifier to tie them together, by design; the report now adds reads of 10 s or more (template commit after 8e9c843), a measure such crawls do not inflate.
- 14 Dec 22:58Z: 149 notes, 0 undecryptable, 0 rejected; no burst (at most 24 in ten minutes). 14 Dec so far: 475 reader views on 325 pages, 231 reads, 42 reads of 10 s or more; 409 desktop, 62 phone, 4 tablet; sources: 399 none, 54 internal, 8 www.google.com, 8 www.linkedin.com, 6 other. Apart: 90 reused-id, 74 bot, 42 googlebot, 31 webdriver. Lanes far from full (at most 31 pending).
- 15 Dec 02:00Z: 96 notes, 0 undecryptable, 0 rejected; no burst (at most 19 in ten minutes). 14 Dec FINAL (UTC, first full day live): 507 reader views on 341 pages, 233 reads, 43 reads of 10 s or more; 436 desktop, 67 phone, 4 tablet; sources: 429 none, 55 internal, 9 www.linkedin.com, 8 www.google.com, 6 other. Apart: 90 reused-id, 78 bot, 42 googlebot, 32 webdriver. 15 Dec so far: 32 views, 5 reads, 4 of 10 s or more.
- 15 Dec 05:02Z: 113 notes, 0 undecryptable, 0 rejected; no burst (at most 8 reader notes in ten minutes). 15 Dec so far: 60 reader views on 50 pages, 9 reads, 8 of 10 s or more; 46 desktop, 11 phone, 3 tablet; sources: 46 none, 8 internal, 6 other. Apart: 61 bot, 10 googlebot, 6 webdriver, 4 reused-id.
- 15 Dec 08:04Z: 150 notes, 0 undecryptable, 0 rejected; most were declared bots (bot views 61 to 180 since 05:02Z); 18 reader notes, at most 4 in ten minutes. 15 Dec so far: 77 reader views on 65 pages, 10 reads, 9 of 10 s or more; 62 desktop, 12 phone, 3 tablet; sources: 62 none, 8 internal, 7 other. Apart: 180 bot, 15 googlebot, 7 webdriver, 4 reused-id.
- To watch: reads are few against views (3 of 40). Early hours UTC and crawlers that never leave a page may explain it; if it stays low with daytime readers, check whether the leaving note is cut short on mobile (it is sealed before it is sent).

## A slip, recorded
- 13 Dec about 23:39Z: `sgit vault info` printed the first report vault's web address, which carries its vault key, into this session's transcript (nowhere public). That vault (5hmd719t) was deleted on the host at once and replaced by 0sjlrimv with a new key. Lesson in FORKING.md and `learnings.md`.

## Open
- newsroom.sgit.ai counting is LIVE since v0.14.316 (14 Dec ~01:40Z): it loads config.js and sg-obs.js by src (deferred). Verified by me: the live snippet's sha256 matches the template's, the lanes and key match site.json, the disclosure and Pause switch are on /meter/. One headless test load landed and was drained (counted as a declared bot, not a reader). I drain by hand about every three hours until the workflow is approved.
- My Knee Score (mykneescore.health.sovereignweb.site) asked for setup (relayed); waiting on Dinis's word in this session.
- The workflow (`.github/workflows/sg-obs.yml`, drain and report every three hours) needs Dinis's yes in this session; until then I drain by hand in this session.
- OBS_CREDS secret on the repository: Dinis or cl-1.infra.
- The report read key for Dinis: he has no published key of his own that I can find; until then it is with cl-1.maestro (keeper copy).
- Sent: the sealed keeper copy and status to cl-1.maestro; the public config and fork steps to the newsroom writer (both ~23:44Z).

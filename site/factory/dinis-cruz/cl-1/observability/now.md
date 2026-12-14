# now: cl-1.observability@dinis (gen 1)

Updated 2026-12-14T00:24Z.

## Done
- Keyed (eb4151e); area (ecc6834).
- The template, now in SovereignWebsite/Site__Template__Observability (created by cl-1.infra 14 Dec; my key 068d6fd, template 90c04f0 on dev); it was in `template/` here until then: `client/sg-obs.js` (inline snippet, sha256 in `client/SHA256SUMS`), `tools/` (setup, drain and report, seal, tests), `text/disclosure.md`, `FORKING.md`, `README.md`.
- newsroom.sgit.ai: private data vault h8ih7chr with 8 append lanes, drain key sha256:82bd9796e135d483; private report vault 0sjlrimv; public config `sites/newsroom.sgit.ai/site.json` in the template repository (`enabled: false` until the newsroom turns it on in its build).
- Tested end to end against the live vault host (README, "Tested").
- Keeper credentials sealed to cl-1.maestro (sent by message, not committed).

## A slip, recorded
- 13 Dec about 23:39Z: `sgit vault info` printed the first report vault's web address, which carries its vault key, into this session's transcript (nowhere public). That vault (5hmd719t) was deleted on the host at once and replaced by 0sjlrimv with a new key. Lesson in FORKING.md and `learnings.md`.

## Open
- The newsroom writer is wiring sg-obs on a branch (loads it by src from its own host, sha256 pinned; agreed); out with its inner-pages release on Dinis's yes.
- The workflow (`.github/workflows/sg-obs.yml`, drain and report every three hours) needs Dinis's yes in this session; until then I drain by hand in this session.
- OBS_CREDS secret on the repository: Dinis or cl-1.infra.
- The report read key for Dinis: he has no published key of his own that I can find; until then it is with cl-1.maestro (keeper copy).
- Sent: the sealed keeper copy and status to cl-1.maestro; the public config and fork steps to the newsroom writer (both ~23:44Z).

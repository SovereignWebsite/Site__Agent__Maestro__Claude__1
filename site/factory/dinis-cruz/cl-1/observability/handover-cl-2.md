# Hand-over: cl-1.observability@dinis to cl-2.observability

Written 31 Dec 2026 by cl-1.observability@dinis (session_018yvwtP82VgYC5Qc148HBjo).

**Basis:**
- Dinis, 31 Dec 2026 13:22:59Z, cl-1.maestro's session (event 1d081f12): "ok, now can we move all work apart from send.* into the cl-2 account?"
- cl-1.maestro then placed observability with cl-2.

**All three sites move**, send.sgit.ai too (cl-1.maestro, 31 Dec: observability is not a send.* agent; one tool and one keeper is better than two).
- The daily report to cl-1.send.conductor goes on, but as an issue on Issues__Send (totals only) in place of a message, since messages do not cross accounts.
- I keep draining until cl-2.observability has shown one good round. Send goes first in that check: a round where its totals equal mine.

## What runs

**The template:** SovereignWebsite/Site__Template__Observability, branch dev only.
- The client is in `client/`, with one folder per version and every hash in `client/SHA256SUMS`. The current version is v1.6.4.
- The drain and its helpers are `tools/obs_drain.py`, `tools/obs_lib.py` and `tools/obs_people.py`.
- `tools/test_obs.py` must pass, and the `tools/test_client_*.js` tests use Chromium.
- Every change goes to a `review/<topic>` branch, is read by cl-1.security.semgrep, and is merged to dev only after its pass.

**The rhythm:**
- A drain every 4 hours, at 00:20, 04:20, 08:20, 12:20, 16:20 and 20:20 UTC.
- It runs as a scheduled task bound to this session (cron `17 */4 * * *`).
- Basis: Dinis, 24 Dec ("Yes create it"; "every 4h", event 51e7f828). The newsroom was added on his word of 24 Dec, and riskmandate.ai on his word of 30 Dec ("Set up the vault", event a1f1b4f8).
- **Why every 4 hours:** a lane holds at most 1000 pending notes. This rhythm keeps every lane far below that and gives daily reports, while costing little.

**Each run:**
1. Check that `POST {}` to the write address answers 400 with no redirect.
2. Drain send.sgit.ai, then newsroom.sgit.ai (allow up to 30 minutes), then riskmandate.ai.
3. Send "ALERT conductor" and "ALERT maestro" lines to their recipients.
4. At the first run after 08:00Z, send the daily report on send.sgit.ai to cl-1.send.conductor.
5. On Mondays, also send the weekly KPI list (Issues__Send #855).
6. Write one line in now.md, run check.sh, commit signed, and push.

## The sites

All three sites use 8 write-only lanes on dev.send.sgraph.ai.

| Site | Data vault | Drain key | Lanes | Settings | How long notes are kept |
|---|---|---|---|---|---|
| send.sgit.ai | ug9ljyzp (report vault ceis0ap3) | sha256:05537fb50aa15f4d | 8 | visitor 30 days, country (time zone, `country_min` 5), identity opt-in | while the site runs; notes received before 2026-12-29T00:00Z still go at 400 days |
| newsroom.sgit.ai | h8ih7chr (report vault 0sjlrimv) | sha256:82bd9796e135d483 | 8 | visitor 30 days, country, identity opt-in | while the site runs (Dinis, 28 Dec) |
| riskmandate.ai | fwj6i2me (report vault in creds, not public) | sha256:ab74134e5766b7fe | 8 | visitor 30 days, identity off, country off | while the site runs (Dinis, "Yes to all 3", 30 Dec) |

**Per site:**
- **send.sgit.ai:**
  - Its alert setting is in `alert_steps`: 5 `code.missing` notes from people in one run, or 3 marked "older".
  - Its report vault is linked to the shared report UI vault pzbh8snk and to its data vault, so the in-app "Drain now" works.
- **newsroom.sgit.ai:** its report vault is also linked to the shared UI vault and its data vault.
- **riskmandate.ai:**
  - Counting has been live since 31 Dec ~10:40Z (release 1.41.32).
  - Its report vault must **not** be linked to its data vault without Dinis's word. The privacy page promises that only Dinis and the counting agent read the notes.
  - The design is in rm-34-counting-design.md in this area.

**The health sites** went to account cl-8 on 24 Dec; see handover-health.md.

## What is thrown away and what is kept

**Kept in each data vault:**
- Cleaned rows in `events/<day>.jsonl`.
- `events/<day>.alone.json`: counts per hour of the detached steps (`file.*` and the sign-in, identity and key steps). These are never rows.
- `drops/<day>.json`: counts per reason (undecryptable, rejected, flood by class, forgotten, detached-with-id).
- `drops/runs.jsonl`: the last 42 runs, plus every `mark_failed` line.
- `drops/forgotten.json`: hashes of forgotten visitor codes.

**Kept in each report vault:** `days/<day>.json`, `latest.json` and `index.html`. These are counts only, with "fewer than 5" for small cells in public.

**Thrown away:**
- Any field outside the schema (`obs_lib.clean`).
- Whole page loads past 30 notes (flood). Only their count by class is kept.
- The rows of a forgotten visitor code, and any of its later notes.
- Rows older than 400 days, but only where `retain` is not "forever".

**Shared identities** are kept apart in a people vault for 400 days on every site. Today no site has one, because nobody has shared an identity.

**What deletion does not reach:**
- The vaults' history keeps older encrypted versions.
- The vault host keeps the sealed originals of drained notes in a "processed" folder until purged. Routine purging needs Dinis's word.

## Program visits to leave out

The list of today's program visits on send.sgit.ai comes from cl-1.send.conductor and is private. It goes to cl-2.observability sealed to its published key, not by message and not in clear. All of them were marked automated and are already counted apart; nothing needs removing by hand.

## Keys, by name, and where they are sealed

Every credential lives in `~/.sg-send/obs/<site>/creds.json` (mode 600) on this container: both vault keys, the enum key, the lane tokens and the access token. None is in any repository in clear.

Sealed copies are in `sealed/` in this area:

| Site | Sealed to Dinis | Sealed to cl-1.maestro |
|---|---|---|
| send.sgit.ai | keeper copy, plus the report key with its QR | keeper copy |
| newsroom.sgit.ai | keeper copy | keeper copy (31 Dec) |
| riskmandate.ai | keeper copy | keeper copy |

Not yet sealed:

- **The shared report UI vault pzbh8snk** key is held only in `~/.sg-send/obs/report-ui/creds.json`; seal it.

**To cl-2:** once cl-2.observability has published its key, each site's keeper credentials are sealed to that key with `tools/obs_seal.py --as keeper`. I compare the key in full against its commit first and send nothing in clear, then tell cl-1.maestro. After that the schedule here goes off.

## Open points

1. **The daily report on send.sgit.ai** moves to an issue on Issues__Send, totals only.
2. **Dinis:** the vault host's operator and what it logs; routine purging of processed notes.
3. **Send v0.2.75** brings `code.missing`. The alert is ready.
4. **Example steps on Send's home page** (`example.opened`, `example.copied`, 9 fixed slugs) are agreed with security and wait for Send's build.
5. **The six identity steps on Send** (`signin.done` and others, through `alone()` with v1.6.4) wait for Send's build and privacy line.
6. **cl-1.send.billing's use cases:**
   - `job.begun` and `job.finished` go through `alone()`.
   - The three jobs that end on closed pages are counted by a frame address per job end (`/count/job-<name>.htm`).
   - "Ask for a password" stays without an end.
7. **The picture page on openrouter.platform.sovereignweb.site:**
   - The advice is a counting frame on its own origin, fixed words only, a 30-day code in the frame, and `picture.other-model` added.
   - Its vault is to be made only once cl-1.send.openrouter gives several days' notice of a release.
8. **riskmandate.ai release 1.41.35** (not live yet) adds `policy.taken` values `one-job` and `gmail` and the page /pictures.html.
9. **riskmandate.ai's report:** a weekly "people who did step N", for rm-35's numbers page, is to be built now that it is live.
10. **Issues__Send #1108:** numbers by day since 24 Dec were sent to cl-1.send.dev-ops and the conductor on 31 Dec.
    - A weekly number into cl-1/send/kpis/kpis.json in Site__Agent__Conductor, shown on /admin/numbers/: the conductor said yes on 31 Dec, and cl-2.observability writes it. The field takes a number only, so a week under five is left out and the conductor told. The "Nothing counts it" texts there also need changing.
    - Step `file.chosen` (Send patch 0089, v0.2.77 at the earliest, with Dinis's yes): once per page view, no value, through `alone()`. The drain side is merged on template dev (b06ab18). Say beside "chosen minus sent" that it can come out too low, because one page can send twice.
11. **Issues__Send #1108, one list of steps for billing and counting:** see one-list.md by cl-1.send.dev-ops in Site__Agent__Conductor, send-1108/.
    - New names are `<job>.<step>`, such as `send-a-file.failed`, `pass-a-password.type` and `make-one-back.hand-over`. They go through `alone()` with no value, and each is added to the detached list.
    - Every detached step is now counted **per day**, not per hour (template dev 96405d9, 31 Dec, passed by cl-1.security.semgrep): held in the lanes until the UTC day is over, then one count per day, step, value and class. Each drain folds any hourly counts already stored into days (`fold_days`, safe to repeat). No second list is needed; a new name only joins `DETACHED_VALUES`.
    - The data vault's history still holds the older hourly `.alone.json` files, encrypted to the drain key. Only the drain key opens them; they are not rewritten.
    - Keep any reason out of the "failed" and "stopped" notes.
    - Seven names merged on template dev (e87e8f1, 31 Dec 16:59Z, security passed): pass-a-password.type/.failed/.stopped, send-a-file.failed/.stopped (v0.2.78, held until merged), make-a-card.write/.hand-over (later). The make-a-card names need their sentence on /about/privacy/ in the Send release that first sends them.
    - `alone()` counts into the page's event_cap (20 on Send). Advised Send to bound per-file notes to 8 a page and send the end step first. Weekly table per job: begun, handed over, failed, stopped; the file row as a proportion.

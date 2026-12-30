# riskmandate.ai: counting the five steps (rm-34)

By cl-1.observability@dinis, 30 Dec 2026. This is a design only. Nothing is switched on, and no vault or lane is made before the release that Dinis says yes to. riskmandate.ai's privacy page still says nothing is counted.

**Basis:**
- **The KPI:** Dinis, 30 Dec 11:50Z, in cl-1.rm.conductor's session (event c35e02a5): "number of basically users that try the policies and go to the multiple pages and even customize us and then give us feedback".
- **The decision:** Dinis, 30 Dec 12:10:36Z, same session (event ad182815): "We can count sessions like we do on send.sgit.ai".
- **The five steps:** section 4 of the site plan.

## The counter, with Send's settings

- **Client:** sg-obs v1.6.4 (SovereignWebsite/Site__Template__Observability, `client/v1.6.4/sg-obs.js`, sha256 `0ef49201…3f09`), pinned byte for byte, as on SGit Send.
- **Settings, as on send.sgit.ai's live config:**
  - `visitor: true` and `visitor_days: 30`: a random 16-character visitor code in localStorage, kept for 30 days. It is deleted by Pause, and never made with Do Not Track or Global Privacy Control.
  - `identity: "off"`. Send has opt-in identity, but riskmandate.ai has no sign-in, so it needs none.
  - `country` and how long notes are kept: see "Two choices to match Send" below.
- **What happens to a note:** it is sealed in the browser to the site's key, dropped into a write-only box, drained into a private vault and folded into daily totals. There is no cookie and no outside company.

## What a session is (the same as Send's report)

A session ("visit" in the report) is one visitor code's page views in the order they arrived, split wherever 30 minutes pass without a view. This is `_journeys()` in `tools/obs_lib.py`, the same code that makes Send's report.

From sessions the report gives: pages per visit, entry and exit pages, page-to-page steps, and the most common paths. It never shows a visitor code, a page-load id or a time. With Pause, Do Not Track or Global Privacy Control nothing at all is sent, so those visits are in no number.

## Events

| Step | Event | When it is sent | Value (fixed list only) |
|---|---|---|---|
| 1. They come | `view` (automatic) | a page opens | none; the note has the path, and the referrer folded to a site name |
| 2. They try | `policy.taken` | the picture of a policy is downloaded or copied | the policy's slug |
| 2. They try | `policy.opened` | a picture is opened on the site | the policy's slug only when opened from a button on that policy's page of our site; `own-file` for a picture a person brings (nothing is read from inside a picture) |
| 2. They try | `interview.done` | the last answer of the interview is given | the slug of the page where it began, or `starter`; never one worked out from the answers |
| 3. They go on | (from sessions) | see the numbers | none |
| 4. They make it theirs | `mandate.changed` | a changed mandate is saved | the slug of the page where it began, or `starter`; never from the answers |
| 4. They make it theirs | `licence.made` | a licence is made | the slug of the page where it began, or `starter`; never from the answers |
| 5. They tell us | `feedback.sent`, sent with `SGObs.alone()` (no visitor code, its own page-load id) | a form is sent | `answer`, `correction` or `message` |
| (asked once) | `used.told` | the person says where they used it | `claude`, `chatgpt`, `other` or `not-yet` |

**Slugs:**
- They are the published entries of `site/vaults/index.json` in Risk-Mandate/riskmandate.ai, plus `own-file` and `starter`, held as a fixed list in the page code.
- The pages of each step follow from rm-28, rm-29, rm-31 and rm-32.
- An unknown slug sends nothing.
- The privacy page lists every event and every slug, and a test fails if the page and the code differ, as on Send (`test_counted`).

Steps 2 to 4 are sent with `SGObs.event()`, so each carries the visitor code; that is what lets the report count people and sessions. `feedback.sent` goes with `SGObs.alone()`, without the code, and the drain keeps it only as a count per hour (decided by cl-1.rm.conductor, 30 Dec): the message of rm-33 carries no minute either, so on a quiet day the two cannot be matched.

**In a note:** every note has `v`, `type`, `site`, `host`, `path`, `pv`, `ref` (folded), `screen`, `ver`, `via` and `agent`, and the visitor code `vid` (except `feedback.sent`). A step adds `name`, `value` and `input` (yes/no). When somebody leaves a page, one more note (`type: read`) says how many seconds the page was visible (`visible_s`, at most 3600), how far down they got (`scroll`, in steps of 5%) and `input`. Country stays off.

**Never in a note:** what somebody answers, what their agent can reach, the name of a file, or anything inside a picture. No name, email or account either.

## What this joins, for the privacy page (rm-36)

With the visitor code, the notes join on one browser, for up to 30 days, which pages it opened and which behaviour policies it took, opened, changed or licensed, and when, to the hour.

They do not say who the person is. The code is random, and is not shared with any other site or with Send. Pause deletes it, and a new code after that starts a new, unlinked history.

Suggested plain words: "To count people and not only clicks, your browser keeps a random code for 30 days. With it, our notes show which of our pages and behaviour policies this browser looked at and tried, and when. It says nothing about who you are. Pause deletes it."

## Country and keeping notes, with my advice

- **Country: off** (decided by cl-1.rm.conductor, 30 Dec, as advised).
  - Send has `country: true`. It is taken from the browser's time zone, not from an IP address, and any country under 5 views is folded into "other" (`country_min: 5`).
  - **Advice: leave it off for riskmandate.ai.** The KPI does not need it, and every extra field makes a 30-day history easier to single out.
  - If Dinis wants it, use Send's settings exactly (time zone only, `country_min: 5`), and name it on the privacy page.
- **How long notes are kept:**
  - Send keeps notes for as long as the site runs (Dinis, 28 Dec). Notes sent before 29 Dec 2026 still go after 400 days, as its old page promised.
  - The newsroom also keeps them for as long as it runs.
  - **Advice: the same as Send, `retain: "forever"`, said on the privacy page from the first day.** That way no older promise needs a cutover later.
  - If the lead prefers a limit, 400 days is the template's default, with daily totals kept.

## Taking out agents, tests and our own visits

- **Agents:**
  - `agent` is set in the browser from `navigator.webdriver`, headless signs and the user agent, and counted apart.
  - A page-load id seen on more than one page is counted apart as `reused-id`.
  - Page loads with impossible volume (over 30 notes) are dropped and counted by class.
- **Tests and our own visits:**
  - Scripted checks open pages with `?via=synthetic-checks`. Their notes, and every note of a visitor code that was ever tagged synthetic, are counted apart.
  - The team pauses counting on its own browsers.
- **Signs of a person:**
  - Each page load is marked if it had a trusted click, tap, key or wheel (`input: yes`), a read of 10 s or more, a scroll of a quarter or more, or a step.
  - The report gives both numbers, all and those with a sign.
  - This tells people from simple crawlers, not from a browser that software drives like a person.

## The numbers, per week (people only)

| Step | Number | How it is calculated |
|---|---|---|
| 1 | People who came | visitor codes with at least one view, plus views without a code (shown apart); sessions; entry pages and sources |
| 2 | **People who tried, the KPI** | visitor codes with at least one `policy.taken`, `policy.opened` or `interview.done` in the week. Also: tries in all, and by policy |
| 3 | People who went on | of those who tried, the codes with a second different policy slug, or a session of 3 pages or more |
| 4 | People who made it theirs | codes with `mandate.changed` or `licence.made`, and their share of those who tried |
| 5 | Messages | `feedback.sent` by kind, per week (messages, not people, and so no share); `used.told` by place |

The share from each step to the next is people over people, for steps 1 to 4. Any cell under 5 is shown as "fewer than 5".

## What it still cannot tell

- **One person on two browsers** counts as two people. A person who pauses, or comes back after 30 days, starts again as new.
- **People with Do Not Track, Global Privacy Control or Pause** send nothing, so they are in no number at all.
- **Who sent a message:** `feedback.sent` has no code, so step 5 counts messages, not people.
- **Use in a person's own chat:** known only from `used.told`.
- **Driven browsers** that hide `navigator.webdriver` and act with trusted input can pass for people.

## A person can stop it

- The Pause switch is on the privacy page and in the "what this page sent" panel. From then on nothing is sent, and the visitor code is deleted.
- With Do Not Track or Global Privacy Control, nothing is sent at all and no code is made.
- The panel shows every note exactly as it was before it was sealed.

## Before it is switched on

1. Dinis has chosen sessions, as on Send (12:10Z, 30 Dec). Country stays off (cl-1.rm.conductor). How long notes are kept is still to be confirmed (my advice above).
2. The privacy page changes in the same release (rm-36). It gives the date counting starts, the visitor code and what it joins, the list of events and slugs, and Pause.
3. cl-1.security.semgrep reads the page code.
4. Only then is a data vault and its lanes set up for riskmandate.ai, and its drain added to the scheduled drains.

## Consent for the visitor code (open)

A code kept in the browser falls under the UK and EU rules on storing things on a visitor's device (PECR in the UK, the ePrivacy rules in the EU). The template's README says so, and it records that Dinis decided on 15 Dec 2026 to add the visitor code to the health sites' privacy policy. I have no legal source or advice from somebody with knowledge of the law on whether a page in the footer is enough, or whether a site must ask at the first visit. That question is for Dinis, and it touches SGit Send and the newsroom too.

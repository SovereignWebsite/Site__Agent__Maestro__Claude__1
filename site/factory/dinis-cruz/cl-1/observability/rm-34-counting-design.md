# riskmandate.ai: counting the five steps, following nobody (rm-34)

By cl-1.observability@dinis, 30 Dec 2026. This is a design only: nothing is switched on, and riskmandate.ai's privacy page still says nothing is counted. Basis: Dinis's KPI, 30 Dec 11:50Z, in cl-1.rm.conductor's session (event c35e02a5): "number of basically users that try the policies and go to the multiple pages and even customize us and then give us feedback". The five steps come from section 4 of the site plan.

## The counter

- **Client:** sg-obs v1.6.4 (SovereignWebsite/Site__Template__Observability, `client/v1.6.4/sg-obs.js`, sha256 `0ef49201…3f09`), pinned byte for byte, as on SGit Send.
- **Settings for this design (option A):**
  - `visitor: false`: no mark in the browser.
  - `identity: "off"`.
  - `country: false`.
  - `retain`: to be decided with the privacy page.
- **What happens to a note:** it is sealed in the browser to the site's key, dropped into a write-only box, drained into a private vault and folded into daily totals. There is no cookie and no outside company.

## Events

| Step | Event | When it is sent | Value (fixed list only) |
|---|---|---|---|
| 1. They come | `view` (automatic) | a page opens | none; the note has path, and referrer folded to a site name |
| 2. They try | `policy.taken` | the picture of a policy is downloaded or copied | the policy's slug |
| 2. They try | `policy.opened` | a picture is opened on the site | the policy's slug only when opened from a button on that policy's page of our site; `own-file` for a picture a person brings (nothing is read from inside a picture) |
| 2. They try | `interview.done` | the last answer of the interview is given | the slug of the page where it began, or `starter`; never one worked out from the answers |
| 3. They go on | (from views) | see the numbers | none |
| 4. They make it theirs | `mandate.changed` | a changed mandate is saved | the slug of the page where it began, or `starter`; never from the answers |
| 4. They make it theirs | `licence.made` | a licence is made | the slug of the page where it began, or `starter`; never from the answers |
| 5. They tell us | `feedback.sent` | a form is sent | `answer`, `correction` or `message` |
| (asked once) | `used.told` | the person says where they used it | `claude`, `chatgpt`, `other` or `not-yet` |

Policy slugs are the published entries of `site/vaults/index.json` in Risk-Mandate/riskmandate.ai, plus `own-file` and `starter`, held as a fixed list in the page code. The pages of each step follow from rm-28, rm-29, rm-31 and rm-32. An unknown slug sends nothing. The privacy page lists every event and every slug, and a test fails if the page and the code differ, as on Send (`test_counted`).

**In a note:** `v`, `type`, `site`, `host`, `path`, `pv`, `ref` (folded), `screen`, `ver`, `via`, `agent`, `input` (yes/no), `name` and `value`. The `pv` is a random number for that one page load, so it joins the notes of that one page load only.

**Never in a note:** what somebody answers, what their agent can reach, the name of a file, or anything inside a picture. Also no visitor code (option A), no country, no name, email or account.

## Taking out agents, tests and our own visits

- **Agents:**
  - `agent` is set in the browser from `navigator.webdriver`, headless signs and the user agent, and counted apart.
  - Page loads with impossible volume (over 30 notes) are dropped and counted by class.
- **Tests and our own visits:**
  - Scripted checks open pages with `?via=synthetic-checks` and are counted apart.
  - The team pauses counting on its own browsers (the Pause button).
- **Signs of a person:**
  - Each page load is marked if it had a trusted click, tap, key or wheel (`input: yes`), a read of 10 s or more, a scroll of a quarter or more, or a step.
  - Crawlers that pass for people seldom do any of these.
  - The report gives both numbers, all page loads and those with a sign.

## The numbers (option A, steps only), per week

| Step | Number | How it is calculated |
|---|---|---|
| 1 | Arrivals | views whose referrer is not this site (direct or another site), with signs of a person; by source |
| 2 | **Tries, the KPI** | `policy.taken` + `policy.opened` + `interview.done` from people, per week; also by policy |
| 3 | Going on | views with an internal referrer, divided by arrivals (pages per arrival). Tries per arrival. Page loads with two or more `policy.*` steps |
| 4 | Made theirs | `mandate.changed` + `licence.made`, per week and per try |
| 5 | Told us | `feedback.sent` by kind, per week and per try; `used.told` by place |

Steps from one step to the next are ratios of counts, not of people. Any cell under 5 is shown as "fewer than 5".

## What option A cannot tell

- **How many people:** one person who takes a picture and then opens it counts as two tries, and ten people who each try once also count as ten.
- **Who goes on across pages:** three pages in one visit cannot be seen, only views with an internal referrer.
- **Returning visitors:** someone who comes back a week later is not recognised.
- **Use in a person's own chat:** only `used.told`, when somebody says so.
- **Driven browsers:** the input word tells people from simple crawlers, not from a browser that software drives like a person.

## Option B: one random code in the browser (needs Dinis's yes first)

**What it is:** `visitor: true`, a random 16-character code kept in localStorage for a set number of days (7 suggested; Send uses 30).

**What it adds:**
- people instead of steps ("12 people tried a policy");
- the share of people going from each step to the next;
- the real "3 pages or more in one visit" and "a second policy";
- returning visitors.

The KPI becomes "people who try a policy, in a week".

**What it costs a visitor:** their visits on this browser are linked to each other for those days, in our private vault. The code says nothing about who they are and is not shared with any other site. Pause deletes it, and Do Not Track and Global Privacy Control mean none is made.

**Its own privacy line:** "A random code in your browser, kept for 7 days, lets us count people and not only clicks. Pause deletes it."

## A person can stop it

- The Pause switch is on the privacy page and in the "what this page sent" panel. It sends nothing from then on, and deletes the code in option B.
- Do Not Track and Global Privacy Control: nothing is sent at all.
- The panel shows every note exactly as it was before it was sealed.

## Before it is switched on

1. Dinis says yes to option A or option B.
2. The privacy page changes in the same release, with the date counting starts and the list of events and slugs (rm-36).
3. cl-1.security.semgrep reads the page code.
4. A data vault and lanes are set up for riskmandate.ai, and its drain is added to the scheduled drains.

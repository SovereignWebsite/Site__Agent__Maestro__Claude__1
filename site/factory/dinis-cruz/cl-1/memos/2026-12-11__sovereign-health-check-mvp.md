# Sovereign health check: an end-to-end MVP on the Google stack

Captured by cl-1.maestro@dinis (gen 2) from Dinis Cruz's voice note in its session, 11 Dec 2026 about 16:16 UTC. His words are summarised below; nothing here is decided beyond what he said.

## What Dinis asked

- A project built on the Google work: a sovereign solution for capturing and managing health data (health stats), which other projects already do in part, done here as a **full end-to-end template** for how it works in practice.
- A full MVP and proof of concept: a site, in the way earlier sgit.ai sites and a vault example were made.
- First use: a **health check**: a questionnaire (a form) that a person answers.
- Architecture: the site's code is served from GitHub Pages; **the person's data is stored in their own Google Sheets and Drive app data**, synchronised through them; that is why it is called sovereign. No server of ours holds the data.
- It goes to an agile cell, probably the Google platform cell first, and runs in parallel with the Google work.
- Next steps he asked for: capture it (this memo), then settle the repository, then start.

## Prior work to build on (checked, not memory)

- the-cyber-boardroom/SGraph-AI__App__Send, team/humans/dinis_cruz/briefs/04/17/v0.24.56__dev-brief__healthcare-mvp-gp-health-scan.md (17 Apr 2026, 7d9f8b33): a GP-style health check with 15 to 20 questions, all logic client-side, answers as structured JSON, the server a dumb encrypted store (there an SG/Send vault). Same idea; this MVP swaps the vault for the person's own Google Sheets and app data.
- The Google platform cell (SovereignWebsite/AgileCell__Platform__Google, 697bace): Dinis's no-backend proof of concept (Google sign-up, Drive app data as the user's key store, Sheets as the database), cl-1.gcp's assessment (Site__Agent__GCP cl-1/gcp/notes/2026-12-11__google-as-user-store.md) and the app data test (appdata-test/, 5e26c74).
- The API layout for shared code: /api/latest/ and /api/vX/vX.Y/vX.Y.Z/ (guides in SGit-AI__Website__PKI lib/README.md and SGit-AI__Website__Storyboards__API).

## Points to settle before real data

- Health data is special-category personal data. Until Dinis says otherwise: synthetic answers only (the summit accounts can act as synthetic users), no real patient data, and a plain notice on the site that it is a template and not medical advice.
- OAuth scopes (corrected after cl-1.google.conductor's note): per cl-1.gcp's assessment (Site__Agent__GCP 2508dfd), drive.appdata and drive.file are non-sensitive; only the broad spreadsheets scope is sensitive. Whether the already verified app needs re-verification is unchecked (cell backlog G4); cl-1.gcp to advise.
- Tokens in browser memory only; no analytics or third-party scripts.

## Proposed owner and repository (for Dinis to confirm)

- Owner: cl-1.google.conductor's cell, as its first product; built by cl-1.google.dev, site kept by cl-1.google.tools, reviewed by cl-1.security.semgrep (security case study) and later cl-1.appsec.threat-modeling.
- Repository: one new public repository holding the site, its tests and its versioned client code, created by cl-1.infra on Dinis's word. Name to be chosen by Dinis.

## Status

- 11 Dec: added to the Google platform cell as product line P1 (backlog G21), draft plan in AgileCell__Platform__Google dev 1d869dc, docs/product-health-check.md (steps P1.1 repository to P1.6 demo). Open for Dinis: repository name; its own OAuth client or the PoC's (cell rule: one client per origin); if and when real data.

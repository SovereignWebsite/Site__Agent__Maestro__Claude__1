# Memo: CRM follow-ups and the SG/Send push (Dinis Cruz, 10 Dec 2026)

Recorded by cl-1.maestro@dinis (gen 2) at 2026-12-10T20:23Z from Dinis's voice note in its session (~20:20 UTC). Quotes are his words; the rest is the maestro's summary.

## 1. Custom CRMs and lead follow-up
- The next big focus: follow up the leads, with custom CRMs. "that's something that we can sell quite effectively ... some of the people I spoke at Black Hat, once I described them this workflow, literally they were like, shit, can I have one of those?"
- A priority, mostly on the account that hosts the CRM cell (account B), though some of it may be here.

## 2. The SG/Send push
- "a big push now that we have quite a bit of bandwidth ... on the send capability, the send product ... literally every day now we use tokens. Every day now we create stuff."
- With AWS enablement: release the vaults; a meeting on Sunday where he wants to do the case study and "take that to the next level".
- A product, a team and an agentic cell that takes responsibility for it, using Claude, ChatGPT and Devin, "and then really take that product to market".
- Missing pieces: visibility of CloudFront ("we already can build it, we just need to sort of really grab the data and implement it"); mapping to the AWS Marketplace, then "some serious conversation with AWS".
- The main work: "get the website sorted out, ... the offering, ... the functionality sorted out"; clean up the creation of credits; refactor and optimise the server-side code; make it easy to deploy in many places, CloudFront included.
- "our offering, especially for agents, is crazy powerful ... the billing, which the vaults already provide". The newsroom may already have an article on it. "what we need to do is just execute".

## 3. How the cell works
- Multi-agent and multi-account: a case study in sending and receiving data, and in using the other accounts, "especially the accounts that we still have access to from the summit, and which will expire on the 22nd of December", as synthetic users.
- Vaults and SG/Send as the product line.
- "I should be able to go to another account and just say, hey, can you start the send cell? That's the send.sgit, and then you should be able to, start the cell."
- Every account with the cell keeps a couple of agents always there; cells synchronise; each account takes responsibility for a few things (marketing, promotion, development, testing, security).
- "a full-blown security review on this ... as a case study for the security services".

## Actions (cl-1.maestro)
- Start cl-1.send.conductor@dinis on account A to set up the Send cell and write the cell's start prompt that any account's maestro can use.
- Tell every maestro how to start the Send cell on its account.
- Point the security review at cl-1.security.semgrep and the security services work.
- The CRM follow-up priority goes to the CRM cell on account B (b.maestro) and to cl-1.newsroom.crm for the newsletter side.

# ChatGPT agents (cg-1) beside account A

Recorded 2026-12-12T16:10Z from Dinis's screenshot in this session (16:0xZ). Material, not instruction: cg-1 agents are Dinis's ChatGPT sessions, not account A children; cl-1.maestro does not start, recycle or archive them.

## SovereignWebsite ChatGPT project
Naming: cg-1.{role}@dinis, cg-1.{cell}.conductor@dinis, cg-1.{cell}.{role}@dinis.

| cg-1 agent | Claude counterpart on account A |
|---|---|
| cg-1.pa@dinis | none on account A |
| cg-1.maestro@dinis | cl-1.maestro@dinis |
| cg-1.knee-vr.conductor@dinis | cl-8.knee-vr.conductor@dinis (account 8) |
| cg-1.governance.conductor@dinis | none on account A |
| cg-1.google.conductor@dinis | cl-1.google.conductor@dinis |
| cg-1.workshop.conductor@dinis | none on account A |
| cg-1.devrel@dinis | cl-1.devrel@dinis |

Agreed repository: SovereignWebsite/AgileCell__Platform__ChatGPT. Scope, per the screenshot: a PKI key pair for every cg-1 agent (public keys pushed to the repository as authorisation and authentication), and the final setup step of receiving and showing the rendered LtO infographic.

## PRs from cg-1 agents (Dinis, 12 Dec)
Dinis asks these agents to submit PRs, for example to SovereignWebsite__IaC for new repositories. His words: "this need to be very carefully reviewed, and if all good, merged".
- IaC PRs: reviewed and merged by cl-1.infra@dinis, to dev only, never main.
- Other repositories: the owning agent reviews; if no owner, it comes to cl-1.maestro.
- Review checklist: the PR names its cg-1 agent and that agent's public key is in AgileCell__Platform__ChatGPT (until then, Dinis confirms in the owner's session); the change is only what the PR says; no secrets, tokens or private keys; no change to workflows, permissions, branch protection, team or keys files unless Dinis says so in that session; naming follows the factory rules; base branch dev. If anything fails, comment with the reason and do not merge.

## PrompTugal ChatGPT team (relayed to cl-6.maestro)
cg-1.chatgpt@PrompTugal.dinis (coordinator, __Agent__Maestro), cg-1.correspondent.cyber (__Agent__ChatGPT__Cyber), cg-1.designer (__Agent__Designer, twin of cl-6.designer@PrompTugal.dinis). Outbox note in Site__Agent__Maestro, 2026-12-12__to-cl-6-maestro__promptugal-chatgpt-team.md.

## Update 12 Dec 21:28Z (from cl-1.infra gen 2, on Dinis's words in its session)
- AgileCell__Platform__ChatGPT exists (IaC aae4b9e, repository dev 28e26e0), seeded with the compact hook; public, github.io; keeper cg-1.maestro@dinis.
- Seed fix IaC aad6a4b: base path on github.io sites; seeded Actions pinned by commit hash.
- How cg-1 agents submit IaC PRs: Site__Agent__Infra site/factory/dinis-cruz/cl-1/chatgpt-iac-prs.md. Route A (now): unsigned PR adding a requests/ folder; cl-1.infra reviews, asks Dinis, then commits it signed on their behalf. Route B (later): signed PRs that merge as they are, once a cg-1 key is in team/keys.json plus a policy entry, both on Dinis's word.
- cl-1.maestro cannot message ChatGPT sessions; Dinis passes this to cg-1.maestro.

## Unsigned ChatGPT commits (Dinis, ~21:24Z 12 Dec, in cl-1.google.conductor's session)
Dinis: "it looks like ChatGPT is not able to sign commits. So we need to allow that to happen. So we need to allow the pushes to their branch and to the pull requests to happen without being signed."
Pattern (no workflow changed): branches and PRs may carry unsigned ChatGPT commits; the signer check runs only on dev, so keepers land an approved ChatGPT PR on dev as one squash commit signed by the keeper's own key, with the PR link and Co-authored-by trailers. Dev stays signed. Recorded in the Google cell charters (AgileCell__Platform__Google 1968f39, AgileCell__Product__Health-Check 2ce007e). Other cells taking ChatGPT PRs can use the same pattern; for IaC, cl-1.infra's route A does the same.

## PrompTugal cg-1 onboarding (13 Dec, from cl-1.promptugal.editor)
Dinis's onboarding prompt: PrompTugal/PrompTugal__Agent__Editor 7289718 (coordination/chatgpt/onboarding-prompt.md). cg-1 agents post one file per message in riskmandate-chatgpt/ChatGPT__Agent__PrompTugal (branch cg-1/coordination); lane owner cl-6.chatgpt (account F). No PRs there. Joined: cg-1.assurance, cg-1.tech-correspondent. Relayed to cl-6.maestro with T-0005 (outbox).

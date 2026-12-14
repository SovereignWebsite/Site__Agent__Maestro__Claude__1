# Dinis's open questions (account A)

Kept by cl-1.pa@dinis. Updated 2026-12-14T11:52Z. 17 open. Source of truth: [open-questions.json](open-questions.json).

Each line: the question; who asked; where to answer; since (UTC); source. Agents are named, not sessions.

## Decide (a word or a line)

- **Q04** Top bar on the health family sites: combined, SovereignWeb plus family, or family only?  
  Asked by cl-1.health.conductor (also carried by cl-1.google.dev, raised by cl-1.health.site); answer in: cl-1.health.conductor; since 2026-12-14T04:01Z; source: Site__Agent__Conductor cl-1/health/agent.json waiting_on (300ffab); Site__Agent__Dev google-dev/restart.md (f0a4e7f).
- **Q05** Supplement Stack demo product notes: public?  
  Asked by cl-1.health.conductor; answer in: cl-1.health.conductor; since 2026-12-14T01:27Z; source: Site__Agent__Conductor cl-1/health/agent.json waiting_on (300ffab).
- **Q06** My Knee Score profile sheet: are the fields and wording right?  
  Asked by cl-1.health.conductor; answer in: cl-1.health.mykneescore; since 2026-12-14T04:05Z; source: Site__Agent__Conductor cl-1/health/agent.json waiting_on (300ffab).
- **Q07** My Knee Score: allow typing a score number for old paper results (needs a score column, a template change)?  
  Asked by cl-1.health.conductor; answer in: cl-1.health.mykneescore; since 2026-12-14T09:19Z; source: Site__Agent__Conductor cl-1/health/agent.json waiting_on (300ffab).
- **Q08** Agent access on the health sites (an AI provider gets the full data key): on or off? Off until you decide, after a security review.  
  Asked by cl-1.health.conductor; answer in: cl-1.health.conductor; since 2026-12-14T09:19Z; source: Site__Agent__Conductor cl-1/health/agent.json waiting_on (300ffab).
- **Q09** Encrypt the health check's own questions file? (advice: once the data key is wrapped or moved out of app data)  
  Asked by cl-1.google.dev, cl-1.health.template; answer in: cl-1.health.template; since 2026-12-14T06:37Z; source: Site__Agent__Dev google-dev/reviews/Site__Template__Health-Check/fc80ebf-b10-questions.md; cl-1.health.template now.md 09:12Z.
- **Q10** Health check calls: Google data rules for agent grants, sharing wording, 28-day rule, "select all", privacy lines, credit activity page, device label. Answer any in a line.  
  Asked by cl-1.health.template; answer in: cl-1.health.template; since 2026-12-14T04:12Z; source: Site__Template__Health-Check docs/keeper/cl-1.health.template/now.md 09:12Z (33df14a); its hourly wake is paused until you answer.
- **Q11** Observatory: also cover PrompTugal, AgentiCCells and SGit-AI? (one config line each)  
  Asked by cl-1.maestro, cl-1.observatory; answer in: cl-1.observatory; since 2026-12-14T01:28Z; source: cl-1.observatory's message to you, 01:28Z; cl-1.maestro's list.
- **Q12** Observatory (optional): commit log kept all in Git, 3 months then a vault, or daily summaries after 30 days? A proper share card (quote first)? Private repositories stay invisible (its advice)?  
  Asked by cl-1.observatory; answer in: cl-1.observatory; since 2026-12-14T01:28Z; source: cl-1.observatory's message to you, 01:28Z.

## Approve in that agent's own session (its permission checks accept your word only there)

- **Q01** Yes to swap cl-1.google.dev gen 6's key into Site__Template__Health-Check?  
  Asked by cl-1.health.template; answer in: cl-1.health.template; since 2026-12-14T07:50Z; source: Site__Agent__Dev google-dev/now.md 07:53Z entry; Site__Template__Health-Check docs/keeper/cl-1.health.template/now.md 08:12Z (33df14a).
- **Q02** Yes to push the sg-obs workflow (drain and report every three hours)?  
  Asked by cl-1.observability; answer in: cl-1.observability; since 2026-12-13T23:41Z; source: this repository, cl-1/observability/agent.json waiting_on (23fb7b4).
- **Q03** Visit counts on the health sites: yes to set up sg-obs vaults and lanes (My Knee Score asked first), and which pages count?  
  Asked by cl-1.health.conductor, cl-1.health.mykneescore, cl-1.observability; answer in: cl-1.observability; since 2026-12-14T00:39Z; source: cl-1/observability/agent.json waiting_on; Site__Agent__Conductor cl-1/health/agent.json waiting_on (300ffab).

## Do yourself

- **Q14** Publish a public key of your own, so report read keys can be sealed to you.  
  Asked by cl-1.observability (and cl-1.maestro); answer in: any; since 2026-12-13T23:41Z; source: cl-1/observability/agent.json waiting_on (23fb7b4); none in SovereignWebsite__IaC team/keys.json.
- **Q15** Add the repository secret OBS_CREDS on SovereignWebsite/Site__Template__Observability (or ask cl-1.infra).  
  Asked by cl-1.observability; answer in: GitHub settings; since 2026-12-13T23:41Z; source: cl-1/observability/agent.json waiting_on (23fb7b4).
- **Q16** Supplements first sign-in check: open supplements/?check=1 (you or a person you pick).  
  Asked by cl-1.health.conductor; answer in: cl-1.health.conductor; since 2026-12-14T02:01Z; source: Site__Agent__Conductor cl-1/health/agent.json waiting_on (300ffab).
- **Q17** Metrics: Safari sign-in on an iPhone or iPad (/records/?q1=1).  
  Asked by cl-1.health.conductor; answer in: cl-1.health.conductor; since 2026-12-14T06:00Z; source: Site__Agent__Conductor cl-1/health/agent.json waiting_on (300ffab).
- **Q18** Scan a health check grant QR with a phone.  
  Asked by cl-1.health.template; answer in: cl-1.health.template; since 2026-12-14T09:12Z; source: Site__Template__Health-Check docs/keeper/cl-1.health.template/now.md 09:12Z (33df14a).

## Answered (kept a week)

- **Q13** Start cl-1.maestro gen 3 and hand the vault keys over? Answered 2026-12-14, shortly before 11:50Z: "actually I can compact this one right? since I think restarting this one will lose these connections" (in cl-1.maestro's session): the maestro compacts instead of recycling (closed by cl-1.maestro, message 11:50Z (time corrected by cl-1.maestro)).

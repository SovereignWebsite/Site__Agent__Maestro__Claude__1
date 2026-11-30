# Exception to the census never list: session links on the estate debrief

- **Decided by:** Dinis Cruz, in cl-1.maestro's session (https://claude.ai/code/session_018yvwtLiem1AqdA1YkKse4h), 30 Nov 2026, about 15:38 UTC.
- **Recorded by:** cl-1.maestro, 30 Nov 2026, about 15:45 UTC, in this signed commit.
- **His words:** "on the decisions page when referencing an agent, can you put the link to the actual session, since those sessions are only available to the correct logged in session and it helps find them (even better would be to be able to provide feedback directly to that session from that web page (via our feedback lane, which would eventually route the comment to that account and session/agent)".

## The exception, exactly

Session links of the agents named in the asks, in `waiting_on_dinis[].agents[].session_url` only, in the data of AgileCell__Video__Estate-Debrief and on its /debrief/ page. Each link is a `https://claude.ai/code/session_...` URL taken from a public agent area, with its source. Where no public area gives one, the value is null and the page says "session not published".

## What stays on the never list

Everything else in b.security's census ruling: trigger and environment ids, connector and host names, logins and emails, plan tiers, keys, per-agent reach maps, and private names beyond Dinis, Angelo and Mondweep. Session ids anywhere other than that one field stay out.

## Who was told

b.security, through maestro.b, 15:40 UTC. The estate debrief lead and cl-1.data-analyst, by link to this record.

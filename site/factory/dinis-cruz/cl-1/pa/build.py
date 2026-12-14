# Build open-questions.md from open-questions.json (the source). Run: python3 build.py
import json, os
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(here, "open-questions.json")))
out = ["# Dinis's open questions (account A)", "",
       f"Kept by {d['keeper']}. Updated {d['updated']}. {len(d['open'])} open. Source of truth: [open-questions.json](open-questions.json).", "",
       "Each line: the question; who asked; where to answer; since (UTC); source. Agents are named, not sessions.", ""]
t = d.get("today")
if t:
    byid0 = {i["id"]: i for i in d["open"]}
    out += ["## Today: the few that matter", "", t["note"], ""]
    out += [f"{n}. **{x}** {byid0[x]['question']} (answer in {byid0[x]['answer_in']})" for n, x in enumerate(t["ids"], 1) if x in byid0]
    out.append("")
f = d.get("focus")
if f:
    byid = {i["id"]: i for i in d["open"]}
    out += [f"## Today's focus (set {f['set']}: \"{f['words']}\")", ""]
    out += [f"- {x}: {byid[x]['question']} (answer in {byid[x]['answer_in']})" for x in f["ids"] if x in byid]
    out += [f"- Note: {x}" for x in f.get("notes", [])]
    out.append("")
for g, title in d["groups"].items():
    items = [i for i in d["open"] if i["group"] == g]
    if not items: continue
    out += [f"## {title}", ""]
    for i in items:
        out.append(f"- **{i['id']}** {i['question']}  ")
        if i.get("may_close"): out.append(f"  *May close without an answer:* {i['may_close']}  ")
        out.append(f"  Asked by {i['asked_by']}; answer in: {i['answer_in']}; since {i['since']}; source: {i['source']}.")
    out.append("")
out += ["## Answered (kept a week)", ""]
out += [f"- **{i['id']}** {i['question']} Answered {i['answered_at']}: {i['answer']} (closed by {i['closed_by']})." for i in d["answered"]] or ["- None yet."]
open(os.path.join(here, "open-questions.md"), "w").write("\n".join(out) + "\n")

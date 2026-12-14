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

# attention.json in cl-8's shape (pa.attention/0.2). Difference: no session links (agents are named, not sessions);
# "where" names the agent whose session takes the answer.
att = {
    "schema": "pa.attention/0.2",
    "owner": "Dinis Cruz",
    "by": f"{d['keeper']} (gen 1)",
    "updated": d["updated"],
    "source": "account A agents' own records (agent.json waiting_on, now.md, debriefs) and their last messages, checked at source; registry site/factory/dinis-cruz/cl-1/agent.json",
    "note": "Each line is typed in the session of the agent named in 'where'. Session links are left out of this public file on purpose.",
    "today": d.get("today", {}).get("ids", []),
    "focus": d.get("focus", {}),
    "needs_dinis": [{
        "id": i["id"], "since": i["since"], "agent": i["asked_by"], "owner": i["asked_by"].split(" ")[0].rstrip(","),
        "where": i["answer_in"], "ask": i["question"], "line": i["question"], "what": i["question"],
        "why": i.get("may_close", ""), "note": i.get("may_close", ""), "area": i["group"], "kind": i["group"], "source": i["source"],
    } for i in sorted(d["open"], key=lambda i: i["since"])],
    "ready_to_look_at": d.get("ready_to_look_at", []),
    "unseen_answers": [],
    "progress": d.get("progress", []),
    "answered": d["answered"],
    "watch_for_parents": [],
}
open(os.path.join(here, "attention.json"), "w").write(json.dumps(att, indent=1, ensure_ascii=False) + "\n")

# The report: HTML, then PDF through Playwright (node pdf.mjs). PDFs land in reports/<date>.pdf and reports/latest.pdf.
import html, subprocess, datetime
e = html.escape
byid = {i["id"]: i for i in d["open"]}
day = d["updated"][:10]
rows = lambda items: "".join(f"<tr><td>{e(i['id'])}</td><td>{e(i['question'])}{'<br><i>May close: '+e(i['may_close'])+'</i>' if i.get('may_close') else ''}</td><td>{e(i['answer_in'])}</td><td>{e(i['since'][:16])}</td></tr>" for i in items)
parts = [f"<h1>Dinis's open questions, account A</h1><p class=m>{e(d['keeper'])} &middot; updated {e(d['updated'])} &middot; {len(d['open'])} open &middot; oldest first within each group</p>"]
if d.get("today"):
    parts.append("<h2>Today: the few that matter</h2><p>" + e(d["today"]["note"]) + "</p><table>" + rows([byid[x] for x in d["today"]["ids"] if x in byid]) + "</table>")
if d.get("focus"):
    f = d["focus"]
    parts.append(f"<h2>Your focus: &ldquo;{e(f['words'])}&rdquo;</h2><table>" + rows([byid[x] for x in f["ids"] if x in byid]) + "</table>" + "".join(f"<p class=n>{e(n)}</p>" for n in f.get("notes", [])))
for g, title in d["groups"].items():
    items = sorted([i for i in d["open"] if i["group"] == g], key=lambda i: i["since"])
    if items: parts.append(f"<h2>{e(title)}</h2><table>" + rows(items) + "</table>")
parts.append("<h2>Answered (kept a week)</h2>" + ("".join(f"<p>{e(i['id'])} {e(i['question'])} <b>{e(i['answer'])}</b> ({e(i['answered_at'])})</p>" for i in d["answered"]) or "<p>None.</p>"))
css = "body{font:10pt/1.4 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#111;margin:0}h1{font-size:16pt;margin:0 0 4px}h2{font-size:12pt;margin:16px 0 6px;border-bottom:1px solid #999}.m{color:#555;margin:0 0 8px}table{border-collapse:collapse;width:100%}td{border-top:1px solid #ddd;padding:4px 6px;vertical-align:top}td:first-child{white-space:nowrap;font-weight:600}td:nth-child(3),td:nth-child(4){width:20%;color:#333}.n{color:#444;font-size:9pt}i{color:#555}"
os.makedirs(os.path.join(here, "reports"), exist_ok=True)
hp = os.path.join(here, "reports", "report.html")
open(hp, "w").write(f"<!doctype html><html lang=en-GB><meta charset=utf-8><title>Open questions {day}</title><style>{css}</style><body>{''.join(parts)}</body></html>")
if os.environ.get("NO_PDF") != "1":
    pdf = os.path.join(here, "reports", f"{day}.pdf")
    subprocess.run(["node", os.path.join(here, "pdf.mjs"), hp, pdf], check=True)
    import shutil; shutil.copyfile(pdf, os.path.join(here, "reports", "latest.pdf"))

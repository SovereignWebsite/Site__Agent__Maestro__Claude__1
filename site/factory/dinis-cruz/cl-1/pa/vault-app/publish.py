# Update the PA shared vault's app and this account's list. Usage: python3 publish.py <vault clone dir>
# Writes index.html (app, data inlined as fallback), app.json, attention/index.json (keeps other accounts' rows),
# attention/cl-1.json and attention/cl-1.md. Never writes the PDF there (Dinis, 14 Dec).
import json, os, sys, shutil
here = os.path.dirname(os.path.abspath(__file__)); pa = os.path.dirname(here); v = sys.argv[1]
os.makedirs(os.path.join(v, "attention"), exist_ok=True)
shutil.copyfile(os.path.join(pa, "attention.json"), os.path.join(v, "attention", "cl-1.json"))
shutil.copyfile(os.path.join(pa, "open-questions.md"), os.path.join(v, "attention", "cl-1.md"))
ip = os.path.join(v, "attention", "index.json")
idx = json.load(open(ip)) if os.path.exists(ip) else {"about": "Each PA adds one row for its account.", "accounts": []}
row = {"account": "cl-1", "by": "cl-1.pa@dinis", "json": "attention/cl-1.json", "md": "attention/cl-1.md"}
idx["accounts"] = [a for a in idx["accounts"] if a["account"] != "cl-1"] + [row]
idx["accounts"].sort(key=lambda a: a["account"])
open(ip, "w").write(json.dumps(idx, indent=1) + "\n")
fb = {"accounts": [dict(a, data=json.load(open(os.path.join(v, a["json"])))) for a in idx["accounts"] if os.path.exists(os.path.join(v, a["json"]))]}
compact = json.dumps(fb, ensure_ascii=False); assert "\n" not in compact
html = open(os.path.join(here, "index.tpl.html")).read().replace("const FALLBACK = /*__DATA__*/{};", "const FALLBACK = /*__DATA__*/" + compact.replace("</", "<\\/") + ";")
open(os.path.join(v, "index.html"), "w").write(html)
if not os.path.exists(os.path.join(v, "app.json")):
    open(os.path.join(v, "app.json"), "w").write(json.dumps({"entry": "index.html", "present": True, "auto_open": True, "title": "Dinis's attention, every account"}, indent=1) + "\n")
print("vault app updated")

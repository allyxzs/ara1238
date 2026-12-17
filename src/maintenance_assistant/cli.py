"""CLI: demo | plan <file> [--json] | grafico [out] | serve | --version."""
import json, sys
from .core import chart_svg, demo_text, plan
from .server import serve

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = args[args.index("--lang") + 1] if "--lang" in args else "en"
    cmd = next((a for a in args if not a.startswith("--") and a != lang), "demo")
    if "--version" in args or cmd == "version":
        print("ara1238 1.0.0"); return 0
    if cmd == "demo":
        print(demo_text(lang)); return 0
    if cmd == "grafico":
        out = args[args.index("grafico") + 1] if len(args) > args.index("grafico") + 1 else "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg())
        print(f"wrote {out}"); return 0
    if cmd == "serve":
        serve(); return 0
    if cmd == "plan":
        path = args[args.index("plan") + 1]
        with open(path, encoding="utf-8") as f:
            result = plan(json.load(f))
        if "--json" in args:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            s = result["summary"]
            print(f"Tasks: {s['tasks']} · Work orders: {s['occurrences']} · Planned: {s['totalMinutes']} min · Overdue: {s['overdue']}")
            for i in result["items"]:
                print(f"  day {i['day']:>3}  {i['id']}  P{i['priority']}  {i['title']}  {i['flag']}")
        return 0
    print("commands: demo | plan <file.json> [--json] | grafico [out.svg] | serve | --version [--lang en|pt|es]", file=sys.stderr)
    return 2

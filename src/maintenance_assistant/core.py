"""Core: expand repetitive maintenance tasks into a work-order plan."""
from collections import Counter

DEMO_INPUT = {"horizonDays": 14, "tasks": [
    {"id": "WO-01", "title": "Lubricate press bearings", "asset": "Press P-01", "priority": 4, "dueInDays": -1, "recurrenceDays": 7, "estimatedMinutes": 45, "skill": "Lube"},
    {"id": "WO-02", "title": "Inspect crane cables", "asset": "Crane C-05", "priority": 5, "dueInDays": 1, "recurrenceDays": 0, "estimatedMinutes": 90, "skill": "Insp"},
    {"id": "WO-03", "title": "Replace oven thermocouple", "asset": "Oven O-03", "priority": 3, "dueInDays": 3, "recurrenceDays": 0, "estimatedMinutes": 120, "skill": "Elec"},
    {"id": "WO-04", "title": "Check pump seals", "asset": "Pump B-04", "priority": 3, "dueInDays": 2, "recurrenceDays": 5, "estimatedMinutes": 40, "skill": "Mech"},
    {"id": "WO-05", "title": "Clean lathe coolant filter", "asset": "Lathe L-02", "priority": 2, "dueInDays": 0, "recurrenceDays": 4, "estimatedMinutes": 30, "skill": "Mech"},
    {"id": "WO-06", "title": "Test mixer interlock", "asset": "Mixer M-06", "priority": 5, "dueInDays": -2, "recurrenceDays": 0, "estimatedMinutes": 60, "skill": "Elec"},
    {"id": "WO-07", "title": "Grease conveyor chain", "asset": "Line L-07", "priority": 2, "dueInDays": 4, "recurrenceDays": 6, "estimatedMinutes": 35, "skill": "Lube"},
    {"id": "WO-05", "title": "Clean lathe coolant filter", "asset": "Lathe L-02", "priority": 2, "dueInDays": 0, "recurrenceDays": 4, "estimatedMinutes": 30, "skill": "Mech"},
]}

def _validate(t):
    for k in ("id", "title", "asset", "skill"):
        if not isinstance(t.get(k), str) or not t[k]:
            raise ValueError(f"task needs {k}")
    if not isinstance(t.get("priority"), (int, float)) or not 1 <= t["priority"] <= 5:
        raise ValueError(f"{t['id']}: priority must be 1-5")
    for k in ("dueInDays", "recurrenceDays", "estimatedMinutes"):
        if not isinstance(t.get(k), (int, float)):
            raise ValueError(f"{t['id']}: {k} must be a number")
    if t["recurrenceDays"] < 0 or t["estimatedMinutes"] <= 0:
        raise ValueError(f"{t['id']}: recurrenceDays >= 0 and estimatedMinutes > 0")

def plan(data):
    if isinstance(data, list):
        data = {"tasks": data}
    if not isinstance(data, dict) or not isinstance(data.get("tasks"), list) or not data["tasks"]:
        raise ValueError('expected {"horizonDays":14,"tasks":[...]}')
    horizon = data.get("horizonDays", 14)
    if not isinstance(horizon, (int, float)) or horizon < 0 or horizon > 366:
        raise ValueError("horizonDays must be 0-366")
    seen, items, duplicates = set(), [], 0
    for t in data["tasks"]:
        _validate(t)
        day = t["dueInDays"]
        while True:
            key = (t["id"], day)
            if key in seen:
                duplicates += 1
            else:
                seen.add(key)
                items.append({"id": t["id"], "title": t["title"], "asset": t["asset"],
                              "skill": t["skill"], "day": day, "priority": t["priority"],
                              "estimatedMinutes": t["estimatedMinutes"],
                              "flag": "overdue" if day < 0 else "due-soon" if day <= 2 else "scheduled"})
            if not t["recurrenceDays"]:
                break
            day += t["recurrenceDays"]
            if day > horizon:
                break
    items.sort(key=lambda i: (i["day"], -i["priority"], i["id"]))
    workload = Counter()
    for i in items:
        workload[i["skill"]] += i["estimatedMinutes"]
    summary = {"tasks": len({t["id"] for t in data["tasks"]}), "occurrences": len(items),
               "totalMinutes": sum(i["estimatedMinutes"] for i in items),
               "overdue": sum(1 for i in items if i["flag"] == "overdue"),
               "urgent": sum(1 for i in items if i["priority"] >= 4),
               "duplicatesRemoved": duplicates, "horizonDays": horizon,
               "workloadBySkill": dict(sorted(workload.items()))}
    return {"summary": summary, "items": items}

def chart_svg():
    result = plan(DEMO_INPUT)
    workload = result["summary"]["workloadBySkill"]
    mx = max(workload.values()) or 1
    rows = []
    for idx, (skill, minutes) in enumerate(workload.items()):
        y = 56 + idx * 44
        w = 560 * minutes / mx
        rows.append(f'<text x="24" y="{y+18}" fill="#f3e8ff" font-family="system-ui" font-size="15">{skill}</text>'
                    f'<rect x="170" y="{y}" width="560" height="24" rx="12" fill="#ffffff22"/>'
                    f'<rect x="170" y="{y}" width="{w:.1f}" height="24" rx="12" fill="#c084fc"/>'
                    f'<text x="742" y="{y+18}" fill="#f3e8ff" font-family="system-ui" font-size="15">{minutes} min</text>')
    h = 80 + len(rows) * 44
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{h}" viewBox="0 0 860 {h}">\n'
            f'<rect width="100%" height="100%" fill="#12061f"/>\n'
            f'<text x="24" y="34" fill="#c084fc" font-family="system-ui" font-size="20" font-weight="bold">ARA 1238 · Planned minutes by skill (14 days)</text>\n'
            + "\n".join(rows) + "\n</svg>\n")

def demo_text(lang="en"):
    r = plan(DEMO_INPUT); s = r["summary"]
    title = {"pt": "ARA 1238 · Assistente de Manutenção — demo (tarefas fictícias, 2026-12-17)",
             "es": "ARA 1238 · Asistente de Mantenimiento — demo (tareas ficticias, 2026-12-17)"}.get(
             lang, "ARA 1238 · Maintenance Assistant — demo (fictional tasks, 2026-12-17)")
    lines = [title,
             f"Tasks: {s['tasks']} · Work orders: {s['occurrences']} · Planned: {s['totalMinutes']} min · Overdue: {s['overdue']} · Urgent: {s['urgent']} · Duplicates removed: {s['duplicatesRemoved']}"]
    for i in r["items"]:
        lines.append(f"  day {i['day']:>3}  {i['id']}  P{i['priority']}  {i['title']:<32} {i['skill']:<5} {i['estimatedMinutes']} min  {i['flag']}")
    lines.append("Workload: " + " · ".join(f"{k} {v} min" for k, v in s["workloadBySkill"].items()))
    return "\n".join(lines)

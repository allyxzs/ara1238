import json, os, sys, threading, unittest, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from maintenance_assistant.core import DEMO_INPUT, chart_svg, demo_text, plan
from maintenance_assistant.server import make_server
from maintenance_assistant.web import I18N, page_html

ROOT = os.path.join(os.path.dirname(__file__), "..")

class CoreTest(unittest.TestCase):
    def test_recurrence_expansion_and_dedup(self):
        r = plan(DEMO_INPUT); s = r["summary"]
        self.assertEqual(s["tasks"], 7)
        self.assertEqual(s["duplicatesRemoved"], 4)  # WO-05 listed twice, 4 occurrences in horizon
        self.assertTrue(all(i["day"] <= 14 for i in r["items"]))
        days = [i["day"] for i in r["items"] if i["id"] == "WO-05"]
        self.assertEqual(days, [0, 4, 8, 12])
    def test_flags_and_sorting(self):
        r = plan(DEMO_INPUT)
        self.assertEqual(r["summary"]["overdue"], 2)
        self.assertEqual(r["items"][0]["flag"], "overdue")
        keys = [(i["day"], -i["priority"]) for i in r["items"]]
        self.assertEqual(keys, sorted(keys))
    def test_workload_sums_to_total(self):
        s = plan(DEMO_INPUT)["summary"]
        self.assertEqual(sum(s["workloadBySkill"].values()), s["totalMinutes"])
    def test_validation(self):
        with self.assertRaises(ValueError): plan({"tasks": []})
        with self.assertRaises(ValueError):
            plan({"tasks": [{"id": "X", "title": "t", "asset": "a", "skill": "s", "priority": 9,
                             "dueInDays": 0, "recurrenceDays": 0, "estimatedMinutes": 10}]})
    def test_demo_and_chart_deterministic(self):
        self.assertEqual(demo_text("en"), demo_text("en"))
        self.assertIn("Assistente de Manutenção", demo_text("pt"))
        self.assertIn("Asistente de Mantenimiento", demo_text("es"))
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("ARA 1238", chart_svg())

class I18nTest(unittest.TestCase):
    def test_dictionaries_same_keys_nonempty(self):
        en = set(I18N["en"])
        self.assertEqual(set(I18N["pt"]), en); self.assertEqual(set(I18N["es"]), en)
        for lang in ("en", "pt", "es"):
            for k, v in I18N[lang].items(): self.assertTrue(v.strip(), f"{lang}.{k}")
    def test_page_selector_default_localstorage(self):
        html = page_html()
        for l in ("en", "pt", "es"): self.assertIn(f'data-lang="{l}"', html)
        self.assertIn('localStorage.getItem("ara1238-lang") || "en"', html)
        self.assertIn('localStorage.setItem("ara1238-lang"', html)
        self.assertIn('<html lang="en">', html)
        self.assertNotIn("https://", html.replace("http://127.0.0.1", ""))
        m = html.split('id="i18n-data" type="application/json">')[1].split("</script>")[0]
        data = json.loads(m)
        self.assertEqual(set(data), {"en", "pt", "es"})
        self.assertEqual(set(data["pt"]), set(data["en"]))
    def test_readmes_link_each_other(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for f in files:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh: text = fh.read()
            for other in files:
                if other != f: self.assertIn(other, text[:1200])
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:12380", text)

class ServerTest(unittest.TestCase):
    def test_health_demo_plan_page(self):
        srv = make_server(0); port = srv.server_address[1]
        th = threading.Thread(target=srv.serve_forever, daemon=True); th.start()
        try:
            base = f"http://127.0.0.1:{port}"
            with urllib.request.urlopen(base + "/api/health") as r:
                self.assertEqual(json.load(r), {"ok": True, "agente": "ara1238", "porta": 12380})
            with urllib.request.urlopen(base + "/api/demo") as r:
                d = json.load(r); self.assertIn("summary", d["result"])
            req = urllib.request.Request(base + "/api/plan", method="POST",
                data=json.dumps(DEMO_INPUT).encode(), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["summary"]["tasks"], 7)
            bad = urllib.request.Request(base + "/api/plan", method="POST", data=b"{bad")
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                urllib.request.urlopen(bad)
            self.assertEqual(ctx.exception.code, 400)
            with urllib.request.urlopen(base + "/") as r:
                self.assertIn('data-lang="es"', r.read().decode())
        finally:
            srv.shutdown(); srv.server_close()

if __name__ == "__main__":
    unittest.main()

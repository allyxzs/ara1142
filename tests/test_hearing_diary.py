import io, json, os, re, sys, threading, unittest, urllib.request
from contextlib import redirect_stdout
from http.server import HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from hearing_diary.cli import main
from hearing_diary.core import analyze, chart_svg, demo_entries, validate
from hearing_diary.server import Handler
from hearing_diary.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def entry(date="2026-12-17", ear="right", tinnitus=3, clarity=8, loud=10, note=""):
    return {"date": date, "ear": ear, "tinnitus": tinnitus, "clarity": clarity,
            "loud_minutes": loud, "note": note}


class TestDiary(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_entries())
        self.assertEqual(s["count"], 10)
        self.assertEqual(s["period_days"], 29)
        self.assertEqual(s["avg_tinnitus"], 5.0)
        self.assertEqual(s["avg_clarity"], 6.3)
        self.assertEqual(s["tinnitus_trend"], 1.2)
        self.assertEqual(s["clarity_trend"], -1.8)
        self.assertEqual(s["worst_tinnitus_day"],
                         {"date": "2026-12-08", "ear": "right", "tinnitus": 7})
        self.assertEqual(s["total_loud_minutes"], 695)
        self.assertEqual(s["flags"],
                         ["persistent_tinnitus", "sudden_clarity_drop", "frequent_loud"])
        self.assertEqual(s["recommendations"],
                         ["see_professional_tinnitus", "urgent_care_same_day",
                          "reduce_loud_exposure"])
        self.assertIn("not medical advice", s["disclaimer"])

    def test_sorting_and_single(self):
        s = analyze([entry("2026-12-10"), entry("2026-12-01")])
        self.assertEqual([e["date"] for e in s["entries"]],
                         ["2026-12-01", "2026-12-10"])
        one = analyze([entry()])
        self.assertEqual(one["period_days"], 0)
        self.assertEqual(one["tinnitus_trend"], 0.0)
        self.assertEqual(one["flags"], [])
        self.assertEqual(one["recommendations"], ["keep_logging"])

    def test_trend_halves(self):
        rows = [entry(f"2026-12-0{i}", tinnitus=t, clarity=c)
                for i, (t, c) in enumerate([(0, 10), (2, 8), (6, 4), (8, 2)], 1)]
        s = analyze(rows)
        self.assertEqual(s["tinnitus_trend"], 6.0)
        self.assertEqual(s["clarity_trend"], -6.0)

    def test_flag_persistent_variants(self):
        five = [entry(f"2026-12-{i:02d}", tinnitus=4) for i in range(1, 6)]
        self.assertIn("persistent_tinnitus", analyze(five)["flags"])
        three = [entry(f"2026-12-{i:02d}", tinnitus=7) for i in range(1, 4)]
        self.assertIn("persistent_tinnitus", analyze(three)["flags"])
        few = [entry(f"2026-12-{i:02d}", tinnitus=4) for i in range(1, 5)]
        self.assertNotIn("persistent_tinnitus", analyze(few)["flags"])

    def test_flag_clarity_drop_and_loud(self):
        drop = [entry("2026-12-01", clarity=9), entry("2026-12-02", clarity=5)]
        self.assertIn("sudden_clarity_drop", analyze(drop)["flags"])
        self.assertEqual(analyze(drop)["max_clarity_drop"], 4)
        mild = [entry("2026-12-01", clarity=9), entry("2026-12-02", clarity=6)]
        self.assertNotIn("sudden_clarity_drop", analyze(mild)["flags"])
        loud = [entry(f"2026-12-{i:02d}", loud=120) for i in range(1, 4)]
        self.assertIn("frequent_loud", analyze(loud)["flags"])
        self.assertEqual(analyze(loud)["total_loud_minutes"], 360)

    def test_validation(self):
        bad = [[], "x", [entry(date="2026-13-01")], [entry(date="17/12/2026")],
               [entry(ear="middle")], [entry(tinnitus=11)], [entry(tinnitus=-1)],
               [entry(clarity=10.5)], [entry(loud=-5)], [entry(tinnitus=True)],
               [dict(entry(), note=3)], [{"date": "2026-12-17"}]]
        for rows in bad:
            with self.assertRaises(ValueError, msg=repr(rows)):
                validate(rows)

    def test_chart_deterministic(self):
        svg = chart_svg(demo_entries())
        self.assertEqual(svg, chart_svg(demo_entries()))
        for needle in ["250 Hz", "8k Hz", "X = left", "O = right", "not audiometry"]:
            self.assertIn(needle, svg)

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1142-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "Hearing Diary", "Diário de Audição", "Diario de Audición",
                       "NOT medical advice", "NÃO é aconselhamento médico",
                       "NO es consejo médico", "flex-wrap", "minmax"]:
            self.assertIn(needle, PAGE)
        blocks = {}
        for lang, nxt in [("en", "pt"), ("pt", "es")]:
            m = re.search(lang + r":\{(.*?)\},\n" + nxt + r":\{", PAGE, re.S)
            blocks[lang] = set(re.findall(r'([a-z_]+):"', m.group(1)))
        m = re.search(r'es:\{(.*?)\}\};', PAGE, re.S)
        blocks["es"] = set(re.findall(r'([a-z_]+):"', m.group(1)))
        self.assertEqual(blocks["en"], blocks["pt"])
        self.assertEqual(blocks["en"], blocks["es"])
        self.assertGreaterEqual(len(blocks["en"]), 30)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "assets/logo.svg", "11420"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/diario.json"), encoding="utf-8") as fh:
            s = analyze(json.load(fh)["entries"])
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["flags"], [])

    def test_cli(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["--version"]), 0)
            self.assertEqual(main(["demo", "--lang", "es"]), 0)
        txt = out.getvalue()
        self.assertIn("ara1142 1.0.0", txt)
        self.assertIn("Diario de Audición", txt)
        self.assertIn("no es consejo médico", txt)

    def test_api(self):
        server = HTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_address[1]}"
        try:
            with urllib.request.urlopen(base + "/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1142", "porta": 11420})
            with urllib.request.urlopen(base + "/api/demo") as r:
                self.assertEqual(json.load(r)["count"], 10)
            req = urllib.request.Request(
                base + "/api/diary", method="POST",
                data=json.dumps({"entries": [entry()]}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["count"], 1)
        finally:
            server.shutdown(); server.server_close()


if __name__ == "__main__":
    unittest.main()

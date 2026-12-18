import json
import os
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from drying_guide.core import demo_request, plan_drying
from drying_guide.grafico import grafico_svg
from drying_guide.server import Handler, PORT
from drying_guide.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class DryingTests(unittest.TestCase):
    def test_demo_mango_yield(self):
        res = plan_drying(demo_request())
        self.assertEqual(res["dried_g"], 207)
        self.assertEqual(res["yield_pct"], 20.7)
        self.assertEqual(res["hours"], 9.5)
        self.assertEqual(res["target_moisture_pct"], 18)

    def test_example_file_matches_demo(self):
        with open(os.path.join(ROOT, "exemplo", "secagem.json"), encoding="utf-8") as fh:
            res = plan_drying(json.load(fh))
        self.assertEqual(res["dried_g"], plan_drying(demo_request())["dried_g"])

    def test_thicker_and_cooler_takes_longer(self):
        thick = plan_drying({"item": "apple", "fresh_g": 1000, "thickness_mm": 10, "temp_c": 52})
        thin = plan_drying({"item": "apple", "fresh_g": 1000, "thickness_mm": 5, "temp_c": 57})
        self.assertGreater(thick["hours"], thin["hours"])

    def test_safety_warnings(self):
        jerky = plan_drying({"item": "beef-jerky", "fresh_g": 1000, "thickness_mm": 5, "temp_c": 57})
        joined = " ".join(jerky["warnings"])
        self.assertIn("71 C", joined)
        self.assertIn("Below the recommended", joined)
        hot = plan_drying({"item": "herbs", "fresh_g": 500, "thickness_mm": 3, "temp_c": 65})
        self.assertIn("case hardening", " ".join(hot["warnings"]))

    def test_invalid_inputs(self):
        for bad in ({"item": "nope", "fresh_g": 1000, "thickness_mm": 5, "temp_c": 57},
                    {"item": "apple", "fresh_g": 50, "thickness_mm": 5, "temp_c": 57},
                    {"item": "apple", "fresh_g": 1000, "thickness_mm": 1, "temp_c": 57},
                    {"item": "apple", "fresh_g": 1000, "thickness_mm": 5, "temp_c": 20}):
            with self.assertRaises(ValueError):
                plan_drying(bad)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(plan_drying(demo_request())),
                         grafico_svg(plan_drying(demo_request())))


class I18nTests(unittest.TestCase):
    def test_page_trilingual_keys_equal(self):
        seg = PAGE.split("const I18N=")[1].split(";\nlet lang")[0]
        i18n = json.loads(seg)
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        self.assertEqual(set(i18n["en"]), set(i18n["pt"]))
        self.assertEqual(set(i18n["en"]), set(i18n["es"]))
        self.assertGreater(len(i18n["en"]), 15)
        for frag in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     "ara1934-lang", "localStorage"):
            self.assertIn(frag, PAGE)

    def test_readmes_exist_and_cross_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg"):
                self.assertIn(link, txt, name + " missing " + link)


class ServerTests(unittest.TestCase):
    def test_health_demo_and_post(self):
        self.assertEqual(PORT, 19340)
        srv = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = "http://127.0.0.1:%d" % srv.server_address[1]
        try:
            health = json.load(urllib.request.urlopen(base + "/api/health"))
            self.assertEqual(health, {"ok": True, "agente": "ara1934", "porta": 19340})
            demo = json.load(urllib.request.urlopen(base + "/api/demo"))
            self.assertEqual(demo["item"], "mango")
            req = urllib.request.Request(base + "/api/dry", method="POST",
                                         data=json.dumps(demo_request()).encode(),
                                         headers={"Content-Type": "application/json"})
            posted = json.load(urllib.request.urlopen(req))
            self.assertEqual(posted["dried_g"], 207)
            self.assertIn("ARA 1934", urllib.request.urlopen(base + "/").read().decode())
        finally:
            srv.shutdown()
            srv.server_close()


if __name__ == "__main__":
    unittest.main()

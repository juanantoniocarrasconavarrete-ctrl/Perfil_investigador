import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pendientes.py")


class Pendientes(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        os.makedirs(os.path.join(self.tmp.name, "entradas"))
        os.makedirs(os.path.join(self.tmp.name, "cerebro", "resumenes"))

    def escribir(self, ruta, texto):
        with open(os.path.join(self.tmp.name, ruta), "w", encoding="utf-8") as f:
            f.write(texto)

    def correr(self, *args):
        return subprocess.run([sys.executable, SCRIPT, *args], cwd=self.tmp.name, capture_output=True, text=True)

    def salida(self, *args):
        r = self.correr(*args)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout)

    def test_lote_duplicados_y_omitidos(self):
        for ruta, texto in [("a.md", "uno"), ("b.md", "uno"), ("c.txt", "dos"), ("d.txt", "tres"), ("e.exe", "x"), ("f.md", "")]:
            self.escribir("entradas/" + ruta, texto)
        r = self.salida("--limite", "2")
        self.assertEqual(r["entradas"], "entradas")
        self.assertEqual([p["archivo"] for p in r["pendientes"]], ["a.md", "c.txt"])
        self.assertEqual(r["restantes"], 1)
        self.assertEqual({o["archivo"] for o in r["omitidos"]}, {"b.md", "e.exe", "f.md"})
        self.assertEqual(r["inconsistencias"], [])

    def test_inconsistencias(self):
        self.escribir("cerebro/resumenes/Nota.md", "x")
        self.escribir("cerebro/INDEX.md", "- [[Nota]]\n- [[Fantasma|alias]]\n")
        self.escribir("cerebro/.procesados.json", json.dumps(
            {"procesados": [{"sha256": "h", "nota": "[[A]]"}, {"sha256": "h", "nota": "[[B]]"}]}))
        fallos = self.salida()["inconsistencias"]
        self.assertEqual(len(fallos), 2, fallos)

    def test_registro_corrupto_detiene(self):
        self.escribir("cerebro/.procesados.json", "{")
        r = self.correr()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("corrupto", r.stderr)


if __name__ == "__main__":
    unittest.main()

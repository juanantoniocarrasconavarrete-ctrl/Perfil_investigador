#!/usr/bin/env python3
"""Verificaciones deterministas para TOR (contrato v4.4.1). Uso:
  gate_check.py huella  texto.md
  gate_check.py marcadores texto.md
  gate_check.py citas   texto.md      (citas autor-año vs sección Referencias)
  gate_check.py ids     P1.md         (IDs B-NN duplicados)
  gate_check.py pesos   P0-R.json     (suma de ponderaciones)
  gate_check.py puerta-teo texto.md [P5.md]   (precondición de TEO)
Salida JSON; código de salida 0 = puerta abierta (OK), 1 = puerta cerrada."""
import sys, re, json
MARK = [r"\[COMPLETAR DATO[^\]]*\]", r"\[INSUMO EMPÍRICO REQUERIDO[^\]]*\]", r"\[Dato pendiente\]",
        r"\[Fuente requerida\]", r"\[Validar con autor\]", r"\[VERIFICAR REFERENCIA\]", r"\[VERIFICAR NORMA\]",
        r"(?<![\w-])TBD(?![\w-])", r"(?<![\w-])XX(?![\w-])"]
def read(p): return open(p, encoding="utf-8").read()
def huella(t):
    heads = re.findall(r"^#{1,3}\s+(.+)$", t, re.M)
    return {"palabras": len(re.findall(r"\w+", t)), "capitulos": len(heads), "titulos": heads,
            "tiene_referencias": any(re.match(r"(?i)\d*\.?\s*referencias|bibliograf", h) for h in heads),
            "ultima_linea": t.strip().splitlines()[-1][:80] if t.strip() else ""}
def marcadores(t):
    out = []
    for i, l in enumerate(t.splitlines(), 1):
        for m in MARK:
            for x in re.finditer(m, l): out.append({"linea": i, "marcador": x.group(0)[:90]})
    return {"abiertos": len(out), "detalle": out}
def citas(t):
    parts = re.split(r"(?im)^#{1,3}\s*(?:\d+\.?\s*)?referencias.*$", t, maxsplit=1)
    cuerpo, refs = (parts[0], parts[1]) if len(parts) == 2 else (t, "")
    en_texto = set()
    for m in re.finditer(r"\(([^()]*?\b(1[89]\d\d|20\d\d)[a-z]?)\)", cuerpo):
        for seg in m.group(1).split(";"):
            a = re.match(r"\s*([A-ZÁÉÍÓÚÑ][\wáéíóúñ'\-]+)", seg); y = re.search(r"(1[89]\d\d|20\d\d)", seg)
            if a and y: en_texto.add((a.group(1), y.group(1)))
    huerfanas = sorted(f"{a} {y}" for a, y in en_texto if not (a in refs and y in refs))
    ref_lines = [l for l in refs.splitlines() if re.search(r"(1[89]\d\d|20\d\d)", l)]
    sin_citar = [l[:70] for l in ref_lines if not any(a in l and y in l for a, y in en_texto)]
    return {"citas_en_texto": len(en_texto), "referencias": len(ref_lines), "huerfanas": huerfanas, "sin_citar": sin_citar}
def ids(t):
    f = re.findall(r"^\|\s*(B(?:-C\d+)?-\d+)\s*\|", t, re.M)
    dup = sorted({x for x in f if f.count(x) > 1})
    return {"total": len(f), "duplicados": dup}
def pesos(t):
    d = json.loads(t); crit = d.get("criterios", [])
    s = sum(float(c.get("ponderacion", 0)) for c in crit)
    tot = d.get("suma_ponderaciones", {}).get("total_declarado")
    return {"criterios": len(crit), "suma": s, "total_declarado": tot, "ok": tot is None or abs(s - float(tot)) < 1e-6}
if __name__ == "__main__":
    if len(sys.argv) < 3: print(__doc__); sys.exit(2)
    cmd, p = sys.argv[1], sys.argv[2]; t = read(p)
    if cmd == "puerta-teo":
        m = marcadores(t); c = citas(t)
        r = {"marcadores_abiertos": m["abiertos"], "citas_huerfanas": c["huerfanas"],
             "ejecutar_teo": m["abiertos"] == 0 and not c["huerfanas"],
             "motivo": "OK" if m["abiertos"] == 0 and not c["huerfanas"] else "EN ESPERA DE AUTOR / citas pendientes: no consumir un ciclo de TEO"}
        print(json.dumps(r, ensure_ascii=False, indent=1)); sys.exit(0 if r["ejecutar_teo"] else 1)
    res = {"huella": huella, "marcadores": marcadores, "citas": citas, "ids": ids, "pesos": pesos}[cmd](t)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    sys.exit(0 if (res.get("abiertos", 0) == 0 and not res.get("huerfanas") and not res.get("duplicados") and res.get("ok", True)) else 1)

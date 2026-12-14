#!/usr/bin/env python3
"""Genera formularios HTML autónomos (un solo archivo, sin dependencias) a partir de
references/formularios.json y assets/motor.html, y regenera la biblioteca en Markdown.

Uso:
  python3 generar_formulario.py --salida biblioteca.html                  # todos
  python3 generar_formulario.py --ids F-01 --salida f01.html              # uno o varios
  python3 generar_formulario.py --defs mis_formularios.json --salida x.html
  python3 generar_formulario.py --md references/biblioteca.md             # regenera el .md
  python3 generar_formulario.py --directorio salida/                      # biblioteca + uno por formulario
"""
import argparse, json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TIPOS = {"texto", "opción", "lista", "número", "sí/no", "fecha", "archivo", "link"}
MARCA = re.compile(r"\{\{\s*([\w-]+)\s*(?:\|\s*\w+)?\s*\}\}")


def validar(defs):
    errores, avisos = [], []
    ids = set()
    for d in defs:
        p = d.get("id", "?")
        if p in ids:
            errores.append(f"{p}: id de formulario repetido")
        ids.add(p)
        campos = d.get("fields") or []
        if not campos:
            errores.append(f"{p}: sin campos")
        nombres = set()
        for f in campos:
            fid = f.get("id", "")
            if not re.fullmatch(r"[a-z][a-z0-9_]*", fid):
                errores.append(f"{p}: id de campo no válido '{fid}'")
            if fid in nombres:
                errores.append(f"{p}: campo repetido '{fid}'")
            nombres.add(fid)
            if f.get("type") not in TIPOS:
                errores.append(f"{p}.{fid}: tipo no válido '{f.get('type')}'")
            if f.get("type") == "opción" and not f.get("options"):
                errores.append(f"{p}.{fid}: opción sin 'options'")
        usados = set(MARCA.findall(d.get("template", "")))
        for u in usados - nombres:
            errores.append(f"{p}: la plantilla usa {{{{{u}}}}} y no existe ese campo")
        for n in nombres - usados:
            avisos.append(f"{p}: el campo '{n}' no aparece en la plantilla (no cambia la instrucción)")
        if len(campos) > 12:
            avisos.append(f"{p}: más de 12 campos; conviene dividir")
    return errores, avisos


def html(motor, defs, drive=None):
    j = json.dumps(defs, ensure_ascii=False).replace("<", "\\u003c")
    nuevo, n = re.subn(
        r'(<script type="application/json" id="defs">).*?(</script>)',
        lambda m: m.group(1) + j + m.group(2), motor, count=1, flags=re.S)
    if n != 1:
        sys.exit("El motor no contiene el bloque <script id=\"defs\">")
    if drive:
        if not drive.startswith("https://"):
            sys.exit("--drive debe empezar con https://")
        nuevo = nuevo.replace('<meta name="drive-url" content="">', '<meta name="drive-url" content="%s">' % drive.replace('"', "&quot;"), 1)
    return nuevo


def md(defs):
    salida = ["# Biblioteca de formularios\n",
              "Generada por `scripts/generar_formulario.py` desde `formularios.json` (fuente única). "
              "No editar a mano: cambie el JSON y regenere.\n",
              "Los campos con `*` son obligatorios.\n"]
    for d in defs:
        salida.append(f"\n---\n\n## {d['id']} · {d['name']}\n")
        salida.append(f"Propósito: {d.get('purpose','')}  \nSalida: `{d.get('mode','')}` · Versión {d.get('version','1.0.0')}\n")
        salida.append("| ID | Etiqueta | Tipo | Ayuda | Validación |\n|---|---|---|---|---|")
        for f in d["fields"]:
            req = "*" if f.get("req") else ("*†" if f.get("reqIf") else "")
            val = []
            if f.get("maxWords"): val.append(f"≤ {f['maxWords']} palabras")
            if f.get("minItems"): val.append(f"≥ {f['minItems']} ítems")
            if f.get("maxItems"): val.append(f"≤ {f['maxItems']} ítems")
            if f.get("sumTo") is not None: val.append(f"suma = {f['sumTo']}")
            if f.get("min") is not None or f.get("max") is not None:
                val.append(f"rango {f.get('min','…')}–{f.get('max','…')}")
            if f.get("options"): val.append(" / ".join(f["options"]))
            if f.get("pattern"): val.append(f.get("patternMsg", "formato fijo"))
            if f.get("question"): val.append("termina en ?")
            if f.get("verb"): val.append("empieza con verbo")
            if f.get("integer"): val.append("entero")
            if f.get("matchCount"): val.append("cantidad = " + f["matchCount"])
            if f.get("sumWith"): val.append("suma con " + f["sumWith"]["id"] + " = " + str(f["sumWith"]["total"]))
            if f.get("type") == "link": val.append("https://; idealmente Drive")
            if f.get("default"): val.append("por defecto: " + str(f["default"]).replace("\n", ", "))
            if f.get("reqIf"): val.append("† obligatorio si " + f["reqIf"]["id"] + " = " + " o ".join(f["reqIf"]["in"]))
            ayuda = (f.get("help") or "").replace("|", "/")
            salida.append(f"| {f['id']}{req} | {f['label']} | {f['type']} | {ayuda} | {'; '.join(val).replace('|','/')} |")
        salida.append("\nInstrucción:\n```\n" + d["template"] + "\n```")
    return "\n".join(salida) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--defs", default=str(RAIZ / "references" / "formularios.json"))
    ap.add_argument("--motor", default=str(RAIZ / "assets" / "motor.html"))
    ap.add_argument("--ids", help="IDs separados por coma (por defecto, todos)")
    ap.add_argument("--salida", help="archivo HTML de salida")
    ap.add_argument("--directorio", help="genera biblioteca + un HTML por formulario")
    ap.add_argument("--md", help="regenera la biblioteca en Markdown")
    ap.add_argument("--drive", help="URL https de la carpeta de Drive que se muestra en la cabecera")
    a = ap.parse_args()

    defs = json.loads(Path(a.defs).read_text(encoding="utf-8"))
    errores, avisos = validar(defs)
    for x in avisos: print("AVISO:", x, file=sys.stderr)
    if errores:
        for x in errores: print("ERROR:", x, file=sys.stderr)
        sys.exit(1)
    if a.ids:
        pedidos = [i.strip() for i in a.ids.split(",")]
        faltan = set(pedidos) - {d["id"] for d in defs}
        if faltan: sys.exit(f"No existen: {', '.join(sorted(faltan))}")
        defs = [d for d in defs if d["id"] in pedidos]
    motor = Path(a.motor).read_text(encoding="utf-8")
    if a.md:
        Path(a.md).write_text(md(defs), encoding="utf-8"); print("OK", a.md)
    if a.salida:
        Path(a.salida).write_text(html(motor, defs, a.drive), encoding="utf-8"); print("OK", a.salida)
    if a.directorio:
        d = Path(a.directorio); d.mkdir(parents=True, exist_ok=True)
        (d / "formularios-biblioteca.html").write_text(html(motor, defs, a.drive), encoding="utf-8")
        for f in defs:
            (d / f"{f['id']}.html").write_text(html(motor, [f], a.drive), encoding="utf-8")
        print(f"OK {d} ({len(defs)+1} archivos)")
    if not (a.salida or a.directorio or a.md):
        ap.print_help()

if __name__ == "__main__":
    main()

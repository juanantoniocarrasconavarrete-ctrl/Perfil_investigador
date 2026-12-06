#!/usr/bin/env python3
"""Genera el Excel de rúbrica de TUTU a partir de un JSON.

Uso:
    python3 generar_excel.py --entrada rubrica.json --salida rubrica.xlsx

Valida el JSON, calcula las validaciones numéricas y escribe cinco hojas:
Resumen, Criterios, Descriptores, Búsqueda y Validaciones.
No inventa datos: lo que falta en el JSON queda vacío y se reporta.
"""
import argparse
import json
import re
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

NIVELES = ["Inicial", "Básico", "Competente", "Avanzado"]
ID_RE = re.compile(r"^R-\d{2,3}(\.\d+)?$")

NEGRO = "1A1A1A"
AMARILLO = "FFB800"
GRIS_CLARO = "EEEEEE"
ROJO_SUAVE = "FDE2E2"

BORDE = Border(*(Side(style="thin", color="CCCCCC"),) * 4)


def cargar(ruta):
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)


def num(valor):
    if valor is None or valor == "":
        return None
    try:
        return float(valor)
    except (TypeError, ValueError):
        return None


def validar(datos):
    """Devuelve (errores_fatales, validaciones_automaticas)."""
    fatales, auto = [], []
    criterios = datos.get("criterios", [])
    descriptores = datos.get("descriptores", [])
    busqueda = datos.get("busqueda", [])
    meta = datos.get("meta", {})

    if not criterios:
        fatales.append("El JSON no contiene criterios.")
        return fatales, auto

    ids, vistos = [], set()
    for c in criterios:
        cid = c.get("id", "")
        if not ID_RE.match(cid):
            fatales.append(f"ID con formato inválido: '{cid}' (esperado R-NN o R-NN.N).")
        if cid in vistos:
            fatales.append(f"ID duplicado: {cid}.")
        vistos.add(cid)
        ids.append(cid)
        if not (c.get("criterio") or "").strip():
            fatales.append(f"{cid}: criterio vacío.")
    if fatales:
        return fatales, auto

    # Suma de ponderaciones: sólo criterios de nivel superior (sin punto) para no duplicar subcriterios.
    pesos = [num(c.get("ponderacion")) for c in criterios if "." not in c["id"]]
    con_peso = [p for p in pesos if p is not None]
    sin_peso = [c["id"] for c in criterios if "." not in c["id"] and num(c.get("ponderacion")) is None]
    total_decl = num(meta.get("total_declarado"))
    if con_peso:
        suma = round(sum(con_peso), 2)
        if total_decl is not None and abs(suma - total_decl) > 0.01:
            auto.append(("Contradicción", f"La suma de ponderaciones es {suma} y el total declarado es {total_decl:g}.",
                         "Hoja Criterios", "¿Cuál es el total correcto o falta algún criterio?"))
        elif total_decl is None:
            auto.append(("Falta", f"La suma de ponderaciones es {suma}, pero no se declaró un total esperado.",
                         "Meta", "¿Cuál es el total de la rúbrica?"))
    if sin_peso:
        auto.append(("Falta", "Criterios sin ponderación: " + ", ".join(sin_peso) + ". No se repartió ningún valor.",
                     "Hoja Criterios", "¿Qué peso tiene cada uno?"))

    # Niveles por criterio
    por_criterio = {}
    for d in descriptores:
        por_criterio.setdefault(d.get("id"), []).append(d.get("nivel"))
    for d in descriptores:
        if d.get("id") not in vistos:
            auto.append(("Ambiguo", f"El descriptor de nivel '{d.get('nivel')}' apunta a un ID inexistente: {d.get('id')}.",
                         "Hoja Descriptores", "¿A qué criterio pertenece?"))
    for cid in ids:
        niveles = por_criterio.get(cid, [])
        if not niveles:
            auto.append(("Falta", f"{cid} no tiene descriptores de nivel.", "Hoja Descriptores",
                         "¿La fuente define niveles para este criterio?"))
            continue
        faltan = [n for n in NIVELES if n not in niveles]
        if faltan:
            auto.append(("Falta", f"{cid} no tiene descriptor para: {', '.join(faltan)}.", "Hoja Descriptores",
                         "¿La fuente define esos niveles?"))
        for n in set(niveles):
            if niveles.count(n) > 1:
                auto.append(("Ambiguo", f"{cid} tiene el nivel {n} repetido.", "Hoja Descriptores",
                             "¿Cuál es el descriptor vigente?"))

    # Criterios sin prompt
    con_prompt = {b.get("id") for b in busqueda if (b.get("prompt_es") or b.get("prompt_en"))}
    sin_prompt = [i for i in ids if i not in con_prompt]
    if sin_prompt:
        auto.append(("Falta", "Criterios sin prompt de búsqueda: " + ", ".join(sin_prompt) + ".",
                     "Hoja Búsqueda", "Redactar el prompt o declarar que no aplica."))
    for b in busqueda:
        if b.get("id") not in vistos:
            auto.append(("Ambiguo", f"Hay un prompt para un ID inexistente: {b.get('id')}.", "Hoja Búsqueda",
                         "¿A qué criterio corresponde?"))
    return fatales, auto


def encabezado(ws, columnas, anchos):
    for i, (titulo, ancho) in enumerate(zip(columnas, anchos), start=1):
        c = ws.cell(row=1, column=i, value=titulo)
        c.font = Font(bold=True, color="FFFFFF", name="Calibri", size=11)
        c.fill = PatternFill("solid", fgColor=NEGRO)
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = Border(bottom=Side(style="medium", color=AMARILLO))
        ws.column_dimensions[get_column_letter(i)].width = ancho
    ws.freeze_panes = "A2"
    ws.row_dimensions[1].height = 24


def fila(ws, r, valores, resaltar=False):
    for i, v in enumerate(valores, start=1):
        c = ws.cell(row=r, column=i, value=v)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        c.border = BORDE
        c.font = Font(name="Calibri", size=11)
        if resaltar:
            c.fill = PatternFill("solid", fgColor=ROJO_SUAVE)
        elif r % 2 == 1:
            c.fill = PatternFill("solid", fgColor=GRIS_CLARO)


def si_no(v):
    if v is True:
        return "Sí"
    if v is False:
        return "No"
    return ""


def generar(datos, auto, salida):
    meta = datos.get("meta", {})
    criterios = datos["criterios"]
    descriptores = datos.get("descriptores", [])
    busqueda = {b["id"]: b for b in datos.get("busqueda", []) if "id" in b}
    wb = Workbook()

    # Resumen
    ws = wb.active
    ws.title = "Resumen"
    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = 90
    total_val = len(datos.get("validaciones", [])) + len(auto)
    resumen = [
        ("Código de caso", meta.get("codigo_caso", "")),
        ("Nivel", meta.get("nivel", "")),
        ("Fuentes leídas", "; ".join(meta.get("fuentes", []))),
        ("Idioma de los prompts", meta.get("idioma_prompts", "")),
        ("Total declarado de la rúbrica", meta.get("total_declarado", "")),
        ("Umbral declarado en la fuente", meta.get("umbral_declarado", "") or "No declarado"),
        ("Criterios", len(criterios)),
        ("Descriptores", len(descriptores)),
        ("Prompts de búsqueda", len(busqueda)),
        ("Validaciones abiertas", total_val),
        ("Aviso sobre los prompts",
         "Los prompts de la hoja Búsqueda orientan la búsqueda de sustento. No son referencias. "
         "Todo resultado debe verificarse antes de citarse."),
    ]
    ws.cell(row=1, column=1, value="Hoja de rúbrica · TUTU").font = Font(bold=True, size=14, name="Calibri")
    for i, (k, v) in enumerate(resumen, start=3):
        a = ws.cell(row=i, column=1, value=k)
        a.font = Font(bold=True, name="Calibri")
        a.fill = PatternFill("solid", fgColor=GRIS_CLARO)
        b = ws.cell(row=i, column=2, value=v)
        b.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left")
        for c in (a, b):
            c.border = BORDE

    # Criterios
    ws = wb.create_sheet("Criterios")
    encabezado(ws, ["ID", "Criterio", "Indicador", "Ponderación (%)", "Obligatorio",
                    "Capítulo o dimensión", "Categoría propuesta", "Origen"],
               [9, 48, 48, 14, 12, 22, 16, 30])
    for r, c in enumerate(criterios, start=2):
        fila(ws, r, [c.get("id"), c.get("criterio"), c.get("indicador") or "",
                     num(c.get("ponderacion")), si_no(c.get("obligatorio")),
                     c.get("capitulo") or "", c.get("categoria_propuesta") or "", c.get("origen") or ""])
    ws.auto_filter.ref = f"A1:H{len(criterios) + 1}"

    # Descriptores (orden: ID de la fuente, luego nivel)
    ws = wb.create_sheet("Descriptores")
    encabezado(ws, ["ID", "Nivel", "Descriptor (literal)", "% de logro de la fuente", "Origen"],
               [9, 14, 80, 16, 30])
    orden_id = {c["id"]: i for i, c in enumerate(criterios)}
    ordenados = sorted(descriptores, key=lambda d: (orden_id.get(d.get("id"), 9999),
                                                    NIVELES.index(d["nivel"]) if d.get("nivel") in NIVELES else 99))
    for r, d in enumerate(ordenados, start=2):
        fila(ws, r, [d.get("id"), d.get("nivel"), d.get("descriptor"), num(d.get("porcentaje")), d.get("origen") or ""])
    ws.auto_filter.ref = f"A1:E{len(ordenados) + 1}"

    # Búsqueda
    ws = wb.create_sheet("Búsqueda")
    encabezado(ws, ["ID", "Criterio", "Prompt sugerido (español)", "Prompt sugerido (inglés)",
                    "Bases sugeridas", "Palabras clave", "Tipo de evidencia", "Estado"],
               [9, 36, 70, 70, 26, 30, 24, 14])
    for r, c in enumerate(criterios, start=2):
        b = busqueda.get(c["id"], {})
        estado = "Provisional" if b.get("provisional") else ("Sin prompt" if not b else "Propuesta")
        fila(ws, r, [c["id"], c.get("criterio"), b.get("prompt_es") or "", b.get("prompt_en") or "",
                     b.get("bases") or "", b.get("palabras_clave") or "", b.get("tipo_evidencia") or "", estado],
             resaltar=(estado == "Sin prompt"))
    ws.auto_filter.ref = f"A1:H{len(criterios) + 1}"

    # Validaciones
    ws = wb.create_sheet("Validaciones")
    encabezado(ws, ["N.º", "Tipo", "Detalle", "Ubicación", "Pregunta para quien decide", "Origen de la detección"],
               [6, 16, 70, 24, 50, 18])
    filas = [(v.get("tipo"), v.get("detalle"), v.get("ubicacion"), v.get("pregunta"), "Lectura de TUTU")
             for v in datos.get("validaciones", [])]
    filas += [(t, d, u, p, "Cálculo del script") for (t, d, u, p) in auto]
    if not filas:
        filas = [("Sin hallazgos", "No se detectaron validaciones abiertas.", "", "", "")]
    for r, (t, d, u, p, o) in enumerate(filas, start=2):
        fila(ws, r, [r - 1, t, d, u, p, o], resaltar=(t in ("Contradicción", "Ilegible")))
    ws.auto_filter.ref = f"A1:F{len(filas) + 1}"

    # Impresión: horizontal y ajustada al ancho de página
    for hoja in wb.worksheets:
        hoja.page_setup.orientation = "landscape"
        hoja.page_setup.fitToWidth = 1
        hoja.page_setup.fitToHeight = 0
        hoja.sheet_properties.pageSetUpPr.fitToPage = True

    wb.save(salida)
    return total_val


def main():
    p = argparse.ArgumentParser(description="Genera el Excel de rúbrica de TUTU.")
    p.add_argument("--entrada", required=True, help="JSON con la rúbrica extraída")
    p.add_argument("--salida", required=True, help="Ruta del .xlsx a generar")
    a = p.parse_args()

    try:
        datos = cargar(a.entrada)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Error al leer el JSON: {e}", file=sys.stderr)
        return 2

    fatales, auto = validar(datos)
    if fatales:
        print("No se generó el Excel. Corrige estos errores:", file=sys.stderr)
        for f in fatales:
            print(f"  - {f}", file=sys.stderr)
        return 1

    n = generar(datos, auto, a.salida)
    print(f"Excel generado: {a.salida}")
    print(f"Criterios: {len(datos['criterios'])} · Validaciones abiertas: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

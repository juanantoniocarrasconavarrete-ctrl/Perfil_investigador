#!/usr/bin/env python3
"""Verifica un feedback contra la rúbrica y el trabajo del estudiante.

Comprueba estructura, no pedagogía:
  ERROR  criterio inexistente en la rúbrica, criterio omitido o repetido,
         nivel ajeno a la rúbrica, cita «…» que no aparece literal en el trabajo.
  AVISO  lenguaje que la skill evita, absolutos sobre la persona, extensión
         fuera de rango, criterio sin próximo paso, apertura repetida en lote.

Uso:
  verificar.py --rubrica r.json --trabajo t.txt --feedback f.md [--max-palabras 350]
  Varios feedbacks: repetir --feedback (se avisa si comparten la primera oración).

Salida: informe en texto. Código de salida 1 si hay algún ERROR, 0 si no.
Solo lee archivos. No modifica nada.
"""
import argparse
import json
import re
import sys
import unicodedata

EVITAR = [
    "está mal", "esta mal", "incorrecto", "pésimo", "pesimo", "deficiente",
    "obviamente", "claramente", "evidentemente", "flojera", "descuido",
    "falta de esfuerzo", "como ya te dije", "lamentablemente",
    "desafortunadamente", "debes ", "tienes que", "excelente trabajo",
]
ABSOLUTOS_PERSONA = re.compile(
    r"\b(siempre|nunca|jamás|jamas)\b[^.\n]{0,40}\b(tú|tu|eres|haces|escribes|sabes)\b",
    re.IGNORECASE,
)


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).lower()
    s = s.replace("“", '"').replace("”", '"').replace("’", "'")
    return re.sub(r"\s+", " ", s).strip()


def fragmentos(cita: str):
    """Divide una cita en tramos literales separados por […] o [...]."""
    partes = re.split(r"\[\s*(?:…|\.\.\.)\s*\]", cita)
    return [p.strip(" .,;:") for p in partes if p.strip(" .,;:")]


def bloques_criterio(texto: str):
    """Devuelve [(nombre, cuerpo)] según encabezados '## Criterio: <nombre>'."""
    patron = re.compile(r"^##\s*Criterio:\s*(.+?)\s*$", re.MULTILINE)
    marcas = list(patron.finditer(texto))
    res = []
    for i, m in enumerate(marcas):
        fin = marcas[i + 1].start() if i + 1 < len(marcas) else len(texto)
        cuerpo = texto[m.end():fin]
        # El cierre global ('## Para tu próximo trabajo') no es parte del criterio.
        corte = re.search(r"^##\s+(?!Criterio:)", cuerpo, re.MULTILINE)
        if corte:
            cuerpo = cuerpo[:corte.start()]
        res.append((m.group(1).strip(), cuerpo))
    return res


def verificar(rubrica, trabajo, texto, max_pal, nombre):
    errores, avisos = [], []
    crit_rubrica = {norm(c["nombre"]): c for c in rubrica["criterios"]}
    niveles = {norm(n): n for n in rubrica["niveles"]}
    trabajo_n = norm(trabajo)

    bloques = bloques_criterio(texto)
    if not bloques:
        errores.append("No se encontró ningún encabezado '## Criterio: …'.")

    vistos = set()
    for nom, cuerpo in bloques:
        clave = norm(nom)
        if clave not in crit_rubrica:
            errores.append(f"Criterio '{nom}' no existe en la rúbrica.")
            continue
        if clave in vistos:
            errores.append(f"Criterio '{nom}' aparece más de una vez.")
        vistos.add(clave)

        m = re.search(r"\*\*Nivel:\*\*\s*(.+)", cuerpo)
        if not m:
            errores.append(f"[{nom}] falta la línea '**Nivel:** …'.")
        else:
            nivel = norm(m.group(1).strip().strip("*"))
            if nivel not in niveles:
                errores.append(
                    f"[{nom}] nivel '{m.group(1).strip()}' no está en la rúbrica "
                    f"({', '.join(rubrica['niveles'])})."
                )

        if "próximo paso" not in norm(cuerpo) and "proximo paso" not in norm(cuerpo):
            avisos.append(f"[{nom}] no tiene 'Próximo paso'.")

        for cita in re.findall(r"«([^»]+)»", cuerpo):
            for tramo in fragmentos(cita):
                if norm(tramo) not in trabajo_n:
                    errores.append(
                        f"[{nom}] cita no literal en el trabajo: «{tramo[:80]}»"
                    )

    for clave, c in crit_rubrica.items():
        if clave not in vistos:
            errores.append(f"Criterio de la rúbrica sin comentar: '{c['nombre']}'.")

    # Citas fuera de bloques de criterio (apertura y cierre) también deben ser literales.
    resto = re.sub(r"^##\s*Criterio:.*?(?=^##\s|\Z)", "", texto, flags=re.MULTILINE | re.DOTALL)
    for cita in re.findall(r"«([^»]+)»", resto):
        for tramo in fragmentos(cita):
            if norm(tramo) not in trabajo_n:
                errores.append(f"Cita no literal en apertura/cierre: «{tramo[:80]}»")

    tn = norm(texto)
    for frase in EVITAR:
        if frase in tn:
            avisos.append(f"Lenguaje a evitar: '{frase.strip()}'.")
    if ABSOLUTOS_PERSONA.search(texto):
        avisos.append("Absoluto sobre la persona (siempre/nunca + tú). Describe el texto, no a la persona.")

    palabras = len(re.findall(r"\w+", texto, flags=re.UNICODE))
    if palabras > max_pal:
        avisos.append(f"Extensión {palabras} palabras (máx. recomendado {max_pal}).")
    elif palabras < 80:
        avisos.append(f"Extensión {palabras} palabras: posible feedback demasiado escueto.")

    return errores, avisos, palabras


def primera_oracion(texto):
    lineas = [l for l in texto.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    cuerpo = " ".join(lineas[1:3]) if len(lineas) > 1 else " ".join(lineas)
    return norm(re.split(r"(?<=[.!?])\s", cuerpo)[0])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rubrica", required=True)
    ap.add_argument("--trabajo", required=True)
    ap.add_argument("--feedback", required=True, action="append")
    ap.add_argument("--max-palabras", type=int, default=350)
    a = ap.parse_args()

    try:
        with open(a.rubrica, encoding="utf-8") as f:
            rubrica = json.load(f)
        with open(a.trabajo, encoding="utf-8") as f:
            trabajo = f.read()
        assert rubrica.get("criterios") and rubrica.get("niveles")
    except (OSError, ValueError, AssertionError) as e:
        print(f"ERROR de entrada: {e}", file=sys.stderr)
        return 2
    if not trabajo.strip():
        print("ERROR de entrada: el trabajo está vacío.", file=sys.stderr)
        return 2

    total_err = 0
    aperturas = {}
    for ruta in a.feedback:
        try:
            with open(ruta, encoding="utf-8") as f:
                texto = f.read()
        except OSError as e:
            print(f"ERROR de entrada: {e}", file=sys.stderr)
            return 2
        err, av, pal = verificar(rubrica, trabajo, texto, a.max_palabras, ruta)
        ap_ = primera_oracion(texto)
        if ap_:
            aperturas.setdefault(ap_, []).append(ruta)
        print(f"== {ruta} ({pal} palabras)")
        for e in err:
            print(f"  ERROR  {e}")
        for w in av:
            print(f"  AVISO  {w}")
        if not err and not av:
            print("  OK")
        total_err += len(err)

    for oracion, rutas in aperturas.items():
        if len(rutas) > 1:
            print(f"AVISO  Apertura repetida en: {', '.join(rutas)}")

    print(f"\nResultado: {'CON ERRORES' if total_err else 'sin errores'}")
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main())

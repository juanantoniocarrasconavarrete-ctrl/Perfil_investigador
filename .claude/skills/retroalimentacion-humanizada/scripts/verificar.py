#!/usr/bin/env python3
"""Verifica un feedback contra la rúbrica y el trabajo del estudiante.

Comprueba estructura y trazabilidad, no pedagogía:
  ERROR  criterio inexistente/omitido/repetido, número de punto que no corresponde
         al criterio de la rúbrica, nivel ajeno a la rúbrica, punto sin 'Lo observado'
         o sin 'Cómo debió hacerse' o sin 'Respuesta tentativa', cifra de la respuesta tentativa
         que no consta en el trabajo/rúbrica/contexto/pauta, cita «…» que no aparece literal en el trabajo,
         marcadores sin completar.
  AVISO  'Cómo debió hacerse' con poca relación con el descriptor/pauta (posible
         contenido inventado), lenguaje a evitar, absolutos sobre la persona,
         extensión, apertura repetida en un lote.

Formatos (ver references/plantilla-retroalimentacion.md):
  breve      (predeterminado) estilo del docente + un bloque por punto a mejorar.
             Exige --puntos "2,4" (puntos a mejorar de la evaluación interna).
  detallado  un bloque '## Criterio:' por cada criterio de la rúbrica.

Uso:
  verificar.py --rubrica r.json --trabajo t.txt --puntos 2,4 --feedback f.md
  verificar.py --formato detallado --rubrica r.json --trabajo t.txt --feedback f.md
  --pauta p.txt      solución modelo / pauta del docente (fuente válida de 'cómo debió hacerse')
  --contexto c.txt   enunciado, caso o instrucciones de la evaluación (fuente válida de la respuesta tentativa)
  --permitir "debes" (repetible) quita ese término de los avisos, según el perfil del docente.
  Varios feedbacks: repetir --feedback (se avisa si comparten la primera oración).

Salida: informe en texto. Código de salida 1 si hay algún ERROR, 0 si no, 2 si falla la entrada.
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
COMO_DEBIO = "cómo debió hacerse"


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).lower()
    s = s.replace("“", '"').replace("”", '"').replace("’", "'")
    return re.sub(r"\s+", " ", s).strip()


def fragmentos(cita: str):
    """Divide una cita en tramos literales separados por […] o [...]."""
    partes = re.split(r"\[\s*(?:…|\.\.\.)\s*\]", cita)
    return [p.strip(" .,;:") for p in partes if p.strip(" .,;:")]


def palabras_clave(t: str):
    return set(re.findall(r"[a-záéíóúñü]{5,}", norm(t)))


def fuente_mejora(criterio, pauta):
    pool = set()
    for d in criterio.get("descriptores", {}).values():
        pool |= palabras_clave(d)
    return pool | palabras_clave(pauta)


def aviso_fuente(nombre, texto_mejora, criterio, pauta, umbral=0.2, min_toks=4):
    """AVISO si 'cómo debió hacerse' casi no comparte vocabulario con descriptor/pauta."""
    toks = palabras_clave(texto_mejora)
    if len(toks) < min_toks:
        return None
    ratio = len(toks & fuente_mejora(criterio, pauta)) / len(toks)
    if ratio < umbral:
        return (f"[{nombre}] 'Cómo debió hacerse' comparte poco vocabulario con el descriptor"
                f"/pauta ({ratio:.0%}). Confirma que no agregaste contenido ajeno a la rúbrica.")
    return None


def revisar_tentativa(nombre, cuerpo, criterio, fuente, trabajo, rubrica):
    """La respuesta tentativa debe existir y no traer cifras ni vocabulario ajenos a las fuentes."""
    errs, avs = [], []
    i = cuerpo.lower().find("respuesta tentativa")
    if i < 0:
        return [f"[{nombre}] falta '**Respuesta tentativa.**' (orientación según rúbrica y contexto)."], avs
    texto = cuerpo[i:]
    j = texto.lower().find("próximo paso")
    if j > 0:
        texto = texto[:j]
    pool = set(re.findall(r"\d+", trabajo + " " + fuente + " " + json.dumps(rubrica, ensure_ascii=False)))
    for tok in sorted(set(re.findall(r"\d+", texto))):
        if len(tok) > 1 and tok not in pool:
            errs.append(f"[{nombre}] cifra '{tok}' en la respuesta tentativa no consta en el trabajo, "
                        f"la rúbrica, el contexto ni la pauta.")
    sin_huecos = re.sub(r"\[[^\]]*\]", " ", texto)  # los [datos del estudiante] no cuentan
    sin_huecos = re.sub(r"respuesta tentativa\.?\*{0,2}|a modo orientativo[^:]*:|una opción es|"
                        r"otra forma también es válida[^.]*\.", " ", sin_huecos, flags=re.IGNORECASE)
    av = aviso_fuente(nombre, sin_huecos, criterio, fuente, umbral=0.1, min_toks=10)
    if av:
        avs.append(av.replace("'Cómo debió hacerse'", "'Respuesta tentativa'"))
    return errs, avs


def citas_literales(texto, trabajo_n, etiqueta):
    errs = []
    for cita in re.findall(r"«([^»]+)»", texto):
        if norm(cita) in ("no se observa en el texto entregado",):
            continue
        for tramo in fragmentos(cita):
            if norm(tramo) not in trabajo_n:
                errs.append(f"{etiqueta}cita no literal en el trabajo: «{tramo[:80]}»")
    return errs


def avisos_lenguaje(texto, permitir=()):
    ok = {norm(x).strip() for x in permitir}
    tn = norm(texto)
    av = [f"Lenguaje a evitar: '{f.strip()}'." for f in EVITAR
          if f in tn and norm(f).strip() not in ok]
    if ABSOLUTOS_PERSONA.search(texto):
        av.append("Absoluto sobre la persona (siempre/nunca + tú). Describe el texto, no a la persona.")
    return av


# ---------------------------------------------------------------- formato breve
def bloques_punto(texto):
    """{n: (nombre, cuerpo)} para bloques que comienzan con '**Punto N — Nombre**'."""
    res, actual = {}, None
    for linea in texto.splitlines():
        m = re.match(r"^\s*\*\*Punto\s+(\d+)\s*[—–-]\s*(.+?)\*{0,2}\s*$", linea)
        if m:
            actual = int(m.group(1))
            res[actual] = [m.group(2).strip().strip("*"), []]
            continue
        if actual is not None:
            if not linea.strip():
                continue
            if re.match(r"^\s*(?:\d+[.)]|[-*])?\s*\*\*", linea):
                res[actual][1].append(linea)
            else:
                actual = None
    return {n: (v[0], "\n".join(v[1])) for n, v in res.items()}


def verificar_breve(rubrica, trabajo, texto, puntos, pauta, permitir):
    errores, avisos = [], []
    crit = rubrica["criterios"]
    n = len(crit)
    if re.search(r"\[?N[°º]\]?(?!\s*\d)", texto):
        errores.append("Queda un marcador 'N°' sin completar.")
    if re.search(r"\{[A-Za-z0-9]+\}", texto):
        errores.append("Queda un hueco {…} sin completar.")
    if not puntos:
        errores.append("Falta --puntos: sin evaluación interna no se puede verificar el mensaje.")
    if "rúbrica" not in norm(texto) and "rubrica" not in norm(texto):
        errores.append("El mensaje no remite a la rúbrica.")

    bloques = bloques_punto(texto)
    esperados = set(puntos)
    for p in sorted(esperados - set(bloques)):
        errores.append(f"Punto {p} a mejorar sin bloque '**Punto {p} — …**'.")
    for p in sorted(set(bloques) - esperados):
        errores.append(f"Hay bloque para el punto {p}, que la evaluación no marcó a mejorar.")
    for p, (nombre, cuerpo) in sorted(bloques.items()):
        if not 1 <= p <= n:
            errores.append(f"Punto {p} fuera de la rúbrica (hay {n} criterios).")
            continue
        criterio = crit[p - 1]
        if norm(nombre) != norm(criterio["nombre"]):
            errores.append(f"Punto {p}: el nombre '{nombre}' no coincide con el criterio {p} de la rúbrica "
                           f"('{criterio['nombre']}').")
        cn = norm(cuerpo)
        if "**lo observado" not in cn:
            errores.append(f"[Punto {p}] falta '**Lo observado.**' (el error o la brecha identificados).")
        if f"**{COMO_DEBIO}" not in cn:
            errores.append(f"[Punto {p}] falta '**Cómo debió hacerse.**' (lo esperado según la rúbrica).")
        else:
            mejora = cuerpo.split("Cómo debió hacerse", 1)[1] if "Cómo debió hacerse" in cuerpo else cuerpo
            mejora = mejora.split("Respuesta tentativa")[0]
            av = aviso_fuente(f"Punto {p}", mejora, criterio, pauta)
            if av:
                avisos.append(av)
        e2, a2 = revisar_tentativa(f"Punto {p}", cuerpo, criterio, pauta, trabajo, rubrica)
        errores += e2
        avisos += a2

    citados = set()
    for m in re.finditer(r"puntos?\s+(?:N[°º]\s*)?(\d+(?:\s*(?:,|y|e|-)\s*\d+)*)", texto, re.IGNORECASE):
        citados |= {int(x) for x in re.findall(r"\d+", m.group(1))}
    for x in sorted(c for c in citados if not 1 <= c <= n):
        errores.append(f"Punto {x} fuera de la rúbrica (hay {n} criterios).")
    if esperados and citados - esperados:
        errores.append(f"El mensaje menciona puntos que la evaluación no marcó: {sorted(citados - esperados)}.")

    errores += citas_literales(texto, norm(trabajo), "")
    avisos += avisos_lenguaje(texto, permitir)
    palabras = len(re.findall(r"\w+", texto, flags=re.UNICODE))
    tope = 90 + 110 * max(len(esperados), 1)
    if palabras > tope:
        avisos.append(f"Extensión {palabras} palabras (formato breve con {len(esperados)} punto(s): "
                      f"máx. recomendado {tope}).")
    return errores, avisos, palabras


# ------------------------------------------------------------- formato detallado
def bloques_criterio(texto: str):
    patron = re.compile(r"^##\s*Criterio:\s*(.+?)\s*$", re.MULTILINE)
    marcas = list(patron.finditer(texto))
    res = []
    for i, m in enumerate(marcas):
        fin = marcas[i + 1].start() if i + 1 < len(marcas) else len(texto)
        cuerpo = texto[m.end():fin]
        corte = re.search(r"^##\s+(?!Criterio:)", cuerpo, re.MULTILINE)
        if corte:
            cuerpo = cuerpo[:corte.start()]
        res.append((m.group(1).strip(), cuerpo))
    return res


def verificar_detallado(rubrica, trabajo, texto, max_pal, pauta, permitir):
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
        elif norm(m.group(1).strip().strip("*")) not in niveles:
            errores.append(f"[{nom}] nivel '{m.group(1).strip()}' no está en la rúbrica "
                           f"({', '.join(rubrica['niveles'])}).")
        cn = norm(cuerpo)
        if COMO_DEBIO not in cn:
            errores.append(f"[{nom}] falta '**Cómo debió hacerse.**' (lo esperado según la rúbrica).")
        else:
            mejora = cuerpo[cn.index(COMO_DEBIO):] if COMO_DEBIO in cuerpo.lower() else cuerpo
            mejora = re.split(r"respuesta tentativa", mejora, flags=re.IGNORECASE)[0]
            av = aviso_fuente(nom, mejora, crit_rubrica[clave], pauta)
            if av:
                avisos.append(av)
        e2, a2 = revisar_tentativa(nom, cuerpo, crit_rubrica[clave], pauta, trabajo, rubrica)
        errores += e2
        avisos += a2
        if "próximo paso" not in cn and "proximo paso" not in cn:
            avisos.append(f"[{nom}] no tiene 'Próximo paso'.")
        errores += citas_literales(cuerpo, trabajo_n, f"[{nom}] ")
    for clave, c in crit_rubrica.items():
        if clave not in vistos:
            errores.append(f"Criterio de la rúbrica sin comentar: '{c['nombre']}'.")

    resto = re.sub(r"^##\s*Criterio:.*?(?=^##\s|\Z)", "", texto, flags=re.MULTILINE | re.DOTALL)
    errores += citas_literales(resto, trabajo_n, "Apertura/cierre: ")
    avisos += avisos_lenguaje(texto, permitir)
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


def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rubrica", required=True)
    ap.add_argument("--trabajo", required=True)
    ap.add_argument("--feedback", required=True, action="append")
    ap.add_argument("--formato", choices=["breve", "detallado"], default="breve")
    ap.add_argument("--puntos", default="", help="puntos a mejorar, p. ej. 2,4 (formato breve)")
    ap.add_argument("--pauta")
    ap.add_argument("--contexto", help="enunciado, caso o instrucciones de la evaluación (fuente válida)")
    ap.add_argument("--permitir", action="append", default=[])
    ap.add_argument("--max-palabras", type=int, default=350, help="solo formato detallado")
    a = ap.parse_args()

    try:
        rubrica = json.loads(leer(a.rubrica))
        trabajo = leer(a.trabajo)
        pauta = leer(a.pauta) if a.pauta else ""
        if a.contexto:
            pauta = pauta + "\n" + leer(a.contexto)
        assert rubrica.get("criterios") and rubrica.get("niveles")
        puntos = [int(x) for x in re.findall(r"\d+", a.puntos)]
    except (OSError, ValueError, AssertionError) as e:
        print(f"ERROR de entrada: {e}", file=sys.stderr)
        return 2
    if not trabajo.strip():
        print("ERROR de entrada: el trabajo está vacío.", file=sys.stderr)
        return 2

    total_err, aperturas = 0, {}
    for ruta in a.feedback:
        try:
            texto = leer(ruta)
        except OSError as e:
            print(f"ERROR de entrada: {e}", file=sys.stderr)
            return 2
        if a.formato == "breve":
            err, av, pal = verificar_breve(rubrica, trabajo, texto, puntos, pauta, a.permitir)
        else:
            err, av, pal = verificar_detallado(rubrica, trabajo, texto, a.max_palabras, pauta, a.permitir)
        op = primera_oracion(texto)
        if op:
            aperturas.setdefault(op, []).append(ruta)
        print(f"== {ruta} ({pal} palabras)")
        for e in err:
            print(f"  ERROR  {e}")
        for w in av:
            print(f"  AVISO  {w}")
        if not err and not av:
            print("  OK")
        total_err += len(err)

    for oracion, rutas in aperturas.items():
        if len(rutas) > 1 and oracion != norm("Primero, te felicito por el esfuerzo realizado en este trabajo."):
            print(f"AVISO  Apertura repetida en: {', '.join(rutas)}")
    print(f"\nResultado: {'CON ERRORES' if total_err else 'sin errores'}")
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main())

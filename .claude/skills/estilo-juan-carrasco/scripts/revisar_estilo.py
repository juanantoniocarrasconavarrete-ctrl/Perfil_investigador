#!/usr/bin/env python3
"""Verificador de estilo Juan Carrasco (modo B). Solo lectura.

Uso: revisar_estilo.py ARCHIVO [ARCHIVO...]   (o '-' para stdin)
Sale con código 1 si encuentra hallazgos, 0 si el texto pasa.
"""
import re
import sys

PATRONES = [
    ("guion largo", r"[—–]"),
    ("exclamación", r"[!¡]"),
    ("adjetivo de folleto", r"\b(revolucionari[oa]s?|disruptiv[oa]s?|hol[ií]stic[oa]s?|sin[ée]rgic[oa]s?|"
     r"sinergias?|vanguardist[ao]s?|de vanguardia|multifac[ée]tic[oa]s?|robust[oa]s?|innovador[a]?s?|"
     r"paradigma[s]?|ecosistema[s]?|transformador[a]?s?|de clase mundial|de primer nivel)\b"),
    ("muletilla de transición", r"\b(cabe destacar|cabe señalar|es importante (señalar|destacar|mencionar)|"
     r"en conclusión|en definitiva|por otro lado|en este sentido|asimismo|adicionalmente|"
     r"por consiguiente|en el marco de)\b"),
    ("introducción inflada", r"\b(en un mundo (cada vez )?(más)?|en la actualidad|hoy en día|"
     r"en el contexto actual|en la era (de|del))\b"),
    ("promesa absoluta", r"\b(garantiz\w+|soluci[oó]n definitiva|[eé]xito (total|asegurado)|"
     r"100% (seguro|efectivo)|sin ning[uú]n riesgo)\b"),
    ("molde 'no solo… sino'", r"\bno (solo|solamente) .{0,80}\bsino (tambi[eé]n|que)\b"),
    ("cortesía vacía", r"\b(espero que (te|se|le|se) encuentre|quedo a su entera disposici[oó]n|"
     r"cualquier consulta adicional|no dude en)\b"),
    ("viñeta con negrita", r"^\s*[-*•]\s+\*\*[^*]+\*\*"),
    ("mayúscula enfática", r"\b[A-ZÁÉÍÓÚÑ]{5,}\b"),
]

SIGLAS_OK = {"CORFO", "DUOC", "ECOWIND", "EMERGENCIA", "BOMBEROS", "AIBD", "DIAIT", "BACKSTAGE",
             "ESTUDIANTIL", "HERRAMIENTA", "HECHO", "BRECHA", "HIPÓTESIS", "INTERPRETACIÓN", "COMPLETAR"}


def revisar(texto, nombre):
    hallazgos = []
    for n, linea in enumerate(texto.splitlines(), 1):
        for etiqueta, patron in PATRONES:
            for m in re.finditer(patron, linea, re.IGNORECASE if etiqueta != "mayúscula enfática" else 0):
                frag = m.group(0).strip()
                if etiqueta == "mayúscula enfática" and frag in SIGLAS_OK:
                    continue
                hallazgos.append((n, etiqueta, frag))
    pendientes = re.findall(r"\[COMPLETAR[^\]]*\]", texto)
    primera = next((l for l in texto.splitlines() if l.strip()), "")
    if re.match(r"^\s*(hola|buen[oa]s|espero|un gusto|¡)", primera, re.I) and len(primera.split()) > 12:
        hallazgos.append((1, "apertura larga", primera[:60] + "…"))
    for n, etiqueta, frag in hallazgos:
        print(f"{nombre}:{n}: {etiqueta}: «{frag}»")
    if pendientes:
        print(f"{nombre}: {len(pendientes)} marcador(es) [COMPLETAR] pendientes: informarlos aparte, fuera del texto final")
    return len(hallazgos)


def main(args):
    if not args:
        print(__doc__)
        return 2
    total = 0
    for a in args:
        texto = sys.stdin.read() if a == "-" else open(a, encoding="utf-8").read()
        total += revisar(texto, "stdin" if a == "-" else a)
    print("OK: sin hallazgos de estilo." if total == 0 else f"{total} hallazgo(s): corregir y volver a ejecutar.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

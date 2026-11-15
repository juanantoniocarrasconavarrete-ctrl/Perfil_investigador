#!/usr/bin/env python3
"""Verifica topes de caracteres y estilo (Juan Carrasco, modo B) de formulario/respuestas.md. Solo lectura.

Uso: verificar_formulario.py RESPUESTAS.md
Sale con código 1 si hay campos sobre el tope o hallazgos de estilo.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                                ".claude", "skills", "estilo-juan-carrasco", "scripts"))
from revisar_estilo import PATRONES, SIGLAS_OK  # noqa: E402


def secciones(texto):
    partes = re.split(r"^### ", texto, flags=re.M)[1:]
    for p in partes:
        titulo, _, cuerpo = p.partition("\n")
        cuerpo = re.split(r"^## ", cuerpo, flags=re.M)[0]
        m = re.search(r"<!--\s*max=(\d+)\s*-->", cuerpo)
        limpio = re.sub(r"<!--.*?-->", "", cuerpo, flags=re.S).strip()
        yield titulo.strip(), (int(m.group(1)) if m else None), limpio


def main(ruta):
    texto = open(ruta, encoding="utf-8").read()
    problemas = pendientes = 0
    for titulo, tope, cuerpo in secciones(texto):
        id_ = titulo.split(".")[0]
        if cuerpo == "[COMPLETAR]" or "[COMPLETAR" in cuerpo:
            pendientes += 1
        n = len(cuerpo)
        if tope and n > tope:
            print(f"{id_}: {n}/{tope} caracteres, sobra {n - tope}")
            problemas += 1
        elif tope and cuerpo != "[COMPLETAR]":
            print(f"{id_}: {n}/{tope} caracteres ({tope - n} libres)")
        for etiqueta, patron in PATRONES:
            flags = 0 if etiqueta == "mayúscula enfática" else re.IGNORECASE
            for m in re.finditer(patron, cuerpo, flags | re.M):
                frag = m.group(0).strip()
                if etiqueta == "mayúscula enfática" and frag in SIGLAS_OK:
                    continue
                print(f"{id_}: estilo, {etiqueta}: «{frag}»")
                problemas += 1
    print(f"\nPendientes [COMPLETAR]: {pendientes}")
    print("OK" if not problemas else f"{problemas} problema(s): corregir y volver a ejecutar.")
    return 1 if problemas else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))

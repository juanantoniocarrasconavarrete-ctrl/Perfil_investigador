#!/usr/bin/env python3
"""Clasifica las entradas del segundo cerebro y revisa la integridad de la base.

Salida JSON por stdout:
  entradas, cerebro  carpetas efectivamente usadas
  pendientes         lote a procesar (contenido sha256 aún no registrado)
  restantes          pendientes que quedan fuera del lote
  ya_procesados      contenido ya registrado
  omitidos           formato no admitido, vacío o duplicado, con motivo
  inconsistencias    si no está vacía, hay que detener la ejecución

Sin --entradas/--cerebro usa ./entradas y ./cerebro si existen; si no, /entradas y /cerebro.
Termina con error si no puede leer las entradas o el registro. Solo lectura.
"""
import argparse
import hashlib
import json
import os
import re
import sys

FORMATOS = {".md", ".txt", ".vtt", ".srt", ".csv", ".json", ".pdf", ".docx"}


def carpeta(indicada, nombre):
    if indicada:
        return indicada
    return nombre if os.path.isdir(nombre) else "/" + nombre


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def cargar_registro(ruta):
    if not os.path.exists(ruta):
        return []
    try:
        with open(ruta, encoding="utf-8") as f:
            entradas = json.load(f)["procesados"]
        for e in entradas:
            e["sha256"], e["nota"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        sys.exit(f"ERROR: registro ilegible o corrupto: {ruta} ({e!r})")
    return entradas


def revisar_base(cerebro, registro):
    """Enlaces rotos en INDEX.md, nombres repetidos y un sha256 en dos notas."""
    fallos = []
    notas = {}
    for raiz, dirs, nombres in os.walk(os.path.join(cerebro, "resumenes")):
        dirs.sort()
        for n in sorted(nombres):
            if n.endswith(".md"):
                notas.setdefault(n[:-3].lower(), []).append(os.path.relpath(os.path.join(raiz, n), cerebro))
    fallos += [f"nombre de nota repetido: {', '.join(r)}" for r in notas.values() if len(r) > 1]

    indice = os.path.join(cerebro, "INDEX.md")
    if os.path.exists(indice):
        try:
            with open(indice, encoding="utf-8") as f:
                texto = f.read()
        except (OSError, UnicodeError) as e:
            sys.exit(f"ERROR: no se puede leer {indice} ({e!r})")
        for enlace in re.findall(r"\[\[([^\]|#]+)", texto):
            if enlace.strip().lower() not in notas:
                fallos.append(f"INDEX.md enlaza una nota inexistente: [[{enlace.strip()}]]")

    por_hash = {}
    for e in registro:
        por_hash.setdefault(e["sha256"], set()).add(e["nota"])
    fallos += [f"mismo sha256 en varias notas: {', '.join(sorted(n))}" for n in por_hash.values() if len(n) > 1]
    return fallos


def clasificar(entradas, registro, limite):
    hechos = {e["sha256"]: e["nota"] for e in registro}
    res = {"pendientes": [], "restantes": 0, "ya_procesados": [], "omitidos": []}
    vistos = {}

    def fallar(e):
        sys.exit(f"ERROR de lectura: {e}")

    for raiz, dirs, nombres in os.walk(entradas, onerror=fallar):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for nombre in sorted(nombres):
            if nombre.startswith("."):
                continue
            ruta = os.path.join(raiz, nombre)
            rel = os.path.relpath(ruta, entradas)
            ext = os.path.splitext(nombre)[1].lower()
            if ext not in FORMATOS:
                res["omitidos"].append({"archivo": rel, "motivo": f"formato no admitido ({ext or 'sin extensión'})"})
                continue
            try:
                if os.path.getsize(ruta) == 0:
                    res["omitidos"].append({"archivo": rel, "motivo": "archivo vacío"})
                    continue
                digest = sha256(ruta)
            except OSError as e:
                fallar(e)
            if digest in hechos:
                res["ya_procesados"].append({"archivo": rel, "nota": hechos[digest]})
            elif digest in vistos:
                res["omitidos"].append({"archivo": rel, "motivo": f"contenido idéntico a {vistos[digest]}"})
            else:
                vistos[digest] = rel
                res["pendientes"].append({"archivo": rel, "sha256": digest})

    res["restantes"] = max(0, len(res["pendientes"]) - limite)
    res["pendientes"] = res["pendientes"][:limite]
    return res


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--entradas")
    p.add_argument("--cerebro")
    p.add_argument("--limite", type=int, default=10)
    a = p.parse_args()
    if a.limite < 1:
        p.error("--limite debe ser 1 o más")

    entradas, cerebro = carpeta(a.entradas, "entradas"), carpeta(a.cerebro, "cerebro")
    if not os.path.isdir(entradas):
        sys.exit(f"ERROR: no existe la carpeta de entradas: {entradas}")

    registro = cargar_registro(os.path.join(cerebro, ".procesados.json"))
    res = {"entradas": entradas, "cerebro": cerebro}
    res.update(clasificar(entradas, registro, a.limite))
    res["inconsistencias"] = revisar_base(cerebro, registro)
    json.dump(res, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()

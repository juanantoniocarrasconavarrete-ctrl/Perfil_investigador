#!/usr/bin/env python3
"""Genera los seis HTML de un caso pedagógico (formato Duoc UC) desde un JSON.

Uso: python3 generar.py ejemplo/caso_ejemplo.json [--salida salida]
"""
import argparse
import base64
import html
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent
NIVELES = [("s", "Sin evidencia"), ("i", "Inicial"), ("b", "Básico"), ("c", "Competente"), ("a", "Avanzado")]
e = lambda t: html.escape(str(t), quote=True)


# ---------------------------------------------------------------- validación
def validar(c):
    faltan = [k for k in ("id", "titulo", "asignatura", "forma", "minutos", "modalidad", "objetivo", "tema", "contexto",
                          "desafio", "datos", "figuras", "alternativas", "preguntas", "metodo", "facilitacion",
                          "errores", "conclusion_docente", "referencias") if k not in c]
    if faltan:
        sys.exit("Faltan campos: " + ", ".join(faltan))
    errores = []
    if not all(ch.isalnum() or ch in "-_" for ch in c["id"]):
        errores.append("id: solo letras, números, guion y guion bajo")
    total = sum(p["puntos"] for p in c["preguntas"])
    if total != 100:
        errores.append(f"los puntos suman {total}, deben sumar 100")
    if not 1 <= c.get("exigencia", 70) <= 99:
        errores.append("exigencia debe estar entre 1 y 99")
    minutos = sum(f[0] for f in c["facilitacion"])
    if minutos != c["minutos"]:
        errores.append(f"la facilitación suma {minutos} min y el caso declara {c['minutos']}")
    if not 2 <= len(c["figuras"]) <= 4:
        errores.append("se requieren entre 2 y 4 figuras")
    if errores:
        sys.exit("Caso inválido:\n- " + "\n- ".join(errores))


# ---------------------------------------------------------------- bloques y figuras
def tabla(cabeza, filas):
    th = "".join(f'<th scope="col">{e(h)}</th>' for h in cabeza)
    tr = "".join("<tr>" + "".join(f"<td>{e(x)}</td>" for x in f) + "</tr>" for f in filas)
    return f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def lista(items, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{e(i)}</li>" for i in items) + f"</{tag}>"


def bloques(bs):
    salida = []
    for b in bs:
        if "p" in b:
            salida.append(f"<p>{e(b['p'])}</p>")
        elif "lista" in b:
            salida.append(lista(b["lista"]))
        elif "tabla" in b:
            salida.append(tabla(b["tabla"]["cabeza"], b["tabla"]["filas"]))
        else:
            sys.exit(f"Bloque desconocido: {b}")
    return "".join(salida)


def rect(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#EEEEEE" stroke="#1A1A1A"/>'


def texto(x, y, par):
    t, s = par
    return (f'<text x="{x}" y="{y}" font-weight="700">{e(t)}</text><text x="{x}" y="{y + 15}">{e(s)}</text>')


def figura(n, f):
    """Tipos: flujo (pasos verticales), linea (hitos), cuadrantes. Textos cortos (hasta 24 caracteres)."""
    tipo, items = f["tipo"], f["items"]
    for par in items:
        if max(len(x) for x in par) > 26:
            print(f"AVISO figura {n}: texto largo, puede salirse: {par}")
    cuerpo = ""
    if tipo == "flujo":
        for i, par in enumerate(items):
            y = 6 + i * 58
            cuerpo += rect(70, y, 220, 42) + texto(180, y + 17, par)
            if i < len(items) - 1:
                cuerpo += f'<path d="M180 {y + 42}v16" stroke="#666666" stroke-width="2"/>'
        alto = len(items) * 58
    elif tipo == "linea":
        paso = 270 / max(len(items) - 1, 1)
        cuerpo = '<path d="M45 30H315" stroke="#666666" stroke-width="2"/>'
        for i, par in enumerate(items):
            x = 45 + i * paso
            cuerpo += f'<circle cx="{x:.0f}" cy="30" r="9" fill="#FFB800" stroke="#1A1A1A"/>' + texto(f"{x:.0f}", 58, par)
        alto = 82
    elif tipo == "cuadrantes":
        for i, par in enumerate(items):
            x, y = 4 + (i % 2) * 180, 4 + (i // 2) * 74
            cuerpo += rect(x, y, 172, 66) + texto(x + 86, y + 28, par)
        alto = ((len(items) + 1) // 2) * 74
    else:
        sys.exit(f"Tipo de figura desconocido: {tipo}")
    desc = "; ".join(": ".join(p) for p in items)
    return (f'<figure><svg viewBox="0 0 360 {alto}" role="img" aria-labelledby="t{n} d{n}" font-family="Calibri,Arial,sans-serif" '
            f'font-size="12" text-anchor="middle" fill="#1A1A1A"><title id="t{n}">{e(f["titulo"])}</title>'
            f'<desc id="d{n}">{e(desc)}</desc>{cuerpo}</svg><figcaption>Figura {n}. {e(f["titulo"])}</figcaption></figure>')


# ---------------------------------------------------------------- documento Duoc UC
def documento(c, cfg, logo, tipo, apartados, conclusion, alumnos=False, anexo="", script="", numeros=None):
    """apartados: lista de (título, html). Devuelve (html, títulos del índice)."""
    numeros = numeros or {}
    indice = [("introduccion", "1. Introducción", False), ("desarrollo", "2. Desarrollo", False)]
    des = ""
    for k, (titulo, cuerpo) in enumerate(apartados, 1):
        indice.append((f"s{k}", f"2.{k} {titulo}", True))
        des += f'<section id="s{k}"><h3>2.{k} {e(titulo)}</h3>{cuerpo}</section>'
    indice += [("conclusion-cap", "3. Conclusión", False), ("referencias", "4. Referencias", False)]
    if anexo:
        indice.append(("anexo", "Anexo A. Rúbrica y nota", False))
    lis = "".join(f'<li class="{"sub" if sub else ""}"><a href="#{i}">{e(t)}</a><span>{numeros.get(t, "")}</span></li>'
                  for i, t, sub in indice)
    marca = (f'<img class="logo" src="data:image/jpeg;base64,{logo["b64"]}" alt="Duoc UC">' if logo
             else '<div style="align-self:flex-start;color:#666666">[Logo oficial Duoc UC]</div>')
    fecha = cfg.get("fecha") or "Fecha: ______"
    comunes = f'<div>Docente: {e(cfg.get("docente", "______"))}</div><div>{e(c["asignatura"])}</div>'
    if script:
        datos = f'<div id="p-alumnos"></div>{comunes}<div id="p-fecha"></div>'
    else:
        datos = ("<div>Alumno(s): ______</div>" if alumnos else "") + comunes + f"<div>{e(fecha)}</div>"
    confidencial = '<p class="aviso"><strong>CONFIDENCIAL. Solo docente.</strong></p>' if "Confidencial" in tipo else ""
    ficha = f'{c["asignatura"]} · Caso {c["id"]} · {c["forma"]} · {c["minutos"]} minutos · {c["modalidad"]}'
    cuerpo = f"""<div class="portada">{marca}<h1>{e(c["titulo"].rstrip("."))}</h1><div class="linea"></div><div class="tipo">{e(tipo)}</div><div class="datos">{datos}</div></div>
<nav class="indice" aria-label="Índice"><h2>Índice</h2><ol>{lis}</ol></nav>
<section id="introduccion"><h2>1. Introducción</h2>{confidencial}<p class="meta">{e(ficha)}</p><p><strong>Objetivo:</strong> {e(c["objetivo"])}</p><p>Tema: {e(c["tema"])}. Contexto: {e(c["contexto"])}. El documento se organiza en introducción, desarrollo, conclusión y referencias.</p></section>
<div id="desarrollo" class="cap-nueva"><h2>2. Desarrollo</h2>{des}</div>
<section id="conclusion-cap"><h2>3. Conclusión</h2>{conclusion}</section>
<section id="referencias"><h2>4. Referencias</h2>{"".join(f"<p>{e(r)}</p>" for r in c["referencias"])}</section>
{f'<section id="anexo" class="cap-nueva"><h2>Anexo A. Rúbrica y nota</h2>{anexo}</section>' if anexo else ""}"""
    abrir = ("addEventListener('beforeprint',()=>document.querySelectorAll('details').forEach(d=>{d.dataset.was=d.open?'1':'';d.open=true}));"
             "addEventListener('afterprint',()=>document.querySelectorAll('details').forEach(d=>d.open=!!d.dataset.was));\n")
    css = (BASE / "plantillas/estilo.css").read_text(encoding="utf-8")
    pagina = (f'<!DOCTYPE html>\n<html lang="es-CL"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
              f'<title>{e(tipo)} · {e(c["titulo"])}</title><style>{css}</style></head><body><main>\n{cuerpo}\n</main><script>\n{abrir}{script}</script></body></html>\n')
    return pagina, [t for _, t, _ in indice]


# ---------------------------------------------------------------- los seis productos
def productos(c, cfg, logo):
    figs = "".join(figura(n, f) for n, f in enumerate(c["figuras"], 1))
    preguntas = lista([p["pregunta"] for p in c["preguntas"]], "ol")
    criterios = tabla(["Criterio", "Qué se evalúa", "Puntos"],
                      [(f"C{i} (P{i})", p["criterio"], p["puntos"]) for i, p in enumerate(c["preguntas"], 1)])
    alternativas = "".join(f'<details><summary>{e(a["titulo"])}</summary><p>{e(a["accion"])}</p><p><strong>Consecuencia observable:</strong> {e(a["consecuencia"])}</p></details>'
                           for a in c["alternativas"])
    desafio = "".join(f"<p>{e(p)}</p>" for p in c["desafio"]) + figs
    caso = [("Desafío", desafio), ("Lo que sabe tu equipo", lista(c["datos"])),
            *([("Elección y consecuencia", "<p>Explora las rutas. Cada una tiene beneficios y costos.</p>" + alternativas)] if alternativas else []),
            ("Qué debes entregar", preguntas + criterios)]
    metodo = [(m["titulo"], lista(m["pasos"], "ol") + f'<p class="aviso"><strong>Ejemplo en otro contexto:</strong> {e(m["ejemplo"])}</p>')
              for m in c["metodo"]]
    resueltas = [(f"P{i}. {p['criterio']} ({p['puntos']} puntos)", f"<p><strong>{e(p['pregunta'])}</strong></p>" + bloques(p["solucion"]))
                 for i, p in enumerate(c["preguntas"], 1)]
    guia_doc = [("Facilitación", tabla(["Min", "Etapa", "Pregunta detonante"], c["facilitacion"])),
                ("Errores frecuentes", lista(c["errores"])),
                ("Matriz de tributación", criterios),
                ("Niveles de referencia", tabla(["Pregunta", "Básico", "Avanzado"],
                                                [(f"P{i}", p["basico"], p["avanzado"]) for i, p in enumerate(c["preguntas"], 1)]))]
    ilustrada = [("El caso en imágenes", desafio), ("Cómo resolverlo", "<p>Sigue los pasos en orden.</p>")] + metodo
    sin_respuesta = "<p>El caso no trae la respuesta: tu equipo la construye con evidencia y declara cómo la validará.</p>"
    resuelta = f"<p>{e(c['conclusion_docente'])}</p>"

    # Hoja de respuesta
    def campo(i, etiqueta, area=False):
        control = f'<textarea id="{i}" data-f></textarea>' if area else f'<input id="{i}" data-f>'
        return f'<label for="{i}">{e(etiqueta)}</label>{control}<div class="print" data-p="{i}"></div>'

    respuestas = ('<p class="meta">Tus datos quedan en este equipo y no se envían a ningún servidor.</p>'
                  + campo("nombres", "Nombre del estudiante (o integrantes, separados por coma)") + campo("seccion", "Sección")
                  + campo("fecha", "Fecha") + campo("rut", "RUT (opcional)")
                  + "".join(campo(f"P{i}", f"P{i}. {p['pregunta']}", True) for i, p in enumerate(c["preguntas"], 1))
                  + campo("conclusion", "Conclusión: ¿qué respuesta das al objetivo y con qué evidencia?", True)
                  + '<p><button id="pdf">Descargar PDF</button><button id="exp">Exportar respuestas (JSON)</button><label class="btn" for="imp">Importar JSON</label>'
                  + '<input id="imp" type="file" accept=".json,application/json" class="noprint"><button id="del">Limpiar todo</button></p><p id="msg" role="status" class="meta"></p>')
    filas = ""
    for i, p in enumerate(c["preguntas"], 1):
        k = f"C{i}"
        opciones = "".join(f'<label><input type="radio" name="{k}" value="{v}">{n}</label>' for v, n in NIVELES)
        filas += (f'<tr><td><strong>{k}. {e(p["criterio"])}</strong> ({p["puntos"]} pts)<br>{e(p["descriptor"])}</td>'
                  f'<td class="niv">{opciones}<div data-niv="{k}"></div></td><td data-pt="{k}">—</td>'
                  f'<td><label for="o{k}" class="meta">Retroalimentación {k}</label><textarea id="o{k}" data-e></textarea><div class="print" data-p="o{k}"></div></td></tr>')
    ex = c.get("exigencia", 70)
    rubrica = f"""<details><summary>Sección docente: rúbrica y nota</summary><p class="aviso">Esta sección plegada no es un control de seguridad. La nota oficial es la que registra el docente en su propia copia, después de importar el JSON.</p>
<label for="ex">Exigencia para nota 4,0 (%)</label><input id="ex" type="number" min="1" max="99" value="{ex}" data-e><div class="print" data-p="ex"></div>
<div class="tw"><table><thead><tr><th scope="col">Criterio</th><th scope="col">Nivel</th><th scope="col">Puntos</th><th scope="col">Observación</th></tr></thead><tbody>{filas}</tbody></table></div>
<label for="oG">Retroalimentación global</label><textarea id="oG" data-e></textarea><div class="print" data-p="oG"></div><div id="res" role="status"></div></details>"""
    intro = (f"Objetivo: {c['objetivo']} Tema: {c['tema']}. Contexto: {c['contexto']}. "
             "El documento se organiza en introducción, desarrollo, conclusión y referencias.")
    constantes = {"ID": c["id"], "PTS": {f"C{i}": p["puntos"] for i, p in enumerate(c["preguntas"], 1)},
                  "LOGO": logo, "TITULO": c["titulo"], "DOCENTE": cfg.get("docente", "______"),
                  "ASIGNATURA": c["asignatura"], "INTRO": intro, "REF": "\n".join(c["referencias"])}
    # "</" se escapa para que ningún texto del caso cierre la etiqueta <script>
    script = "".join(f"const {k}={json.dumps(v, ensure_ascii=False)};\n" for k, v in constantes.items()).replace("</", "<\\/")
    script += (BASE / "plantillas/hoja.js").read_text(encoding="utf-8")

    return {
        "caso_estudiante": dict(tipo="Caso para el estudiante", apartados=caso, conclusion=sin_respuesta, alumnos=True),
        "guia_docente": dict(tipo="Guía docente · Confidencial", apartados=guia_doc, conclusion=resuelta),
        "hoja_respuesta_rubrica": dict(tipo="Hoja de respuesta", apartados=[("Respuestas", respuestas)],
                                       conclusion="<p>Escribe tu conclusión en el último campo de respuestas.</p>", anexo=rubrica, script=script),
        "caso_resuelto_docente": dict(tipo="Caso resuelto · Confidencial", apartados=[("El caso en imágenes", figs)] + resueltas, conclusion=resuelta),
        "guia_ilustrada_estudiante": dict(tipo="Guía ilustrada", apartados=ilustrada,
                                          conclusion="<p>Resolver el caso es decidir con criterios explícitos y comprobar el supuesto más riesgoso.</p>", alumnos=True),
        "guia_ilustrada_con_solucion": dict(tipo="Guía ilustrada con solución", apartados=ilustrada + resueltas, conclusion=resuelta, alumnos=True),
    }


def revisar_filtraciones(c, paginas):
    """El material previo a la entrega no puede contener textos de la solución."""
    secretos = [c["conclusion_docente"]]
    for p in c["preguntas"]:
        for b in p["solucion"]:
            secretos += [b["p"]] if "p" in b else b.get("lista", [])
            secretos += [x for f in b.get("tabla", {}).get("filas", []) for x in f]
    secretos = [str(s) for s in secretos if len(str(s)) >= 30]
    for nombre in ("caso_estudiante", "guia_ilustrada_estudiante", "hoja_respuesta_rubrica"):
        fugas = [s for s in secretos if e(s) in paginas[nombre] or s in paginas[nombre]]
        if fugas:
            sys.exit(f"FILTRACIÓN de la solución en {nombre}: {fugas[0][:80]}")


def paginar(ruta, titulos):
    """Número de página de cada entrada del índice. Requiere Node + Playwright y pdftotext."""
    if not (shutil.which("node") and shutil.which("pdftotext")):
        return None
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();"
          "await p.goto(require('url').pathToFileURL(process.argv[2]).href);await p.pdf({path:process.argv[3],preferCSSPageSize:true});await b.close()})();")
    with tempfile.TemporaryDirectory() as tmp:
        script, pdf = Path(tmp) / "r.js", Path(tmp) / "d.pdf"
        script.write_text(js, encoding="utf-8")
        npm = shutil.which("npm")
        env = dict(os.environ)
        if npm:
            raiz = subprocess.run([npm, "root", "-g"], capture_output=True, text=True).stdout.strip()
            env["NODE_PATH"] = os.pathsep.join(filter(None, [env.get("NODE_PATH"), raiz]))
        if subprocess.run(["node", str(script), str(ruta.resolve()), str(pdf)], env=env, capture_output=True).returncode:
            return None
        out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, encoding="utf-8")
        hojas = out.stdout.split("\f")
    junto = lambda s: " ".join(s.split())
    nums = {}
    for t in titulos:
        for i, hoja in enumerate(hojas[2:], 3):
            if any(junto(l).startswith(junto(t)[:28]) for l in hoja.splitlines()):
                nums[t] = i
                break
    return nums


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("caso", type=Path)
    ap.add_argument("--salida", type=Path, default=BASE / "salida")
    args = ap.parse_args()
    c = json.loads(args.caso.read_text(encoding="utf-8"))
    validar(c)
    ruta_cfg = BASE / "config.json"
    cfg = json.loads(ruta_cfg.read_text(encoding="utf-8")) if ruta_cfg.exists() else {}
    logo, ruta_logo = None, BASE / "plantillas/logo.jpg"
    if ruta_logo.exists():
        datos = ruta_logo.read_bytes()
        i = 2  # dimensiones desde el marcador SOF del JPEG
        while datos[i + 1] not in (0xC0, 0xC1, 0xC2):
            i += 2 + int.from_bytes(datos[i + 2:i + 4], "big")
        logo = {"b64": base64.b64encode(datos).decode(), "h": int.from_bytes(datos[i + 5:i + 7], "big"),
                "w": int.from_bytes(datos[i + 7:i + 9], "big")}

    plan = productos(c, cfg, logo)
    paginas = {n: documento(c, cfg, logo, **k) for n, k in plan.items()}
    revisar_filtraciones(c, {n: p[0] for n, p in paginas.items()})
    destino = args.salida / c["id"]
    destino.mkdir(parents=True, exist_ok=True)
    sin_numeros = False
    for nombre, (pagina, titulos) in paginas.items():
        ruta = destino / f"{nombre}.html"
        ruta.write_text(pagina, encoding="utf-8")
        if nombre == "hoja_respuesta_rubrica":
            continue  # el PDF que descarga el alumno calcula su propio índice
        nums = paginar(ruta, titulos)
        if nums is None:
            sin_numeros = True
        else:
            ruta.write_text(documento(c, cfg, logo, numeros=nums, **plan[nombre])[0], encoding="utf-8")
    print(f"6 archivos en {destino}")
    if not logo:
        print("AVISO: sin plantillas/logo.jpg; las portadas dejan el espacio rotulado.")
    if sin_numeros:
        print("AVISO: índice sin números de página (faltan Node+Playwright o pdftotext).")


if __name__ == "__main__":
    main()

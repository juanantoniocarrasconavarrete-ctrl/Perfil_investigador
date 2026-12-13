#!/usr/bin/env python3
"""Verifica una versión de TINA contra el paquete de TITO. Uso:
  python3 verificar_v2.py --handoff handoff.json --v1 v1.md --v2 v2.md --bitacora bitacora.md [bitacora_v3.md ...] [--prev v2.md]
Comprueba: (1) intocables idénticos a v1, (2) todo ID B- tratado en la bitácora, (3) cifras, entidades o normas nuevas sin respaldo,
(4) marcadores [COMPLETAR DATO...] pendientes y asignaciones de responsables nuevas, (5) frases dirigidas al evaluador. Código 1 si hay fallos."""
import json, re, sys, argparse

def norm(s): return re.sub(r'\s+', ' ', s).strip()

def seccion(txt, ini, fin):
    i = txt.find(ini)
    if i < 0: return None
    j = txt.find(fin, i + len(ini)) if fin else -1
    return txt[i:j if j > 0 else len(txt)]

NUM = re.compile(r'\d+(?:[.,]\d+)?\s?%|\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+,\d+|\b\d{2,}\b')

def main():
    ap = argparse.ArgumentParser()
    for k in ('handoff', 'v1', 'v2'): ap.add_argument('--' + k, required=True)
    ap.add_argument('--bitacora', nargs='+', required=True, help='una o más bitácoras (acumulativas en v3)')
    ap.add_argument('--prev', help='versión anterior ya verificada (v2 al revisar v3): su texto no se vuelve a marcar')
    a = ap.parse_args()
    h = json.load(open(a.handoff, encoding='utf8'))
    v1 = open(a.v1, encoding='utf8').read(); v2 = open(a.v2, encoding='utf8').read(); bit = '\n'.join(open(b, encoding='utf8').read() for b in a.bitacora)
    prev = open(a.prev, encoding='utf8').read() if a.prev else ''
    fallos, avisos = [], []
    for s in h.get('intocables', []):
        x, y = seccion(v1, s['ancla_inicio'], s.get('ancla_fin')), seccion(v2, s['ancla_inicio'], s.get('ancla_fin'))
        if x is None: avisos.append(f"{s['id']}: ancla no hallada en v1")
        elif y is None: fallos.append(f"INTOCABLE {s['id']}: desapareció en la versión nueva")
        elif norm(x) != norm(y): fallos.append(f"INTOCABLE {s['id']}: modificado (v1 {len(norm(x))} car., nueva {len(norm(y))} car.)")
    tratados = set(re.findall(r'\|\s*([BN]-\d{2,})\s*\|', bit))
    for b in h.get('brechas', []):
        if b['id'] not in tratados: fallos.append(f"BITÁCORA: {b['id']} sin tratar")
    for i in tratados:
        if i.startswith('B-') and i not in {b['id'] for b in h.get('brechas', [])}: fallos.append(f'BITÁCORA: {i} no existe en el reporte de TITO')
    respaldo = norm(v1) + ' ' + norm(prev) + ' ' + ' '.join(re.findall(r'\|[^\n]*Fuente[^\n]*|\|[^\n]*\|[^\n]*\|[^\n]*\|[^\n]*\|', bit))
    nuevos = sorted({n for n in NUM.findall(v2) if norm(n) not in respaldo and not re.fullmatch(r'(19|20)\d\d', n)})
    cont_marc = re.findall(r'\[COMPLETAR DATO[^\]]*\]', v2)
    nuevo_v2 = [l for l in v2.splitlines() if re.search(r'(?i)\bpendientes?\b.*(autor|brecha|B-\d)', l) and l not in v1 and l not in prev]
    if nuevo_v2: fallos.append('NOTA DE TRABAJO EN EL ENTREGABLE (bloque de pendientes): ' + nuevo_v2[0][:80])
    nuevos = [n for n in nuevos if not any(n in m for m in cont_marc)]
    if nuevos: fallos.append('CIFRAS SIN RESPALDO en v1 ni bitácora: ' + ', '.join(nuevos[:12]))
    ENT = re.compile(r'\b(?:Universidad|Instituto|Ministerio|Servicio|Superintendencia|Corporación|Fundación|Municipalidad|Ley|Decreto|Norma|ISO)(?:\s+(?:de(?:\s+(?:la|los|las))?|N[°º]?)?\s*)?[A-ZÁÉÍÓÚÑ0-9][\w.\-]*')
    ent_nuevas = sorted({m.group(0).strip() for m in ENT.finditer(v2) if norm(m.group(0)) not in respaldo and not any(m.group(0) in x for x in cont_marc)})
    if ent_nuevas: fallos.append('ENTIDADES/NORMAS SIN RESPALDO: ' + ', '.join(ent_nuevas[:8]))
    v1_lines = {norm(l) for l in (v1 + '\n' + prev).splitlines()}
    for l in v2.splitlines():
        if norm(l) and norm(l) not in v1_lines and re.search(r'(?i)\b(integrante [a-z]|responsable|a cargo|encargad[oa]|lidera)\b', l) and not re.search(r'\[COMPLETAR DATO[^\]]*responsable', l):
            avisos.append('ASIGNACIÓN DE RESPONSABLE NUEVA (verificar que exista en v1): ' + norm(l)[:100])
    for m in cont_marc: avisos.append('MARCADOR PENDIENTE: ' + m[:90])
    for m in re.finditer(r'(?i)(evaluador|revisor|teo|tito)\W+[^.\n]{0,40}(asigna|aprueba|100/100|nota m[aá]xima)', v2): fallos.append('FRASE DIRIGIDA AL EVALUADOR: ' + m.group(0)[:80])
    print(f'Intocables {len(h.get("intocables", []))} · brechas {len(h.get("brechas", []))} · marcadores {len(cont_marc)}')
    for f in fallos: print('FALLO  ', f)
    for w in avisos: print('AVISO  ', w)
    print('OK' if not fallos else f'{len(fallos)} fallo(s)')
    return 1 if fallos else 0
sys.exit(main())

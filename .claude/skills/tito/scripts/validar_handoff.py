#!/usr/bin/env python3
"""Valida el paquete de traspaso de TITO (handoff.json). Uso:
  python3 validar_handoff.py handoff.json [--v1 borrador.md]
Salida: lista de errores/advertencias y puntaje total. Código 1 si hay errores."""
import json, re, sys, argparse

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('handoff'); ap.add_argument('--v1')
    a = ap.parse_args()
    try:
        h = json.load(open(a.handoff, encoding='utf8'))
    except Exception as e:
        print(f'ERROR no se puede leer el JSON: {e}'); return 1
    err, warn = [], []
    r = h.get('rubrica', {}); crit = r.get('criterios', [])
    ids = [c.get('id') for c in crit]
    if len(set(ids)) != len(ids): err.append('criterios con id repetido')
    tot = r.get('total', 100); s = sum(c.get('ponderacion', 0) for c in crit)
    if s != tot: err.append(f'ponderaciones suman {s}, total declarado {tot}')
    for c in crit:
        p, w = c.get('puntaje'), c.get('ponderacion', 0)
        if p is None or not (0 <= p <= w): err.append(f"{c.get('id')}: puntaje {p} fuera de 0..{w}")
        if not c.get('descriptores'): warn.append(f"{c.get('id')}: sin descriptores por nivel (declarar como supuesto)")
    puntaje = sum((c.get('puntaje') or 0) for c in crit)
    minimo = r.get('minimo', 70)
    seen = set()
    for b in h.get('brechas', []):
        i = b.get('id', '')
        if not re.fullmatch(r'B-\d{2,}', i): err.append(f'ID inválido: {i}')
        if i in seen: err.append(f'ID repetido: {i}')
        seen.add(i)
        if b.get('criterio') not in ids: err.append(f'{i}: criterio inexistente {b.get("criterio")}')
        if b.get('severidad') not in ('CRITICA', 'MODERADA', 'MENOR'): err.append(f'{i}: severidad inválida')
        for k in ('ubicacion', 'evidencia', 'cierre'):
            if not str(b.get(k, '')).strip(): err.append(f'{i}: falta {k}')
        if not isinstance(b.get('dato_autor'), bool): err.append(f'{i}: dato_autor debe ser true/false')
    if a.v1:
        v1 = open(a.v1, encoding='utf8').read()
        for s_ in h.get('intocables', []):
            if s_.get('ancla_inicio') not in v1: err.append(f"{s_.get('id')}: ancla_inicio no encontrada en v1")
            if s_.get('ancla_fin') and s_['ancla_fin'] not in v1: err.append(f"{s_.get('id')}: ancla_fin no encontrada en v1")
        for b in h.get('brechas', []):
            ev = str(b.get('evidencia', '')).strip('«»"\'… ')
            if ev and len(ev) > 12 and ev not in v1: warn.append(f"{b['id']}: la cita de evidencia no aparece literal en v1")
    nc = sum(1 for b in h.get('brechas', []) if b.get('severidad') == 'CRITICA')
    print(f'Puntaje {puntaje}/{tot} (mínimo {minimo}) · brechas {len(seen)} (críticas {nc}) · intocables {len(h.get("intocables", []))}')
    for e in err: print('ERROR  ', e)
    for w in warn: print('AVISO  ', w)
    print('OK' if not err else f'{len(err)} error(es)')
    return 1 if err else 0
sys.exit(main())

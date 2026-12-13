#!/usr/bin/env python3
"""Valida el paquete de traspaso de TITO (handoff.json). Uso:
  python3 validar_handoff.py handoff.json [--v1 borrador.md] [--rubrica rubrica.md]
Regla anti-alucinación: toda brecha cita literalmente el descriptor de rúbrica que no se cumple
(o, si es MENOR, una exigencia explícita de las instrucciones). Con --rubrica, la cita debe aparecer
literal en el archivo de la rúbrica oficial. Lo que la rúbrica no exige va en observaciones_fuera_de_rubrica.
Salida: lista de errores/advertencias y puntaje total. Código 1 si hay errores."""
import json, re, sys, argparse

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('handoff'); ap.add_argument('--v1'); ap.add_argument('--rubrica')
    a = ap.parse_args()
    try:
        h = json.load(open(a.handoff, encoding='utf8'))
    except Exception as e:
        print(f'ERROR no se puede leer el JSON: {e}'); return 1
    err, warn = [], []
    norm = lambda s: re.sub(r'\s+', ' ', str(s)).strip().strip('«»"').lower()
    rub_txt = norm(open(a.rubrica, encoding='utf8').read()) if a.rubrica else None
    r = h.get('rubrica', {}); crit = r.get('criterios', [])
    ids = [c.get('id') for c in crit]
    if len(set(ids)) != len(ids): err.append('criterios con id repetido')
    tot = r.get('total', 100); s = sum(c.get('ponderacion', 0) for c in crit)
    if s != tot: err.append(f'ponderaciones suman {s}, total declarado {tot}')
    for c in crit:
        p, w = c.get('puntaje'), c.get('ponderacion', 0)
        if p is None or not (0 <= p <= w): err.append(f"{c.get('id')}: puntaje {p} fuera de 0..{w}")
        if not c.get('descriptores'): warn.append(f"{c.get('id')}: sin descriptores por nivel (declarar como [BRECHA], no suponer)")
        na = c.get('nivel_asignado')
        if na is not None:
            try:
                esperado = w * float(na) / 100
                if abs(esperado - (p or 0)) > 0.01: err.append(f"{c.get('id')}: puntaje {p} no coincide con nivel {na} % de {w} (= {esperado})")
            except ValueError: err.append(f"{c.get('id')}: nivel_asignado inválido {na}")
    puntaje = sum((c.get('puntaje') or 0) for c in crit)
    minimo = r.get('minimo') or 'no declarado por la rúbrica (sin umbral)'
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
        c = next((x for x in crit if x.get('id') == b.get('criterio')), {})
        cita = norm(b.get('descriptor_no_cumplido', ''))
        if b.get('severidad') == 'MENOR' and not cita:
            ex = norm(b.get('exigencia_explicita', ''))
            if not ex: err.append(f'{i}: brecha MENOR sin descriptor ni exigencia_explicita')
            elif not any(ex in norm(e) for e in h.get('exigencias_explicitas', [])): err.append(f'{i}: exigencia_explicita no figura en exigencias_explicitas')
            elif rub_txt is not None and ex not in rub_txt: err.append(f'{i}: exigencia_explicita no aparece literal en el archivo de rúbrica')
        else:
            if not cita: err.append(f'{i}: sin descriptor_no_cumplido (sin descriptor explícito no hay brecha; usar observaciones_fuera_de_rubrica)')
            else:
                niveles = {k: norm(v) for k, v in (c.get('descriptores') or {}).items()}
                hallados = [k for k, v in niveles.items() if cita in v or v in cita]
                if not hallados: err.append(f'{i}: el descriptor citado no está en los descriptores de {b.get("criterio")}')
                elif c.get('nivel_asignado') is not None and all(float(k) <= float(c['nivel_asignado']) for k in hallados if k.replace('.', '').isdigit()):
                    err.append(f'{i}: el descriptor citado no es de un nivel superior al asignado ({c["nivel_asignado"]} %)')
                if rub_txt is not None and cita not in rub_txt: err.append(f'{i}: descriptor citado no aparece literal en el archivo de rúbrica')
        if b.get('severidad') == 'CRITICA' and c.get('nivel_asignado') is not None and float(c['nivel_asignado']) > 30:
            err.append(f'{i}: CRITICA exige nivel asignado <= 30 % en {b.get("criterio")} (tiene {c["nivel_asignado"]} %); usar MODERADA')
        if not isinstance(b.get('dato_autor'), bool): err.append(f'{i}: dato_autor debe ser true/false')
    for s_ in h.get('intocables', []):
        cc = next((x for x in crit if x.get('id') == s_.get('criterio')), None)
        if cc is None: err.append(f"{s_.get('id')}: criterio inexistente {s_.get('criterio')}")
        elif cc.get('nivel_asignado') is not None and float(cc['nivel_asignado']) < 100:
            err.append(f"{s_.get('id')}: intocable exige nivel 100 % en {s_.get('criterio')} (tiene {cc['nivel_asignado']} %)")
    if a.v1:
        v1 = open(a.v1, encoding='utf8').read()
        for s_ in h.get('intocables', []):
            if s_.get('ancla_inicio') not in v1: err.append(f"{s_.get('id')}: ancla_inicio no encontrada en v1")
            if s_.get('ancla_fin') and s_['ancla_fin'] not in v1: err.append(f"{s_.get('id')}: ancla_fin no encontrada en v1")
        for b in h.get('brechas', []):
            ev = str(b.get('evidencia', '')).strip('«»"\'… ')
            if ev and len(ev) > 12 and ev not in v1: warn.append(f"{b['id']}: la cita de evidencia no aparece literal en v1")
    nc = sum(1 for b in h.get('brechas', []) if b.get('severidad') == 'CRITICA')
    for o in h.get('observaciones_fuera_de_rubrica', []): warn.append('FUERA DE RÚBRICA (sin puntaje ni bloqueo): ' + str(o)[:90])
    print(f'Puntaje {puntaje}/{tot} (mínimo {minimo}) · brechas {len(seen)} (críticas {nc}) · intocables {len(h.get("intocables", []))}')
    for e in err: print('ERROR  ', e)
    for w in warn: print('AVISO  ', w)
    print('OK' if not err else f'{len(err)} error(es)')
    return 1 if err else 0
sys.exit(main())

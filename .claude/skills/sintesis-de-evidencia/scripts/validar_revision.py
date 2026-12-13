#!/usr/bin/env python3
"""Valida el registro de una revisión de evidencia. Uso: python3 -I validar_revision.py revision.json [--md revision.md]
Código 1 si hay errores."""
import json,sys,argparse
NS={'bajo','moderado','alto','no_evaluado'}; CZ={'alta','moderada','baja','muy baja','no evaluable'}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('rev');ap.add_argument('--md');a=ap.parse_args()
    try: r=json.load(open(a.rev,encoding='utf8'))
    except Exception as x: print('ERROR no se puede leer el JSON:',x); return 1
    err=[];warn=[]
    for k in ('titulo','pregunta','protocolo_fecha','criterios','fuentes','flujo','sintesis'):
        if not r.get(k): err.append(f'falta {k}')
    cr=r.get('criterios') or {}
    if not cr.get('inclusion') or not cr.get('exclusion'): err.append('criterios de inclusión y exclusión obligatorios')
    fu=r.get('fuentes',[])
    if len(fu)<2: err.append('se requieren ≥2 fuentes de búsqueda')
    for f in fu:
        if not f.get('cadena') or not f.get('fecha_busqueda'): err.append(f"fuente «{f.get('nombre')}» sin cadena o fecha de búsqueda")
        elif r.get('protocolo_fecha') and f['fecha_busqueda']<r['protocolo_fecha']: err.append(f"fuente «{f.get('nombre')}»: búsqueda anterior a la fecha del protocolo")
    fl=r.get('flujo') or {}
    try:
        if fl['identificados']-fl['duplicados']!=fl['cribados']: err.append(f"flujo: identificados {fl['identificados']} − duplicados {fl['duplicados']} ≠ cribados {fl['cribados']}")
        if fl['cribados']-fl['excluidos_cribado']!=fl['evaluados_texto_completo']: err.append('flujo: cribados − excluidos ≠ evaluados a texto completo')
        et=sum(x['n'] for x in fl['excluidos_texto_completo'])
        if fl['evaluados_texto_completo']-et!=fl['incluidos']: err.append(f"flujo: evaluados {fl['evaluados_texto_completo']} − excluidos a texto completo {et} ≠ incluidos {fl['incluidos']}")
        for x in fl['excluidos_texto_completo']:
            if x['motivo'] not in cr.get('exclusion',[]): err.append(f"motivo de exclusión «{x['motivo']}» no figura en los criterios del protocolo")
    except (KeyError,TypeError) as x: err.append(f'flujo incompleto o mal formado: falta {x}')
    inc=r.get('estudios_incluidos',[])
    if fl.get('incluidos') is not None and len(inc)!=fl['incluidos']: err.append(f"estudios_incluidos ({len(inc)}) ≠ flujo.incluidos ({fl['incluidos']})")
    for e in inc:
        for k in ('referencia','diseno','hallazgo_principal'):
            if not e.get(k): err.append(f"{e.get('id')}: falta {k}")
        rs=e.get('riesgo_sesgo') or {}
        if rs.get('nivel') not in NS: err.append(f"{e.get('id')}: riesgo_sesgo.nivel inválido")
        elif not rs.get('razon'): err.append(f"{e.get('id')}: riesgo de sesgo sin razón")
    s=r.get('sintesis') or {}
    if s.get('certeza') not in CZ: err.append('síntesis: certeza inválida')
    if not s.get('conclusion'): err.append('síntesis sin conclusión')
    if not s.get('limitaciones'): err.append('síntesis sin limitaciones')
    if not inc and s.get('certeza')!='no evaluable': err.append('sin estudios incluidos: la certeza debe ser «no evaluable»')
    if inc and s.get('certeza')=='alta' and sum(1 for e in inc if (e.get('riesgo_sesgo') or {}).get('nivel')=='alto')*2>len(inc): err.append('certeza «alta» incompatible con mayoría de estudios de riesgo de sesgo alto')
    if len(inc)==1 and s.get('certeza') in ('alta','moderada'): warn.append('un único estudio incluido: revisar la certeza declarada')
    if r.get('brechas_datos'): warn.append(f"[BRECHA] {len(r['brechas_datos'])} dato(s) pendiente(s) declarado(s)")
    for x in err: print('ERROR  ',x)
    for x in warn: print('AVISO  ',x)
    if a.md and not err:
        L=[f"# {r['titulo']}",f"**Pregunta:** {r['pregunta']} · Protocolo: {r['protocolo_fecha']}","","## Flujo de selección",f"Identificados {fl['identificados']} → sin duplicados {fl['cribados']} → texto completo {fl['evaluados_texto_completo']} → incluidos {fl['incluidos']}","","## Estudios incluidos"]
        L+=[f"- {e['id']} {e['referencia']} · {e['diseno']} · {e['hallazgo_principal']} · sesgo {e['riesgo_sesgo']['nivel']} ({e['riesgo_sesgo']['razon']})" for e in inc]
        L+=["",f"## Síntesis ({s.get('tipo','—')}) · certeza {s['certeza']}",s['conclusion'],"Limitaciones: "+"; ".join(s['limitaciones']),"","## [BRECHA] Pendientes"]+[f"- {b}" for b in r.get('brechas_datos',[])]
        open(a.md,'w',encoding='utf8').write('\n'.join(L)); print('revisión escrita')
    print('OK' if not err else f'{len(err)} error(es)'); return 1 if err else 0
sys.exit(main())

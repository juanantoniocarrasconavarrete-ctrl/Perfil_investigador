#!/usr/bin/env python3
"""Valida el diseño de un estudio (estudio.json) y lo exporta como ficha.
Uso: python3 -I validar_estudio.py estudio.json [--md ficha.md]   Código 1 si hay errores."""
import json,sys,argparse,re
DISENOS={'experimental','cuasi-experimental','pre-post','series-temporales','caso','descriptivo','correlacional'}
CAUSALES={'experimental','cuasi-experimental','series-temporales'}
AMEN=['seleccion','historia','maduracion','atricion','instrumentacion','regresion_media']
AFIRM={'descriptiva','asociativa','causal'}
ROLES={'independiente','dependiente','confusora','moderadora','mediadora'}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('estudio');ap.add_argument('--md');a=ap.parse_args()
    try: e=json.load(open(a.estudio,encoding='utf8'))
    except Exception as x: print('ERROR no se puede leer el JSON:',x); return 1
    err=[];warn=[]
    for k in ('titulo','pregunta','tipo_afirmacion','hipotesis','variables','diseno','muestra','amenazas','plan_analisis','etica'):
        if not e.get(k): err.append(f'falta {k}')
    af=e.get('tipo_afirmacion'); d=(e.get('diseno') or {}).get('tipo')
    if af and af not in AFIRM: err.append(f'tipo_afirmacion inválido: {af}')
    if d and d not in DISENOS: err.append(f'diseño inválido: {d}')
    if not (e.get('diseno') or {}).get('justificacion'): err.append('diseño sin justificación')
    gc=e.get('grupo_comparacion') or {}
    if af=='causal':
        if d not in CAUSALES: err.append(f'afirmación causal no sostenida por diseño «{d}»: rebajar a asociativa/descriptiva o cambiar diseño')
        if not gc.get('existe'): err.append('afirmación causal sin grupo de comparación')
        if d=='cuasi-experimental' and not gc.get('emparejamiento'): err.append('cuasi-experimental sin emparejamiento o ajuste declarado')
        if not any(v.get('rol')=='confusora' for v in e.get('variables',[])): err.append('afirmación causal sin variables confusoras declaradas')
    vid={v.get('id') for v in e.get('variables',[])}
    for v in e.get('variables',[]):
        if v.get('rol') not in ROLES: err.append(f"{v.get('id')}: rol inválido")
        for k in ('operacionalizacion','instrumento','momento'):
            if not v.get(k): err.append(f"{v.get('id')}: falta {k}")
    if not any(v.get('rol')=='dependiente' for v in e.get('variables',[])): err.append('sin variable dependiente')
    aid={p.get('id') for p in e.get('plan_analisis',[])}
    for h in e.get('hipotesis',[]):
        if h.get('variable_dependiente') not in vid: err.append(f"{h.get('id')}: variable_dependiente inexistente")
        if h.get('analisis') not in aid: err.append(f"{h.get('id')}: sin técnica de análisis en plan_analisis")
        if re.search(r'\b(mejor[ao]?|impacto|influye)\b',h.get('texto','').lower()) and not re.search(r'(mayor|menor|más|menos|diferencia|\d)',h.get('texto','').lower()): warn.append(f"{h.get('id')}: hipótesis sin dirección o magnitud explícita (falsabilidad)")
    for p in e.get('plan_analisis',[]):
        if not p.get('tecnica'): err.append(f"{p.get('id')}: falta técnica")
        if af=='causal' and not p.get('confusoras'): err.append(f"{p.get('id')}: análisis causal sin control de confusoras")
        for c in p.get('confusoras',[]):
            if c not in vid: err.append(f"{p.get('id')}: confusora {c} no declarada en variables")
    tip={am.get('tipo'):am for am in e.get('amenazas',[])}
    for t in AMEN:
        am=tip.get(t)
        if not am: err.append(f'amenaza «{t}» no tratada (dar control o no_aplica con razón)')
        elif not (am.get('control') or am.get('no_aplica')): err.append(f'amenaza «{t}» sin control ni razón de no aplicar')
    m=e.get('muestra') or {}
    if m.get('n') is None:
        if not any(re.search(r'muestra|potencia|tamaño',b.lower()) for b in e.get('brechas_datos',[])): err.append('muestra.n ausente sin [BRECHA] declarada en brechas_datos')
        else: warn.append('muestra.n no entregado: queda como [BRECHA]; no se calcula potencia sin insumos')
    elif not isinstance(m['n'],int) or m['n']<=0: err.append('muestra.n debe ser entero positivo o null')
    for k in ('criterio_seleccion','metodo','atricion'):
        if not m.get(k): err.append(f'muestra sin {k}')
    et=e.get('etica') or {}
    for k in ('consentimiento','datos'):
        if not et.get(k): warn.append(f'ética: {k} no declarado; registrar como [BRECHA]')
    if not e.get('mediciones'): err.append('sin mediciones (momentos)')
    elif af=='causal' and len(e['mediciones'])<2: err.append('afirmación causal con una sola medición')
    for x in err: print('ERROR  ',x)
    for x in warn: print('AVISO  ',x)
    if a.md and not err:
        L=[f"# Ficha del estudio: {e['titulo']}",f"**Pregunta:** {e['pregunta']}",f"**Afirmación:** {af} · **Diseño:** {d} — {e['diseno']['justificacion']}","","## Hipótesis"]
        L+=[f"- {h['id']}: {h['texto']} (análisis {h['analisis']})" for h in e['hipotesis']]
        L+=["","## Variables"]+[f"- {v['id']} {v['nombre']} [{v['rol']}]: {v['operacionalizacion']} · {v['instrumento']} · {v['momento']}" for v in e['variables']]
        L+=["","## Muestra",f"- n: {m['n'] if m.get('n') is not None else '[BRECHA]'} · criterio: {m['criterio_seleccion']} · método: {m['metodo']} · atrición: {m['atricion']}","","## Amenazas a la validez"]
        L+=[f"- {t}: {tip[t].get('control') or 'No aplica — '+tip[t]['no_aplica']}" for t in AMEN]
        L+=["","## Plan de análisis"]+[f"- {p['id']}: {p['tecnica']} (confusoras: {', '.join(p.get('confusoras',[])) or '—'})" for p in e['plan_analisis']]
        L+=["","## [BRECHA] Datos pendientes"]+[f"- {b}" for b in e.get('brechas_datos',[])]
        open(a.md,'w',encoding='utf8').write('\n'.join(L)); print('ficha escrita')
    print('OK' if not err else f'{len(err)} error(es)')
    return 1 if err else 0
sys.exit(main())

#!/usr/bin/env python3
"""Valida un caso FICHTE-TECH (caso.json) y lo exporta (caso para el aula + ficha docente).
Uso: python3 -I validar_caso.py caso.json [--md caso.md]   Código 1 si hay errores."""
import json,sys,argparse,re
SOL=re.compile(r'\b(la solución es|la respuesta es|la solucion es|debe elegir|se debe rediseñar)\b',re.I)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('caso');ap.add_argument('--md');a=ap.parse_args()
    try: c=json.load(open(a.caso,encoding='utf8'))
    except Exception as x: print('ERROR no se puede leer el JSON:',x); return 1
    err=[];warn=[]
    for k in ('titulo','rap','quiebre_cognitivo','actores','actos','pistas','cadena_causal','normativa','rubrica'):
        if not c.get(k): err.append(f'falta {k}')
    q=c.get('quiebre_cognitivo') or {}
    for k in ('creencia_previa','evidencia_contraria'):
        if not q.get(k): err.append(f'quiebre_cognitivo sin {k}')
    ac=c.get('actores',[])
    if len(ac)<3: err.append(f'multiactor exige ≥3 actores (hay {len(ac)})')
    for x in ac:
        if not x.get('interes'): err.append(f"actor «{x.get('nombre')}» sin interés declarado")
    ids=[x.get('id') for x in c.get('actos',[])]
    if len(ids)!=3: err.append(f'se requieren exactamente 3 actos (hay {len(ids)})')
    for x in c.get('actos',[]):
        if len(x.get('situacion','').split())<8: err.append(f"acto {x.get('id')}: situación demasiado breve")
    p=c.get('pistas',[])
    if sorted(x.get('nivel') for x in p)!=[1,2,3]: err.append('se requieren exactamente 3 pistas con niveles 1, 2 y 3')
    for x in p:
        if x.get('acto') not in ids: err.append(f"pista nivel {x.get('nivel')}: acto inexistente")
        if SOL.search(x.get('texto','')): err.append(f"pista nivel {x.get('nivel')}: entrega la solución")
        if len(x.get('texto','').split())<5: err.append(f"pista nivel {x.get('nivel')}: demasiado breve")
    pn=[x for x in sorted(p,key=lambda x:x.get('nivel',0)) if x.get('acto') in ids]
    ix=[ids.index(x['acto']) for x in pn]
    if ix!=sorted(ix): err.append('las pistas no avanzan con los actos (nivel mayor en acto anterior)')
    ver=0
    for e in c.get('cadena_causal',[]):
        if not e.get('verificacion') and not e.get('por_verificar'): err.append(f"eslabón «{e.get('causa')}»: sin verificación ni marca por_verificar")
        elif e.get('por_verificar'): warn.append(f"[BRECHA] eslabón «{e.get('causa')}» por verificar")
        else: ver+=1
    if len(c.get('cadena_causal',[]))<2: err.append('cadena causal con menos de 2 eslabones')
    for n in c.get('normativa',[]):
        if not n.get('aplicacion'): err.append(f"norma «{n.get('norma')}» sin aplicación al caso")
        if not n.get('verificada'): warn.append(f"[BRECHA] norma «{n.get('norma')}» no verificada contra el texto vigente")
    r=c.get('rubrica') or {}
    if r.get('puntos')!=100: err.append('la rúbrica FT suma 100 puntos')
    if r.get('exigencia')!=70: err.append('la rúbrica FT usa exigencia del 70 %')
    if sum(x.get('puntos',0) for x in r.get('criterios',[]))!=100: err.append('los criterios de la rúbrica no suman 100')
    if len(r.get('criterios',[]))<3: err.append('la rúbrica requiere ≥3 criterios')
    for b in ['brechas_datos']:
        if (any(w.startswith('[BRECHA]') for w in warn)) and not c.get(b): err.append('hay elementos por verificar sin registrar en brechas_datos')
    for x in err: print('ERROR  ',x)
    for x in warn: print('AVISO  ',x)
    if a.md and not err:
        L=[f"# {c['titulo']}","## Caso para el estudiante",f"**RAP:** {c['rap']}",""]
        L+=["**Actores:** "+"; ".join(f"{x['nombre']} ({x['interes']})" for x in c['actores']),""]
        for x in c['actos']: L+= [f"### {x['id']} · {x['titulo']}",x['situacion'],""]
        L+=["### Pistas"]+[f"- Nivel {x['nivel']} ({x['acto']}): {x['texto']}" for x in sorted(p,key=lambda x:x['nivel'])]
        L+=["","## Ficha del docente",f"**Quiebre cognitivo:** creencia previa: {q['creencia_previa']} · evidencia: {q['evidencia_contraria']}","**Cadena causal:**"]
        L+=[f"- {e['causa']} → {e['efecto']} · "+(e.get('verificacion') or '[BRECHA] por verificar') for e in c['cadena_causal']]
        L+=["**Normativa:**"]+[f"- {n['norma']}: {n['aplicacion']} · "+('verificada' if n.get('verificada') else '[BRECHA] no verificada') for n in c['normativa']]
        L+=[f"**Rúbrica:** 100 puntos, exigencia 70 %"]+[f"- {x['nombre']}: {x['puntos']} pts" for x in r['criterios']]
        L+=["**[BRECHA] Pendientes:**"]+[f"- {b}" for b in c.get('brechas_datos',[])]
        open(a.md,'w',encoding='utf8').write('\n'.join(L)); print('caso escrito')
    print('OK' if not err else f'{len(err)} error(es)')
    return 1 if err else 0
sys.exit(main())

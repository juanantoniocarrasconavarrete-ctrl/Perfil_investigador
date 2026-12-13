#!/usr/bin/env python3
"""Valida un levantamiento de vinculación con el medio y exporta la ficha.
Uso: python3 -I validar_vinculacion.py vinculacion.json [--md vinculacion.md]
No detiene el trabajo: lo inválido se excluye y se lista como «datos a corregir» (código 0)."""
import json,sys,argparse,datetime as dt
TIPOS={'oferta_laboral','entrevista','visita','documento_oficial','experiencia_docente'}
def D(s):
    try: return dt.date.fromisoformat(s)
    except Exception: return None
def main():
    ap=argparse.ArgumentParser();ap.add_argument('p');ap.add_argument('--md');a=ap.parse_args()
    try: r=json.load(open(a.p,encoding='utf8'))
    except Exception as x: print('[BRECHA] no se puede leer vinculacion.json:',x,'· usar references/ejemplo-vinculacion.json'); return 0
    mal=[];brecha=[]
    for k in ('carrera','perfil_egreso'):
        if not r.get(k): brecha.append(f'falta {k}')
    tareas=[]
    for t in r.get('tareas_actuales') or []:
        f=t.get('fuente') or {}
        if not t.get('descripcion'): mal.append(f"tarea {t.get('id')}: sin descripción"); continue
        if f.get('tipo') not in TIPOS: mal.append(f"tarea {t.get('id')}: sin fuente válida (tipos: {', '.join(sorted(TIPOS))}); se excluye: sin evidencia no hay descripción de trabajo"); continue
        if not D(f.get('fecha','')) or not f.get('detalle'): mal.append(f"tarea {t.get('id')}: fuente sin fecha AAAA-MM-DD o sin detalle; se excluye"); continue
        tareas.append(t)
    if not tareas: brecha.append('sin tareas de trabajo con evidencia: no se describe la realidad laboral')
    tid={t['id'] for t in tareas}
    comps=[]
    for c in r.get('competencias') or []:
        ts=[x for x in c.get('tareas',[]) if x in tid]
        if not ts: mal.append(f"competencia {c.get('id')}: no se liga a ninguna tarea con evidencia; se excluye"); continue
        if not c.get('resultado_aprendizaje'): brecha.append(f"competencia {c['id']} sin resultado de aprendizaje asociado")
        comps.append(dict(c,tareas=ts))
    cid={c['id'] for c in comps}
    casos=[]
    for k in r.get('casos') or []:
        e=[]
        for f in ('titulo','contraparte','entregable'):
            if not str(k.get(f,'')).strip(): e.append(f'falta {f}')
        for f in ('tiempo_horas','presupuesto_clp'):
            if not isinstance(k.get(f),(int,float)) or k[f]<0: e.append(f'{f} debe ser un número declarado ≥ 0')
        pa=k.get('pasos') or []
        if len(pa)<3: e.append('menos de 3 pasos ejecutables')
        if not k.get('insumos'): e.append('sin insumos declarados')
        cs=[x for x in k.get('competencias',[]) if x in cid]
        if not cs: e.append('no desarrolla ninguna competencia con evidencia')
        if k.get('riesgo_fisico') and not k.get('seguridad'): e.append('riesgo físico sin medidas de seguridad ni normativa')
        if e: mal.append(f"caso {k.get('id')}: "+'; '.join(e)+' → se excluye'); continue
        casos.append(dict(k,competencias=cs))
    cub={x for k in casos for x in k['competencias']}
    for c in comps:
        if c['id'] not in cub: brecha.append(f"competencia {c['id']} ({c.get('nombre')}) sin caso que la desarrolle")
    print(f"Tareas válidas {len(tareas)} · competencias {len(comps)} · casos {len(casos)} · datos a corregir {len(mal)} · brechas {len(brecha)}")
    for m in mal: print('CORREGIR',m)
    for b in brecha: print('[BRECHA]',b)
    if a.md:
        L=[f"# Vinculación con el medio — {r.get('carrera','[BRECHA carrera]')}",'',f"Perfil de egreso: {r.get('perfil_egreso','[BRECHA]')}",'','## Cómo se trabaja hoy (con evidencia)']
        L+=[f"- **{t['id']}** {t['descripcion']} — fuente: {t['fuente']['tipo']}, {t['fuente']['fecha']}, {t['fuente']['detalle']}" for t in tareas] or ['- [BRECHA] sin evidencia']
        L+=['','## Competencias necesarias']+[f"- **{c['id']} {c.get('nombre')}** ← tareas {', '.join(c['tareas'])}; RA: {c.get('resultado_aprendizaje','[BRECHA]')}" for c in comps]
        L+=['','## Casos prácticos ejecutables']
        for k in casos:
            L+=[f"### {k['id']} {k['titulo']}",f"- Contraparte: {k['contraparte']} · {k['tiempo_horas']} h · ${k['presupuesto_clp']:,} CLP",f"- Insumos: {', '.join(k['insumos'])}","- Pasos: "+' → '.join(k['pasos']),f"- Entregable: {k['entregable']}",f"- Competencias: {', '.join(k['competencias'])}"]
            if k.get('seguridad'): L.append(f"- Seguridad y normativa: {k['seguridad']}")
        if brecha: L+=['','## [BRECHA]']+[f'- {b}' for b in brecha]
        open(a.md,'w',encoding='utf8').write('\n'.join(L)+'\n'); print('md escrito')
    return 0
sys.exit(main())

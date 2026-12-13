#!/usr/bin/env python3
"""Valida una rúbrica (rubrica.json) y la exporta en el formato que lee TITO.
Uso: python3 -I validar_rubrica.py rubrica.json [--md rubrica.md]   Código 1 si hay errores."""
import json,re,sys,argparse
VAGAS=['adecuad','bueno','buena','suficiente','correct','aceptable','regular','mejorable','insuficiente']
VERBOS=r'(analiza|evalúa|evalua|crea|aplica|calcula|clasifica|justifica|compara|diseña|diseña|identifica|explica|interpreta|presenta|resume|argumenta|propone|describe|formula|construye|redacta|cita|declara|selecciona|demuestra|distingue)'
tok=lambda s:set(re.findall(r'[a-záéíóúñ0-9]+',s.lower()))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('rubrica');ap.add_argument('--md');a=ap.parse_args()
    try: r=json.load(open(a.rubrica,encoding='utf8'))
    except Exception as e: print('ERROR no se puede leer el JSON:',e); return 1
    err=[];warn=[]
    for k in ('titulo','resultado_aprendizaje','niveles','criterios'):
        if not r.get(k): err.append(f'falta {k}')
    niv=r.get('niveles',[]);crit=r.get('criterios',[])
    pcts=[n.get('pct') for n in niv]
    if len(set(pcts))!=len(pcts): err.append('niveles con % repetido')
    if any(not isinstance(p,(int,float)) for p in pcts): err.append('nivel con pct no numérico')
    if 100 not in pcts: err.append('falta nivel de 100 %')
    if len(niv)<3: err.append('al menos 3 niveles')
    orden=sorted([p for p in pcts if isinstance(p,(int,float))],reverse=True)
    ids=[c.get('id') for c in crit]
    if len(set(ids))!=len(ids): err.append('criterios con id repetido')
    s=sum(c.get('ponderacion',0) for c in crit)
    if s!=100: err.append(f'ponderaciones suman {s}, deben sumar 100')
    ex=r.get('exigencia')
    if ex is not None and not (isinstance(ex,(int,float)) and 0<ex<=100): err.append('exigencia debe ser null o número entre 0 y 100')
    if ex is None: warn.append('exigencia no declarada: no se infiere umbral (sin supuestos)')
    for c in crit:
        i=c.get('id'); d=c.get('descriptores',{})
        if not c.get('evidencia'): err.append(f'{i}: falta evidencia observable')
        faltan=[str(int(p)) if float(p).is_integer() else str(p) for p in orden if str(int(p)) not in d]
        if faltan: err.append(f'{i}: faltan descriptores para niveles {", ".join(faltan)}')
        textos=[(k,v) for k,v in d.items()]
        for k,v in textos:
            if len(v.split())<(3 if float(k)==0 else 6): err.append(f'{i}/{k}: descriptor demasiado corto')
            for vg in VAGAS:
                if re.search(r'\b'+vg,v.lower()) and not re.search(r'\b(solo|pero|sin|menos|más|todos|algun|mayor|menor|errores)',v.lower()):
                    warn.append(f'{i}/{k}: término no observable «{vg}…» sin contraste explícito')
        if d.get('100') and not re.search(VERBOS,d['100'].lower()): warn.append(f'{i}/100: sin verbo observable reconocible')
        ks=sorted(d,key=lambda x:-float(x))
        for x,y in zip(ks,ks[1:]):
            if d[x].strip().lower()==d[y].strip().lower(): err.append(f'{i}: descriptores {x} y {y} idénticos')
            else:
                A,B=tok(d[x]),tok(d[y]); j=len(A&B)/max(1,len(A|B))
                if j>0.85: err.append(f'{i}: descriptores {x} y {y} casi idénticos (Jaccard {j:.2f}); no se distinguen')
                if x!='0' and y!='0' and j<0.15 and len(A)>5: warn.append(f'{i}: {x} y {y} muy distintos (Jaccard {j:.2f}): verificar que el gradiente sea progresivo')
    for e in err: print('ERROR  ',e)
    for w in warn: print('AVISO  ',w)
    if a.md and not err:
        L=[f"# {r['titulo']}",f"RAP: {r['resultado_aprendizaje']}","Niveles: "+"; ".join(f"{n['nombre']} {n['pct']} %" for n in sorted(niv,key=lambda n:-n['pct']))+". "+(f"Exigencia: {ex} %." if ex is not None else "El documento no declara puntaje mínimo."),""]
        for c in crit:
            L.append(f"IE {c['id']} {c['nombre']} (ponderación {c['ponderacion']} %). Evidencia: {c['evidencia']}")
            for k in sorted(c['descriptores'],key=lambda x:-float(x)): L.append(f"- {k} %: {c['descriptores'][k]}")
            L.append('')
        open(a.md,'w',encoding='utf8').write('\n'.join(L)); print('rubrica.md escrita')
    print('OK' if not err else f'{len(err)} error(es)')
    return 1 if err else 0
sys.exit(main())

#!/usr/bin/env python3
"""Verifica el reporte PRISMA 2020 de una revisión sistemática.
Uso: python3 -I verificar_prisma.py prisma.json [--md prisma.md] [--svg flujo.svg]   Código 1 si hay errores.
Los nombres de ítem son paráfrasis de PRISMA 2020 (Page et al., 2021); cotejar con el texto oficial."""
import json,sys,argparse,html
ITEMS=[('1','Título: se identifica como revisión sistemática'),('2','Resumen estructurado'),('3','Justificación'),('4','Objetivos o pregunta'),
('5','Criterios de elegibilidad'),('6','Fuentes de información'),('7','Estrategia de búsqueda'),('8','Proceso de selección'),('9','Proceso de recolección de datos'),
('10a','Variables de resultado'),('10b','Otras variables'),('11','Riesgo de sesgo de los estudios'),('12','Medidas de efecto'),
('13a','Elegibilidad de estudios para cada síntesis'),('13b','Preparación de datos'),('13c','Tabulación o presentación visual'),('13d','Métodos de síntesis'),
('13e','Exploración de heterogeneidad'),('13f','Análisis de sensibilidad'),('14','Sesgo de reporte'),('15','Certeza de la evidencia'),
('16a','Resultado de la selección'),('16b','Estudios excluidos con motivo'),('17','Características de los estudios'),('18','Riesgo de sesgo en los estudios'),
('19','Resultados de estudios individuales'),('20a','Resultados de síntesis: estudios contribuyentes'),('20b','Resultados de síntesis: estimaciones'),
('20c','Resultados: heterogeneidad'),('20d','Resultados: sensibilidad'),('21','Sesgos de reporte (resultados)'),('22','Certeza de la evidencia (resultados)'),
('23a','Discusión: interpretación'),('23b','Discusión: limitaciones de la evidencia'),('23c','Discusión: limitaciones del proceso'),('23d','Discusión: implicancias'),
('24a','Registro de la revisión'),('24b','Acceso al protocolo'),('24c','Cambios al protocolo'),('25','Financiamiento y apoyo'),('26','Conflictos de interés'),
('27','Disponibilidad de datos, código y materiales')]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('p');ap.add_argument('--md');ap.add_argument('--svg');a=ap.parse_args()
    try: r=json.load(open(a.p,encoding='utf8'))
    except Exception as x: print('ERROR no se puede leer el JSON:',x); return 1
    err=[];brecha=[];it=r.get('items') or {}
    if not r.get('titulo'): err.append('falta titulo')
    for k,_ in ITEMS:
        x=it.get(k)
        if not x: err.append(f'ítem {k} ausente'); continue
        e=x.get('estado')
        if e=='cumple':
            if not str(x.get('ubicacion','')).strip(): err.append(f'ítem {k}: cumple sin ubicación en el manuscrito')
        elif e=='no_aplica':
            if len(str(x.get('justificacion','')).split())<4: err.append(f'ítem {k}: no_aplica sin justificación escrita')
        elif e=='pendiente': brecha.append(f'ítem {k} sin cubrir')
        else: err.append(f'ítem {k}: estado inválido «{e}» (cumple, no_aplica, pendiente)')
    for k in it:
        if k not in dict(ITEMS): err.append(f'ítem desconocido {k}')
    if 'revisión sistemática' not in str(r.get('titulo','')).lower() and 'revision sistematica' not in str(r.get('titulo','')).lower(): err.append('ítem 1: el título no se identifica como revisión sistemática')
    reg=r.get('registro')
    if not reg: err.append('falta registro: declarar plataforma y número, o {"registrada": false}')
    elif reg.get('registrada') is True and not (reg.get('plataforma') and reg.get('numero')): err.append('registro: registrada=true exige plataforma y número')
    elif reg.get('registrada') is False: brecha.append('revisión no registrada (declarar en ítem 24a)')
    fl=r.get('flujo') or {}
    try:
        n=fl['identificados']-fl['duplicados']
        if n!=fl['cribados']: err.append(f"flujo: identificados {fl['identificados']} − duplicados {fl['duplicados']} ≠ cribados {fl['cribados']}")
        if fl['cribados']-fl['excluidos_cribado']!=fl['buscados_texto_completo']: err.append('flujo: cribados − excluidos ≠ informes buscados')
        if fl['buscados_texto_completo']-fl['no_recuperados']!=fl['evaluados']: err.append('flujo: buscados − no recuperados ≠ evaluados')
        et=sum(x['n'] for x in fl['excluidos_motivos'])
        if fl['evaluados']-et!=fl['incluidos']: err.append(f"flujo: evaluados {fl['evaluados']} − excluidos {et} ≠ incluidos {fl['incluidos']}")
        if any(not str(x.get('motivo','')).strip() for x in fl['excluidos_motivos']): err.append('flujo: exclusión sin motivo')
    except (KeyError,TypeError) as x: err.append(f'flujo incompleto: falta {x}')
    for e in err: print('ERROR  ',e)
    for b in brecha: print('[BRECHA]',b)
    print(f"{len(ITEMS)} ítems revisados · {sum(1 for k,_ in ITEMS if it.get(k,{}).get('estado')=='cumple')} cumplen · {len(brecha)} brechas · {len(err)} error(es)")
    if a.md and not err:
        L=[f"# Lista PRISMA 2020 — {r['titulo']}",'','| Ítem | Descripción (paráfrasis) | Estado | Ubicación / justificación |','|:-|:-|:-|:-|']
        for k,n in ITEMS: x=it[k]; L.append(f"| {k} | {n} | {x['estado']} | {x.get('ubicacion') or x.get('justificacion') or '[BRECHA]'} |")
        open(a.md,'w',encoding='utf8').write('\n'.join(L)+'\n'); print('md escrito')
    if a.svg and not err and fl:
        bx=[('Identificación',f"Registros identificados: {fl['identificados']}\nDuplicados retirados: {fl['duplicados']}"),
            ('Cribado',f"Registros cribados: {fl['cribados']}\nExcluidos: {fl['excluidos_cribado']}"),
            ('Elegibilidad',f"Informes buscados: {fl['buscados_texto_completo']}\nNo recuperados: {fl['no_recuperados']}\nEvaluados: {fl['evaluados']}\nExcluidos: {sum(x['n'] for x in fl['excluidos_motivos'])}"),
            ('Inclusión',f"Estudios incluidos: {fl['incluidos']}")]
        s=['<svg xmlns="http://www.w3.org/2000/svg" width="460" height="640" font-family="sans-serif" font-size="14">']
        y=10
        for i,(t,txt) in enumerate(bx):
            ls=txt.split('\n'); h=40+20*len(ls)
            s.append(f'<rect x="20" y="{y}" width="420" height="{h}" rx="10" fill="#e8f1fb" stroke="#2b6cb0"/><text x="35" y="{y+24}" font-weight="bold">{html.escape(t)}</text>')
            for j,l in enumerate(ls): s.append(f'<text x="35" y="{y+46+20*j}">{html.escape(l)}</text>')
            y+=h
            if i<3: s.append(f'<path d="M230 {y} v20" stroke="#2b6cb0" stroke-width="2"/>'); y+=20
        s.append('</svg>'); open(a.svg,'w',encoding='utf8').write('\n'.join(s)); print('svg escrito')
    return 1 if err else 0
sys.exit(main())

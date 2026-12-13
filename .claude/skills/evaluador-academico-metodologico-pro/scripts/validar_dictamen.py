#!/usr/bin/env python3
"""Valida la matriz de auditoría y deriva el dictamen según la regla de la skill.
Uso: python3 -I validar_dictamen.py dictamen.json [--texto manuscrito.md] [--md dictamen.md]
No detiene la evaluación (código 0): lo inválido se excluye y se lista."""
import json,sys,argparse,unicodedata,re
DIM=['encuadre','rigor','evidencia','discusion','integridad']
NIV={'Alto','Medio','Bajo','No Aplica','no_evaluable'}
DICT=['Aceptable','Requiere revisiones menores','Requiere revisiones mayores','No concluyente','Metodológicamente inválido']
def sp(s): return re.sub(r'\s+',' ',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).strip()
def main():
    ap=argparse.ArgumentParser();ap.add_argument('p');ap.add_argument('--texto');ap.add_argument('--md');a=ap.parse_args()
    try: r=json.load(open(a.p,encoding='utf8'))
    except Exception as x: print('[BRECHA] no se puede leer dictamen.json:',x,'· usar references/ejemplo-dictamen.json'); return 0
    doc=sp(open(a.texto,encoding='utf8').read()) if a.texto else None
    mal=[];br=[];ok={}
    if doc is None: br.append('sin --texto: los extractos no se verificaron contra el manuscrito')
    for d in r.get('dimensiones') or []:
        k=d.get('id'); n=d.get('nivel')
        if k not in DIM or n not in NIV: mal.append(f'{k}: id (encuadre|rigor|evidencia|discusion|integridad) o nivel (Alto|Medio|Bajo|No Aplica|no_evaluable) inválido; se excluye'); continue
        if n=='No Aplica':
            if not d.get('motivo_no_aplica'): mal.append(f'{k}: «No Aplica» exige motivo declarado en la verificación previa; se excluye'); continue
            ok[k]=d; continue
        if n=='no_evaluable': br.append(f'{k}: no evaluable con la información disponible (no se asume)'); ok[k]=d; continue
        hs=[];bad=False
        for h in d.get('hallazgos') or []:
            ex=h.get('extracto','')
            if not ex or not h.get('seccion'): mal.append(f'{k}: hallazgo sin sección y extracto; se excluye'); continue
            if len(ex.split())>25: mal.append(f'{k}: extracto de {len(ex.split())} palabras (máx. ~25); se excluye'); continue
            if doc is not None and sp(ex) not in doc: mal.append(f'{k}: extracto no aparece literal en el manuscrito; se excluye'); continue
            hs.append(h)
        if not hs and not d.get('ausencia_explicada'): mal.append(f'{k}: nivel {n} sin evidencia textual válida (ni ausencia explicada); se excluye'); continue
        if n in ('Medio','Bajo') and not d.get('observacion'): mal.append(f'{k}: nivel {n} exige observación crítica; se excluye'); continue
        d['hallazgos']=hs; ok[k]=d
    faltan=[k for k in DIM if k not in ok]
    if faltan: br.append('dimensiones sin matriz válida: '+', '.join(faltan)+' (no se deriva dictamen completo)')
    # señales de mala praxis
    for s in r.get('senales_integridad') or []:
        if s.get('estatus')!='hipotesis' or not s.get('extracto'): mal.append('señal de integridad: debe ser estatus «hipotesis» con extracto; se excluye (nunca acusación cerrada)')
    niv=lambda k:ok[k]['nivel'] if k in ok else None
    der=None;cand=[];nota=[]
    if not faltan:
        ap=[niv(k) for k in DIM if niv(k)!='No Aplica']
        medios=ap.count('Medio'); bajos=[k for k in DIM if niv(k)=='Bajo']; ne=[k for k in DIM if niv(k)=='no_evaluable']
        if (niv('rigor')=='Bajo' or niv('integridad')=='Bajo') and r.get('compromete_validez_irreparable') is True: cand.append(DICT[4])
        elif niv('rigor')=='Bajo' or niv('integridad')=='Bajo': nota.append('Bajo en rigor o integridad sin declarar `compromete_validez_irreparable`: la regla no lo cubre; decide el evaluador')
        if ne and any(k in ne for k in ('rigor','integridad')): cand.append(DICT[3]); nota.append('[INTERPRETACIÓN] «dimensiones críticas» se toma como rigor e integridad (nombradas en la regla); la skill no lo define')
        if not bajos and not ne: cand.append(DICT[0])
        if not bajos and not ne and 1<=medios<=2: cand.append(DICT[1])
        if any(k in bajos for k in ('encuadre','evidencia','discusion')) and niv('rigor')!='Bajo' and niv('integridad')!='Bajo': cand.append(DICT[2])
        cand=list(dict.fromkeys(cand))
        if len(cand)>1:
            sev=max(cand,key=DICT.index); nota.append(f'[BRECHA] la regla de la skill se solapa ({" / ".join(cand)}); se propone el más severo, «{sev}», y el evaluador decide'); der=sev
        elif cand: der=cand[0]
        else: nota.append('[BRECHA] ninguna regla cubre esta combinación de niveles; dictamen a decisión justificada del evaluador')
    dec=r.get('dictamen')
    if dec and dec not in DICT: mal.append(f'dictamen «{dec}» no es una categoría de la skill')
    elif dec and der and dec!=der and not r.get('desviacion_justificada'): mal.append(f'dictamen declarado «{dec}» difiere del derivado «{der}» sin `desviacion_justificada` (la skill exige declarar la desviación)')
    conf=r.get('confianza')
    if conf=='Alto' and any(niv(k)=='no_evaluable' for k in DIM): mal.append('confianza «Alto» es incompatible con dimensiones no evaluables')
    if len(r.get('recomendaciones') or [])>3: mal.append('más de 3 recomendaciones (máximo 3, priorizadas por impacto)')
    print(f"Dimensiones válidas {len(ok)}/5 · dictamen derivado: {der or '[BRECHA] no derivable'} · datos a corregir {len(mal)} · brechas {len(br)}")
    for m in mal: print('CORREGIR',m)
    for b in br: print('[BRECHA]',b)
    for n in nota: print('NOTA',n)
    if a.md:
        L=['| Dimensión | Hallazgos identificados | Nivel | Observación crítica |','|---|---|---|---|']
        for k in DIM:
            if k in ok:
                d=ok[k]; L.append(f"| {k} | "+'; '.join(f"{h['seccion']}: «{h['extracto']}»" for h in d.get('hallazgos',[]))+f" | {d['nivel']} | {d.get('observacion',d.get('motivo_no_aplica',''))} |")
        L+=['',f"Dictamen derivado por regla: {der or '[BRECHA]'}"]+[f'- {n}' for n in nota]
        open(a.md,'w',encoding='utf8').write('\n'.join(L)+'\n'); print('md escrito')
    return 0
sys.exit(main())

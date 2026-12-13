#!/usr/bin/env python3
"""Valida la matriz de alineamiento Bloom y exporta el informe base.
Uso: python3 -I validar_bloom.py matriz.json [--texto documento.md] [--md matriz.md]
No detiene la revisión (código 0): lo inválido se excluye y se lista como «datos a corregir»."""
import json,sys,argparse,unicodedata,re
LEX={'recordar':1,'comprender':2,'aplicar':3,'analizar':4,'evaluar':5,'crear':6}
V={1:'reconocer identificar definir listar nombrar recordar',2:'explicar describir interpretar resumir clasificar comprender',3:'utilizar ejecutar resolver demostrar implementar aplicar',4:'comparar diferenciar organizar relacionar examinar analizar',5:'justificar argumentar validar criticar priorizar evaluar',6:'disenar formular construir desarrollar proponer crear'}
VERB={v:n for n,s in V.items() for v in s.split()}
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
def sp(s): return re.sub(r'\s+',' ',norm(s)).strip()
def main():
    ap=argparse.ArgumentParser();ap.add_argument('p');ap.add_argument('--texto');ap.add_argument('--md');a=ap.parse_args()
    try: r=json.load(open(a.p,encoding='utf8'))
    except Exception as x: print('[BRECHA] no se puede leer matriz.json:',x,'· usar references/ejemplo-matriz.json'); return 0
    doc=sp(open(a.texto,encoding='utf8').read()) if a.texto else None
    mal=[];br=[];ok={}
    if doc is None: br.append('sin --texto: los extractos no se verificaron contra el documento')
    for e in r.get('elementos') or []:
        i=e.get('id','?'); t=e.get('tipo')
        if not e.get('id') or t not in ('resultado','actividad','evaluacion'): mal.append(f'{i}: falta id o tipo (resultado|actividad|evaluacion); se excluye'); continue
        d=e.get('diagnostico')
        if d not in ('alineado','desalineado','no_evidenciado'): mal.append(f'{i}: diagnóstico inválido (alineado|desalineado|no_evidenciado); se excluye'); continue
        ex=(e.get('evidencia') or {}).get('extracto')
        if d!='no_evidenciado':
            if not ex or not (e.get('evidencia') or {}).get('seccion'): mal.append(f'{i}: sin sección y extracto literal; se excluye'); continue
            if doc is not None and sp(ex) not in doc: mal.append(f'{i}: extracto no aparece literal en el documento; se excluye'); continue
        elif not e.get('brecha'): mal.append(f'{i}: «no evidenciado» exige explicar el impacto en `brecha`; se excluye'); continue
        v=norm(e.get('verbo','')); niv=VERB.get(v) or LEX.get(v)
        if d!='no_evidenciado':
            if niv is None:
                nd=LEX.get(norm(e.get('nivel_declarado','')))
                if nd: niv=nd; br.append(f'{i}: verbo «{e.get("verbo")}» fuera del léxico del skill; se usa el nivel «{e["nivel_declarado"]}» fijado por el revisor (juicio, no verificado)')
                else: br.append(f'{i}: verbo «{e.get("verbo")}» fuera del léxico del skill y sin nivel_declarado; no se calcula')
            elif e.get('nivel_declarado') and LEX.get(norm(e['nivel_declarado']))!=niv: mal.append(f'{i}: nivel_declarado «{e["nivel_declarado"]}» no corresponde al verbo «{e["verbo"]}» (léxico: {[k for k,x in LEX.items() if x==niv][0]}); se excluye'); continue
        if d=='desalineado' and not (e.get('brecha') and e.get('mejora')): mal.append(f'{i}: un desalineado exige brecha y mejora propuesta; se excluye'); continue
        e['_niv']=niv; ok[i]=e
    res={k:e for k,e in ok.items() if e['tipo']=='resultado'}
    nom={v:k for k,v in LEX.items()}
    hall=[]
    for k,e in ok.items():
        if e['tipo']=='resultado': continue
        ra=e.get('resultado_asociado')
        if not ra: hall.append((k,'sin trazabilidad: no declara resultado_asociado')); continue
        if ra not in res: mal.append(f'{k}: resultado_asociado {ra} inexistente o excluido'); continue
        n1,n2=e['_niv'],res[ra]['_niv']
        if n1 and n2:
            if n1<n2: hall.append((k,f'exige {nom[n1]} y el resultado {ra} exige {nom[n2]}: desalineación calculada'+('' if e['diagnostico']!='alineado' else ' (contradice su diagnóstico «alineado»)')))
            elif n1>n2: hall.append((k,f'exige {nom[n1]}, sobre el {nom[n2]} del resultado {ra}: exceso respecto de lo declarado'))
    for k in res:
        tipos={e['tipo'] for e in ok.values() if e.get('resultado_asociado')==k}
        for t in ('actividad','evaluacion'):
            if t not in tipos: hall.append((k,f'resultado sin {t} asociada: trazabilidad incompleta'))
    print(f"Elementos válidos {len(ok)} · resultados {len(res)} · hallazgos calculados {len(hall)} · datos a corregir {len(mal)} · brechas {len(br)}")
    for m in mal: print('CORREGIR',m)
    for b in br: print('[BRECHA]',b)
    for k,h in hall: print('HALLAZGO',k,'·',h)
    if a.md:
        L=['| Elemento | Evidencia documental | Nivel Bloom | Diagnóstico | Brecha o riesgo | Mejora propuesta |','|---|---|---|---|---|---|']
        for k,e in ok.items():
            ev=e.get('evidencia') or {}; L.append(f"| {k} ({e['tipo']}) | {ev.get('seccion','No evidenciado en el documento')}: «{ev.get('extracto','')}» | {nom.get(e['_niv'],'[BRECHA]')} | {e['diagnostico']} | {e.get('brecha','')} | {e.get('mejora','')} |")
        L+=['','Hallazgos calculados:']+[f'- {k}: {h}' for k,h in hall]
        open(a.md,'w',encoding='utf8').write('\n'.join(L)+'\n'); print('md escrito')
    return 0
sys.exit(main())

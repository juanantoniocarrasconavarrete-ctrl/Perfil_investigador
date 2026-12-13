#!/usr/bin/env python3
"""Valida el mapa de ingeniería inversa de un documento y lo exporta.
Uso: python3 -I validar_mapa.py mapa.json [--texto documento.md] [--md mapa.md]
Con --texto, todo extracto debe aparecer literal en el documento. No detiene el trabajo (código 0):
lo inválido se excluye y se lista."""
import json,sys,argparse,re
def norm(s): return re.sub(r'\s+',' ',re.sub(r'[*_`#]','',s)).strip().lower()
def main():
    ap=argparse.ArgumentParser();ap.add_argument('p');ap.add_argument('--texto');ap.add_argument('--md');a=ap.parse_args()
    try: r=json.load(open(a.p,encoding='utf8'))
    except Exception as x: print('[BRECHA] no se puede leer mapa.json:',x,'· usar references/ejemplo-mapa.json'); return 0
    T=norm(open(a.texto,encoding='utf8').read()) if a.texto else None
    mal=[];brecha=[]
    if T is None: brecha.append('sin --texto: los extractos no se verificaron contra el documento')
    def lit(e): return bool(e) and (T is None or norm(e) in T)
    esq=[]
    for s in r.get('esqueleto') or []:
        if not lit(s.get('extracto')): mal.append(f"esqueleto {s.get('id')}: extracto no aparece literal en el documento; se excluye"); continue
        if not s.get('funcion'): mal.append(f"esqueleto {s.get('id')}: sin función retórica"); continue
        esq.append(s)
    if not esq: brecha.append('sin esqueleto verificable')
    tes=r.get('tesis') or {}
    if not lit(tes.get('extracto')): mal.append('tesis: extracto no literal o ausente; se excluye'); tes={}
    arg=[]
    for x in r.get('argumentos') or []:
        if not lit(x.get('extracto')): mal.append(f"argumento {x.get('id')}: extracto no literal; se excluye"); continue
        if not x.get('evidencia'): mal.append(f"argumento {x.get('id')}: declarar la evidencia que cita (o «ninguna»); se excluye"); continue
        arg.append(x)
    exp={e['id']:e for e in (r.get('contexto') or {}).get('expectativas',[]) if e.get('fuente')}
    omi=[]
    for o in r.get('omisiones') or []:
        if o.get('expectativa_id') not in exp: mal.append(f"omisión «{o.get('que')}»: sin expectativa con fuente declarada; se excluye (no hay omisión sin expectativa)"); continue
        if not o.get('indicio_de_ausencia'): mal.append(f"omisión «{o.get('que')}»: sin indicio de ausencia; se excluye"); continue
        omi.append(o)
    aud=r.get('audiencia') or {}
    ind=[i for i in aud.get('indicios',[]) if lit(i)]
    if aud and len(ind)<1: mal.append('audiencia: sin indicios literales; se excluye'); aud={}
    inten=[]
    for k in r.get('intenciones') or []:
        e=[]
        if k.get('estatus')!='hipotesis': e.append('toda intención debe tener estatus «hipotesis»')
        ii=[i for i in k.get('indicios',[]) if lit(i.get('extracto'))]
        if len(ii)<2: e.append('menos de 2 indicios literales verificables')
        if not str(k.get('alternativa','')).strip(): e.append('sin explicación alternativa')
        if k.get('confianza') not in ('baja','media','alta'): e.append('confianza inválida (baja, media, alta)')
        elif k.get('confianza')=='alta' and (len(ii)<3 or len({i.get('seccion') for i in ii})<2): e.append('confianza alta exige ≥3 indicios de ≥2 secciones')
        if re.search(r'\b(quería engañar|mintió|con mala fe|plagi)',k.get('hipotesis','').lower()): e.append('atribuye motivos o conductas personales que el texto no prueba')
        if e: mal.append(f"intención {k.get('id')}: "+'; '.join(e)+' → se excluye'); continue
        inten.append(dict(k,indicios=ii))
    if not inten: brecha.append('sin intenciones con respaldo suficiente: no se afirma ninguna')
    print(f"Esqueleto {len(esq)} · argumentos {len(arg)} · omisiones {len(omi)} · intenciones {len(inten)} · datos a corregir {len(mal)} · brechas {len(brecha)}")
    for m in mal: print('CORREGIR',m)
    for b in brecha: print('[BRECHA]',b)
    if a.md:
        L=[f"# Ingeniería inversa — {r.get('documento','')}",'','## Esqueleto [INTERPRETACIÓN]']+[f"{i+1}. **{s['seccion']}** — {s['funcion']}: «{s['extracto']}»" for i,s in enumerate(esq)]
        if tes: L+=['',f"## Tesis [INTERPRETACIÓN]",f"{tes.get('texto','')} — «{tes['extracto']}»"]
        L+=['','## Argumentos y evidencia']+[f"- **{x['id']}** {x['afirmacion']} — evidencia: {x['evidencia']} («{x['extracto']}»)" for x in arg]
        L+=['','## Omisiones frente a expectativas con fuente']+[f"- {o['que']} (expectativa {o['expectativa_id']}: {exp[o['expectativa_id']]['fuente']}) — {o['indicio_de_ausencia']}" for o in omi]
        if aud: L+=['','## Audiencia [HIPÓTESIS]',aud.get('hipotesis','')]+[f"- indicio: «{i}»" for i in ind]
        L+=['','## Intenciones [HIPÓTESIS]']
        for k in inten: L+=[f"- **{k['id']}** ({k['confianza']}) {k['hipotesis']}"]+[f"  - indicio ({i.get('seccion')}): «{i['extracto']}»" for i in k['indicios']]+[f"  - alternativa: {k['alternativa']}"]
        if brecha: L+=['','## [BRECHA]']+[f'- {b}' for b in brecha]
        open(a.md,'w',encoding='utf8').write('\n'.join(L)+'\n'); print('md escrito')
    return 0
sys.exit(main())

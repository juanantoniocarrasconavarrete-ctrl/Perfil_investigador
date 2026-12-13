#!/usr/bin/env python3
"""Valida una clase en capas y la exporta como HTML con diagrama SVG.
Uso: python3 -I validar_clase.py clase.json [--html clase.html]   No detiene la sesión (código 0)."""
import json,sys,argparse,html
NIV={'comprender','aplicar','analizar','evaluar','crear'}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('p');ap.add_argument('--html');a=ap.parse_args()
    try: r=json.load(open(a.p,encoding='utf8'))
    except Exception as x: print('[BRECHA] no se puede leer clase.json:',x,'· usar references/ejemplo-clase.json'); return 0
    mal=[];brecha=[]
    fu={}
    for f in r.get('fuentes') or []:
        if f.get('id') and f.get('autores') and f.get('anio') and f.get('titulo') and f.get('origen') in ('provista','recuperada'): fu[f['id']]=f
        else: mal.append(f"fuente {f.get('id')}: sin autores, año, título u origen (provista o recuperada, nunca de memoria); se excluye")
    if not fu: brecha.append('sin fuentes: las afirmaciones técnicas quedan como [BRECHA]')
    for k in ('concepto','intuicion'):
        if not r.get(k): brecha.append(f'falta {k}')
    ej=r.get('ejemplo') or {}
    if len(ej.get('pasos') or [])<2: brecha.append('ejemplo trabajado con menos de 2 pasos')
    d=r.get('diagrama') or {}; nodos={n['id']:n for n in d.get('nodos',[]) if n.get('id') and n.get('etiqueta')}
    ar=[e for e in d.get('aristas',[]) if e.get('de') in nodos and e.get('a') in nodos]
    if len(d.get('aristas',[]))!=len(ar): mal.append('diagrama: arista con nodo inexistente; se excluye')
    if len(nodos)<2: brecha.append('diagrama con menos de 2 nodos: sin imagen')
    tec=[]
    for t in r.get('formalizacion') or []:
        if t.get('fuente_id') in fu and t.get('texto'): tec.append(t)
        else: mal.append(f"formalización «{str(t.get('texto'))[:40]}»: sin fuente válida; se excluye (queda [BRECHA])")
    pq=[]
    for q in r.get('practica') or []:
        if q.get('nivel') in NIV and q.get('pregunta') and q.get('respuesta') and q.get('porque'): pq.append(q)
        else: mal.append(f"pregunta «{str(q.get('pregunta'))[:40]}»: requiere nivel, respuesta y explicación del porqué; se excluye")
    if len(pq)<3: brecha.append('menos de 3 preguntas de práctica válidas')
    print(f"Fuentes {len(fu)} · formalización con fuente {len(tec)} · nodos {len(nodos)} · preguntas {len(pq)} · datos a corregir {len(mal)} · brechas {len(brecha)}")
    for m in mal: print('CORREGIR',m)
    for b in brecha: print('[BRECHA]',b)
    if a.html:
        E=html.escape; ks=list(nodos); W=max(1,len(ks)); pos={k:(60+i*(520/max(1,W-1)) if W>1 else 300,70) for i,k in enumerate(ks)}
        sv=f'<svg viewBox="0 0 640 140" style="width:100%"><defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#475"/></marker></defs>'
        for e in ar:
            (x1,y1),(x2,y2)=pos[e['de']],pos[e['a']]; sv+=f'<path d="M{x1+48:.0f} {y1} L{x2-52:.0f} {y2}" stroke="#475" stroke-width="2" marker-end="url(#a)"/>'
            if e.get('etiqueta'): sv+=f'<text x="{(x1+x2)/2:.0f}" y="{y1-12}" font-size="11" text-anchor="middle" fill="#475">{E(e["etiqueta"])}</text>'
        for k,(x,y) in pos.items(): sv+=f'<rect x="{x-48:.0f}" y="{y-24}" width="96" height="48" rx="12" fill="#2b6cb0"/><text x="{x:.0f}" y="{y+5}" font-size="12" font-weight="bold" fill="#fff" text-anchor="middle">{E(nodos[k]["etiqueta"][:16])}</text>'
        sv+='</svg>'
        h=f'<!doctype html><meta charset="utf-8"><body style="font-family:Segoe UI,Arial;max-width:760px;margin:24px auto;padding:0 16px;color:#222"><h1 style="color:#2b6cb0">{E(r.get("concepto",""))}</h1><h2>1 · Intuición</h2><p>{E(r.get("intuicion",""))}</p>'
        if ej.get('pasos'): h+=f'<h2>2 · Ejemplo trabajado</h2><p><i>{E(ej.get("enunciado",""))}</i></p><ol>'+''.join(f'<li>{E(p)}</li>' for p in ej['pasos'])+'</ol>'
        if len(nodos)>=2: h+=f'<h2>3 · Imagen</h2>{sv}<p><small>{E(d.get("descripcion",""))}</small></p>'
        h+='<h2>4 · Formalización técnica</h2><ul>'+''.join(f'<li>{E(t["texto"])} <small>[{E(t["fuente_id"])}]</small></li>' for t in tec)+'</ul>'
        if r.get('errores_comunes'): h+='<h2>5 · Errores comunes</h2><ul>'+''.join(f'<li>{E(x)}</li>' for x in r['errores_comunes'])+'</ul>'
        h+='<h2>6 · Práctica</h2><ol>'+''.join(f'<li>({E(q["nivel"])}) {E(q["pregunta"])}<details><summary>Respuesta y porqué</summary>{E(q["respuesta"])} — {E(q["porque"])}</details></li>' for q in pq)+'</ol><h2>Fuentes</h2><ul>'+''.join(f'<li>[{k}] {E(f["autores"])} ({f["anio"]}). {E(f["titulo"])}. <small>{f["origen"]}</small></li>' for k,f in fu.items())+'</ul></body>'
        open(a.html,'w',encoding='utf8').write(h); print('html escrito')
    return 0
sys.exit(main())

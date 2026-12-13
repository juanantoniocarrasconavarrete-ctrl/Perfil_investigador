#!/usr/bin/env python3
"""Valida una ficha científica y exporta una tarjeta HTML con gráfico SVG.
Uso: python3 -I validar_ficha.py ficha.json [--html ficha.html]
No detiene el trabajo: lo inválido se excluye y se lista (código 0)."""
import json,sys,argparse,html,re
EST={'hecho','interpretacion','hipotesis'}; NIV={'analizar','evaluar','crear'}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('p');ap.add_argument('--html');a=ap.parse_args()
    try: r=json.load(open(a.p,encoding='utf8'))
    except Exception as x: print('[BRECHA] no se puede leer ficha.json:',x,'· usar references/ejemplo-ficha.json'); return 0
    mal=[];brecha=[]
    fu={}
    for f in r.get('fuentes') or []:
        if not (f.get('autores') and f.get('anio') and f.get('titulo')): mal.append(f"fuente {f.get('id')}: sin autores, año o título; se excluye"); continue
        if f.get('origen') not in ('provista','recuperada'): mal.append(f"fuente {f['id']}: origen debe ser provista o recuperada (nunca de memoria); se excluye"); continue
        fu[f['id']]=f
        if not f.get('verificada'): brecha.append(f"fuente {f['id']} no verificada: sus afirmaciones quedan como [BRECHA]")
    if not fu: brecha.append('sin literatura: no se afirma nada científico')
    con=[]
    for c in r.get('conceptos') or []:
        if c.get('estatus') not in EST: mal.append(f"concepto {c.get('id')}: estatus inválido; se excluye"); continue
        if c.get('fuente_id') not in fu: mal.append(f"concepto {c.get('id')}: sin fuente válida; se excluye"); continue
        c=dict(c); c['sin_verificar']=not fu[c['fuente_id']].get('verificada'); con.append(c)
    g=r.get('gancho') or {}
    if not g.get('texto'): brecha.append('falta gancho narrativo')
    elif g.get('ficcion') is not True: mal.append('gancho: debe marcarse ficcion=true; se excluye'); g={}
    elif re.search(r'\d',g['texto']): mal.append('gancho: la ficción no lleva cifras ni datos; se excluye'); g={}
    v=r.get('visual') or {}; datos=[]
    for d in v.get('datos') or []:
        if d.get('fuente_id') in fu and isinstance(d.get('valor'),(int,float)): datos.append(d)
        else: mal.append(f"visual: dato «{d.get('etiqueta')}» sin fuente válida o sin valor numérico; se excluye")
    if v and not datos: brecha.append('visual sin datos con fuente')
    pq=[q for q in r.get('preguntas') or [] if q.get('texto') and q.get('nivel') in NIV]
    if len(pq)<3: brecha.append('menos de 3 preguntas de nivel analizar, evaluar o crear')
    s=r.get('semilla_caso') or {}
    if not (s.get('dilema') and len(s.get('actores') or [])>=3): brecha.append('semilla de caso incompleta: se requiere dilema y ≥3 actores')
    print(f"Fuentes {len(fu)} · conceptos válidos {len(con)} · datos de gráfico {len(datos)} · preguntas {len(pq)} · datos a corregir {len(mal)} · brechas {len(brecha)}")
    for m in mal: print('CORREGIR',m)
    for b in brecha: print('[BRECHA]',b)
    if a.html:
        E=html.escape;mx=max([d['valor'] for d in datos],default=1) or 1
        bars=''.join(f'<g><text x="0" y="{26+i*34}" font-size="13">{E(str(d["etiqueta"]))}</text><rect x="170" y="{10+i*34}" width="{300*d["valor"]/mx:.0f}" height="22" rx="5" fill="#5b8def"/><text x="{176+300*d["valor"]/mx:.0f}" y="{26+i*34}" font-size="13">{d["valor"]} [{E(d["fuente_id"])}]</text></g>' for i,d in enumerate(datos))
        h=f'<!doctype html><meta charset="utf-8"><body style="font-family:Segoe UI,Arial;background:#0b1026;color:#e8ecff;max-width:760px;margin:24px auto;padding:0 16px"><h1 style="color:#ffd27d">{E(r.get("tema",""))}</h1>'
        if g.get('texto'): h+=f'<blockquote style="border-left:4px solid #ffd27d;padding-left:12px;font-style:italic">{E(g["texto"])} <small>(ficción: no aporta datos)</small></blockquote>'
        h+='<h2>Lo que dice la literatura</h2><ul>'+''.join(f'<li><b>[{E(c["estatus"])}]</b> {E(c["afirmacion"])} <small>[{E(c["fuente_id"])}]{" · [BRECHA] fuente no verificada" if c["sin_verificar"] else ""}</small></li>' for c in con)+'</ul>'
        if datos: h+=f'<h2>{E(v.get("titulo",""))}</h2><svg width="640" height="{20+34*len(datos)}" fill="#e8ecff">{bars}</svg>'
        h+='<h2>Preguntas de quiebre</h2><ol>'+''.join(f'<li>({E(q["nivel"])}) {E(q["texto"])}</li>' for q in pq)+'</ol>'
        if s.get('dilema'): h+=f'<h2>Semilla de caso</h2><p>{E(s["dilema"])}</p><p>Actores: {E(", ".join(s.get("actores",[])))}</p>'
        h+='<h2>Fuentes</h2><ul>'+''.join(f'<li>[{E(k)}] {E(f["autores"])} ({E(str(f["anio"]))}). {E(f["titulo"])}. <small>{E(f["origen"])}{"" if f.get("verificada") else " · no verificada"}</small></li>' for k,f in fu.items())+'</ul></body>'
        open(a.html,'w',encoding='utf8').write(h); print('html escrito')
    return 0
sys.exit(main())

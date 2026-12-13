#!/usr/bin/env python3
"""Verifica consistencia de citas y referencias APA. Uso: python3 -I verificar_refs.py texto.md   Código 1 si hay errores.
Detecta: citas sin referencia, referencias sin cita, duplicados, año fuera de rango, DOI mal formado.
No verifica la existencia real de las fuentes."""
import re,sys,datetime,unicodedata
AÑO=datetime.date.today().year
def norm(s): return re.sub(r'[^a-z]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def main():
    t=open(sys.argv[1],encoding='utf8').read()
    ms=list(re.finditer(r'^[ \t\f]*(?:#+\s*)?(?:\d+(?:\.\d+)*\.?\s*)?(?:Referencias(?: bibliogr[aá]ficas)?|Bibliograf[ií]a|Fuentes)\s*$',t,re.M|re.I))
    if not ms: print('ERROR sin sección «Referencias» (se aceptan también «Bibliografía» y «Fuentes», con o sin numeración)'); return 1
    m=ms[-1]  # el último encabezado: en PDFs el índice repite el título
    fin=re.search(r'^(?:#+\s|\d+(?:\.\d+)*\.?\s+(?:Anexos?|ANEXOS?)\b|ANEXO\b)',t[m.end():],re.M)
    cuerpo,refs=t[:m.start()],t[m.end():m.end()+fin.start()] if fin else t[m.end():]
    # une líneas de continuación (URL, título partido) y descarta pies de página
    ents=[]
    for l in [x.strip() for x in refs.splitlines() if x.strip() and not re.match(r'^pág\.?\s*\d+$',x.strip(),re.I)]:
        if re.match(r'^[A-ZÁÉÍÓÚÑ]',l) and re.search(r'\((?:\d{4}[a-z]?|s\. ?f\.)\)',l) or not ents: ents.append(l)
        else: ents[-1]+=' '+l
    refs='\n'.join(ents)
    R=[]; err=[]; warn=[]
    for l in [x.strip() for x in refs.splitlines() if x.strip()]:
        mm=re.match(r'^([A-ZÁÉÍÓÚÑ][^(]*?)\s*\((\d{4}|s\. ?f\.)[a-z]?\)\.?\s*(.+)$',l)
        if not mm: err.append(f'referencia no interpretable (Apellido, I. (año). Título): {l[:70]}'); continue
        ap,anio,resto=mm.group(1).split(',')[0].strip(' .'),mm.group(2),mm.group(3)
        if anio.isdigit() and not (1900<=int(anio)<=AÑO): err.append(f'año fuera de rango ({anio}): {l[:60]}')
        d=re.search(r'10\.\S+',l)
        if d and not re.fullmatch(r'10\.\d{4,9}/\S+',d.group(0).rstrip('.')): err.append(f'DOI mal formado: {d.group(0)}')
        if 'doi' in l.lower() and not d: err.append(f'DOI declarado sin valor: {l[:60]}')
        R.append(dict(ap=norm(ap.split()[0] if ' y ' not in ap else ap.split()[0]),anio=anio,titulo=norm(resto.split('.')[0]),txt=l))
    vistos={}
    for r in R:
        k=(r['ap'],r['anio'],r['titulo'])
        if k in vistos: err.append(f"referencia duplicada: {r['txt'][:60]}")
        vistos[k]=1
    W=lambda x:{norm(w) for w in re.findall(r"[A-ZÁÉÍÓÚÑ][\wáéíóúñ'-]+",x)}
    citas=[]  # (palabras del autor, año, texto)
    for c in re.findall(r'\(([^()]*\d{4}[a-z]?[^()]*)\)',cuerpo):
        for part in c.split(';'):
            mm=re.search(r'^(.*?),?\s*(\d{4})[a-z]?\b',part.strip())
            if mm and W(mm.group(1)): citas.append((W(mm.group(1)),mm.group(2),mm.group(1).strip()))
    for mm in re.finditer(r'([A-ZÁÉÍÓÚÑ][\wáéíóúñ\'-]+(?: et al\.| y [A-ZÁÉÍÓÚÑ][\wáéíóúñ\'-]+)?) \((\d{4})[a-z]?\)',cuerpo): citas.append((W(mm.group(1)),mm.group(2),mm.group(1)))
    for r in R: r['w']=W(r['ap'])|{r['ap']}
    cit_distintas={(c[2],c[1]) for c in citas}
    for pal,anio,txt in sorted({(tuple(sorted(c[0])),c[1],c[2]) for c in citas},key=lambda x:x[2]):
        if not any(anio==r['anio'] and set(pal)&r['w'] for r in R): err.append(f'cita sin referencia: {txt} {anio}')
    for r in R:
        if not any(r['anio']==c[1] and c[0]&r['w'] for c in citas): warn.append(f"referencia sin cita en el texto: {r['txt'][:60]}")
    for e in err: print('ERROR  ',e)
    for w in warn: print('AVISO  ',w)
    print(f'Citas distintas: {len(cit_distintas)} · Referencias: {len(R)}')
    print('[BRECHA] La existencia y el contenido de cada fuente NO se verificaron: comprobar manualmente en la base original.')
    print('OK' if not err else f'{len(err)} error(es)'); return 1 if err else 0
sys.exit(main())

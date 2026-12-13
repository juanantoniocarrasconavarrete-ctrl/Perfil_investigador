#!/usr/bin/env python3
"""Verifica consistencia de citas y referencias APA. Uso: python3 -I verificar_refs.py texto.md   Código 1 si hay errores.
Detecta: citas sin referencia, referencias sin cita, duplicados, año fuera de rango, DOI mal formado.
No verifica la existencia real de las fuentes."""
import re,sys,datetime,unicodedata
AÑO=datetime.date.today().year
def norm(s): return re.sub(r'[^a-z]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def main():
    t=open(sys.argv[1],encoding='utf8').read()
    m=re.search(r'^#+\s*Referencias.*?$',t,re.M|re.I)
    if not m: print('ERROR sin sección «Referencias»'); return 1
    cuerpo,refs=t[:m.start()],t[m.end():]
    R=[]; err=[]; warn=[]
    for l in [x.strip() for x in refs.splitlines() if x.strip()]:
        mm=re.match(r'^([A-ZÁÉÍÓÚÑ][^,(]+?),.*?\((\d{4}|s\. ?f\.)[a-z]?\)\.?\s*(.+)$',l)
        if not mm: err.append(f'referencia no interpretable (Apellido, I. (año). Título): {l[:70]}'); continue
        ap,anio,resto=mm.group(1),mm.group(2),mm.group(3)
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
    citas=set()
    for c in re.findall(r'\(([^()]*\d{4}[a-z]?[^()]*)\)',cuerpo):
        for part in c.split(';'):
            mm=re.search(r'([A-ZÁÉÍÓÚÑ][\wáéíóúñ\'-]+)(?: et al\.| y [A-ZÁÉÍÓÚÑ][\wáéíóúñ\'-]+| & [A-ZÁÉÍÓÚÑ][\wáéíóúñ\'-]+)?,?\s*(\d{4})',part)
            if mm: citas.add((norm(mm.group(1)),mm.group(2)))
    for mm in re.finditer(r'([A-ZÁÉÍÓÚÑ][\wáéíóúñ\'-]+)(?: et al\.| y [A-ZÁÉÍÓÚÑ][\wáéíóúñ\'-]+)? \((\d{4})[a-z]?\)',cuerpo): citas.add((norm(mm.group(1)),mm.group(2)))
    ref_keys={(r['ap'],r['anio']) for r in R}
    for c in sorted(citas-ref_keys): err.append(f'cita sin referencia: {c[0]} {c[1]}')
    for r in R:
        if (r['ap'],r['anio']) not in citas: warn.append(f"referencia sin cita en el texto: {r['txt'][:60]}")
    for e in err: print('ERROR  ',e)
    for w in warn: print('AVISO  ',w)
    print(f'Citas distintas: {len(citas)} · Referencias: {len(R)}')
    print('[BRECHA] La existencia y el contenido de cada fuente NO se verificaron: comprobar manualmente en la base original.')
    print('OK' if not err else f'{len(err)} error(es)'); return 1 if err else 0
sys.exit(main())

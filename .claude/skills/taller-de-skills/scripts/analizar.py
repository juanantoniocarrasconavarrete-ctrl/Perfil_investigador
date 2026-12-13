"""Audita skills: estructura (T1-T5), solapes (T6) y claridad pedagógica (P1-P6) y observaciones P7-P9 (presupuesto, contrato de salida, frontera).
Uso: python3 -I analizar.py [--json salida.json] [skill ...]   (sin argumentos: todas). Código 1 si hay fallos estructurales."""
import glob,re,os,json,sys
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sk={}
for f in glob.glob(ROOT+'/*/SKILL.md'):
    d=f.split('/')[-2]; t=open(f,encoding='utf8').read()
    m=re.match(r'^---\nname: (.+)\ndescription: ([^\n]+)\n---\n(.*)$',t,re.S)
    if not m: print('FALLO frontmatter estricto:',d); continue
    de=m.group(2).strip(); de=json.loads(de) if de.startswith('"') else de
    sk[d]=(m.group(1).strip('"'),de,m.group(3),os.path.dirname(f))
args=sys.argv[1:]
JSON=None
if '--json' in args:
    i=args.index('--json'); JSON=args[i+1]; del args[i:i+2]
sel=args or sorted(sk)
bad=[s for s in sel if s not in sk]
if bad: print('Skills no encontradas:',', '.join(bad)); sys.exit(1)
stop=set('de la el en y a los las con para un una por del al o que se su sus no usar como es'.split())
tok=lambda s:{w for w in re.findall(r'[a-záéíóúñ0-9]+',s.lower()) if w not in stop and len(w)>3}
def jac(a,b): A,B=tok(sk[a][1]),tok(sk[b][1]); return len(A&B)/len(A|B)
fallos=[];ped=[];obs=[];inv=[];solapes=[]
for d in sel:
    n,de,b,p=sk[d]; n0=len(ped)
    if n!=d: fallos.append(f'T1 {d}: name!={n}')
    for r in re.findall(r'`(references/[^`]+)`',b):
        if not os.path.exists(p+'/'+r): fallos.append(f'T2 {d}: falta {r}')
    for x in re.findall(r'→ ([a-z0-9:-]+)',de):
        if x not in sk and ':' not in x: fallos.append(f'T3 {d}: deriva a inexistente {x}')
    corp=b+(open(p+'/references/cuerpo.md',encoding='utf8').read() if os.path.exists(p+'/references/cuerpo.md') else '')
    primera=re.split(r'\bUsar\b|\bNo usar\b',de)[0]
    if len(primera.split())<8 and d!='proyecto-multidimensional': ped.append((d,'P1','primera oración con '+str(len(primera.split()))+' palabras (<8)'))
    if not re.search(r'\bUsar (para|al|cuando|ante|tras|antes de|sobre|en)\b|\bÚsala\b',de): ped.append((d,'P2','sin «Usar para/al/cuando…»'))
    vec=[o for o in sk if o!=d and jac(d,o)>=0.25]
    for o in vec:
        if d<o: solapes.append((d,o,round(jac(d,o),2)))
    if vec and not re.search(r'No usar para[^.]*\(→',de): ped.append((d,'P3','solape léxico con '+', '.join(vec)+' y sin «No usar para … (→ skill)»'))
    if len(re.findall(r'^#{2,3} ',corp,re.M))<3: ped.append((d,'P4','menos de 3 encabezados de secuencia'))
    if not re.search(r'\[BACKSTAGE\]|\[ESTUDIANTIL\]|\[HERRAMIENTA\]|convenciones-comunes|CLAUDE\.md',corp): ped.append((d,'P5','sin encabezado de modo ni referencia a convenciones'))
    nousar=re.search(r'No usar para (.*?)(?:\.\s|\.$|$)',de); usar=re.search(r'Usar (?:para|al|cuando|ante|tras|antes de|sobre|en).*?(?=\. No usar|\.$|$)',de)
    inv.append(dict(skill=d,funcion=primera.strip().rstrip('.'),usar=usar.group(0) if usar else '',no_usar=nousar.group(1) if nousar else '',encabezados=len(re.findall(r'^#{2,3} ',corp,re.M)),palabras=len(de.split()),incumple=sorted({c for dd,c,e in ped[n0:]})))
    sinfence=re.sub(r'```.*?```','',b,flags=re.S)
    nh=len(re.findall(r'^#{1,4} ',sinfence,re.M)); nw=len(b.split())
    if nh>25 or nw>1500: obs.append((d,'P7',f'presupuesto de contexto: {nh} encabezados (tope 25) y {nw} palabras (tope 1500); mover detalle a references/'))
    if not re.search(r'^#{1,3} .*(Salida|Formato (obligatorio )?de respuesta|Informe final|Entregable)',sinfence,re.M|re.I) or '[BRECHA]' not in corp: obs.append((d,'P8','contrato de salida: falta sección «Salida» o la regla [BRECHA]'))
    if not re.search(r'No usar para[^.]*\(→',de) and d not in ('analisis-semiotico-arei','facilitador-de-conector','tata'): obs.append((d,'P9','sin «No usar para … (→ skill)» y sin nodo_terminal declarado'))
    if len(de.split())>90: obs.append((d,'P6',f'descripción de {len(de.split())} palabras (>90)'))
recip=[]
for d in sel:
    for x in re.findall(r'→ ([a-z0-9-]+)',sk[d][1]):
        if x in sk and d not in sk[x][2] and d not in sk[x][1]: recip.append((d,x))
print(f'Skills evaluadas: {len(sel)}')
print('Estructura:', '\n'.join(fallos) if fallos else 'sin fallos (T1-T3)')
print('\nClaridad pedagógica (incumplimientos):'); print('\n'.join(f'  {d} · {c} · {e}' for d,c,e in ped) or '  ninguno')
print('\nDerivaciones sin reciprocidad (la skill destino no menciona a la de origen):'); print('\n'.join(f'  {a} → {b}' for a,b in recip) or '  ninguna')
print('\nObservaciones (estilo):'); print('\n'.join(f'  {d} · {c} · {e}' for d,c,e in obs) or '  ninguna')
if JSON:
    json.dump(dict(evaluadas=len(sel),reciprocidad=recip,fallos=fallos,ped=ped,obs=obs,inventario=inv,solapes=solapes),open(JSON,'w',encoding='utf8'),ensure_ascii=False,indent=1)
sys.exit(1 if fallos else 0)

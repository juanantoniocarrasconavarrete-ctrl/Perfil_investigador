import glob,re,os,json,math,collections
R='/home/user/Perfil_investigador/.claude/skills'
sk={}
for f in glob.glob(R+'/*/SKILL.md'):
    d=f.split('/')[-2]; t=open(f,encoding='utf8').read()
    m=re.match(r'^---\nname: (.+)\ndescription: ([^\n]+)\n---\n(.*)$',t,re.S)
    if not m: print('SIN FRONTMATTER ESTRICTO',d); continue
    de=m.group(2).strip(); de=json.loads(de) if de.startswith('"') else de
    sk[d]=(m.group(1),de,m.group(3),os.path.dirname(f))
fails=[]
# T1 nombre=carpeta, T2 referencias a archivos existen, T3 derivaciones (→ x) apuntan a skills reales
for d,(n,de,b,p) in sk.items():
    if n!=d: fails.append(f'T1 {d}: name!={d}')
    for r in re.findall(r'`(references/[^`]+)`',b):
        if not os.path.exists(p+'/'+r): fails.append(f'T2 {d}: falta {r}')
    for x in re.findall(r'→ ([a-z0-9:-]+)',de):
        if ':' in x: continue
        if x not in sk: fails.append(f'T3 {d}: deriva a inexistente {x}')
    if len(de.split())<12 and d not in('proyecto-multidimensional',): fails.append(f'T4 {d}: descripción corta')
    if len(b.encode())>26000 and not os.path.exists(p+'/references'): fails.append(f'T5 {d}: cuerpo >26KB sin references')
print('Skills evaluadas:',len(sk)); print('\n'.join(fails) or 'T1-T5 sin fallos')
# T6 solapamiento léxico de descripciones (Jaccard)
stop=set('de la el en y a los las con para un una por del al o que se su sus no usar como es'.split())
tok=lambda s:{w for w in re.findall(r'[a-záéíóúñ0-9]+',s.lower()) if w not in stop and len(w)>3}
names=sorted(sk); print('\nT6 pares con Jaccard>=0.25:')
for i,a in enumerate(names):
    for b in names[i+1:]:
        A,B=tok(sk[a][1]),tok(sk[b][1]); j=len(A&B)/len(A|B)
        if j>=0.25: print(f'  {j:.2f} {a} ~ {b}')

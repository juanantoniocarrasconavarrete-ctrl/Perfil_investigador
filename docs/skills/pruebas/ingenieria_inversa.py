"""Pruebas de ingenieria-inversa-documental. Uso: python3 -I ingenieria_inversa.py"""
import json,subprocess,tempfile,copy
R='/home/user/Perfil_investigador/.claude/skills/ingenieria-inversa-documental/'; d=tempfile.mkdtemp(); fails=[]; n_=[0]
base=json.load(open(R+'references/ejemplo-mapa.json',encoding='utf8'))
def t(n,mod,tx,no=None,texto=True,raw=None):
    n_[0]+=1; r=copy.deepcopy(base); mod(r); open(d+'/m.json','w',encoding='utf8').write(raw if raw is not None else json.dumps(r,ensure_ascii=False))
    cmd=['python3','-I',R+'scripts/validar_mapa.py',d+'/m.json']+(['--texto',R+'references/ejemplo-documento.md'] if texto else [])
    p=subprocess.run(cmd,capture_output=True,text=True); o=p.stdout+p.stderr; ok=p.returncode==0 and tx in o and (no is None or no not in o)
    print(('OK   ' if ok else 'FALLA'),n)
    if not ok: fails.append(n); print(p.returncode,o[:500])
t('ejemplo válido: 0 datos a corregir',lambda r:None,'datos a corregir 0')
t('extracto inventado (no literal) se excluye',lambda r:r['esqueleto'][1].update(extracto='una frase que el documento nunca dice'),'no aparece literal')
t('argumento con cita inventada se excluye',lambda r:r['argumentos'][0].update(extracto='cita falsa'),'argumento A1: extracto no literal')
t('intención con un solo indicio se excluye',lambda r:r['intenciones'][0].update(indicios=r['intenciones'][0]['indicios'][:1]),'menos de 2 indicios')
t('intención sin alternativa se excluye',lambda r:r['intenciones'][0].pop('alternativa'),'sin explicación alternativa')
t('intención presentada como hecho se excluye',lambda r:r['intenciones'][0].update(estatus='hecho'),'estatus «hipotesis»')
t('confianza alta con 2 indicios se excluye',lambda r:r['intenciones'][0].update(confianza='alta'),'confianza alta exige')
t('atribución de mala fe se excluye',lambda r:r['intenciones'][0].update(hipotesis='El autor mintió para obtener la aprobación'),'atribuye motivos')
t('omisión sin expectativa con fuente se excluye',lambda r:r['omisiones'][0].update(expectativa_id='E9'),'sin expectativa con fuente')
t('sin --texto: avisa que no verificó extractos',lambda r:None,'no se verificaron',texto=False)
t('JSON ilegible no detiene',lambda r:None,'no se puede leer',raw='{x')
t('sin ninguna intención respaldada: no afirma',lambda r:r.update(intenciones=[]),'no se afirma ninguna')
print('Resultado:',f'{n_[0]-len(fails)}/{n_[0]}'); raise SystemExit(1 if fails else 0)

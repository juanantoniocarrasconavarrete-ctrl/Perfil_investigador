"""Pruebas de validar_bloom.py. Uso: python3 -I bloom.py"""
import json,subprocess,tempfile,copy
R='/home/user/Perfil_investigador/.claude/skills/revision-bloom-forense/'; d=tempfile.mkdtemp(); fails=[]
base=json.load(open(R+'references/ejemplo-matriz.json',encoding='utf8'))
def t(n,mod,tx,no=None,raw=None,texto=True):
    r=copy.deepcopy(base); mod(r); open(d+'/m.json','w',encoding='utf8').write(raw if raw is not None else json.dumps(r,ensure_ascii=False))
    a=['python3','-I',R+'scripts/validar_bloom.py',d+'/m.json']+(['--texto',R+'references/ejemplo-documento.md'] if texto else [])
    p=subprocess.run(a,capture_output=True,text=True); o=p.stdout+p.stderr
    ok=p.returncode==0 and tx in o and (no is None or no not in o)
    print(('OK   ' if ok else 'FALLA'),n)
    if not ok: fails.append(n); print(p.returncode,o[:500])
E=lambda r,i:[e for e in r['elementos'] if e['id']==i][0]
t('ejemplo: calcula desalineación actividad/evaluación vs resultado',lambda r:None,'A1 · exige recordar y el resultado RA1 exige aplicar')
t('resultado sin actividad ni evaluación',lambda r:None,'RA3 · resultado sin actividad asociada')
t('verbo fuera del léxico: nivel del revisor, marcado como juicio',lambda r:None,'juicio, no verificado')
t('verbo fuera del léxico sin nivel: no se calcula',lambda r:E(r,'RA1').pop('nivel_declarado'),'sin nivel_declarado; no se calcula')
t('nivel declarado incongruente con el verbo: se excluye',lambda r:E(r,'A2').update(nivel_declarado='crear'),'no corresponde al verbo')
t('extracto inventado: se excluye',lambda r:E(r,'A2')['evidencia'].update(extracto='Los estudiantes diseñan un simulador'),'no aparece literal')
t('sin --texto: avisa que no verificó extractos',lambda r:None,'sin --texto',texto=False)
t('desalineado sin mejora: se excluye (crítica regenerativa)',lambda r:E(r,'E1').pop('mejora'),'exige brecha y mejora')
t('«alineado» que contradice el cálculo: lo señala',lambda r:E(r,'A1').update(diagnostico='alineado'),'contradice su diagnóstico')
t('no evidenciado sin impacto: se excluye',lambda r:r['elementos'].append({'id':'X1','tipo':'actividad','diagnostico':'no_evidenciado'}),'exige explicar el impacto')
t('actividad sin resultado asociado: sin trazabilidad',lambda r:E(r,'A2').pop('resultado_asociado'),'A2 · sin trazabilidad')
t('JSON ilegible: brecha y exit 0',lambda r:None,'no se puede leer',raw='{no')
t('datos vacíos: no se cae',lambda r:None,'Elementos válidos 0',raw='{}')
print('Resultado:',f'{13-len(fails)}/13'); raise SystemExit(1 if fails else 0)

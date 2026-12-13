"""Pruebas de gestor-de-proyectos. Uso: python3 -I gestor_proyectos.py"""
import json,subprocess,tempfile,copy
R='/home/user/Perfil_investigador/.claude/skills/gestor-de-proyectos/'; d=tempfile.mkdtemp(); fails=[]
base=json.load(open(R+'references/ejemplo-proyecto.json',encoding='utf8'))
def t(n,mod,tx,no=None,raw=None):
    r=copy.deepcopy(base); mod(r); open(d+'/p.json','w',encoding='utf8').write(raw if raw is not None else json.dumps(r,ensure_ascii=False))
    p=subprocess.run(['python3','-I',R+'scripts/tablero_proyecto.py',d+'/p.json'],capture_output=True,text=True); o=p.stdout+p.stderr
    ok=p.returncode==0 and tx in o and (no is None or no not in o)
    print(('OK   ' if ok else 'FALLA'),n)
    if not ok: fails.append(n); print(p.returncode,o[:600])
t('ejemplo: detecta sobregasto, atraso, inicio antes de predecesora',lambda r:None,'gastado 95,000 > presupuestado 90,000')
t('valor ganado con método declarado',lambda r:None,'SPI 0.63')
t('sin método declarado: no calcula valor ganado',lambda r:r['presupuesto'].pop('metodo_valor_planificado'),'valor ganado no calculado','SPI')
t('suma de partidas distinta del total: avisa y sigue',lambda r:r['presupuesto'].update(total=999),'suma de partidas')
t('idea aprobada sin reflejo en el plan',lambda r:None,'sin tarea ni partida')
t('idea aprobada con tarea asociada: sin hallazgo',lambda r:r['ideas'][0].update(tarea_asociada='T3'),'Tablero','Idea aprobada')
t('dependencia inexistente: avisa y sigue',lambda r:r['tareas'][2].update(depende_de=['T9']),'dependencia inexistente T9')
t('ciclo de dependencias: avisa y sigue',lambda r:(r['tareas'][0].update(depende_de=['T3'])),'dependencias con ciclo')
t('sin riesgos: brecha, no detiene',lambda r:r.pop('riesgos'),'sin registro de riesgos')
t('JSON ilegible: brecha y exit 0',lambda r:None,'no se puede leer',raw='{no')
t('datos vacíos: no se cae',lambda r:None,'Tablero',raw='{}')
print('Resultado:',f'{11-len(fails)}/11'); raise SystemExit(1 if fails else 0)

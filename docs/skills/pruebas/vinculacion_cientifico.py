"""Pruebas de asistente-de-vinculacion y asistente-cientifico. Uso: python3 -I vinculacion_cientifico.py"""
import json,subprocess,tempfile,copy
R='/home/user/Perfil_investigador/.claude/skills/'; d=tempfile.mkdtemp(); fails=[]; n_=[0]
def run(skill,script,ref,mod,tx,no=None,raw=None):
    base=json.load(open(R+skill+'/references/'+ref,encoding='utf8')); r=copy.deepcopy(base); mod(r)
    open(d+'/p.json','w',encoding='utf8').write(raw if raw is not None else json.dumps(r,ensure_ascii=False))
    return subprocess.run(['python3','-I',R+skill+'/scripts/'+script,d+'/p.json'],capture_output=True,text=True)
def t(n,skill,script,ref,mod,tx,no=None,raw=None):
    n_[0]+=1; p=run(skill,script,ref,mod,tx,no,raw); o=p.stdout+p.stderr
    ok=p.returncode==0 and tx in o and (no is None or no not in o)
    print(('OK   ' if ok else 'FALLA'),n)
    if not ok: fails.append(n); print(p.returncode,o[:500])
V=('asistente-de-vinculacion','validar_vinculacion.py','ejemplo-vinculacion.json')
t('vinculación: ejemplo válido',*V,lambda r:None,'datos a corregir 0 · brechas 0')
t('tarea sin fuente se excluye (no describe realidad de memoria)',*V,lambda r:r['tareas_actuales'][0].pop('fuente'),'sin fuente válida')
t('fuente sin fecha se excluye',*V,lambda r:r['tareas_actuales'][1]['fuente'].pop('fecha'),'sin fecha')
t('sin ninguna evidencia: brecha y sigue',*V,lambda r:r.update(tareas_actuales=[]),'no se describe la realidad laboral')
t('competencia sin tarea con evidencia se excluye',*V,lambda r:r['competencias'][0].update(tareas=['T9']),'no se liga a ninguna tarea')
t('caso con riesgo físico sin seguridad se excluye',*V,lambda r:r['casos'][1].pop('seguridad'),'riesgo físico sin medidas')
t('caso sin presupuesto declarado se excluye',*V,lambda r:r['casos'][0].pop('presupuesto_clp'),'presupuesto_clp debe ser un número declarado')
t('competencia sin caso: brecha',*V,lambda r:r['casos'].pop(),'sin caso que la desarrolle')
t('vinculación: JSON ilegible no detiene',*V,lambda r:None,'no se puede leer',raw='{x')
F=('asistente-cientifico','validar_ficha.py','ejemplo-ficha.json')
t('ficha: ejemplo válido con fuente no verificada declarada',*F,lambda r:None,'fuente F1 no verificada')
t('concepto sin fuente se excluye',*F,lambda r:r['conceptos'][0].update(fuente_id='F9'),'sin fuente válida')
t('fuente de memoria (origen inválido) se excluye',*F,lambda r:r['fuentes'][0].update(origen='memoria'),'nunca de memoria')
t('gancho sin marca de ficción se excluye',*F,lambda r:r['gancho'].pop('ficcion'),'debe marcarse ficcion=true')
t('gancho con cifras se excluye',*F,lambda r:r['gancho'].update(texto='Quedan 72 horas de oxígeno'),'la ficción no lleva cifras')
t('dato de gráfico sin fuente se excluye',*F,lambda r:r['visual']['datos'][0].update(fuente_id='X'),'sin fuente válida o sin valor')
t('menos de 3 preguntas: brecha',*F,lambda r:r['preguntas'].pop(),'menos de 3 preguntas')
t('sin literatura: no afirma nada',*F,lambda r:r.update(fuentes=[]),'sin literatura')
t('ficha: JSON ilegible no detiene',*F,lambda r:None,'no se puede leer',raw='{x')
print('Resultado:',f'{n_[0]-len(fails)}/{n_[0]}'); raise SystemExit(1 if fails else 0)

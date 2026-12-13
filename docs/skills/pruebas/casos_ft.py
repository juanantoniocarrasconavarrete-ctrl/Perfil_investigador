"""Pruebas de disenador-de-casos-ft. Uso: python3 -I casos_ft.py"""
import json,subprocess,tempfile,copy
R='/home/user/Perfil_investigador/.claude/skills/disenador-de-casos-ft/'
V=R+'scripts/validar_caso.py'; base=json.load(open(R+'references/ejemplo-caso.json',encoding='utf8')); d=tempfile.mkdtemp(); fails=[]
def t(n,mod,rc_esp,txt=None):
    c=copy.deepcopy(base); mod(c); json.dump(c,open(d+'/c.json','w',encoding='utf8'),ensure_ascii=False)
    p=subprocess.run(['python3','-I',V,d+'/c.json'],capture_output=True,text=True); ok=p.returncode==rc_esp and (txt is None or txt in p.stdout)
    print(('OK   ' if ok else 'FALLA'),n)
    if not ok: fails.append(n); print(p.stdout)
t('positivo (con avisos [BRECHA])',lambda c:None,0,'[BRECHA]')
t('menos de 3 actores',lambda c:c.update(actores=c['actores'][:2]),1,'≥3 actores')
t('actor sin interés',lambda c:c['actores'][0].pop('interes'),1,'sin interés')
t('4 actos',lambda c:c['actos'].append(dict(c['actos'][0],id='A4')),1,'exactamente 3 actos')
t('solo 2 pistas',lambda c:c.update(pistas=c['pistas'][:2]),1,'3 pistas')
t('pista entrega la solución',lambda c:c['pistas'][2].update(texto='La solución es rediseñar los turnos y las cargas del área.'),1,'entrega la solución')
t('pista con acto inexistente',lambda c:c['pistas'][0].update(acto='A9'),1,'acto inexistente')
t('pistas no progresan con los actos',lambda c:(c['pistas'][0].update(acto='A3'),c['pistas'][2].update(acto='A1')),1,'no avanzan')
t('eslabón sin fuente ni marca',lambda c:c['cadena_causal'][0].pop('verificacion'),1,'sin verificación')
t('norma sin aplicación',lambda c:c['normativa'][0].pop('aplicacion'),1,'sin aplicación')
t('rúbrica exigencia 60',lambda c:c['rubrica'].update(exigencia=60),1,'70 %')
t('rúbrica no suma 100',lambda c:c['rubrica']['criterios'][0].update(puntos=10),1,'no suman 100')
t('quiebre sin evidencia',lambda c:c['quiebre_cognitivo'].pop('evidencia_contraria'),1,'evidencia_contraria')
t('por verificar sin brechas_datos',lambda c:c.update(brechas_datos=[]),1,'brechas_datos')
t('todo verificado sin brechas',lambda c:(c['cadena_causal'][1].pop('por_verificar'),c['cadena_causal'][1].update(verificacion='Estudio X, tabla 2'),c['normativa'][0].update(verificada=True),c.update(brechas_datos=[])),0)
print('\nRESULTADO:','todas pasan' if not fails else 'fallan: '+', '.join(fails)); raise SystemExit(1 if fails else 0)

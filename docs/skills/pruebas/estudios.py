"""Pruebas de disenador-de-estudios: 1 positivo, negativos y avisos. Uso: python3 -I estudios.py"""
import json,subprocess,tempfile,copy
R='/home/user/Perfil_investigador/.claude/skills/disenador-de-estudios/'
V=R+'scripts/validar_estudio.py'; base=json.load(open(R+'references/ejemplo-estudio.json',encoding='utf8'))
d=tempfile.mkdtemp(); fails=[]
def run(r):
    json.dump(r,open(d+'/e.json','w',encoding='utf8'),ensure_ascii=False); p=subprocess.run(['python3','-I',V,d+'/e.json'],capture_output=True,text=True); return p.returncode,p.stdout
def t(n,mod,rc_esp,txt=None):
    r=copy.deepcopy(base); mod(r); rc,out=run(r); ok=rc==rc_esp and (txt is None or txt in out)
    print(('OK   ' if ok else 'FALLA'),n,'rc=',rc)
    if not ok: fails.append(n); print(out)
t('positivo',lambda r:None,0,'[BRECHA]' if False else 'AVISO')
t('causal sin grupo de comparación',lambda r:r['grupo_comparacion'].update(existe=False),1,'sin grupo de comparación')
t('causal con diseño pre-post',lambda r:r['diseno'].update(tipo='pre-post'),1,'no sostenida por diseño')
t('afirmación asociativa con pre-post: válido',lambda r:(r.update(tipo_afirmacion='asociativa'),r['diseno'].update(tipo='pre-post')),0)
t('cuasi sin emparejamiento',lambda r:r['grupo_comparacion'].pop('emparejamiento'),1,'sin emparejamiento')
t('falta amenaza atrición',lambda r:r.update(amenazas=[a for a in r['amenazas'] if a['tipo']!='atricion']),1,'atricion')
t('amenaza sin control ni razón',lambda r:r['amenazas'][0].pop('control'),1,'sin control ni razón')
t('hipótesis sin técnica',lambda r:r['hipotesis'][0].update(analisis='A9'),1,'sin técnica de análisis')
t('hipótesis con variable inexistente',lambda r:r['hipotesis'][0].update(variable_dependiente='V9'),1,'inexistente')
t('causal sin confusoras',lambda r:r.update(variables=[v for v in r['variables'] if v['rol']!='confusora']),1,'sin variables confusoras')
t('análisis causal sin control de confusoras',lambda r:r['plan_analisis'][0].update(confusoras=[]),1,'sin control de confusoras')
t('muestra.n ausente sin brecha',lambda r:r.update(brechas_datos=[]),1,'sin [BRECHA]')
t('n inventado inválido',lambda r:r['muestra'].update(n=-5),1,'entero positivo')
t('una sola medición en causal',lambda r:r.update(mediciones=r['mediciones'][:1]),1,'una sola medición')
t('n entregado por el usuario',lambda r:(r['muestra'].update(n=120),r.update(brechas_datos=[])),0)
t('variable sin instrumento',lambda r:r['variables'][0].pop('instrumento'),1,'falta instrumento')
print('\nRESULTADO:','todas pasan' if not fails else 'fallan: '+', '.join(fails)); raise SystemExit(1 if fails else 0)

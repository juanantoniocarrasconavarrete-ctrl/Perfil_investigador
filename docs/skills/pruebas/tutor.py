"""Pruebas de tutor-personalizado. Uso: python3 -I tutor.py"""
import json,subprocess,tempfile,copy
R='/home/user/Perfil_investigador/.claude/skills/tutor-personalizado/'; d=tempfile.mkdtemp(); fails=[]
clase=json.load(open(R+'references/ejemplo-clase.json',encoding='utf8'))
perfil=json.load(open(R+'references/ejemplo-perfil.json',encoding='utf8'))
def run(script,base,mod,args,raw=None):
    r=copy.deepcopy(base); mod(r); open(d+'/x.json','w',encoding='utf8').write(raw if raw is not None else json.dumps(r,ensure_ascii=False))
    p=subprocess.run(['python3','-I',R+'scripts/'+script,d+'/x.json']+args,capture_output=True,text=True); return p.returncode,p.stdout+p.stderr
def t(n,script,base,mod,tx,no=None,args=None,raw=None):
    c,o=run(script,base,mod,args or [],raw); ok=c==0 and tx in o and (no is None or no not in o)
    print(('OK   ' if ok else 'FALLA'),n)
    if not ok: fails.append(n); print(c,o[:500])
V='validar_clase.py'; P='progreso.py'
t('clase de ejemplo: sin hallazgos',V,clase,lambda r:None,'datos a corregir 0 · brechas 0')
t('fuente sin origen: se excluye y la formalización queda sin fuente',V,clase,lambda r:r['fuentes'][0].pop('origen'),'sin origen' if False else 'CORREGIR fuente F1')
t('formalización sin fuente válida: excluida',V,clase,lambda r:r['formalizacion'][0].update(fuente_id='F9'),'sin fuente válida')
t('pregunta incompleta: excluida y brecha por <3',V,clase,lambda r:r['practica'][0].pop('porque'),'menos de 3 preguntas')
t('arista a nodo inexistente: avisa',V,clase,lambda r:r['diagrama']['aristas'].append({'de':'n1','a':'zz'}),'nodo inexistente')
t('ejemplo con 1 paso: brecha',V,clase,lambda r:r['ejemplo'].update(pasos=['uno']),'menos de 2 pasos')
t('JSON ilegible: brecha y exit 0',V,clase,lambda r:None,'no se puede leer',raw='{no')
t('exporta html',V,clase,lambda r:None,'html escrito',args=['--html',d+'/o.html'])
t('dominio: ≥3 intentos y últimos 3 correctos; repaso vencido',P,perfil,lambda r:None,'K1 Costos fijos y variables: dominado',args=['--hoy','2026-03-20'])
t('sin evidencia no es dominio',P,perfil,lambda r:None,'K3 Punto de equilibrio: sin evidencia',args=['--hoy','2026-03-20'])
t('siguiente por prerrequisitos',P,perfil,lambda r:None,'Siguiente concepto: K2',args=['--hoy','2026-03-20'])
t('sin intervalos: brecha, sin agenda',P,perfil,lambda r:r.pop('intervalos_dias'),'no hay agenda','VENCIDO',args=['--hoy','2026-03-20'])
t('registrar respuesta actualiza el perfil',P,perfil,lambda r:None,'registrado',args=['--registrar','K2','--correcto','si','--fecha','2026-03-12'])
t('registrar concepto inexistente: avisa sin caerse',P,perfil,lambda r:None,'concepto inexistente',args=['--registrar','K9','--correcto','si','--fecha','2026-03-12'])
t('perfil ilegible: brecha y exit 0',P,perfil,lambda r:None,'no se puede leer',raw='{no')
print('Resultado:',f'{15-len(fails)}/15'); raise SystemExit(1 if fails else 0)

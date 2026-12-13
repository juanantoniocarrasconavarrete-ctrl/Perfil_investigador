"""Pruebas de disenador-de-rubricas: positivo, negativos e integración con TITO. Uso: python3 -I rubricas.py"""
import json,subprocess,tempfile,os,copy
R='/home/user/Perfil_investigador/.claude/skills/'
V=R+'disenador-de-rubricas/scripts/validar_rubrica.py'; TITO=R+'tito/scripts/validar_handoff.py'
base=json.load(open(R+'disenador-de-rubricas/references/ejemplo-rubrica.json',encoding='utf8'))
d=tempfile.mkdtemp(); fails=[]
def run(cmd): p=subprocess.run(['python3','-I']+cmd,capture_output=True,text=True); return p.returncode,p.stdout
def caso(nombre,mod,esperado_err):
    r=copy.deepcopy(base); mod(r); f=d+'/r.json'; json.dump(r,open(f,'w',encoding='utf8'),ensure_ascii=False)
    rc,out=run([V,f]); ok=(rc==1)==esperado_err and (not esperado_err or any(t in out for t in esperado_err_t[nombre]))
    print(('OK   ' if ok else 'FALLA'),nombre,'rc=',rc); 
    if not ok: fails.append(nombre); print(out)
esperado_err_t={}
def neg(n,mod,txt): esperado_err_t[n]=[txt]; caso(n,mod,True)
caso('positivo',lambda r:None,False)
neg('pesos suman 90',lambda r:r['criterios'][1].update(ponderacion=50),'ponderaciones suman 90')
neg('falta nivel 50',lambda r:r['criterios'][0]['descriptores'].pop('50'),'faltan descriptores')
neg('descriptores idénticos',lambda r:r['criterios'][0]['descriptores'].update({'75':r['criterios'][0]['descriptores']['100']}),'idénticos')
neg('descriptores casi idénticos',lambda r:r['criterios'][1]['descriptores'].update({'75':r['criterios'][1]['descriptores']['100']+' Además.'}),'casi idénticos')
neg('sin evidencia',lambda r:r['criterios'][0].pop('evidencia'),'falta evidencia')
neg('sin nivel 100',lambda r:r.update(niveles=[n for n in r['niveles'] if n['pct']!=100]),'falta nivel de 100')
neg('exigencia fuera de rango',lambda r:r.update(exigencia=150),'exigencia debe ser')
# aviso por término vago (no debe ser error)
r=copy.deepcopy(base); r['criterios'][0]['descriptores']['50']='El trabajo es bueno en general sobre los costos del negocio presentado.'
json.dump(r,open(d+'/v.json','w',encoding='utf8'),ensure_ascii=False); rc,out=run([V,d+'/v.json'])
ok=rc==0 and 'término no observable' in out; print(('OK   ' if ok else 'FALLA'),'vaguedad = aviso, no error'); 
if not ok: fails.append('vaguedad'); print(out)
# integración con TITO: la rúbrica generada alimenta validar_handoff --rubrica
md=d+'/rubrica.md'; run([V,R+'disenador-de-rubricas/references/ejemplo-rubrica.json','--md',md])
desc=base['criterios'][1]['descriptores']
def handoff(cita,nivel):
    return {"version":"1","documento":"x","rubrica":{"minimo":None,"total":100,"criterios":[
     {"id":"C1","nombre":"a","ponderacion":40,"nivel_asignado":100,"puntaje":40,"descriptores":base['criterios'][0]['descriptores']},
     {"id":"C2","nombre":"b","ponderacion":60,"nivel_asignado":nivel,"puntaje":60*nivel/100,"descriptores":desc}]},
     "brechas":[{"id":"B-01","criterio":"C2","severidad":"MODERADA","ubicacion":"s1","evidencia":"texto","cierre":"c","dato_autor":False,"descriptor_no_cumplido":cita}],
     "intocables":[],"observaciones_fuera_de_rubrica":[]}
for nombre,cita,esp in [('integración TITO: cita literal válida',desc['100'],0),('integración TITO: cita inventada rechazada','Incluye análisis de sensibilidad del punto de equilibrio',1)]:
    json.dump(handoff(cita,75),open(d+'/h.json','w',encoding='utf8'),ensure_ascii=False)
    open(d+'/v1.md','w').write('texto')
    rc,out=run([TITO,d+'/h.json','--v1',d+'/v1.md','--rubrica',md]); ok=rc==esp
    print(('OK   ' if ok else 'FALLA'),nombre,'rc=',rc)
    if not ok: fails.append(nombre); print(out)
print('\nRESULTADO:','todas pasan' if not fails else 'fallan: '+', '.join(fails)); raise SystemExit(1 if fails else 0)

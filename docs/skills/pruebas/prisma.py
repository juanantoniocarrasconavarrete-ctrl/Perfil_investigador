"""Pruebas de asistente-prisma. Uso: python3 -I prisma.py"""
import json,subprocess,tempfile,copy
R='/home/user/Perfil_investigador/.claude/skills/asistente-prisma/'; d=tempfile.mkdtemp(); fails=[]
base=json.load(open(R+'references/ejemplo-prisma.json',encoding='utf8'))
def t(n,mod,rc,tx=None):
    r=copy.deepcopy(base); mod(r); json.dump(r,open(d+'/p.json','w',encoding='utf8'),ensure_ascii=False)
    p=subprocess.run(['python3','-I',R+'scripts/verificar_prisma.py',d+'/p.json'],capture_output=True,text=True); ok=p.returncode==rc and (tx is None or tx in p.stdout)
    print(('OK   ' if ok else 'FALLA'),n)
    if not ok: fails.append(n); print(p.stdout)
t('ejemplo válido con brechas declaradas',lambda r:None,0,'[BRECHA]')
t('ítem ausente',lambda r:r['items'].pop('9'),1,'ítem 9 ausente')
t('cumple sin ubicación',lambda r:r['items']['3'].update(estado='cumple',ubicacion=''),1,'sin ubicación')
t('no_aplica sin justificación',lambda r:r['items']['3'].update(estado='no_aplica',justificacion='n/a'),1,'sin justificación')
t('estado inválido',lambda r:r['items']['3'].update(estado='ok'),1,'estado inválido')
t('título sin identificar revisión sistemática',lambda r:r.update(titulo='Ergonomía en bodegas'),1,'ítem 1')
t('sin registro declarado',lambda r:r.pop('registro'),1,'falta registro')
t('registrada sin número',lambda r:r.update(registro={'registrada':True,'plataforma':'X'}),1,'plataforma y número')
t('flujo no cuadra',lambda r:r['flujo'].update(cribados=99),1,'flujo')
t('exclusión sin motivo',lambda r:r['flujo']['excluidos_motivos'][0].update(motivo=''),1,'sin motivo')
t('flujo incompleto',lambda r:r['flujo'].pop('incluidos'),1,'incompleto')
t('ítem desconocido',lambda r:r['items'].update({'99':{'estado':'pendiente'}}),1,'desconocido')
print('Resultado:',f'{12-len(fails)}/12'); raise SystemExit(1 if fails else 0)

"""Pruebas de validar_dictamen.py. Uso: python3 -I dictamen.py"""
import json,subprocess,tempfile,copy
R='/home/user/Perfil_investigador/.claude/skills/evaluador-academico-metodologico-pro/'; d=tempfile.mkdtemp(); fails=[]
base=json.load(open(R+'references/ejemplo-dictamen.json',encoding='utf8'))
def t(n,mod,tx,no=None,raw=None,texto=True):
    r=copy.deepcopy(base); mod(r); open(d+'/d.json','w',encoding='utf8').write(raw if raw is not None else json.dumps(r,ensure_ascii=False))
    a=['python3','-I',R+'scripts/validar_dictamen.py',d+'/d.json']+(['--texto',R+'references/ejemplo-documento.md'] if texto else [])
    p=subprocess.run(a,capture_output=True,text=True); o=p.stdout+p.stderr
    ok=p.returncode==0 and tx in o and (no is None or no not in o)
    print(('OK   ' if ok else 'FALLA'),n)
    if not ok: fails.append(n); print(p.returncode,o[:500])
D=lambda r,k:[x for x in r['dimensiones'] if x['id']==k][0]
t('ejemplo: deriva «Requiere revisiones mayores»',lambda r:None,'derivado: Requiere revisiones mayores','CORREGIR')
t('extracto inventado: excluye la dimensión',lambda r:D(r,'rigor')['hallazgos'][0].update(extracto='Hubo grupo de control aleatorizado'),'no aparece literal')
t('extracto de más de 25 palabras',lambda r:D(r,'rigor')['hallazgos'][0].update(extracto=' '.join(['palabra']*30)),'máx. ~25')
t('«No Aplica» sin motivo: se excluye',lambda r:D(r,'integridad').pop('motivo_no_aplica'),'exige motivo')
t('Medio sin observación crítica: se excluye',lambda r:D(r,'encuadre').pop('observacion'),'exige observación')
t('dictamen declarado distinto del derivado sin justificar',lambda r:r.update(dictamen='Aceptable'),'difiere del derivado')
t('desviación justificada: se acepta',lambda r:r.update(dictamen='Aceptable',desviacion_justificada='criterio experto'),'datos a corregir 0')
t('señal de integridad como acusación: se excluye',lambda r:r.update(senales_integridad=[{'estatus':'fraude','extracto':'x'}]),'nunca acusación cerrada')
t('Bajo en rigor sin declarar irreparable: la regla no lo cubre',lambda r:D(r,'rigor').update(nivel='Bajo',observacion='sin diseño'),'la regla no lo cubre')
t('Bajo en rigor con validez comprometida: inválido',lambda r:(D(r,'rigor').update(nivel='Bajo',observacion='sin diseño'),r.update(compromete_validez_irreparable=True,dictamen='Metodológicamente inválido')),'derivado: Metodológicamente inválido')
t('solape Aceptable/Menores: lo declara y propone el más severo',lambda r:(D(r,'encuadre').update(nivel='Alto'),D(r,'rigor').update(nivel='Alto'),D(r,'evidencia').update(nivel='Medio',observacion='x'),D(r,'discusion').update(nivel='Alto'),r.update(dictamen='Requiere revisiones menores')),'se solapa')
t('no evaluable con confianza Alto: contradicción',lambda r:(D(r,'evidencia').update(nivel='no_evaluable'),r.update(confianza='Alto')),'incompatible')
t('más de 3 recomendaciones',lambda r:r.update(recomendaciones=[{'dimension':'x','texto':'a'}]*4),'máximo 3')
t('dimensión faltante: no deriva',lambda r:r['dimensiones'].pop(),'no derivable')
t('JSON ilegible: brecha y exit 0',lambda r:None,'no se puede leer',raw='{no')
t('sin --texto: avisa',lambda r:None,'sin --texto',texto=False)
print('Resultado:',f'{16-len(fails)}/16'); raise SystemExit(1 if fails else 0)

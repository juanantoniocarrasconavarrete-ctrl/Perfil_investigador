"""Ejecuta cada skill con script sobre sus ejemplos sintéticos y guarda la salida real en /tmp/ejemplos.json (la usa build.py).
Uso: python3 -I ejemplos.py"""
import json,subprocess,tempfile,os
import numpy as np,pandas as pd
R='/home/user/Perfil_investigador/.claude/skills/'; P='/home/user/Perfil_investigador/docs/skills/pruebas/'; d=tempfile.mkdtemp()
def run(*a):
    p=subprocess.run(['python3','-I',*a],capture_output=True,text=True); return (p.stdout+p.stderr).strip()
def head(s,n=16): L=s.split('\n'); return '\n'.join(L[:n]+(['…'] if len(L)>n else []))
rng=np.random.default_rng(3); n=1500; exp=rng.integers(0,6,n); t=(rng.random(n)<.5).astype(int)
y=(rng.random(n)<1/(1+np.exp(-(-0.6+0.9*t+0.15*exp)))).astype(float)
pd.DataFrame(dict(participa=t,exp_previa=exp,empleo6m=y)).to_csv(d+'/d.csv',index=False)
E=[
('disenador-de-rubricas','Valida una rúbrica y la exporta al formato que lee TITO','python3 validar_rubrica.py rubrica.json --md rubrica.md',
 head(run(R+'disenador-de-rubricas/scripts/validar_rubrica.py',R+'disenador-de-rubricas/references/ejemplo-rubrica.json','--md',d+'/r.md')+'\n---- rubrica.md ----\n'+open(d+'/r.md',encoding='utf8').read(),14)),
('disenador-de-estudios','Valida el diseño de un estudio (variables, grupo de control, plan de análisis)','python3 validar_estudio.py estudio.json',
 head(run(R+'disenador-de-estudios/scripts/validar_estudio.py',R+'disenador-de-estudios/references/ejemplo-estudio.json'))),
('analista-de-estudios','Ejecuta solo el plan de análisis declarado y reporta efecto con IC95 % y límites causales (datos sintéticos)','python3 analizar_estudio.py estudio.json datos.csv',
 head(run(R+'analista-de-estudios/scripts/analizar_estudio.py',R+'disenador-de-estudios/references/ejemplo-estudio.json',d+'/d.csv'),18)),
('disenador-de-casos-ft','Valida un caso FICHTE-TECH (3 actos, 3 pistas, cadena causal, rúbrica de 100 puntos)','python3 validar_caso.py caso.json',
 head(run(R+'disenador-de-casos-ft/scripts/validar_caso.py',R+'disenador-de-casos-ft/references/ejemplo-caso.json'))),
('sintesis-de-evidencia','Valida el protocolo, el flujo de selección y la certeza de una revisión','python3 validar_revision.py revision.json',
 head(run(R+'sintesis-de-evidencia/scripts/validar_revision.py',R+'sintesis-de-evidencia/references/ejemplo-revision.json'))),
('asistente-prisma','Controla el reporte PRISMA 2020 y dibuja el flujo','python3 verificar_prisma.py prisma.json',
 (lambda o:'\n'.join(o.split('\n')[:6]+['…']+o.split('\n')[-1:]))(run(R+'asistente-prisma/scripts/verificar_prisma.py',R+'asistente-prisma/references/ejemplo-prisma.json'))),
('verificador-de-referencias','Cruza citas y referencias, duplicados, años y DOI','python3 verificar_refs.py texto.md',
 head(run(R+'verificador-de-referencias/scripts/verificar_refs.py',R+'verificador-de-referencias/references/ejemplo-texto.md'))),
('asistente-de-vinculacion','Levanta con evidencia la realidad laboral de una especialidad y valida casos prácticos ejecutables','python3 validar_vinculacion.py vinculacion.json --md vinculacion.md',
 head(run(R+'asistente-de-vinculacion/scripts/validar_vinculacion.py',R+'asistente-de-vinculacion/references/ejemplo-vinculacion.json','--md',d+'/v.md')+'\n---- vinculacion.md ----\n'+open(d+'/v.md',encoding='utf8').read(),22)),
('asistente-cientifico','Valida una ficha científica (fuentes, ficción separada de los datos, gráfico con fuente) y la exporta como tarjeta HTML','python3 validar_ficha.py ficha.json --html ficha.html',
 head(run(R+'asistente-cientifico/scripts/validar_ficha.py',R+'asistente-cientifico/references/ejemplo-ficha.json','--html',d+'/f.html'))),
('tutor-personalizado','Valida una clase en capas (fuentes, ejemplo trabajado, diagrama) y lleva el progreso del alumno solo con respuestas registradas','python3 validar_clase.py clase.json --html clase.html · python3 progreso.py perfil.json',
 head(run(R+'tutor-personalizado/scripts/validar_clase.py',R+'tutor-personalizado/references/ejemplo-clase.json','--html',d+'/c.html')+'\n---- progreso ----\n'+run(R+'tutor-personalizado/scripts/progreso.py',R+'tutor-personalizado/references/ejemplo-perfil.json','--hoy','2026-03-20'))),
('revision-bloom-forense','Cruza verbo, nivel Bloom, actividad y evaluación: extractos literales, desalineaciones calculadas y trazabilidad por resultado','python3 validar_bloom.py matriz.json --texto documento.md --md matriz.md',
 head(run(R+'revision-bloom-forense/scripts/validar_bloom.py',R+'revision-bloom-forense/references/ejemplo-matriz.json','--texto',R+'revision-bloom-forense/references/ejemplo-documento.md','--md',d+'/b.md'))),
('evaluador-academico-metodologico-pro','Deriva el dictamen con la regla de la skill desde la matriz de 5 dimensiones; verifica extractos literales y declara solapes de la regla','python3 validar_dictamen.py dictamen.json --texto manuscrito.md --md dictamen.md',
 head(run(R+'evaluador-academico-metodologico-pro/scripts/validar_dictamen.py',R+'evaluador-academico-metodologico-pro/references/ejemplo-dictamen.json','--texto',R+'evaluador-academico-metodologico-pro/references/ejemplo-documento.md','--md',d+'/dd.md'))),
('ingenieria-inversa-documental','Reconstruye esqueleto, argumentos, omisiones e intenciones (como hipótesis) con extractos verificados contra el texto','python3 validar_mapa.py mapa.json --texto documento.md --md mapa.md',
 head(run(R+'ingenieria-inversa-documental/scripts/validar_mapa.py',R+'ingenieria-inversa-documental/references/ejemplo-mapa.json','--texto',R+'ingenieria-inversa-documental/references/ejemplo-documento.md','--md',d+'/m.md')+'\n---- mapa.md ----\n'+open(d+'/m.md',encoding='utf8').read(),24)),
('gestor-de-proyectos','Arma el tablero de un proyecto en curso (finanzas, plan, riesgos, ideas) y sugiere la skill para cada hallazgo; no detiene el trabajo','python3 tablero_proyecto.py proyecto.json',
 head(run(R+'gestor-de-proyectos/scripts/tablero_proyecto.py',R+'gestor-de-proyectos/references/ejemplo-proyecto.json'),30)),
('tito','Valida el traspaso de TITO: cada brecha cita un descriptor literal de la rúbrica','python3 validar_handoff.py handoff.json --v1 v1.md',
 head(run(R+'tito/scripts/validar_handoff.py',P+'caso-manejo-cargas/handoff.json','--v1',P+'caso-manejo-cargas/v1.md','--rubrica',P+'caso-manejo-cargas/rubrica.md'))),
('taller-de-skills','Audita todas las skills: estructura, solapes, claridad pedagógica','python3 analizar.py',
 head(run(R+'taller-de-skills/scripts/analizar.py'),16)),
]
json.dump([dict(skill=a,que=b,cmd=c,salida=s) for a,b,c,s in E],open('/tmp/ejemplos.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
for a,_,_,s in E: print('==',a,'\n',s[:300])

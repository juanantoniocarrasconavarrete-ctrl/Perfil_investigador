import glob,re,os,json,math,collections
SRC=glob.glob(os.path.expanduser('~/.claude/plugins/synced/*/'))[0]
R='/home/user/Perfil_investigador/.claude/skills'
def fm(t):
    m=re.match(r'^---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---',t); d=m.group(2).strip()
    return m.group(1).strip('"'), (json.loads(d) if d.startswith('"') else d)
new={};old={}
for f in glob.glob(R+'/*/SKILL.md'):
    n,d=fm(open(f,encoding='utf8').read()); new[n]=re.split(r'No usar',d)[0]
import json as _j
CUSTOM=set('tata teo corfo-agente-gestion-proyectos corfo-calendario-programas estilo-redaccion analizador-casos-diabetes-adolescentes agente-vigilante-tegnologico agente informes-profesionales proyecto-multidimencional analisis-critico facilitador-de-conector evaluador-academico-metodologico-pro analisis-de-inteligencia generador-vr-gamificado analisis-blomm vigilancia-tegnologica brechas-nuevas-investigativas documentos-tecnicos formato-de-informes-duoc bucle revisor-de-pruebas asistente-pedagogico investigador-perplexityu investigador-pro crea-prompt revisor-academico-maestro analizador-de-procesos-de-practuica retroalimentacion brechas investigador-serio detector-de-brechas colaboratito casito pensador apoyador-pedagogico desarrollador-de-contenidos'.split())
for f in glob.glob(SRC+'*/skills/*/SKILL.md'):
    n=f.split('/')[-2]
    if n not in CUSTOM: continue
    try: old[n]=fm(open(f,encoding='utf8').read())[1]
    except Exception: pass
# (frase, esperado nuevo, aceptables viejos)
T=[
("Necesito el estado del arte con fuentes verificables sobre aprendizaje inmersivo en construcción",'investigador-pro',['investigador-pro','investigador-perplexityu','investigador-serio']),
("Busca qué brechas de investigación existen sobre ergonomía en manejo manual de cargas",'brechas-nuevas-investigativas',['brechas-nuevas-investigativas','brechas','detector-de-brechas']),
("Evalúa la viabilidad técnica, comercial y regulatoria de mi idea de producto y su competencia",'detector-de-brechas',['detector-de-brechas']),
("Haz vigilancia tecnológica de patentes y mercado en eólica de baja potencia",'vigilancia-tecnologica',['vigilancia-tegnologica','agente-vigilante-tegnologico']),
("Diséñame un prompt para investigar brechas con validación documental anti alucinación",'prompt-investigacion',['investigador-serio','crea-prompt']),
("Revisa este informe de un estudiante con la rúbrica y ponle nota",'revisor-academico-maestro',['revisor-academico-maestro','retroalimentacion','agente']),
("Solo dame retroalimentación formativa para este trabajo, sin nota",'revisor-academico-maestro',['retroalimentacion','revisor-academico-maestro']),
("Audita la calidad metodológica de este paper antes de enviarlo a revista",'evaluador-academico-metodologico-pro',['evaluador-academico-metodologico-pro']),
("Analiza este informe de práctica profesional de un alumno",'analizador-informes-practica',['analizador-de-procesos-de-practuica']),
("Corrige esta prueba en HTML y entrega puntaje por ítem",'revisor-de-pruebas',['revisor-de-pruebas']),
("Verifica si mi guía está alineada con los resultados de aprendizaje y niveles de Bloom",'revision-bloom-forense',['analisis-blomm']),
("Critica a fondo esta propuesta: supuestos frágiles y qué mejorar",'analisis-critico',['analisis-critico']),
("Detecta falacias y supuestos ocultos en este discurso",'analisis-semiotico-arei',['analisis-de-inteligencia']),
("Mejora la redacción de este párrafo técnico sin cambiar la estructura",'estilo-redaccion',['estilo-redaccion']),
("Dale formato profesional estándar a este informe, norma Duoc",'informes-profesionales',['informes-profesionales','formato-de-informes-duoc']),
("Quiero redactar desde cero un documento técnico académico extenso por fases",'documentos-tecnicos',['documentos-tecnicos']),
("Diseña una clase con actividades dinámicas para desarrollar habilidades",'asistente-pedagogico',['asistente-pedagogico','apoyador-pedagogico','desarrollador-de-contenidos']),
("Escribe un informe-caso educativo sobre transformación digital en el retail",'casito',['casito']),
("Crea un programa para gestionar casos colaborativos con grupos y reportes",'colaboratito',['colaboratito']),
("Tengo una idea nueva, conviértela en un prompt",'crea-prompt',['crea-prompt']),
("Optimiza este prompt que ya tengo con simulación y ficha técnica",'bucle',['bucle']),
("Construye una app full-stack funcional para mi proyecto",'pensador',['pensador']),
("Evalúa y robustece mi propuesta de proyecto",'proyecto-multidimensional',['proyecto-multidimencional']),
("Ayúdame a configurar un conector MCP",'facilitador-de-conector',['facilitador-de-conector']),
("Hay un dictamen BLOQUEADO de TEO por vacío metodológico",'tata',['tata']),
("Audita el informe v2 de TINA y dictamina si se aprueba",'teo',['teo']),
("Revisa mis skills: hay descripciones vagas o solapadas y quiero mejorar su claridad pedagógica",'taller-de-skills',[]),
("Revisa si mis skills tienen conflictos entre sí y regenera el libro de skills",'taller-de-skills',[]),
("Crea una rúbrica analítica con descriptores por nivel para este resultado de aprendizaje",'disenador-de-rubricas',[]),
("Necesito rehacer la rúbrica de mi evaluación con criterios ponderados y niveles de logro",'disenador-de-rubricas',[]),
("Diseña el estudio: grupo de control, muestra y amenazas a la validez para medir el impacto de mi programa",'disenador-de-estudios',[]),
("Necesito plan de análisis y variables confusoras para mi investigación cuasi-experimental",'disenador-de-estudios',[]),
("Tengo los datos del seguimiento en un CSV: ejecuta el plan de análisis de mi estudio con el grupo de comparación",'analista-de-estudios',[]),
("Calcula el efecto estimado con intervalo de confianza y revisa el balance de covariables y la atrición",'analista-de-estudios',[]),
("Diseña un caso FICHTE-TECH con quiebre cognitivo, tres actos y tres pistas progresivas",'disenador-de-casos-ft',[]),
("Necesito un caso de estudio multiactor con causalidad verificada y rúbrica de 100 puntos al 70%",'disenador-de-casos-ft',[]),
("Planifica una revisión sistemática con protocolo, criterios de inclusión y exclusión y flujo de selección de estudios",'sintesis-de-evidencia',[]),
("Registra el riesgo de sesgo de cada estudio incluido y sintetiza la certeza de la evidencia",'sintesis-de-evidencia',[]),
("Revisa el estado de mi proyecto en curso: presupuesto, cronograma, riesgos e ideas, y sugiere qué cambiar",'gestor-de-proyectos',[]),
("Mi proyecto va atrasado y gasté más de lo presupuestado en una partida, qué hago",'gestor-de-proyectos',[]),
("Quiero que mis alumnos de logística vean cómo se trabaja hoy en una bodega con casos prácticos que puedan ejecutar con una empresa",'asistente-de-vinculacion',[]),
("Levanta qué competencias exige el mercado laboral de mi carrera y diséñame actividades con una empresa colaboradora",'asistente-de-vinculacion',[]),
("Crea una ficha científica visual y atractiva con gancho de misión espacial a partir de estos artículos para mis clases",'asistente-cientifico',[]),
("Hazme contenido de divulgación científica moderno con gráfico y preguntas de quiebre sobre este tema",'asistente-cientifico',[]),
("Procesa los archivos nuevos de entradas y actualiza el índice de mi segundo cerebro",'segundo-cerebro',[]),
("Reconstruye cómo se armó este informe: su estructura, la lógica de sus argumentos y qué intención probable hay detrás",'ingenieria-inversa-documental',[]),
("Quiero entender la estructura mental detrás de este documento y qué omite",'ingenieria-inversa-documental',[]),
("Quiero aprender yo este tema como alumno: explícame con ejemplos, imágenes y detalle técnico y evalúa lo que voy entendiendo",'tutor-personalizado',[]),
("Sé mi profesor personal: enséñame paso a paso con una ruta de estudio y ejercicios para mí",'tutor-personalizado',[]),
("Mapea mi manuscrito de revisión sistemática a la lista de verificación PRISMA 2020 y arma el diagrama de flujo",'asistente-prisma',[]),
("Revisa que mi reporte de revisión sistemática cumpla todos los ítems PRISMA",'asistente-prisma',[]),
("Revisa que todas las citas del texto tengan su referencia y que no haya referencias duplicadas ni DOI mal escritos",'verificador-de-referencias',[]),
("Antes de entregar mi artículo, comprueba la consistencia entre citas y lista de referencias",'verificador-de-referencias',[]),
("Audita este borrador contra la rúbrica y lista las brechas con severidad",'tito',[]),
("Corrige el informe cerrando las brechas del reporte de TITO sin inventar datos",'tina',[]),
]
stop=set('de la el en y a los las con para un una por del al o que se su sus mi este esta es lo sin si ya'.split())
tk=lambda s:[w for w in re.findall(r'[a-záéíóúñ0-9]+',s.lower()) if w not in stop and len(w)>2]
def rank(docs,q):
    N=len(docs); df=collections.Counter(w for d in docs.values() for w in set(tk(d)))
    def vec(s):
        c=collections.Counter(tk(s)); return {w:(1+math.log(v))*math.log((N+1)/(df.get(w,0)+0.5)) for w,v in c.items()}
    qv=vec(q); out=[]
    for n,d in docs.items():
        dv=vec(d); dot=sum(qv[w]*dv.get(w,0) for w in qv)
        out.append((dot/(math.sqrt(sum(x*x for x in qv.values()))*math.sqrt(sum(x*x for x in dv.values()))+1e-9),n))
    return sorted(out,reverse=True)
def run(docs,idx):
    ok=0;rows=[]
    for q,e,acc in T:
        accs=[e] if idx==0 else acc
        if not accs: rows.append((q,None,'—')); continue
        top=rank(docs,q); t1=top[0][1]; hit=t1 in accs; ok+=hit; rows.append((q,t1,'OK' if hit else 'FALLA'))
    n=sum(1 for _,_,a in T if (a or idx==0)); return ok,n,rows
a,n,ra=run(old,1); b,m,rb=run(new,0)
print(f'BASE (descripciones originales, {len(old)} skills): {a}/{n}')
print(f'NUEVA (descripciones nuevas, {len(new)} skills): {b}/{m}')
print('\nFrase | esperado | base | nuevo')
for (q,e,acc),r1,r2 in zip(T,ra,rb): print(f'- {q[:62]}… | {e} | {r1[1]} {r1[2]} | {r2[1]} {r2[2]}')

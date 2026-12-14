# Biblioteca de formularios

Generada por `scripts/generar_formulario.py` desde `formularios.json` (fuente única). No editar a mano: cambie el JSON y regenere.

Los campos con `*` son obligatorios.


---

## F-01 · Evaluación y rúbrica

Propósito: Generar un instrumento de evaluación con rúbrica analítica y tabla de conversión a nota.  
Salida: `[ESTUDIANTIL]` · Versión 1.0.0

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| asignatura* | Asignatura y código | texto |  | ≤ 15 palabras |
| nombre_nota | Nombre de la nota | texto | Cómo se llama esta nota en el registro (opcional). | ≤ 8 palabras |
| rap* | Resultado de aprendizaje | texto | Empieza con verbo de Bloom nivel 4 a 6. | empieza con verbo |
| nivel_bloom* | Nivel de Bloom | opción |  | Analizar / Evaluar / Crear |
| tipo* | Tipo de instrumento | opción |  | Prueba / Informe / Caso / Proyecto |
| perfil* | Perfil del estudiante | texto |  | ≤ 25 palabras |
| criterios* | Criterios y pesos | lista | Cada ítem termina en su peso. Los pesos suman 100. | ≥ 2 ítems; suma = 100 |
| niveles | Niveles de logro | lista |  | por defecto: Inicial, Básico, Competente, Avanzado |
| exigencia | Exigencia para la nota 4,0 (%) | número |  | rango 50–90; por defecto: 70 |
| tiempo* | Tiempo disponible (minutos) | número |  | rango 1–… |
| contexto | Contexto o caso base | texto | Sector, normativa aplicable (opcional). |  |

Instrucción:
```
Diseña un instrumento de evaluación de tipo {{tipo}} para {{asignatura}}, que mida el resultado de aprendizaje: "{{rap}}" (Bloom: {{nivel_bloom}}).
Perfil de los estudiantes: {{perfil}}. Tiempo disponible: {{tiempo}} minutos.
Criterios y ponderaciones (suman 100): {{criterios}}.
Para cada criterio redacta un descriptor observable por nivel ({{niveles}}), sin adjetivos vagos; cada descriptor debe poder verificarse leyendo la entrega.
La nota 4,0 corresponde al {{exigencia}}% de logro. Incluye la tabla de conversión de puntaje a nota (escala 1,0 a 7,0).
Contexto: {{contexto}}
Nombre de la nota: {{nombre_nota}}
Entrega: enunciado para el estudiante, rúbrica en tabla y pauta de corrección para el docente.
```

---

## F-02 · Creación de contenidos

Propósito: Planificar y redactar material didáctico o divulgativo.  
Salida: `[ESTUDIANTIL]` · Versión 1.0.0

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| tema* | Tema | texto |  | ≤ 15 palabras |
| objetivo* | Qué debe lograr el lector | texto |  | empieza con verbo |
| audiencia* | Audiencia | texto | Nivel previo, oficio, contexto. | ≤ 25 palabras |
| formato* | Formato | opción |  | Guía / Clase / Infografía / Guion / Ficha |
| extension* | Extensión | texto | Con unidad: palabras, diapositivas, minutos. |  |
| tono | Tono | opción |  | Cercano / Técnico / Formal; por defecto: Cercano |
| conceptos* | Conceptos que deben ir | lista |  | ≥ 3 ítems; ≤ 7 ítems |
| excluir | Qué dejar fuera | lista | Poda explícita (opcional). |  |
| ejemplos | Casos o datos locales | lista | Realidad chilena. No inventar cifras. |  |

Instrucción:
```
Crea un/a {{formato}} sobre {{tema}} de {{extension}}, dirigido a: {{audiencia}}. Al terminar, el lector debe poder: {{objetivo}}.
Tono: {{tono}}. Incluye obligatoriamente: {{conceptos}}.
Deja fuera: {{excluir}}.
Usa ejemplos del contexto chileno: {{ejemplos}}. No inventes cifras ni citas; donde falte un dato, usa [COMPLETAR DATO: …].
Estructura: apertura que plantea un problema, núcleo conceptual que desarrolla sólo esos conceptos, aplicación con un ejemplo, cierre con una pregunta de verificación.
```

---

## F-03 · Caso de estudio (FICHTE-TECH)

Propósito: Caso de tres actos con tres pistas progresivas y rúbrica.  
Salida: `[ESTUDIANTIL]` · Versión 1.0.0

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| competencia* | Competencia o RAP | texto |  | empieza con verbo |
| sector* | Sector y contexto | texto |  | ≤ 20 palabras |
| quiebre* | Quiebre cognitivo | texto | Qué creencia debe romperse. | ≤ 30 palabras |
| actores* | Actores | lista | Mínimo 3, cada uno con interés propio. | ≥ 3 ítems |
| normativa | Norma aplicable | lista | Sólo normas vigentes y verificables (opcional). |  |
| presupuesto | Presupuesto del microproyecto (CLP) | número |  | rango 1–… |
| puntaje | Puntaje total | número |  | rango 1–…; por defecto: 100 |

Instrucción:
```
Escribe un caso de estudio en tres actos para desarrollar: {{competencia}}. Contexto: {{sector}}. Actores: {{actores}}.
El quiebre cognitivo es: {{quiebre}}. Cada acto cierra con una pista; las tres pistas son progresivas y la tercera permite decidir.
Norma aplicable: {{normativa}}.
Presupuesto de referencia: {{presupuesto}} CLP.
La causalidad debe ser verificable y los datos coherentes entre actos. Incluye rúbrica analítica de {{puntaje}} puntos con exigencia 70%.
Marca con [COMPLETAR DATO: …] todo dato que no provenga del formulario.
```

---

## F-04 · Retroalimentación

Propósito: Devolver observaciones accionables sobre un trabajo.  
Salida: `[ESTUDIANTIL]` · Versión 1.0.0

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| trabajo* | Trabajo a revisar | texto | Código de caso y referencia al adjunto; nunca nombres ni RUT. |  |
| link_trabajo | Enlace de Drive del trabajo | link | Pegue el enlace de Drive. El evaluador debe poder leerlo (compartido con él o «cualquiera con el enlace»). Sin nombres de estudiantes en carpetas o archivos. | https://; idealmente Drive |
| criterios* | Criterios de referencia | lista | Tomados de la rúbrica. | ≥ 1 ítems |
| tono* | Tono | opción |  | Directo / Cercano / Formal |
| foco | Foco | opción |  | Fondo / Forma / Ambos; por defecto: Fondo |
| limite | Máximo de observaciones | número |  | rango 1–10; por defecto: 5 |

Instrucción:
```
Revisa {{trabajo}} contra: {{criterios}}. Foco: {{foco}}. Tono: {{tono}}.
Enlace del trabajo: {{link_trabajo}}
Entrega como máximo {{limite}} observaciones, ordenadas por impacto. Cada una con: dónde está (ubicación), qué ocurre (cita breve), por qué importa y una propuesta concreta de mejora.
Abre con lo que ya funciona. No reescribas el trabajo ni inventes fallas sin evidencia en el texto.
```

---

## F-05 · Admisión de informe (entrada de TOR)

Propósito: Reunir el paquete P0 para activar el sistema de informes.  
Salida: `[BACKSTAGE]` · Versión 1.0.0

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| nivel* | Nivel | opción |  | Pregrado / Magíster / Doctorado |
| tipo* | Tipo de trabajo | opción |  | Informe / Proyecto / Tesis / Artículo |
| trabajo* | Documento | archivo | Texto completo y legible, no truncado. |  |
| rubrica | Rúbrica o reglamento | archivo | Si existe, pasa primero por TUTU. |  |
| link_drive | Carpeta de Drive del caso | link | Pegue el enlace de Drive. El evaluador debe poder leerlo (compartido con él o «cualquiera con el enlace»). Sin nombres de estudiantes en carpetas o archivos. | https://; idealmente Drive |
| paradigma*† | Paradigma | opción | Obligatorio en magíster y doctorado. | Cuantitativo / Cualitativo / Mixto / Otro; † obligatorio si nivel = Magíster o Doctorado |
| disciplina* | Disciplina y programa | texto |  | ≤ 15 palabras |
| capitulos*† | Estructura por capítulos | lista | Obligatorio en magíster y doctorado. | † obligatorio si nivel = Magíster o Doctorado |
| caso | Código de caso | texto |  | Formato CASO-AAAA-NNN, p. ej. CASO-2026-014 |

Instrucción:
```
Activa TOR con este paquete P0: nivel {{nivel}}, tipo {{tipo}}, disciplina {{disciplina}}.
Paradigma: {{paradigma}}. Capítulos: {{capitulos}}.
Documento: {{trabajo}}. Rúbrica: {{rubrica}}. Caso: {{caso}}.
Enlace de Drive: {{link_drive}}
Modo: completo. Declara como supuesto todo dato que falte.
```

---

## F-06 · Búsqueda de investigación

Propósito: Orientar una búsqueda con protocolo reproducible y fuentes verificables.  
Salida: `[BACKSTAGE]` · Versión 1.0.0

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| pregunta* | Pregunta o criterio | texto |  | termina en ? |
| disciplina* | Disciplina | texto |  | ≤ 10 palabras |
| periodo* | Periodo | texto |  | Formato AAAA–AAAA, p. ej. 2020–2026 |
| bases | Bases de datos | lista | Si no se indican, el agente declara las usadas. |  |
| incluir | Criterios de inclusión | lista |  |  |
| excluir | Criterios de exclusión | lista |  |  |
| salida* | Salida | opción |  | Síntesis crítica / Tabla de fuentes |

Instrucción:
```
Busca evidencia para responder: {{pregunta}} (disciplina: {{disciplina}}; periodo: {{periodo}}).
Bases: {{bases}}.
Criterios de inclusión: {{incluir}}.
Criterios de exclusión: {{excluir}}.
Registra los términos usados y los registros revisados. Cada fuente con DOI o URL verificable; lo no comprobable se marca [VERIFICAR REFERENCIA]. Ninguna referencia se cita de memoria.
Salida: {{salida}}, con la brecha que se deriva de la literatura.
```

---

## F-07 · Instrucción genérica (CO-STAR)

Propósito: Cualquier tarea que no calce en los demás formularios.  
Salida: `[HERRAMIENTA]` · Versión 1.0.0

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| contexto* | Contexto | texto | Situación y datos relevantes. |  |
| objetivo* | Objetivo | texto |  | empieza con verbo |
| estilo | Estilo | texto |  |  |
| tono | Tono | texto |  |  |
| audiencia* | Audiencia | texto |  |  |
| respuesta* | Formato de respuesta | texto | Con medida: tabla de 5 filas, 300 palabras. |  |
| restricciones | Restricciones | lista | Qué no hacer, límites (opcional). |  |

Instrucción:
```
Contexto: {{contexto}}
Objetivo: {{objetivo}}
Estilo: {{estilo}} · Tono: {{tono}}
Audiencia: {{audiencia}}
Formato de respuesta: {{respuesta}}
Restricciones: {{restricciones}}
No inventes datos; usa [COMPLETAR DATO: …] donde falte información.
```

---

## F-08 · Revisión de trabajos con nota ponderada

Propósito: Analizar una rúbrica, evaluar N trabajos y combinar la nota con el Excel de presentaciones para obtener la nota final con la exigencia indicada.  
Salida: `[ESTUDIANTIL]` · Versión 1.0.0

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| asignatura* | Asignatura y código | texto |  | ≤ 15 palabras |
| nombre_nota* | Nombre de la nota | texto | Cómo se llama esta nota en el registro. | ≤ 8 palabras |
| rubrica_link* | Enlace de Drive de la rúbrica | link | Pegue el enlace de Drive. El evaluador debe poder leerlo (compartido con él o «cualquiera con el enlace»). Sin nombres de estudiantes en carpetas o archivos. | https://; idealmente Drive |
| trabajos_link* | Enlace de Drive de la carpeta de trabajos | link | Pegue el enlace de Drive. El evaluador debe poder leerlo (compartido con él o «cualquiera con el enlace»). Sin nombres de estudiantes en carpetas o archivos. | https://; idealmente Drive |
| n_trabajos* | N° de trabajos a evaluar | número |  | rango 1–…; entero |
| codigos | Códigos de los trabajos | lista | Opcional. Un código por línea (T01, T02…); deben coincidir con el N° de trabajos. Sin nombres de estudiantes. | cantidad = n_trabajos |
| ponderacion* | Ponderación de esta nota en la nota final (%) | número | Junto con la ponderación del Excel de presentaciones debe sumar 100. | rango 1–100; suma con pond_excel = 100 |
| excel_link* | Enlace de Drive del Excel de presentaciones | link | Pegue el enlace de Drive. El evaluador debe poder leerlo (compartido con él o «cualquiera con el enlace»). Sin nombres de estudiantes en carpetas o archivos. El Excel ya trae su propia nota con sus ponderaciones. | https://; idealmente Drive |
| nombre_nota_pres | Nombre de la nota de presentaciones | texto |  | ≤ 8 palabras; por defecto: Presentaciones |
| pond_excel* | Ponderación del Excel de presentaciones (%) | número |  | rango 1–100 |
| exigencia | Nivel de exigencia para la nota 4,0 (%) | número |  | rango 50–90; por defecto: 70 |
| retro | Retroalimentación breve por trabajo | sí/no |  | por defecto: Sí |

Instrucción:
```
Actúa como evaluador riguroso. Trabaja en dos pasos y no pases al segundo si el primero encuentra problemas.
PASO 1 · Analiza la rúbrica ({{rubrica_link}}): lista sus criterios, pesos y niveles de logro. Avísame, antes de evaluar, si los pesos no suman el total, si hay criterios sin descriptor o si algo es contradictorio. No inventes criterios ni pesos.
PASO 2 · Evalúa {{n_trabajos}} trabajos de {{asignatura}} ubicados en {{trabajos_link}}. Códigos: {{codigos}}. Identifica cada trabajo sólo por su código; no uses nombres de estudiantes.
Por cada trabajo entrega el nivel de logro por criterio con evidencia (cita breve y ubicación), el puntaje por criterio y el puntaje total.
La nota se llama «{{nombre_nota}}». Escala 1,0 a 7,0 con exigencia del {{exigencia}}% para el 4,0: con logro L entre 0 y 1 y exigencia E = {{exigencia}}/100, si L < E la nota es 1,0 + 3,0 × L / E; si L ≥ E la nota es 4,0 + 3,0 × (L − E) / (1 − E). Redondea a un decimal.
Ponderación: «{{nombre_nota}}» vale {{ponderacion}}% de la nota final y «{{nombre_nota_pres}}» (Excel de presentaciones: {{excel_link}}) vale {{pond_excel}}%. Usa la nota de presentaciones del Excel tal como está, sin recalcularla.
Nota final = «{{nombre_nota}}» × {{ponderacion}}/100 + «{{nombre_nota_pres}}» × {{pond_excel}}/100. Une ambas tablas por el código del trabajo; si un código falta en alguna, repórtalo y no calcules su nota final.
Retroalimentación breve por trabajo: {{retro}}.
Entrega una tabla apta para pegar en Excel con las columnas: código, puntaje por criterio, puntaje total, % de logro, «{{nombre_nota}}», «{{nombre_nota_pres}}», Nota final y observaciones. Si no puedes abrir un enlace, dilo y detente. Marca con [COMPLETAR DATO: …] lo que no puedas leer.
```

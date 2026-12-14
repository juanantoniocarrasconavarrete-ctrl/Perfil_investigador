# Biblioteca de formularios

Siete formularios base. Cada uno sigue la anatomía de `SKILL.md` §2. Los campos marcados con `*` son obligatorios.

---

## F-01 · Evaluación y rúbrica
Propósito: generar un instrumento de evaluación con rúbrica analítica.
Salida: `[ESTUDIANTIL]` (lista para el aula).

| ID | Etiqueta | Tipo | Ayuda / ejemplo | Validación |
|---|---|---|---|---|
| asignatura* | Asignatura y código | texto | "Fundamentos de Economía (GEA1108)" | ≤ 15 palabras |
| rap* | Resultado de aprendizaje | texto | Verbo de Bloom nivel 4 a 6 | Debe empezar con verbo |
| nivel_bloom* | Nivel de Bloom | opción | Analizar / Evaluar / Crear | Lista cerrada |
| tipo* | Tipo de instrumento | opción | Prueba, informe, caso, proyecto | Lista cerrada |
| perfil* | Perfil del estudiante | texto | "Adultos trabajadores, 10-20 años de experiencia" | ≤ 25 palabras |
| criterios* | Criterios y pesos | lista | "Análisis causal: 30" | Suma = 100 |
| niveles | Niveles de logro | lista | Inicial, Básico, Competente, Avanzado | Por defecto: estos cuatro |
| exigencia | Exigencia para la nota 4,0 | número (%) | 70 | 50–90; por defecto 70 |
| tiempo* | Tiempo disponible | número (min) | 90 | > 0 |
| contexto | Contexto o caso base | texto | Sector, normativa aplicable | opcional |

Instrucción:
```
Diseña un instrumento de evaluación de tipo {{tipo}} para {{asignatura}}, que mida el resultado de aprendizaje: "{{rap}}" (Bloom: {{nivel_bloom}}).
Perfil de los estudiantes: {{perfil}}. Tiempo disponible: {{tiempo}} minutos.
Criterios y ponderaciones (suman 100): {{criterios}}.
Para cada criterio redacta un descriptor observable por nivel ({{niveles}}), sin adjetivos vagos; cada descriptor debe poder verificarse leyendo la entrega.
La nota 4,0 corresponde al {{exigencia}}% de logro. Incluye la tabla de conversión de puntaje a nota (escala 1,0 a 7,0).
{{contexto}}
Entrega: enunciado para el estudiante, rúbrica en tabla y pauta de corrección para el docente.
```

---

## F-02 · Creación de contenidos
Propósito: planificar y redactar material didáctico o divulgativo.
Salida: `[ESTUDIANTIL]`.

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| tema* | Tema | texto | | ≤ 15 palabras |
| objetivo* | Qué debe lograr el lector | texto | Verbo observable | Empieza con verbo |
| audiencia* | Audiencia | texto | Nivel previo, oficio, contexto | ≤ 25 palabras |
| formato* | Formato | opción | Guía, clase, infografía, guion, ficha | Lista cerrada |
| extension* | Extensión | número + unidad | 1200 palabras / 8 diapositivas | > 0 |
| tono | Tono | opción | Cercano, técnico, formal | Por defecto: cercano |
| conceptos* | Conceptos que sí o sí van | lista | 3 a 7 | Máx. 7 |
| excluir | Qué dejar fuera | lista | Poda explícita | opcional |
| ejemplos | Casos o datos locales | lista | Realidad chilena | Sin datos inventados |

Instrucción:
```
Crea un/a {{formato}} sobre {{tema}} de {{extension}}, dirigido a: {{audiencia}}. Al terminar, el lector debe poder: {{objetivo}}.
Tono: {{tono}}. Incluye obligatoriamente: {{conceptos}}. Deja fuera: {{excluir}}.
Usa ejemplos del contexto chileno: {{ejemplos}}. No inventes cifras ni citas; donde falte un dato, usa [COMPLETAR DATO: …].
Estructura: apertura que plantea un problema, núcleo conceptual que desarrolla sólo esos conceptos, aplicación con un ejemplo, cierre con una pregunta de verificación.
```

---

## F-03 · Caso de estudio (formato FICHTE-TECH)
Propósito: caso de tres actos con tres pistas progresivas.
Salida: `[ESTUDIANTIL]`.

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| competencia* | Competencia o RAP | texto | | Empieza con verbo |
| sector* | Sector y contexto | texto | "Construcción, Santiago" | ≤ 20 palabras |
| quiebre* | Quiebre cognitivo | texto | Qué creencia debe romperse | ≤ 30 palabras |
| actores* | Actores | lista | Mínimo 3, con interés propio | ≥ 3 |
| normativa | Norma aplicable | lista | Ley 20.949, ISO 11228… | Sólo normas vigentes y verificables |
| presupuesto | Presupuesto del microproyecto | número (CLP) | 150000 | > 0 |
| puntaje* | Puntaje total | número | 100 | Por defecto 100 |

Instrucción:
```
Escribe un caso de estudio en tres actos para desarrollar: {{competencia}}. Contexto: {{sector}}. Actores: {{actores}}.
El quiebre cognitivo es: {{quiebre}}. Cada acto cierra con una pista; las tres pistas son progresivas y la tercera permite decidir.
Norma aplicable: {{normativa}}. Presupuesto de referencia: {{presupuesto}} CLP.
La causalidad debe ser verificable y los datos coherentes entre actos. Incluye rúbrica analítica de {{puntaje}} puntos con exigencia 70%.
Marca con [COMPLETAR DATO: …] todo dato que no provenga del formulario.
```

---

## F-04 · Retroalimentación
Propósito: devolver observaciones accionables sobre un trabajo.
Salida: `[ESTUDIANTIL]`.

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| trabajo* | Trabajo (adjunto o texto) | archivo / texto | Código de caso, no nombre | Sin datos personales |
| criterios* | Criterios de referencia | lista | De la rúbrica | ≥ 1 |
| tono* | Tono | opción | Directo, cercano, formal | Lista cerrada |
| foco | Foco | opción | Fondo / forma / ambos | Por defecto: fondo |
| limite | Máximo de observaciones | número | 5 | 1–10; por defecto 5 |

Instrucción:
```
Revisa {{trabajo}} contra: {{criterios}}. Foco: {{foco}}. Tono: {{tono}}.
Entrega como máximo {{limite}} observaciones, ordenadas por impacto. Cada una con: dónde está (ubicación), qué ocurre (cita breve), por qué importa y una propuesta concreta de mejora.
Abre con lo que ya funciona. No reescribas el trabajo ni inventes fallas sin evidencia en el texto.
```

---

## F-05 · Admisión de informe (entrada de TOR)
Propósito: reunir el paquete P0 para el sistema de informes.
Salida: `[BACKSTAGE]`.

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| nivel* | Nivel | opción | Pregrado / magíster / doctorado | Lista cerrada |
| tipo* | Tipo de trabajo | opción | Informe, proyecto, tesis, artículo | Lista cerrada |
| trabajo* | Documento | archivo | Texto completo y legible | No truncado |
| rubrica | Rúbrica o reglamento | archivo | Si hay, pasa por TUTU | |
| paradigma | Paradigma | opción | Cuantitativo / cualitativo / mixto / otro | Obligatorio en magíster y doctorado |
| disciplina* | Disciplina y programa | texto | | ≤ 15 palabras |
| capitulos | Estructura por capítulos | lista | | Obligatorio en magíster y doctorado |
| caso | Código de caso | texto | CASO-AAAA-NNN | Sin datos personales |

Instrucción:
```
Activa TOR con este paquete P0: nivel {{nivel}}, tipo {{tipo}}, disciplina {{disciplina}}, paradigma {{paradigma}}, capítulos {{capitulos}}. Documento: {{trabajo}}. Rúbrica: {{rubrica}}. Caso: {{caso}}.
Modo: completo. Declara como supuesto todo dato que falte.
```

---

## F-06 · Búsqueda de investigación
Propósito: orientar una búsqueda con protocolo reproducible.
Salida: `[BACKSTAGE]`.

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| pregunta* | Pregunta o criterio | texto | | Formulada como pregunta |
| disciplina* | Disciplina | texto | | |
| periodo* | Periodo | texto | "2020–2026" | Años válidos |
| bases | Bases | lista | Scopus, SciELO, Google Scholar | Por defecto: declarar las usadas |
| incluir | Criterios de inclusión | lista | | ≥ 1 |
| excluir | Criterios de exclusión | lista | | ≥ 1 |
| salida* | Salida | opción | Síntesis crítica / tabla de fuentes | Lista cerrada |

Instrucción:
```
Busca evidencia para responder: {{pregunta}} ({{disciplina}}, {{periodo}}). Bases: {{bases}}. Incluye: {{incluir}}. Excluye: {{excluir}}.
Registra términos usados y registros revisados. Cada fuente con DOI o URL verificable; lo no comprobable se marca [VERIFICAR REFERENCIA]. Ninguna referencia se cita de memoria.
Salida: {{salida}}, con la brecha que se deriva de la literatura.
```

---

## F-07 · Instrucción genérica (CO-STAR)
Propósito: cualquier tarea que no calce en F-01 a F-06.
Salida: según tarea.

| ID | Etiqueta | Tipo | Ayuda | Validación |
|---|---|---|---|---|
| contexto* | Contexto | texto | Situación y datos relevantes | |
| objetivo* | Objetivo | texto | Qué se espera lograr | Empieza con verbo |
| estilo | Estilo | texto | | |
| tono | Tono | opción | | |
| audiencia* | Audiencia | texto | | |
| respuesta* | Formato de respuesta | texto | Tabla, lista, texto de N palabras | Con medida |
| restricciones | Restricciones | lista | Qué no hacer, límites | |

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

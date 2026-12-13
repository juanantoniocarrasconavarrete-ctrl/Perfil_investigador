# Registro y auditoría de skills — Perfil Investigador

Alcance: 40 skills propias (1 en este repo y 39 en plugins sincronizados de la cuenta; verificado contando carpetas). Excluye skills de terceros (carta, twilio, wix, etc.).
Método: lectura de frontmatter y estructura de encabezados de cada SKILL.md. Los cuerpos de las skills >10 KB se muestrearon, no se auditaron línea a línea. [BRECHA]

## 1. Diagnóstico

[HECHO] Causa raíz de los conflictos: el enrutamiento de Claude se decide casi solo por `description`. Estado actual:

| Problema | Skills afectadas | Efecto |
|---|---|---|
| Descripción = una palabra o mayúsculas sin criterio de activación | agente, analisis-blomm ("analisis"), analisis-de-inteligencia ("ANALSISI"), analisis-critico, brechas, bucle, casito, colaboratito, crea-prompt, desarrollador-de-contenidos, documentos-tecnicos, facilitador-de-conector, formato-de-informes-duoc, informes-profesionales, investigador-pro, investigador-perplexityu, investigador-serio, pensador, proyecto-multidimencional, retroalimentacion, revisor-de-pruebas, vigilancia-tegnologica, apoyador-pedagogico, asistente-pedagogico, analizador-de-procesos-de-practuica, brechas-nuevas-investigativas, detector-de-brechas, agente-vigilante-tegnologico | Activación aleatoria o nula; dos skills compiten por la misma frase del usuario |
| Descripciones idénticas | `agente` y `agente-vigilante-tegnologico` ("agente") | Colisión directa |
| Referencia rota | `agente` ordena "Activa la Skill revisor-rubrica-academica", que no existe | Falla silenciosa |
| Trilogía incompleta | `tata` y `teo` exigen `TITO` y `TINA` (contrato y flujo `v1→TITO→TATA→TINA→TEO`); no están instaladas | Flujo no ejecutable |
| Nombres con errores | `tegnologica`, `multidimencional`, `practuica` | Dificulta invocación manual y búsqueda |
| Cuerpo con instrucciones de "persona" que pisan el contrato global | varias abren con "Actúa como…" y fijan su propio formato de salida | Conflicto con R1 (zero filler) y con etiquetas de modo [BACKSTAGE]/[ESTUDIANTIL]/[HERRAMIENTA] |
| Tamaño | documentos-tecnicos 74 KB, facilitador-de-conector 44 KB, analizador-de-procesos 42 KB, investigador-serio 40 KB, asistente-pedagogico 35 KB | Costo de contexto alto al activarse; contenido que debería ir en `references/` |

## 2. Clústeres y decisión

Leyenda de acción: **CONSERVAR** (solo reescribir descripción) · **FUSIONAR** (absorber en otra) · **ARCHIVAR** (retirar de la carga automática) · **CORREGIR**.

### A. Investigación, vigilancia y brechas (8 → 4)

| Skill | Acción | Destino / criterio |
|---|---|---|
| investigador-pro | CONSERVAR (canónica IUP) | Búsqueda académica con certeza bibliográfica, modos escalables, informe unificado |
| investigador-perplexityu | FUSIONAR → investigador-pro | Emite el mismo título de informe ("Informe de vigilancia científica y detección de brechas") |
| investigador-serio | CORREGIR de rol | Su cuerpo es un *arquitecto de prompts de investigación*, no un investigador. Renombrar `prompt-investigacion` y delimitar frente a `crea-prompt` |
| brechas-nuevas-investigativas | CONSERVAR | Brechas **académicas** (estado del arte → brecha → propuesta) |
| brechas (MNI-INSIGHT SOTA) | FUSIONAR → brechas-nuevas-investigativas | Mismo objetivo; conservar su sección SOTA como `references/` |
| detector-de-brechas | CONSERVAR | Brechas **tecnológicas/comerciales** (expediente C-suite, 4 capas) |
| vigilancia-tegnologica + agente-vigilante-tegnologico | FUSIONAR en `vigilancia-tecnologica` | Mismo protocolo de fases y APA 7 |

### B. Revisión, evaluación y retroalimentación (9 → 5)

| Skill | Acción | Destino / criterio |
|---|---|---|
| revisor-academico-maestro | CONSERVAR (canónica para trabajos de estudiantes, escala 1.0–7.0) | Tiene descripción correcta; usarla de modelo |
| agente | ARCHIVAR; su plantilla (consigna + rúbrica + trabajo) pasa a `revisor-academico-maestro/references/plantilla-rubrica.md` | Referencia rota y descripción duplicada |
| retroalimentacion | FUSIONAR → revisor-academico-maestro como modo "solo retroalimentación" | Mismo producto final |
| analizador-de-procesos-de-practuica | CONSERVAR, renombrar `analizador-informes-practica` | Alcance específico: informes de práctica |
| revisor-de-pruebas | CONSERVAR | Alcance específico: pruebas vía HTML |
| evaluador-academico-metodologico-pro | CONSERVAR | Papers/tesis/SR (calidad científica), no trabajos de estudiantes |
| analisis-blomm | CONSERVAR, renombrar `revision-bloom-forense` | Alineamiento RAP–Bloom–actividad |
| analisis-critico | CONSERVAR | Crítica científica/filosófica/creativa de material general |
| analisis-de-inteligencia (AREI) | CONSERVAR, renombrar `analisis-semiotico-arei` | Discurso y falacias |

Regla de desempate A/B: *material de un estudiante → revisor-academico-maestro; paper/tesis publicable → evaluador-academico-metodologico-pro; informe de práctica → analizador-informes-practica.*

### C. Redacción e informes (4 → 3)

| Skill | Acción | Criterio |
|---|---|---|
| estilo-redaccion | CONSERVAR | Edición de **texto** (sin cambiar estructura documental) |
| informes-profesionales | CONSERVAR | Reformateo de informes genérico |
| formato-de-informes-duoc | FUSIONAR → informes-profesionales como perfil "DUOC" (norma Bibliotecas Duoc UC) | Es un subconjunto de reglas de formato |
| documentos-tecnicos (74 KB) | CONSERVAR, **dividir**: SKILL.md ≤ 5 KB + fases en `references/fase-N.md` | Es un curso, no una skill; carga completa en cada activación |

### D. Pedagogía y casos (7 → 5)

| Skill | Acción | Criterio |
|---|---|---|
| asistente-pedagogico (35 KB) | CONSERVAR, dividir en `references/` | Diseño instruccional general |
| apoyador-pedagogico | FUSIONAR → asistente-pedagogico (modo "GEM de habilidades") | Mismo dominio; descripciones intercambiables |
| desarrollador-de-contenidos | FUSIONAR → asistente-pedagogico (modo "autoaprendizaje") | Ídem |
| casito | CONSERVAR | Informe-caso educativo (documento) |
| colaboratito | CONSERVAR | Programa/app de casos colaborativos (herramienta) |
| generador-vr-gamificado | CONSERVAR | Ya con descripción correcta |
| analizador-casos-diabetes-adolescentes | CONSERVAR | Ya con descripción correcta |

### E. Meta-prompting y desarrollo (6 → 5)

| Skill | Acción | Criterio |
|---|---|---|
| crea-prompt | CONSERVAR | Idea nueva → prompt |
| bucle | CONSERVAR | Optimización iterativa de un prompt **existente** |
| prompt-investigacion (ex investigador-serio) | CONSERVAR | Prompts específicos de investigación |
| pensador | CONSERVAR | Construcción de productos full-stack |
| proyecto-multidimencional → `proyecto-multidimensional` | CONSERVAR, renombrar | Diseño/evaluación de propuestas de proyecto |
| facilitador-de-conector (44 KB) | CONSERVAR, dividir (script Python, HTML y CLI a `scripts/`) | Tres sub-skills en un solo archivo |

### F. Trilogía/tetralogía y otras

| Skill | Acción |
|---|---|
| tata, teo | CORREGIR: mantener, pero agregar en la descripción "requiere TITO/TINA; si faltan, aplicar el contrato §6" o instalar TITO y TINA |
| corfo-agente-gestion-proyectos, corfo-calendario-programas | CONSERVAR (descripciones correctas) |
| notebooklm, animation-studio, segundo-cerebro | CONSERVAR |

**Resultado: 40 → 34 skills** (28 en este repo, incluidas TITO, TINA y segundo-cerebro, más 6 sin cambios en la cuenta: corfo ×2, notebooklm, animation-studio, generador-vr-gamificado, analizador-casos-diabetes-adolescentes). En las pruebas simuladas no quedó solapamiento de disparadores.

## 3. Descripciones vigentes (copiadas de los SKILL.md del repo; incluyen los ajustes posteriores a las pruebas)

Fórmula: *[qué hace] + [material de entrada] + "Usar cuando…" + "No usar para… (→ skill X)"*.

```yaml
analisis-critico: "Análisis crítico de cualquier material en capas científica, filosófica y creativa, con decisión de intervención. Usar para criticar y mejorar una idea, texto o propuesta. No usar para calificar (→ revisor-academico-maestro)."
analisis-semiotico-arei: "Análisis semiótico-discursivo de textos: supuestos, falacias y rigor epistemológico (AREI). Usar para auditar un discurso o argumento."
analizador-informes-practica: "Revisa informes de práctica profesional de estudiantes: estructura, coherencia, evidencia y mejoras. No usar para otros trabajos (→ revisor-academico-maestro)."
asistente-pedagogico: "Diseño instruccional: planes, actividades dinámicas, materiales y habilidades, incluye modos GEM de habilidades y autoaprendizaje. Usar para crear material docente. No usar para auditar material existente (→ revision-bloom-forense)."
brechas-nuevas-investigativas: "Identifica brechas de investigación académicas (vacíos en la literatura) y propone estudios nuevos, con fuentes corroboradas. Usar para formular líneas de investigación. No usar para la revisión de literatura general (→ investigador-pro) ni para mercado/tecnología (→ detector-de-brechas)."
bucle: "Optimiza iterativamente un prompt existente: diagnóstico, reestructuración, simulación y ficha técnica. No usar para crear desde cero (→ crea-prompt)."
casito: "Redacta un informe-caso educativo moderno y atractivo sobre un tema dado. Usar cuando el entregable sea un documento. No usar para el programa de gestión (→ colaboratito)."
colaboratito: "Crea un programa funcional de casos de estudio colaborativos por grupos secuenciales con validación automática y reportes. Usar cuando el entregable sea una herramienta."
crea-prompt: "Convierte una idea nueva en un prompt estructurado listo para usar. No usar para mejorar un prompt existente (→ bucle)."
detector-de-brechas: "Transforma una idea en expediente estratégico: vigilancia tecnológica, competencia, brechas y viabilidad técnica, comercial y regulatoria. Usar para evaluar ideas de producto o proyecto. No usar para brechas puramente académicas (→ brechas-nuevas-investigativas)."
documentos-tecnicos: "Guía por fases para escribir desde cero documentos técnico-académicos extensos con estructura metodológica avanzada. Usar cuando el documento aún no existe. No usar para pulir un texto existente (→ estilo-redaccion)."
estilo-redaccion: "Mejora la redacción de un texto: claridad, concisión, ortografía y tono técnico, sin alterar su estructura. Usar al pedir corregir, clarificar o pulir un párrafo o documento. No usar para reformatear un informe completo (→ informes-profesionales)."
evaluador-academico-metodologico-pro: "Audita calidad científica y metodológica de artículos, tesis, informes de investigación y revisiones sistemáticas con dictamen auditable. No usar para trabajos de estudiantes con rúbrica (→ revisor-academico-maestro)."
facilitador-de-conector: "Asistente para configurar conectores MCP: configurador automático, interfaz HTML y CLI pedagógico. Usar al conectar o depurar un conector."
informes-profesionales: "Reformatea informes a estándar profesional con diagnóstico editorial y lista de verificación; incluye perfil DUOC (norma Bibliotecas Duoc UC). Usar al pedir mejorar la presentación de un informe. No usar para corregir solo redacción (→ estilo-redaccion)."
investigador-pro: "Investigación académica con búsqueda verificable, etiquetas de certeza bibliográfica y informe unificado de vigilancia científica y brechas (APA 7). Usar al pedir estado del arte, revisión de literatura o detección de brechas con fuentes. No usar para evaluar un paper ajeno (→ evaluador-academico-metodologico-pro) ni brechas tecnológicas/comerciales (→ detector-de-brechas)."
pensador: "Arquitecto de ejecución full-stack: construye productos funcionales y validados. Usar al pedir desarrollar una app o herramienta."
prompt-investigacion: "Diseña prompts de investigación con validación documental y mitigación de alucinaciones. Usar cuando el entregable sea un prompt, no el informe. No usar para prompts generales (→ crea-prompt)."
proyecto-multidimensional: "Diseña, evalúa y robustece una propuesta de proyecto, identificando su tipo y entregables."
revision-bloom-forense: "Audita contenidos y actividades: alineamiento resultado de aprendizaje–nivel Bloom–evaluación. Usar sobre material docente ya escrito. No usar para crear material (→ asistente-pedagogico)."
revisor-academico-maestro: "Revisa trabajos de estudiantes (informes, ensayos, casos, proyectos, código) con retroalimentación anclada en evidencia y nota 1.0–7.0 según consigna y rúbrica. Incluye modo solo-retroalimentación. No usar para papers/tesis (→ evaluador-academico-metodologico-pro) ni informes de práctica (→ analizador-informes-practica)."
revisor-de-pruebas: "Revisa pruebas y evaluaciones entregadas en HTML: puntaje, errores y retroalimentación por ítem. No usar para informes ni ensayos."
tata: "TATA, curador de dominio. Usar ante brechas críticas de fondo o dictamen [BLOQUEADO] de TEO. Parte de TITO→TATA→TINA→TEO (contrato en teo §6)."
teo: "TEO, compuerta final de QA. Usar al auditar el informe v2/v3 de TINA y dictaminar su aprobación. Parte de TITO→TATA→TINA→TEO (contrato en §6)."
tina: "TINA, editora regenerativa del flujo TITO→TATA→TINA→TEO. Reescribe el informe cerrando las brechas de TITO y los módulos de TATA, sin inventar datos ni tocar Secciones Intocables, y entrega informe completo, bitácora por ID y marcadores [COMPLETAR DATO], verificados con script. Usar tras TITO o TATA, o para la v3 con órdenes de TEO. No usar para auditar (→ tito), aportar fondo disciplinar (→ tata) ni aprobar (→ teo)."
tito: "TITO, auditor de brechas, primer eslabón de TITO→TATA→TINA→TEO. Compara un borrador v1 con una rúbrica oficial y entrega brechas con ID, severidad y criterio de cierre, puntaje por criterio y Secciones Intocables, más un paquete de traspaso validable (handoff.json). Usar antes de corregir un informe. No usar para editar (→ tina), resolver vacíos de fondo (→ tata) ni dictaminar (→ teo)."
vigilancia-tecnologica: "Vigilancia tecnológica en fases (alcance, investigación, síntesis, informe ejecutivo con APA 7) sobre ciencia, patentes, mercado y regulación. Usar al monitorear un tema o portafolio de proyectos. No usar para auditar un documento (→ analisis-critico)."
```

## 4. Reglas anti-conflicto (aplicar a toda skill nueva)

1. **Una skill, un disparador.** Si dos descripciones podrían aceptar la misma frase del usuario, una debe llevar "No usar para… (→ otra)".
2. **Descripción mínima de 20 palabras:** qué hace, qué recibe, cuándo usarla.
3. **SKILL.md ≤ 5 KB.** Plantillas, fases y código van a `references/` y `scripts/`.
4. **Sin "Actúa como…" que fije formato global.** El formato de salida lo define la skill solo para su entregable; el encabezado de modo ([BACKSTAGE]/[ESTUDIANTIL]/[HERRAMIENTA]) y R1 (zero filler) se heredan.
5. **Nombres ASCII correctos** (sin typos) y prefijo por familia cuando haya varias: `investigar-`, `revisar-`, `redactar-`, `disenar-`, `prompt-`.
6. **Sin referencias a skills inexistentes:** cada dependencia se declara con su nombre y se verifica al instalar.
7. **Una fuente de verdad por tema** (p. ej. etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]) en una sola skill de referencia; las demás la citan.

## 5. Pendientes y límites

- [BRECHA] Estas skills viven en tu cuenta (plugins sincronizados); desde esta sesión cualquier edición se pierde al reciclarse el contenedor. Este registro es la especificación; la aplicación requiere editar cada skill en claude.ai o empaquetarlas en este repo.
- [HECHO] TITO y TINA creadas en el repo (`.claude/skills/tito`, `tina`) desde el contrato de TEO §6; sin probar con un informe real. [BRECHA] Falta correr el flujo completo con un caso y ajustar.
- [HECHO] Convenciones comunes en `CLAUDE.md`; cada skill empaquetada hereda un bloque que prevalece sobre saludos, personas y formatos del cuerpo.
- [BRECHA] Fusiones propuestas (perplexityu→pro, brechas→nuevas, apoyador/desarrollador→asistente) se decidieron por descripción y estructura; confirmar contra el cuerpo completo antes de borrar contenido.
- [HIPÓTESIS] Tras aplicar las descripciones, la tasa de activación correcta debería subir; verificar con 10 frases de prueba por clúster.

## 6. Pruebas

Ver `docs/skills/pruebas/`: estática (28 skills sin fallos), enrutamiento simulado (28/28 frente a 14/26 con las descripciones originales) y simulación del flujo TITO→TEO. Alcance y límites en cada archivo.

## 7. taller-de-skills (13-12-2026)
Skill de mantenimiento: audita estructura (T1–T3), solapes y claridad pedagógica (rúbrica P1–P6 en `references/rubrica-pedagogica.md`) con `scripts/analizar.py`, y sincroniza libro y cuaderno de Drive. Derivaciones: crear desde cero → `anthropic-skills:skill-creator`; criticar ideas → `analisis-critico`; auditar informes → `tito`. Prueba: enrutamiento 30/30 con 2 casos nuevos; estática T1–T5 sin fallos sobre 29 skills.

## 8. disenador-de-rubricas (13-12-2026)
Crea rúbricas analíticas (criterios observables, ponderaciones que suman 100, descriptores literales por nivel) y las exporta en el formato que lee TITO (`--rubrica`). Validador `scripts/validar_rubrica.py`. Derivaciones: calificar → `revisor-academico-maestro`; auditar informes → `tito`; material docente → `asistente-pedagogico`. Pruebas: `docs/skills/pruebas/rubricas.py` (11 casos: 1 positivo, 7 negativos, 1 aviso, 2 de integración con TITO) y enrutamiento 32/32.

## 9. disenador-de-estudios (13-12-2026)
Diseña el estudio antes de ejecutarlo (pregunta, hipótesis, variables, diseño, comparación, muestra, amenazas a la validez con control, plan de análisis) y lo valida con `scripts/validar_estudio.py`. Una afirmación causal sin grupo de comparación o sin confusoras se rechaza; `n` no se inventa (`[BRECHA]`). Cadena: investigador-pro → brechas-nuevas-investigativas → disenador-de-estudios → evaluador-academico-metodologico-pro. Pruebas: `docs/skills/pruebas/estudios.py` (16 casos) y enrutamiento 34/34.

## 10. analista-de-estudios y disenador-de-casos-ft (13-12-2026)
- `analista-de-estudios`: ejecuta solo el plan de análisis de la ficha de `disenador-de-estudios` sobre un CSV (balance, atrición, estimación con IC95 %, límites según diseño). Rechaza técnicas fuera de lista. Pruebas: `docs/skills/pruebas/analisis.py` (10 casos con datos sintéticos de efecto conocido: el IC contiene el OR verdadero 2,46; sin efecto el IC contiene 1).
- `disenador-de-casos-ft`: casos FICHTE-TECH (quiebre cognitivo, 3 actos, 3 pistas progresivas, multiactor, cadena causal verificada o marcada por verificar, rúbrica 100 pts al 70 %). Pruebas: `docs/skills/pruebas/casos_ft.py` (15 casos). [HECHO] La estructura FT proviene del resumen de tu perfil; [BRECHA] si tu marco FT tiene reglas adicionales, hay que incorporarlas al validador.
- Mejoras de enlace: secciones «Interacciones con otras skills» en investigador-pro, brechas-nuevas-investigativas, evaluador-academico-metodologico-pro, revisor-academico-maestro, asistente-pedagogico, disenador-de-estudios y disenador-de-rubricas; casito y colaboratito derivan a disenador-de-casos-ft. `taller-de-skills` reporta derivaciones sin reciprocidad como observación. Enrutamiento 38/38.

## 11. sintesis-de-evidencia y verificador-de-referencias (13-12-2026)
- `sintesis-de-evidencia`: protocolo y registro de revisión sistemática/rápida; el validador exige conteos de flujo que cuadran, motivos de exclusión del protocolo, riesgo de sesgo por estudio y certeza coherente (no «alta» con mayoría de sesgo alto). No inventa estudios.
- `verificador-de-referencias`: coherencia citas↔referencias, duplicados, años y DOI; declara [BRECHA] fija: no verifica existencia real de las fuentes.
- Pruebas: `docs/skills/pruebas/revision_referencias.py` (19 casos); enrutamiento 42/42; cadena documentada en `docs/skills/CADENA-INVESTIGACION.md`.
- El libro se rediseñó como cuaderno: por skill, ejemplo de pedido, qué entrega y diferencias; comparativa por capítulo; mapa de flujos y guía «¿Qué skill uso?».

## 12. Reciprocidad de derivaciones

- [HECHO] `analizar.py` detectaba 9 pares donde la skill de origen deriva a otra y la destino no la menciona. Se agregó a cada "Interacciones con otras skills" una línea de reciprocidad: revisor-academico-maestro (2), investigador-pro, colaboratito, tito (2), estilo-redaccion, evaluador-academico-metodologico-pro, detector-de-brechas, crea-prompt, analisis-critico (2).
- [HECHO] Verificación: reciprocidad "ninguna"; estática T1–T5 sin fallos; enrutamiento 42/42.

## 13. Segundo tipo de documento (TITO→TEO)
- Ver `docs/skills/pruebas/PRUEBA-SEGUNDO-DOCUMENTO.md`. Cambios: `validar_handoff.py` valida intocables (nivel 100 %); TEO reglas 3, 7 y contrato de TINA alineados.

## 14. asistente-prisma y ejemplos de resultados
- [HECHO] Nueva skill `asistente-prisma` (36 skills): `verificar_prisma.py` controla 27 ítems PRISMA 2020 (42 filas con subítems), registro, flujo reconciliado, exporta lista `.md` y diagrama `.svg`. Pruebas `docs/skills/pruebas/prisma.py` 12/12. Derivaciones recíprocas con sintesis-de-evidencia, disenador-de-estudios, analista-de-estudios y verificador-de-referencias; enrutamiento 44/44.
- [BRECHA] Los nombres de ítem son paráfrasis de PRISMA 2020 (Page et al., 2021, BMJ 372:n71), sin cotejar contra el texto oficial.
- [HECHO] `docs/skills/libro/ejemplos.py` ejecuta 9 skills con script sobre ejemplos sintéticos y el libro (capítulo final) muestra la salida real.

## 15. Edición única del cuaderno
- [HECHO] `build.py` agrega capítulos «Salud de las skills» (infografía embebida), «Inventario» e «Historial de cambios y pruebas»; el libro es la edición única vigente en Drive (37 páginas). Excel e infografía dejan de subirse por separado.

## 16. gestor-de-proyectos
- [HECHO] Revisión previa: el repositorio no tenía una skill de gestión de proyectos en curso (`proyecto-multidimensional` solo diseña y robustece propuestas). Skills de plugin `corfo-agente-gestion-proyectos` y `corfo-calendario-programas` existen fuera del repo y no se revisaron [BRECHA].
- [HECHO] Nueva `gestor-de-proyectos` (37 skills): tablero de finanzas, plan (ruta crítica, atrasos, dependencias), riesgos e ideas, con skill sugerida por hallazgo. Valor ganado solo con método declarado. Diseñada para no detener el trabajo: datos inválidos se listan como «datos a corregir» y el tablero se arma con lo válido (exit 0). Pruebas `gestor_proyectos.py` 11/11; enrutamiento 46/46. Derivaciones recíprocas con proyecto-multidimensional, informes-profesionales y evaluador-academico-metodologico-pro.

## 17. asistente-de-vinculacion y asistente-cientifico
- [HECHO] Revisión previa: sin incompatibilidades ni skill equivalente en el repo (casito, disenador-de-casos-ft, colaboratito, analizador-informes-practica, vigilancia-tecnologica cubren otros alcances). Se crearon dos skills nuevas y se cerró la reciprocidad con 7 skills existentes.
- `asistente-de-vinculacion`: levanta la realidad de trabajo de una especialidad solo con evidencia fechada (oferta, entrevista, visita, documento, experiencia docente), deriva competencias y valida casos prácticos con contraparte, tiempo, presupuesto declarados y seguridad si hay riesgo físico. No bloquea: excluye lo inválido y lo lista.
- `asistente-cientifico`: ficha de divulgación con gancho narrativo de misión (la película solo inspira el estilo; sin guion ni citas), ficción marcada y sin cifras, afirmaciones y datos del gráfico con fuente, fuentes nunca de memoria; exporta tarjeta HTML. No bloquea.
- Pruebas `vinculacion_cientifico.py` 18/18; enrutamiento 50/50 (39 skills); estática y taller sin incumplimientos.
- [BRECHA] La tarjeta HTML de `asistente-cientifico` no fue revisada visualmente; la normativa del ejemplo de seguridad está marcada como no verificada.

## 18. Cuaderno con imágenes pedagógicas y flujos
- [HECHO] `docs/skills/libro/visuales.py` agrega: anatomía de una ficha, ecosistema de las 39 skills, árbol de decisión «¿qué skill uso?», flujo de calidad TITO→TEO con artefactos y ciclo 2, flujo de investigación con artefactos, flujos de docencia/vinculación y de proyecto en curso; y en cada ficha una tira «pedido → pasos → entrega». Libro de 54 páginas.
- [BRECHA] Revisado en imagen: las 6 páginas nuevas y 2 fichas del capítulo 1; el resto de las fichas con tira no se revisó una por una.

## 19. Mapas de colecciones y ejemplos de uso y respuesta
- [HECHO] `visuales.py`: un mapa por colección (7), con flechas de derivación internas y chips de derivaciones hacia otras colecciones; capítulo «Ejemplos de uso y respuesta» con pedido y forma de respuesta de las 39 skills. Libro de 70 páginas.
- [HECHO] Respuesta real solo donde hay script (10 skills); donde la skill declara «Salida», el esqueleto de esa sección; en las 26 sin sección «Salida», el resumen de su descripción, rotulado como tal. Nada de contenido simulado como si fuera salida real.
- [BRECHA] Las skills sin script no tienen una respuesta de muestra real; se podrían registrar corridas reales con un documento sintético.

## 20. ingenieria-inversa-documental
- [HECHO] Respuesta a «¿es posible?»: sí, con límites. Del texto se reconstruye el diseño del documento (esqueleto, tesis, argumentos, inclusiones y omisiones, audiencia); las intenciones solo como hipótesis con ≥2 citas literales y una alternativa; no se infiere autoría, uso de IA ni motivos personales.
- [HECHO] Nueva skill (40): `validar_mapa.py` verifica que cada extracto aparezca literal en el documento (impide citas inventadas), exige expectativa con fuente para cada omisión, confianza alta solo con ≥3 indicios en ≥2 secciones, y no detiene el trabajo. Pruebas `ingenieria_inversa.py` 12/12; enrutamiento 53/53. Reciprocidad con analisis-semiotico-arei, analisis-critico y revisor-academico-maestro.
- [BRECHA] Se interpretó «análisis inversores» como «análisis inverso» (ingeniería inversa del documento).

## 21. tutor-personalizado
- [HECHO] Respuesta a «¿se podrá?»: sí, con límites. El usuario es el alumno: diagnóstico → ruta por prerrequisitos → clase en capas (intuición, ejemplo trabajado, imagen, formalización con fuente, errores comunes) → práctica ≥3 preguntas con el porqué → registro de progreso.
- [HECHO] Nueva skill (41): `validar_clase.py` excluye fuentes sin origen, formalización sin fuente válida, preguntas incompletas y aristas a nodos inexistentes (no detiene; exporta HTML con diagrama SVG); `progreso.py` declara dominio solo con ≥3 intentos y los 3 últimos correctos, «sin evidencia» sin respuestas y no agenda repasos si el perfil no declara `intervalos_dias`.
- [HECHO] Pruebas `pruebas/tutor.py` 15/15; enrutamiento 55/55 con 41 skills; reciprocidad cerrada con asistente-pedagogico, investigador-pro, verificador-de-referencias, asistente-cientifico, disenador-de-casos-ft y revisor-academico-maestro.
- [BRECHA] No se corrió una sesión real de tutoría; el HTML de la clase no se revisó visualmente. Los intervalos de repaso y el criterio de dominio son parámetros declarados, no validados empíricamente. Las fuentes de una clase real deben ser provistas o recuperadas: el skill no las verifica contra su existencia.

## 22. Aplicación del «Informe de Mejora del Ecosistema de Skills v5»
Informe recibido (docx) sobre el cuaderno v5 (39 skills). Se contrastó cada hallazgo con el estado actual (41 skills) antes de actuar.
- [HECHO] Ya resueltos antes de recibirlo: conteo de portada (ahora calculado de los datos), nombres, documentos-tecnicos 80→2 encabezados, prompt-investigacion y facilitador-de-conector podados, 4 nodos huérfanos (reciprocidad 0 vacíos), referencias a páginas.
- [HECHO] Aplicado: (1) Árbol de decisión 41/41 con chequeo automático en `build.py` (faltaban 9: capítulo 2, detector-de-brechas, prompt-investigacion, segundo-cerebro, colaboratito, facilitador-de-conector); (2) `No usar para` en pensador y segundo-cerebro, con reciprocidad en crea-prompt, gestor-de-proyectos e investigador-pro; (3) sección `Salida` con regla `[BRECHA]` en 14 skills que no la tenían, y `[BRECHA]` en teo y tina; (4) poda por presupuesto de contexto: vigilancia-tecnologica 2444→631 palabras y colaboratito 2556→698 (detalle a `references/`), evaluador-academico-metodologico-pro y brechas-nuevas-investigativas bajo 1500 palabras; (5) taller-de-skills: observaciones P7 (≤25 encabezados fuera de código y ≤1500 palabras), P8 (Salida + [BRECHA]), P9 (No usar para o skill terminal); P10 como conteo calculado en build.py.
- [INTERPRETACIÓN] El tope de 12 encabezados del informe se llevó a 25 y se midió fuera de bloques de código: skills cuyo entregable son plantillas (proyecto-multidimensional A–K, revision-bloom-forense) no son sobrecarga de contexto. El tope de palabras (1500) es un umbral propuesto, no validado.
- [HECHO] No aplicado, con razón: fusionar 39→30 skills. Fusionar detector-de-brechas con vigilancia-tecnologica y los revisores de práctica/pruebas dentro de revisor-academico-maestro rompería rutas probadas (enrutamiento 55/55), el script de TITO/TEO y las descripciones ≤90 palabras; la fricción de elección ya se resolvió con «No usar para» + árbol de decisión. Mover prompt-investigacion de capítulo es un cambio de presentación sin efecto de enrutamiento.
- [BRECHA] Validadores nuevos (validar_dictamen.py, validar_bloom.py, validar_tata.py, validar_teo.py) no construidos: requieren definir contratos JSON con el usuario; el beneficio es real pero sin datos de uso que prioricen cuál primero. Propuesta: empezar por validar_bloom.py (cruce verbo–nivel, determinista).
- [BRECHA] La nueva métrica P7 usa umbrales no calibrados; el informe tampoco justifica 12 encabezados.

## 23. validar_bloom.py (primer validador del informe v5)
- [HECHO] `revision-bloom-forense/scripts/validar_bloom.py` + `references/ejemplo-matriz.json` y `ejemplo-documento.md` (sintéticos). Verifica extractos literales contra el documento, coherencia verbo–nivel (léxico del propio skill), que actividades y evaluaciones no exijan menos que su resultado, trazabilidad de cada resultado (actividad y evaluación), y exige brecha + mejora en todo desalineado. No detiene la revisión (exit 0). Exporta la matriz en Markdown.
- [HECHO] Pruebas `pruebas/bloom.py` 13/13.
- [INTERPRETACIÓN] El léxico de verbos es el del SKILL.md (5 verbos por nivel); verbos como «calcular» quedan fuera y exigen nivel fijado por el revisor, marcado como juicio no verificado. Ampliar el léxico es decisión del usuario.
- [BRECHA] No se probó con un documento docente real. Siguen sin validador: evaluador-academico-metodologico-pro, tata y teo.

## 24. validar_dictamen.py (evaluador-academico-metodologico-pro)
- [INTERPRETACIÓN] El mensaje «como se puede solucionar, aplica solución» se leyó como cerrar la [BRECHA] pendiente del informe v5: validadores sin construir. Se construyó el de evaluador-academico-metodologico-pro.
- [HECHO] `scripts/validar_dictamen.py` + ejemplo sintético. Verifica extractos literales (≤25 palabras), «No Aplica» con motivo, observación en Medio/Bajo, señales de integridad solo como hipótesis, ≤3 recomendaciones, y deriva el dictamen con la regla de la skill; el dictamen declarado que difiere del derivado exige `desviacion_justificada`. Pruebas `pruebas/dictamen.py` 16/16.
- [BRECHA] La regla de la skill se solapa (Aceptable cubre todo caso sin «Bajo»; Menores es un subconjunto) y no cubre «Bajo» en rigor/integridad sin invalidez irreparable ni define «dimensiones críticas»: el script lo declara y propone el dictamen más severo, el evaluador decide. Corregir la redacción de la regla es decisión del usuario. Sin validador aún: tata y teo. No probado con un manuscrito real.

## 25. Prueba con un informe de gestión real
- [HECHO] Corrida de `validar_mapa.py`, `validar_dictamen.py` y `verificar_refs.py` sobre un informe de control de gestión real (47 págs.) más casos negativos; detalle agregado en `docs/skills/pruebas/PRUEBA-INFORME-GESTION.md` (sin datos ni nombres reales en el repo).
- [HECHO] Defecto hallado y corregido en `verificador-de-referencias` (encabezado «Bibliografía», PDFs, autores corporativos, referencias partidas); 3 pruebas nuevas, 26 de la suite pasan.
- [BRECHA] Sin rúbrica del informe no se corrió TITO→TEO.

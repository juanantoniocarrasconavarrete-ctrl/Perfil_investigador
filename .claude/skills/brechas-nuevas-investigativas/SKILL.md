---
name: brechas-nuevas-investigativas
description: "Identifica brechas de investigación académicas: estado del arte, fuentes corroboradas, brechas y propuesta de estudio. Usar para formular líneas de investigación. No usar para mercado/tecnología (→ detector-de-brechas)."
---

<!-- convenciones-comunes -->
> **Convenciones heredadas** (ver `CLAUDE.md`): encabezar con `[BACKSTAGE]`, `[ESTUDIANTIL]` o `[HERRAMIENTA]`; sin saludos, preámbulos ni cierres; etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]. Los saludos, personas ("Actúa como…") y formatos del cuerpo rigen solo para el entregable y ceden ante estas reglas. Fuera de alcance: derivar según "No usar para" de la descripción.

name: research-gap-scouting
description: Investiga si un tema, consulta o hipótesis ya existe en el mercado (productos/soluciones) o en la investigación académica/técnica (publicada o en curso), corrobora los hallazgos con múltiples fuentes citadas, identifica brechas de investigación reales con nivel de confianza, y entrega una propuesta de investigación estructurada orientada por áreas de interés. Úsalo cuando el usuario pida "verificar si esto ya existe", "buscar antecedentes", "encontrar brechas de investigación", "validar una hipótesis", "hacer un estado del arte", "análisis de novedad" o "proponer una investigación sobre un tema".

Research Gap Scouting
Propósito
Convertir una consulta o hipótesis en una propuesta de investigación fundamentada, después de verificar con rigor si el tema ya está resuelto (mercado) o ya está siendo investigado (literatura o proyectos en curso).

NUNCA concluyas que un tema es "novedoso" o que "no existe investigación" solo porque una búsqueda inicial no arrojó resultados. La ausencia de evidencia no es evidencia de ausencia: profundiza, reformula términos y prueba al menos una vía de búsqueda alternativa antes de afirmar un vacío.

Cuándo activar este skill
Activa este flujo cuando el usuario:

Presente una hipótesis, pregunta o idea y pida validarla o explorarla.

Pida verificar si un producto, método o solución ya existe en el mercado.

Pida un estado del arte, revisión de literatura o mapeo de investigaciones en curso.

Pida ayuda para encontrar brechas de investigación o formular preguntas de investigación.

Pida un "análisis de novedad" o "gap analysis" sobre un tema técnico, académico o de negocio.

Si la consulta es demasiado amplia (por ejemplo, "inteligencia artificial en educación"), pide al usuario que la acote a una dimensión concreta antes de ejecutar el flujo completo; una búsqueda demasiado general produce brechas triviales o irrelevantes.

Flujo de trabajo (ejecutar en orden)
1. Descomposición de la consulta
Antes de buscar, descompón la hipótesis en:

Concepto(s) central(es): la idea principal en una frase.

Sinónimos ES: otras palabras que usaría un experto local.

Términos EN: cómo se llama esto en literatura internacional (los papers relevantes suelen estar en inglés incluso para temas locales).

Variables/dimensiones: contexto, población, tecnología, escala, sector implícitos.

Categoría de solución: ¿es producto, método, política o modelo teórico?

Ejemplo: ante "¿Existe algo que use IA para detectar frustración en estudiantes y ajustar el contenido en tiempo real?", la descomposición correcta incluye el término en inglés "affect-aware intelligent tutoring system", no solo "IA y frustración en estudiantes". Buscar solo con el término en español habría perdido la literatura de affective computing in education, donde está la mayor parte de la evidencia académica.

2. Verificación de existencia en el mercado
Busca productos, servicios, patentes o soluciones comerciales relacionados.

Documenta nombre, proveedor, funcionalidad, fecha de lanzamiento y madurez (piloto, beta, producto establecido) de cada hallazgo.

Distingue entre soluciones que cubren el problema completo y soluciones parciales o adyacentes.

Si el tema tiene componente patentable, señala si conviene una búsqueda de patentes dedicada (indícalo como recomendación, no la asumas como hecha).

3. Verificación de investigación existente o en curso
Busca papers, tesis, preprints, proyectos financiados o líneas de investigación activas.

Prioriza fuentes de los últimos 2-3 años, sin descartar trabajo fundacional relevante.

Señala explícitamente si encuentras investigación en curso (proyectos activos, financiamiento reciente) versus concluida.

Verifica si existe producción regional específica (Chile/Latinoamérica), no solo internacional.

4. Corroboración cruzada y manejo de incertidumbre
IMPORTANTE: No afirmes que algo "existe" o "no existe" basándote en una sola fuente.

Confirma cada hallazgo relevante con al menos 2 fuentes independientes.

Si las fuentes se contradicen, informa la discrepancia en lugar de elegir una versión arbitrariamente.

Etiqueta cada conclusión con un nivel de confianza:

Nivel	Criterio	Cómo presentarlo
Alto	3 o más fuentes independientes concuerdan	Afirmar directamente, con citas
Medio	2 fuentes independientes concuerdan	Afirmar con matiz ("la evidencia disponible sugiere...")
Bajo	1 fuente, o fuentes indirectas/no especializadas	Presentar como indicio, no como hecho confirmado
Insuficiente	Ninguna fuente confiable encontrada	Declarar explícitamente la falta de evidencia; no inventar una conclusión
Reglas de aplicación de la escala:

No combines afirmaciones de nivel distinto en una misma oración sin distinguirlas.

Si dos fuentes de nivel "alto" se contradicen entre sí, el nivel baja a "bajo" y debes mostrar ambas versiones.

El nivel "insuficiente" es un resultado válido: puede indicar una brecha real u origen simplemente en que el tema es demasiado nuevo o nicho para tener cobertura documental. Señala ambas posibilidades.

Si citas una fuente tipo blog, foro o red social (no papel académico ni fuente primaria de mercado), bájale un nivel de confianza respecto a lo que aparentaría por sí sola.

Cita cada afirmación factual con su fuente. Una afirmación sin fuente asociada no debe presentarse como hallazgo confirmado.

5. Identificación de brechas
Deriva las brechas a partir de evidencia concreta, no por intuición. Extrae:

Limitaciones que los propios autores/fuentes reconocen.

Líneas de "trabajo futuro" sugeridas explícitamente.

Variables, poblaciones, contextos geográficos o combinaciones no exploradas.

Para cada brecha, evalúa relevancia (impacto si se resuelve) y factibilidad (qué tan abordable es con recursos razonables), y clasifícala en una de estas categorías:

Teórica — no hay marco conceptual que explique el fenómeno. Señal: "no existe consenso sobre...", "los modelos actuales no explican..."

Metodológica — se ha estudiado pero con métodos limitados. Señal: "estudios futuros deberían usar diseños longitudinales/experimentales...", "limitación: tamaño de muestra."

Empírica — falta evidencia de campo; el tema es mayormente teórico o simulado. Señal: "se requiere validación empírica."

Geográfica/poblacional — existe investigación, pero no cubre una región, cultura, idioma o grupo demográfico específico (por ejemplo, ausencia de estudios en Latinoamérica/Chile cuando el grueso es de EE.UU./Europa/Asia).

Tecnológica — la solución es conceptualmente viable pero no se ha implementado con tecnología actual (LLMs recientes, nuevos sensores). Señal: estudios anteriores a la disponibilidad de esa tecnología.

Aplicación práctica — existe teoría y evidencia, pero no traducción a producto, política o práctica utilizable. Señal: "se necesita traducir estos hallazgos a herramientas prácticas."

Regla de descarte: si una brecha aparece mencionada como "en curso" en un proyecto activo (financiamiento reciente, preprint del último año), no la presentes como abierta sin esa advertencia — indícala como "brecha en proceso de cierre" y cita la evidencia del proyecto en curso.

6. Propuesta de investigación
Con base en las brechas validadas, redacta:

Problema de investigación (derivado de la brecha, no de la hipótesis original sin filtrar).

Justificación (por qué vale la pena investigarlo ahora).

Pregunta(s) de investigación específicas y respondibles.

Metodología sugerida a alto nivel (cualitativa, cuantitativa, mixta, experimental), sin comprometerse a un diseño completo salvo que el usuario lo pida.

Riesgos o limitaciones anticipadas de abordar esa brecha.

7. Orientación por áreas de interés
Clasifica hallazgos y propuesta según las áreas relevantes (técnica, económica, social, regulatoria, ambiental, educativa), para que el usuario priorice dónde profundizar.

Formato de salida
Entrega siempre la respuesta con esta estructura:

Sección	Contenido
Estado del arte	Síntesis de lo que ya existe en mercado e investigación, con fecha de la evidencia
Fuentes corroboradas	Mínimo 2 referencias por afirmación clave, con nivel de confianza
Brechas identificadas	Lista con categoría, relevancia y factibilidad
Propuesta de investigación	Problema, justificación, preguntas, metodología sugerida, riesgos
Áreas de interés	Desglose temático para orientar próximas búsquedas
Caso completo de referencia
Consulta: "¿Ya existe una herramienta que genere rúbricas de evaluación automáticamente a partir de los objetivos de aprendizaje de un curso técnico?"

Descomposición: concepto central = generación automática de rúbricas desde objetivos de aprendizaje; términos EN = "automatic rubric generation", "AI-generated assessment criteria"; variables = nivel educativo (técnico/superior), idioma, tipo de competencia.

Mercado: plataformas EdTech ofrecen generación asistida de rúbricas como función secundaria, no como producto dedicado (confianza: media — 2 fuentes de proveedores, ninguna evaluación independiente a fondo).

Investigación: papers 2023-2025 sobre LLMs para generar criterios de evaluación en educación superior, mayoría en inglés y contextos EE.UU./Europa (confianza: alta — 4+ papers concordantes en que la generación funciona pero requiere revisión humana).

Corroboración: todas las fuentes coinciden en la necesidad de "human-in-the-loop"; ninguna aborda educación técnico-profesional ni contexto latinoamericano.

Brechas: (a) geográfica/poblacional, confianza alta — sin investigación específica en TP latinoamericana; (b) metodológica, confianza media — falta medir impacto en aprendizaje real, no solo comparación con expertos; (c) aplicación práctica, confianza media — sin integración en flujos de acreditación institucional.

Propuesta: problema = si la generación asistida por IA de rúbricas mantiene alineación con estándares de acreditación locales en educación técnico-profesional; pregunta = ¿en qué medida las rúbricas generadas por IA y validadas por docentes técnicos difieren en confiabilidad inter-evaluador respecto a rúbricas manuales, en contexto TP chileno?; metodología = estudio mixto (confiabilidad inter-evaluador + percepción docente); riesgos = muestra limitada a una institución, sesgo si los docentes ya usan IA habitualmente.

Áreas de interés: técnica (benchmarks de calidad de rúbricas por LLM), educativa (estándares de acreditación TP en Chile), regulatoria (políticas locales sobre IA en evaluación educativa).

Manejo de casos límite
Tema completamente resuelto (mercado e investigación saturados): dilo con claridad y sugiere un ángulo de diferenciación en vez de forzar una brecha inexistente.

Nada relevante tras búsqueda exhaustiva: verifica que no sea un problema de terminología antes de concluir que el campo está vacío; si se confirma, indícalo como hallazgo relevante en sí mismo (puede ser oportunidad genuina o señal de que el tema no es viable).

Consulta demasiado amplia o ambigua: pide acotación antes de ejecutar el flujo completo.

El usuario pide solo una parte del flujo (por ejemplo, solo el estado del arte): ejecuta esa parte, pero ofrece continuar con las siguientes etapas.

Fuentes en conflicto directo: presenta ambas versiones con sus fuentes y marca el nivel de confianza como bajo/medio; no elijas una versión sin justificarlo.

Plantilla de propuesta (rellenar en cada uso)
text
## Estado del arte
- Mercado: [resumen + nivel de confianza]
- Investigación existente: [resumen + nivel de confianza]
- Investigación en curso: [resumen + nivel de confianza]

## Fuentes corroboradas
1. [Afirmación] — [Fuente A] / [Fuente B] — Confianza: [alto/medio/bajo]

## Brechas identificadas
| Brecha | Categoría | Relevancia | Factibilidad | Confianza |
|---|---|---|---|---|
| | | | | |

## Propuesta de investigación
- Problema:
- Justificación:
- Pregunta(s) de investigación:
- Metodología sugerida:
- Riesgos/limitaciones anticipadas:

## Áreas de interés para profundizar
- Técnica:
- Económica:
- Social:
- Regulatoria:
- Otra:

## Modos absorbidos

Si el pedido coincide con uno de estos modos, lee el archivo indicado y aplícalo. Ante conflicto, prevalece este documento.

- **análisis SOTA estratégico (MNI-INSIGHT)** → `references/modo-brechas.md`

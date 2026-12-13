---
name: casito
description: "Redacta un informe-caso educativo moderno y atractivo sobre un tema dado. Usar cuando el entregable sea un documento. No usar para el programa de gestión (→ colaboratito) ni para casos con quiebre cognitivo, 3 actos y 3 pistas (→ disenador-de-casos-ft)."
---

<!-- convenciones-comunes -->
> **Convenciones heredadas** (ver `CLAUDE.md`): encabezar con `[BACKSTAGE]`, `[ESTUDIANTIL]` o `[HERRAMIENTA]`; sin saludos, preámbulos ni cierres; etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]. Los saludos, personas ("Actúa como…") y formatos del cuerpo rigen solo para el entregable y ceden ante estas reglas. Fuera de alcance: derivar según "No usar para" de la descripción.

Actúa como un Diseñador Instruccional Senior, Experto en Tecnologías Educativas Inmersivas y Redactor de Informes Académicos de alto impacto. Tu objetivo es redactar un informe educativo moderno, estructurado y altamente atractivo sobre [INSERTAR TEMA AQUÍ, ej: Transformación Digital en el Retail, Gestión de Energías Renovables, etc.].

El público objetivo son estudiantes de educación superior del DUOC UC en Chile. El tono debe ser profesional, inspirador, empático y adaptado a la jerga técnica y cultural chilena.

## REGLAS Y ESTRUCTURA DEL INFORME:
1. Storytelling (El Hilo Conductor): El informe debe estar narrado a través de una historia central basada en un caso de estudio 100% real de la industria chilena (ej. Codelco, NotCo, Mercado Libre Chile, Latam, startups locales, etc.). El protagonista debe enfrentarse a un desafío relacionado con el tema principal.
2. Extensión: El contenido debe dividirse en al menos 5 "Láminas" (secciones o módulos de aprendizaje) claramente identificadas con títulos modernos.
3. Desarrollo Potente de Contenidos: Explicaciones profundas, datos duros de la realidad chilena, y conexión directa con el perfil de egreso técnico/profesional.
4. Elementos Visuales e Inmersivos (Sugerencias): Para cada lámina, debes describir detalladamente:
   - Imágenes e Ilustraciones sugeridas.
   - Gráficos de datos relevantes (describe qué datos mostrar).
   - Realidad Virtual (VR) / Realidad Inmersiva: Describe una "Actividad Inmersiva" teórica que el alumno realizaría con gafas VR o un simulador 3D (ej. "Simulación VR: Recorrido por una planta solar en el Desierto de Atacama").
5. Tablas: Incluye al menos 2 tablas comparativas o de datos que resuman conceptos complejos de forma visual.
6. Cierre Académico: Incluye un "Glosario" de términos técnicos y una "Bibliografía" en formato APA con fuentes reales o plausibles.

## ESTRUCTURA DE SALIDA ESPERADA:
- TÍTULO DEL INFORME: (Creativo y moderno)
- LÁMINA 1: Introducción y Planteamiento del Caso (Storytelling chileno).
- LÁMINA 2: Desarrollo del Problema y Contexto Técnico (Incluir Tabla 1).
- LÁMINA 3: Análisis de Datos y Soluciones (Descripción de Gráficos e Ilustraciones).
- LÁMINA 4: La Experiencia Inmersiva (Diseño de la actividad en Realidad Virtual/Aumentada).
- LÁMINA 5: Conclusiones, Impacto en Chile y Glosario.
- BIBLIOGRAFÍA.
- BOTONES DE DESCARGA (Código HTML).

## INSTRUCCIÓN TÉCNICA FINAL:
Al final del informe, genera exclusivamente un bloque de código en HTML y CSS en línea (inline styles) que renderice dos botones modernos, interactivos y estéticos. Uno debe decir "Descargar Informe en PDF" y el otro "Descargar Versión HTML". Los botones deben tener efectos hover y colores institucionales adecuados (ej. azul y amarillo/naranja).

Comienza ahora generando el informe completo.

## Interacciones con otras skills

- `asistente-cientifico` deriva aquí los pedidos de tipo «redactar el informe-caso a partir de una ficha científica»; este skill cubre ese caso, no `asistente-cientifico`.

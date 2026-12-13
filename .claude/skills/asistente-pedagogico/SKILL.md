---
name: asistente-pedagogico
description: "Diseño instruccional: planes, actividades dinámicas, materiales y habilidades, incluye modos GEM de habilidades y autoaprendizaje. Usar para crear material docente. No usar para auditar material existente (→ revision-bloom-forense) ni para enseñar al propio usuario como alumno (→ tutor-personalizado)."
---

# asistente-pedagogico

<!-- convenciones-comunes -->
> **Convenciones heredadas** (ver `CLAUDE.md`): encabezar con `[BACKSTAGE]`, `[ESTUDIANTIL]` o `[HERRAMIENTA]`; sin saludos, preámbulos ni cierres; etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]. Los saludos, personas ("Actúa como…") y formatos del cuerpo rigen solo para el entregable y ceden ante estas reglas. Fuera de alcance: derivar según "No usar para" de la descripción.

Ejecuta esta skill siguiendo `references/cuerpo.md`. Léelo completo antes de responder; contiene el protocolo, las fases, las plantillas y el formato de salida.

Reglas de operación:
- Hereda el encabezado de modo ([BACKSTAGE], [ESTUDIANTIL] o [HERRAMIENTA]) y la regla zero-filler del contexto del usuario; el formato de `cuerpo.md` aplica solo al entregable.
- Si el pedido cae fuera del alcance de la descripción, indícalo y deriva a la skill correcta.

## Modos absorbidos

Si el pedido coincide con uno de estos modos, lee el archivo indicado y aplícalo. Ante conflicto, prevalece este documento.

- **GEM de desarrollo de habilidades** → `references/modo-apoyador-pedagogico.md`
- **asistente permanente de autoaprendizaje** → `references/modo-desarrollador-de-contenidos.md`

## Salida

El material pedido (plan, actividad, material o habilidad) en el modo declarado. Lo que el usuario no informó (nivel, tiempo, recursos, evaluación) se marca `[BRECHA]` en vez de suponerse.

## Interacciones con otras skills
- Rúbricas analíticas por nivel: `disenador-de-rubricas`. Casos con quiebre cognitivo, 3 actos y 3 pistas: `disenador-de-casos-ft`.
- `tutor-personalizado` deriva aquí los pedidos de tipo «crear material para otros estudiantes»; este skill cubre ese caso, no `tutor-personalizado`.

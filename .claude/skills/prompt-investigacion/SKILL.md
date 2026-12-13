---
name: prompt-investigacion
description: "Diseña prompts de investigación con validación documental y mitigación de alucinaciones. Usar cuando el entregable sea un prompt, no el informe. No usar para prompts generales (→ crea-prompt)."
---

# prompt-investigacion

<!-- convenciones-comunes -->
> **Convenciones heredadas** (ver `CLAUDE.md`): encabezar con `[BACKSTAGE]`, `[ESTUDIANTIL]` o `[HERRAMIENTA]`; sin saludos, preámbulos ni cierres; etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]. Los saludos, personas ("Actúa como…") y formatos del cuerpo rigen solo para el entregable y ceden ante estas reglas. Fuera de alcance: derivar según "No usar para" de la descripción.

Ejecuta esta skill siguiendo `references/cuerpo.md`. Léelo completo antes de responder; contiene el protocolo, las fases, las plantillas y el formato de salida.

Reglas de operación:
- Hereda el encabezado de modo ([BACKSTAGE], [ESTUDIANTIL] o [HERRAMIENTA]) y la regla zero-filler del contexto del usuario; el formato de `cuerpo.md` aplica solo al entregable.
- Si el pedido cae fuera del alcance de la descripción, indícalo y deriva a la skill correcta.

## Salida

El prompt de investigación con validación documental y mitigación de alucinaciones (no el informe). Fuente o criterio no definido: `[BRECHA]`.


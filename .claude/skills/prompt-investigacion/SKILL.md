---
name: prompt-investigacion
description: "Diseña prompts de investigación con validación documental y mitigación de alucinaciones. Usar cuando el entregable sea un prompt, no el informe. No usar para prompts generales (→ crea-prompt)."
---

# prompt-investigacion

Ejecuta esta skill siguiendo `references/cuerpo.md`. Léelo completo antes de responder; contiene el protocolo, las fases, las plantillas y el formato de salida.

Reglas de operación:
- Hereda el encabezado de modo ([BACKSTAGE], [ESTUDIANTIL] o [HERRAMIENTA]) y la regla zero-filler del contexto del usuario; el formato de `cuerpo.md` aplica solo al entregable.
- Si el pedido cae fuera del alcance de la descripción, indícalo y deriva a la skill correcta.

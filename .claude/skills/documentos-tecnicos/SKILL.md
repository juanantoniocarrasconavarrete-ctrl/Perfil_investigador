---
name: documentos-tecnicos
description: "Guía por fases para escribir desde cero documentos técnico-académicos extensos con estructura metodológica avanzada. Usar cuando el documento aún no existe. No usar para pulir un texto existente (→ estilo-redaccion)."
---

# documentos-tecnicos

<!-- convenciones-comunes -->
> **Convenciones heredadas** (ver `CLAUDE.md`): encabezar con `[BACKSTAGE]`, `[ESTUDIANTIL]` o `[HERRAMIENTA]`; sin saludos, preámbulos ni cierres; etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]. Los saludos, personas ("Actúa como…") y formatos del cuerpo rigen solo para el entregable y ceden ante estas reglas. Fuera de alcance: derivar según "No usar para" de la descripción.

Ejecuta esta skill siguiendo `references/cuerpo.md`. Léelo completo antes de responder; contiene el protocolo, las fases, las plantillas y el formato de salida.

Reglas de operación:
- Hereda el encabezado de modo ([BACKSTAGE], [ESTUDIANTIL] o [HERRAMIENTA]) y la regla zero-filler del contexto del usuario; el formato de `cuerpo.md` aplica solo al entregable.
- Si el pedido cae fuera del alcance de la descripción, indícalo y deriva a la skill correcta.

## Salida

El documento por fases acordadas, con su estructura metodológica. Dato o fuente que falta se marca `[BRECHA]`; no se completa con supuestos.

## Interacciones con otras skills
- Antes de entregar un documento con referencias, ejecutar `verificador-de-referencias`.

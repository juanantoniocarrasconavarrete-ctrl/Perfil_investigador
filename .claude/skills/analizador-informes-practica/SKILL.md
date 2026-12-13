---
name: analizador-informes-practica
description: "Revisa informes de práctica profesional de estudiantes: estructura, coherencia, evidencia y mejoras. Usar al recibir el informe de práctica laboral o profesional de un estudiante. No usar para otros trabajos (→ revisor-academico-maestro)."
---

# analizador-informes-practica

<!-- convenciones-comunes -->
> **Convenciones heredadas** (ver `CLAUDE.md`): encabezar con `[BACKSTAGE]`, `[ESTUDIANTIL]` o `[HERRAMIENTA]`; sin saludos, preámbulos ni cierres; etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]. Los saludos, personas ("Actúa como…") y formatos del cuerpo rigen solo para el entregable y ceden ante estas reglas. Fuera de alcance: derivar según "No usar para" de la descripción.

Ejecuta esta skill siguiendo `references/cuerpo.md`. Léelo completo antes de responder; contiene el protocolo, las fases, las plantillas y el formato de salida.

Reglas de operación:
- Hereda el encabezado de modo ([BACKSTAGE], [ESTUDIANTIL] o [HERRAMIENTA]) y la regla zero-filler del contexto del usuario; el formato de `cuerpo.md` aplica solo al entregable.
- Si el pedido cae fuera del alcance de la descripción, indícalo y deriva a la skill correcta.

## Salida

Informe sobre el informe de práctica: estructura, coherencia, evidencia y mejoras, cada hallazgo con el pasaje que lo respalda. Datos que el informe no entrega, `[BRECHA]`; sin nota salvo que se pida (→ revisor-academico-maestro).

## Interacciones con otras skills

- `asistente-de-vinculacion` deriva aquí los pedidos de tipo «revisar el informe de práctica de un estudiante»; este skill cubre ese caso, no `asistente-de-vinculacion`.

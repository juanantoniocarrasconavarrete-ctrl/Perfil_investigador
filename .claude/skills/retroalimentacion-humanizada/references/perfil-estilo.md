# Perfil de estilo del docente (archivo vivo)

Este archivo lo lee y lo actualiza la skill `retroalimentacion-humanizada`. Reglas de mantenimiento:

- Solo entra lo observado en textos escritos por el docente o en sus ediciones. No se inventan preferencias.
- Sin datos personales de estudiantes: nada de nombres, RUT, correos ni notas individuales.
- Estados: **por confirmar** (visto una vez) → **confirmado** (visto en 2 ciclos independientes, o dicho explícitamente por el docente) → **retirado** (contradicho; se conserva con el motivo).
- Las invariantes de `SKILL.md` (rúbrica, evidencia, nivel exacto) prevalecen sobre cualquier patrón de este archivo.

## Estado

```
muestras: 1   (un mensaje, entregado en dos versiones: borrador y versión depurada)
ciclos_de_ajuste: 1
ultima_actualizacion: 2026-12-11
```

La muestra es una sola; por eso los patrones siguen **por confirmar**. Se aplican igual como valor por defecto. Se confirman o corrigen solos con el ciclo de ajuste cuando el docente edite un borrador (ver `SKILL.md`).

## Muestra de calibración (texto del docente, sin datos de estudiantes)

Versión depurada:

> Estimada/o estudiante:
>
> Primero, te felicito por el esfuerzo realizado en este trabajo.
>
> Hay aspectos que debes mejorar en los puntos [N°]. Te recomiendo revisar los criterios de la rúbrica del punto [N°], donde se muestra cómo presentar correctamente el resultado esperado. Haz lo mismo con los puntos [N°].
>
> Incorpora estas mejoras en tus próximas evaluaciones. Mejorar paso a paso es una parte fundamental del aprendizaje.
>
> ¡Sigue así!

## Preferencias declaradas por el docente

Estas provienen de las instrucciones permanentes del docente, no de inferencia. Se aplican como **confirmado**.

- Escala de niveles de rúbrica: Inicial, Básico, Competente, Avanzado, con exigencia base del 70 %.
- Contexto de los estudiantes: técnico-profesionales, muchos trabajadores con años de experiencia tácita, tiempo y presupuesto acotados (referencia: microproyectos de hasta ~150.000 CLP).
- Marco normativo y de dominio: chileno (por ejemplo, Ley 20.949 en manejo manual de cargas) cuando la rúbrica o el trabajo lo mencionan. No se agrega normativa que el trabajo no trate.
- Etiquetado de estatus en la nota para el docente: [HECHO], [INTERPRETACIÓN], [HIPÓTESIS], [BRECHA].
- El feedback identifica los errores, señala los espacios de mejora y muestra cómo debió hacerse, siempre con fuente en la rúbrica o la pauta (indicación del docente, 2026-12-11).
- Cada punto a mejorar incluye una respuesta tentativa que oriente el aprendizaje según la rúbrica y el contexto evaluativo (indicación del docente, 2026-12-11).
- El feedback va en forma enumerada: puntos numerados según la rúbrica y pasos numerados dentro de cada punto (indicación del docente, 2026-12-11).
- Una crítica siempre va acompañada de una alternativa viable (brecha → propuesta → viabilidad).

## Patrones de estilo

| Dimensión | Patrón | Estado | Evidencia (anonimizada) | Fecha |
|---|---|---|---|---|
| Tratamiento | tú («te felicito», «te recomiendo», «debes», «haz») | por confirmar | Muestra 1 | 2026-12-11 |
| Apertura | «Estimada/o estudiante:» (forma neutra de género), seguida de línea en blanco | por confirmar | Muestra 1 | 2026-12-11 |
| Estructura | 1) felicitación por el esfuerzo, 2) puntos a mejorar, 3) remisión a la rúbrica, 4) incorporar en próximas evaluaciones, 5) cierre | por confirmar | Muestra 1 | 2026-12-11 |
| Referencia a la rúbrica | Remite a los **puntos numerados** de la rúbrica y manda a revisar los criterios del punto donde «se muestra cómo presentar correctamente el resultado esperado»; luego «Haz lo mismo con los puntos…» | por confirmar | Muestra 1 | 2026-12-11 |
| Extensión | Breve: unas 70–80 palabras, 3 párrafos cortos más cierre | por confirmar | Muestra 1 | 2026-12-11 |
| Cierre | Mejora «paso a paso» como parte fundamental del aprendizaje; termina con «¡Sigue así!» | por confirmar | Muestra 1 | 2026-12-11 |
| Verbos de indicación | Usa «debes» y «te recomiendo» sin problema; no es lenguaje a evitar para este docente | por confirmar | Muestra 1 | 2026-12-11 |
| Citas del trabajo / nivel | La muestra 1 no cita al estudiante ni menciona el nivel. La indicación posterior de identificar errores agrega «Lo observado» (con cita breve literal cuando exista); el nivel sigue sin nombrarse en el texto | por confirmar | Muestra 1 + indicación del docente | 2026-12-11 |
| Edición borrador → versión final | Del borrador a la versión depurada: corrige ortografía, separa en párrafos, pasa de impersonal («hay que mejorar») a segunda persona («debes mejorar»), y agrega «Primero,» y «¡Sigue así!» | por confirmar | Muestra 1 (comparación de versiones) | 2026-12-11 |

Dimensiones que la calibración debe llenar: apertura, cierre, tratamiento, longitud, uso de preguntas, uso de ejemplos, uso de negritas o viñetas, léxico recurrente, léxico que el docente evita, nivel de formalidad, manejo de elogio.

## Registro de ajustes

Una línea por ciclo: `AAAA-MM-DD · qué cambió el docente · patrón registrado o modificado`.

2026-12-11 · el docente entregó un mensaje en dos versiones (borrador y depurada) · registrados 9 patrones como «por confirmar»; formato breve fijado como predeterminado.
2026-12-11 · el docente pidió identificar errores, señalar mejoras y cómo debió hacerse, y que sea enumerado · formato A pasa a bloques numerados por punto con «Lo observado» y «Cómo debió hacerse».

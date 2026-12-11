# Perfil de estilo del docente (archivo vivo)

Este archivo lo lee y lo actualiza la skill `retroalimentacion-humanizada`. Reglas de mantenimiento:

- Solo entra lo observado en textos escritos por el docente o en sus ediciones. No se inventan preferencias.
- Sin datos personales de estudiantes: nada de nombres, RUT, correos ni notas individuales.
- Estados: **por confirmar** (visto una vez) → **confirmado** (visto en 2 ciclos independientes, o dicho explícitamente por el docente) → **retirado** (contradicho; se conserva con el motivo).
- Las invariantes de `SKILL.md` (rúbrica, evidencia, nivel exacto) prevalecen sobre cualquier patrón de este archivo.

## Estado

```
muestras: 0
ciclos_de_ajuste: 0
ultima_actualizacion: (sin datos)
```

Mientras `muestras` sea 0, la skill pide 2 o 3 retroalimentaciones previas del docente antes de la primera entrega (ver *Calibración inicial* en `SKILL.md`).

## Preferencias declaradas por el docente

Estas provienen de las instrucciones permanentes del docente, no de inferencia. Se aplican como **confirmado**.

- Escala de niveles de rúbrica: Inicial, Básico, Competente, Avanzado, con exigencia base del 70 %.
- Contexto de los estudiantes: técnico-profesionales, muchos trabajadores con años de experiencia tácita, tiempo y presupuesto acotados (referencia: microproyectos de hasta ~150.000 CLP).
- Marco normativo y de dominio: chileno (por ejemplo, Ley 20.949 en manejo manual de cargas) cuando la rúbrica o el trabajo lo mencionan. No se agrega normativa que el trabajo no trate.
- Etiquetado de estatus en la nota para el docente: [HECHO], [INTERPRETACIÓN], [HIPÓTESIS], [BRECHA].
- Una crítica siempre va acompañada de una alternativa viable (brecha → propuesta → viabilidad).

## Patrones de estilo

| Dimensión | Patrón | Estado | Evidencia (anonimizada) | Fecha |
|---|---|---|---|---|
| Tratamiento | tú | por confirmar (valor por defecto, sin muestra) | — | — |
| Extensión por estudiante | 250–350 palabras | por confirmar (valor por defecto, sin muestra) | — | — |

Dimensiones que la calibración debe llenar: apertura, cierre, tratamiento, longitud, uso de preguntas, uso de ejemplos, uso de negritas o viñetas, léxico recurrente, léxico que el docente evita, nivel de formalidad, manejo de elogio.

## Registro de ajustes

Una línea por ciclo: `AAAA-MM-DD · qué cambió el docente · patrón registrado o modificado`.

(vacío)

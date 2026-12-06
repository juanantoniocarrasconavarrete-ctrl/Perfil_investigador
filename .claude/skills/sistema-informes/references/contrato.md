---
name: contrato-sistema-informes
description: Contrato compartido entre TITO, TATA, TINA y TEO. Define nivel de exigencia (pregrado, magíster, doctorado), unidad de auditoría por capítulo, IDs (incluidos los `R-` de la hoja de rúbrica), severidades, categorías C1-C20, bloqueantes de grado, umbrales, marcadores, paquetes de traspaso, ciclos y declaraciones obligatorias. Fuente única: si una skill contradice este archivo, prevalece este archivo.
version: 4.1.0
---

# Contrato compartido del sistema de informes

Versión 4.1.0. Cualquier cambio exige actualizar las cuatro skills y registrarlo en `bitacora.md` (Historial de versiones).

## 0. Nivel de exigencia (parámetro obligatorio de admisión)

El orquestador fija el nivel antes de TITO. Sin nivel declarado, no se inicia la auditoría: se pregunta.

| Aspecto | Pregrado (informe, proyecto) | Magíster (tesis o informe de grado) | Doctorado (tesis doctoral) |
|---|---|---|---|
| Unidad de auditoría | Documento completo | Capítulo + matriz global | Capítulo + matriz global + revisión de contribución |
| Contribución original | Recomendable | Exigida y declarada | Exigida, demostrada y comparada con el estado del arte |
| Revisión de literatura | Descriptiva aceptable | Crítica y sintetizada | Sistemática o exhaustiva, con criterios de búsqueda explícitos |
| Validez y confiabilidad | Declaradas | Demostradas o justificadas | Demostradas con evidencia y limitaciones discutidas |
| Ética | Declarar si aplica | Declarar aprobación o exención | Aprobación de comité de ética o exención fundada, con consentimiento |
| Umbral de aprobación | 70 % (base 100) | 75 % (**supuesto**) | 80 % (**supuesto**) + cero bloqueantes de grado |

Los umbrales marcados como supuesto deben reemplazarse por los del reglamento del programa. Mientras no se confirmen, el dictamen los declara como supuesto.

## 1. Identificadores (inmutables)

| Prefijo | Quién lo asigna | Formato | Regla |
|---|---|---|---|
| `R-NN` | TUTU | `R-01`… (subcriterios `R-03.1`) en orden de aparición en la rúbrica | Criterio de la rúbrica. Es la fuente única de criterios y pesos para TITO y TEO. |
| `B-NN` | TITO | `B-01`… global, en orden de aparición en el documento | Brecha. Incluye columna de capítulo. Se conserva en todo el flujo. |
| `M-NN` | TATA | `M-01`… un módulo por criterio o por capítulo | Lista los `B-` que cierra. |
| `N-NN` | TEO | `N-01`… hallazgos no listados por TITO | Críticos bloquean igual que los `B-`. |
| Entrada de bitácora | TINA | Correlativo por versión (`v2-01`, `v3-01`…) | Vincula cada cambio con su `B-`, `N-` o `M-`. |

Nunca se renumera. Un ID nuevo continúa la secuencia.

## 2. Severidades

| Severidad | Criterio |
|---|---|
| **CRÍTICA** | Impide cumplir un indicador completo o compromete la validez: conclusión sin evidencia, objetivo sin respuesta, dato sin fuente, sección obligatoria ausente, bloqueante de grado abierto. |
| **MODERADA** | Cumple parcialmente un indicador; el requisito pendiente es localizable. |
| **MENOR** | Forma o redacción sin efecto en puntaje. Se reporta sólo si afecta al lector. |

**Bloqueantes de grado.** En doctorado, cualquier brecha de las categorías C11, C13, C14, C15, C16 y C17 es automáticamente `CRÍTICA`, aunque TITO la hubiera calificado menor. En magíster, lo son C11 y C16. Un bloqueante de grado abierto impide la aprobación aunque el puntaje cumpla el umbral.

## 3. Categorías de brecha

| Código | Categoría | Ejemplo típico |
|---|---|---|
| C1 | Objetivo o pregunta sin respuesta | Objetivo específico sin resultado ni conclusión asociada |
| C2 | Afirmación sin evidencia | Afirmación causal o valorativa sin fuente ni dato |
| C3 | Dato sin fuente o no trazable | Cifra, fecha, nombre o cita sin referencia comprobable |
| C4 | Método ausente o no replicable | Muestra, instrumento o procedimiento no descritos |
| C5 | Causalidad no verificada | Sin grupo de control, variables confusoras no tratadas |
| C6 | Marco normativo faltante o desactualizado | Norma chilena omitida o derogada, o sin verificar vigencia |
| C7 | Coherencia interna | Terminología, numeración, referencias cruzadas o definiciones inconsistentes entre capítulos |
| C8 | Citación | Formato distinto al exigido por la pauta (APA 7 u otro) |
| C9 | Estructura o forma exigida | Sección obligatoria faltante o estructura no conforme con el reglamento |
| C10 | Viabilidad | Propuesta sin presupuesto, plazo o recursos declarados |
| **C11** | **Contribución original no declarada o no demostrada** | El texto no distingue qué aporta respecto de lo existente; la novedad se afirma sin comparación |
| **C12** | **Revisión de literatura descriptiva o desactualizada** | Listado de autores sin síntesis, sin posicionamiento, o sin brechas derivadas de la literatura |
| **C13** | **Coherencia paradigmática** | Ontología, epistemología, metodología y técnicas desalineadas o sin justificación |
| **C14** | **Validez y confiabilidad no demostradas** | Validez interna, externa o de constructo sin evidencia; en cualitativo, credibilidad, transferibilidad, confirmabilidad o dependencia sin tratamiento |
| **C15** | **Análisis inadecuado o no reportado** | Supuestos no verificados, sin tamaño de efecto ni intervalos, sin cálculo de potencia, comparaciones múltiples sin corrección, datos faltantes sin tratamiento; en cualitativo, codificación o saturación no descritas |
| **C16** | **Ética no declarada** | Sin aprobación de comité o exención fundada, consentimiento ausente, tratamiento de datos personales sin base declarada |
| **C17** | **Reproducibilidad insuficiente** | Datos, código, instrumentos o protocolos no disponibles, ni referenciados, ni anexados |
| **C18** | **Discusión no contrastada** | Resultados no comparados con antecedentes; divergencias sin explicación |
| **C19** | **Limitaciones y alcance no declarados** | Generalización sin soporte; ausencia de sección de limitaciones |
| **C20** | **Precisión académica** | Términos sin definir o usados con dos sentidos, sobreafirmación (ausencia de calificadores donde corresponde), anglicismos sin traducción justificada |

**Referencias de método (verificar antes de citar).** Para diseños específicos, la exigencia de reporte la fija la guía del diseño: por ejemplo, PRISMA para revisiones sistemáticas, STROBE para estudios observacionales, CONSORT para ensayos, COREQ o SRQR para cualitativos, y Lincoln y Guba (1985) para criterios de confiabilidad cualitativa. Ninguna de estas referencias se cita en un entregable sin verificación previa con búsqueda.

## 4. Tipo de brecha para TATA

| Tipo | Significado | Quién la resuelve |
|---|---|---|
| **K** | Conocimiento disciplinar o metodológico | TATA |
| **E** | Evidencia empírica privada del autor | Autor. TATA diseña método o plantilla de cálculo. |
| **M** | Mixta | TATA separa la parte K de la E |
| **F** | Forma | TINA, sin intervención de TATA |

TITO propone el tipo; TATA lo confirma o corrige.

## 5. Niveles de rúbrica y conversión a puntaje

Escala analítica: **Inicial, Básico, Competente, Avanzado**.

| Nivel | % de logro por defecto | Nota |
|---|---|---|
| Avanzado | 100 % | Nivel máximo. Activa la regla de sección intocable. |
| Competente | 75 % | Supuesto por defecto. |
| Básico | 50 % | Supuesto por defecto. |
| Inicial | 25 % | Supuesto por defecto. |

Si la rúbrica define sus propios niveles o porcentajes, prevalecen. Si no, se usa esta tabla y el dictamen lo declara como supuesto. Puntaje ponderado = % de logro × ponderación del criterio.

## 6. Umbrales de aprobación

Ver §0 para el umbral por nivel. Reglas adicionales:
- Escala chilena 1.0–7.0: nota 4.0 (60 %), sólo si la pauta califica en esa escala.
- En doctorado, el umbral numérico **no compensa** un bloqueante de grado abierto.

## 7. Marcadores de dato pendiente

Forma única:

```
[COMPLETAR DATO: métrica o evidencia | cómo obtenerla | unidad | fuente aceptable]
```

Equivalentes que TEO también debe detectar: `[INSUMO EMPÍRICO REQUERIDO: …]` (forma heredada), `[Dato pendiente]`, `[Fuente requerida]`, `[Validar con autor]`, `[Anexo no proporcionado]`, `[VERIFICAR REFERENCIA]`, `XX`, `TBD`, `pendiente`. Las citas numéricas (p. ej. `[12]`) no son marcadores.

Un marcador abierto impide la aprobación.

## 8. Etiquetas de estatus de afirmación

- **[HECHO]**: dato o norma verificable en el propio documento o en una fuente comprobada.
- **[INTERPRETACIÓN]**: deducción razonada, sujeta a contexto.
- **[HIPÓTESIS]**: proposición pendiente de contrastación.
- **[BRECHA]**: vacío de información o riesgo no cubierto.
- **[CONTRIBUCIÓN]**: afirmación de aporte original del autor. Exige comparación explícita con el estado del arte citado.

## 9. Estados de cierre de brecha (TEO)

| Estado | Condición |
|---|---|
| **Resuelta** | Cumple el criterio de cierre completo, con evidencia localizable. |
| **Parcial** | Avance real con requisito pendiente explícito. |
| **No resuelta** | Sin evidencia localizable en el texto auditado. |

## 10. Paquetes de traspaso

| Paquete | De → a | Contenido mínimo |
|---|---|---|
| **P0-R** | TUTU → orquestador | Excel de rúbrica (hojas Resumen, Criterios, Descriptores, Búsqueda, Validaciones) y el JSON de origen |
| **P0** | Orquestador → TITO | Nivel de exigencia, reglamento o pauta del programa, paradigma declarado, disciplina, catálogo de brechas recurrentes y, si existe, P0-R |
| **P1** | TITO → TATA | Reporte de brechas (B-IDs con todos sus campos, capítulo incluido), matriz global de coherencia, v1, rúbrica, intocables |
| **P2** | TEO → TATA | Dictamen BLOQUEADO con causa, versión vigente de TINA, rúbrica, reporte TITO, v1 |
| **P3** | TATA → TINA | Módulos `M-NN`, matriz de entrega por capítulo, marcadores que el autor debe completar |
| **P4** | TINA → TEO | Informe vN completo por capítulo, bitácora de trazabilidad, marcadores pendientes, Filtro Yoko, declaración de uso de IA, rúbrica, reporte TITO, v1, órdenes de TEO si es v3 |

Un paquete incompleto no se procesa: el receptor indica qué falta y se detiene.

## 11. Ciclos y límites de ejecución

| Ejecución de TEO | Condición de entrada | Resultados posibles |
|---|---|---|
| **Ciclo 1** | TINA v2 | APROBADO · RECHAZADO (→ Ciclo 2) · BLOQUEADO |
| **Ciclo 2** | TINA v3 con órdenes del Ciclo 1 | APROBADO · BLOQUEADO |
| **Reingreso** | TINA v4 tras rescate de TATA y datos del autor | APROBADO · BLOQUEADO (final) |

- Máximo tres ejecuciones de TEO por caso.
- `RECHAZADO` sólo puede darse en Ciclo 1.
- TATA: una ejecución preventiva y una de rescate por caso. En doctorado, la preventiva puede correr por capítulo, pero cuenta como una sola ejecución lógica.
- TITO: una ejecución por versión de v1 y por capítulo. La matriz global se reconstruye en cada versión.

## 12. Causa del BLOQUEADO y ruta

| Causa del bloqueo | Ruta |
|---|---|
| Brecha de contenido tipo K, E o M, o bloqueante de grado de contenido (C11, C12, C13, C14, C15, C18) | Rescate con TATA → autor completa datos → TINA v4 → TEO Reingreso |
| Bloqueante de grado de proceso (C16 ética, C17 reproducibilidad) | Autor aporta documento de comité, consentimiento, datos o código. TATA sólo redacta el marco si hace falta. |
| Falta de archivo visual o de forma no verificable en texto | Autor entrega docx o pdf final. TATA no se activa. |
| Rúbrica o reglamento contradictorio | Docente o programa aclara. TATA no se activa. |

## 13. Declaraciones obligatorias

| Declaración | Nivel | Verificación |
|---|---|---|
| Uso de herramientas de IA (qué, en qué parte, con qué verificación humana) | Magíster y doctorado, o según reglamento | TEO verifica presencia. Sin ella, C16-equivalente: se reporta como bloqueante de proceso. |
| Aprobación o exención de comité de ética | Magíster y doctorado cuando hay sujetos o datos personales | TEO verifica presencia y número o fecha. |
| Disponibilidad de datos, código e instrumentos | Doctorado | TEO verifica referencia o anexo. |
| Autoría y contribución de coautores | Cuando existan coautores | TEO verifica presencia. |

Ninguna declaración puede inventarla TINA. Si falta, se marca como `[COMPLETAR DATO: declaración de …]`.

## 14. Estándar de trazabilidad de referencias

- Toda referencia citada en un entregable debe tener DOI o URL estable, verificado con búsqueda en la sesión.
- Una referencia no verificable se marca `[VERIFICAR REFERENCIA]` y cuenta como dato no trazable.
- Ninguna skill reconstruye una referencia de memoria.

## 15. Etiquetas de salida

| Agente | Etiqueta |
|---|---|
| TITO, TATA, TEO, orquestador | `[BACKSTAGE]` |
| TUTU (Excel y script) | `[HERRAMIENTA]` |
| TINA: capítulo o informe entregable | `[ESTUDIANTIL]` |
| TINA: bitácora y marcadores | `[BACKSTAGE]` |

## 16. Hoja de rúbrica (Excel de TUTU)

Fuente única de criterios cuando existe. Si TUTU no se ejecutó, TITO y TEO usan la rúbrica en texto libre, como antes.

| Hoja | Uso en el sistema |
|---|---|
| Resumen | Fuentes, nivel, conteos, estado de validaciones |
| Criterios | IDs `R-`, ponderaciones y obligatoriedad. TITO audita cada ID; TEO recalcula con los mismos pesos. |
| Descriptores | Texto literal de cada nivel. TITO lo cita al asignar nivel. |
| Búsqueda | Prompts de orientación para TATA. No son referencias (§14). |
| Validaciones | Ambigüedades, contradicciones y faltantes. Las abiertas se resuelven con el docente o el programa antes de puntuar. |

Reglas:
- Los `R-` no se renumeran. Un criterio nuevo continúa la secuencia.
- TITO reporta la cobertura de cada `R-` (qué capítulo lo cubre y en qué nivel).
- TEO verifica que la suma de ponderaciones coincida con el total declarado y que no haya `R-` sin puntuar.
- Una validación `Contradicción` abierta que cambia el veredicto es causa de `BLOQUEADO` por rúbrica (§12).
- El Excel no contiene datos personales.

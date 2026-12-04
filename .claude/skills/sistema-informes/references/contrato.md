---
name: contrato-sistema-informes
description: Contrato compartido entre TITO, TATA, TINA y TEO. Define IDs, severidades, categorías, niveles de rúbrica, marcadores, paquetes de traspaso, umbrales y límites de ciclo. Fuente única: si una skill contradice este archivo, prevalece este archivo.
version: 3.0.0
---

# Contrato compartido del sistema de informes

Versión 3.0.0. Cualquier cambio aquí exige actualizar las cuatro skills y registrar el cambio en `bitacora.md` (sección Historial de versiones).

## 1. Identificadores (inmutables)

| Prefijo | Quién lo asigna | Formato | Regla |
|---|---|---|---|
| `B-NN` | TITO | `B-01`, `B-02`… en orden de aparición en el borrador v1 | Brecha. Se conserva en todo el flujo. |
| `M-NN` | TATA | `M-01`… un módulo por criterio de rúbrica | Cada módulo lista los `B-` que cierra. |
| `N-NN` | TEO | `N-01`… hallazgos no listados por TITO | Críticos bloquean igual que los `B-`. |
| Entrada de bitácora | TINA | Número correlativo por versión (`v2-01`, `v3-01`…) | Vincula cada cambio con su `B-`, `N-` o `M-`. |

Nunca se renumera. Un ID nuevo continúa la secuencia.

## 2. Severidades (TITO)

| Severidad | Criterio |
|---|---|
| **CRÍTICA** | Impide cumplir un indicador completo o compromete la validez: conclusión sin evidencia, objetivo sin respuesta, dato sin fuente, sección obligatoria ausente. |
| **MODERADA** | Cumple parcialmente un indicador; el requisito pendiente es localizable. |
| **MENOR** | Forma o redacción sin efecto en puntaje. Se reporta sólo si afecta al lector. |

Bloqueo: TEO no aprueba con ninguna `CRÍTICA` abierta. Las `MODERADA` abiertas no bloquean, descuentan puntaje y se listan como riesgo residual.

## 3. Categorías de brecha

| Código | Categoría | Ejemplo típico |
|---|---|---|
| C1 | Objetivo sin respuesta | Objetivo específico sin resultado ni conclusión asociada |
| C2 | Afirmación sin evidencia | Afirmación causal o valorativa sin fuente ni dato |
| C3 | Dato sin fuente o no trazable | Cifra, fecha o nombre sin referencia |
| C4 | Método ausente o no replicable | Muestra, instrumento o procedimiento no descritos |
| C5 | Causalidad no verificada | Sin grupo de control, variables confusoras no tratadas |
| C6 | Marco normativo faltante o desactualizado | Norma chilena omitida o derogada |
| C7 | Coherencia interna | Terminología, numeración o referencias cruzadas inconsistentes |
| C8 | Citación | Formato distinto al exigido por la pauta (APA 7 u otro) |
| C9 | Estructura o formato exigido | Sección obligatoria faltante o estructura no conforme |
| C10 | Viabilidad | Propuesta sin presupuesto, plazo o recursos declarados |

## 4. Tipo de brecha para TATA

| Tipo | Significado | Quién la resuelve |
|---|---|---|
| **K** | Conocimiento disciplinar o metodológico | TATA |
| **E** | Evidencia empírica privada del autor | Autor (TATA diseña el método o la plantilla de cálculo) |
| **M** | Mixta | TATA separa la parte K de la parte E |
| **F** | Forma | TINA, sin intervención de TATA |

TITO propone el tipo; TATA lo confirma o corrige en su diagnóstico.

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

| Tipo de rúbrica | Mínimo para aprobar | Fuente |
|---|---|---|
| Puntos (base 100) | 70 % | Exigencia DUOC UC. Default si la rúbrica no define otro. |
| Escala chilena 1.0–7.0 | Nota 4.0 (60 %) | Sólo si la pauta califica en esa escala. |

## 7. Marcadores de dato pendiente

Forma única:

```
[COMPLETAR DATO: métrica o evidencia | cómo obtenerla | unidad | fuente aceptable]
```

Equivalentes que TEO también debe detectar como pendientes: `[INSUMO EMPÍRICO REQUERIDO: …]` (forma heredada de TATA v2), `[Dato pendiente]`, `[Fuente requerida]`, `[Validar con autor]`, `[Anexo no proporcionado]`, `XX`, `TBD`, `pendiente`. Los corchetes que son citas numéricas (p. ej. `[12]`) no son marcadores.

Un marcador abierto impide la aprobación.

## 8. Etiquetas de estatus de afirmación

- **[HECHO]**: dato o norma verificable en el propio documento o en una fuente comprobada.
- **[INTERPRETACIÓN]**: deducción razonada, sujeta a contexto.
- **[HIPÓTESIS]**: proposición pendiente de contrastación.
- **[BRECHA]**: vacío de información o riesgo no cubierto.

## 9. Estados de cierre de brecha (TEO)

| Estado | Condición |
|---|---|
| **Resuelta** | Cumple el criterio de cierre completo, con evidencia localizable. |
| **Parcial** | Avance real con requisito pendiente explícito. |
| **No resuelta** | Sin evidencia localizable en el texto auditado. |

## 10. Paquetes de traspaso

| Paquete | De → a | Contenido mínimo |
|---|---|---|
| **P1** | TITO → TATA | Reporte de brechas (B-IDs con todos los campos), v1, rúbrica, catálogo de intocables |
| **P2** | TEO → TATA | Dictamen BLOQUEADO con causa, versión vigente de TINA, rúbrica, reporte TITO, v1 |
| **P3** | TATA → TINA | Módulos M-NN, matriz de entrega, lista de marcadores que el autor debe completar |
| **P4** | TINA → TEO | Informe vN completo, bitácora de trazabilidad, marcadores pendientes, Filtro Yoko, rúbrica, reporte TITO, v1, órdenes de TEO si es v3 |

Un paquete incompleto no se procesa: el receptor indica qué falta y se detiene.

## 11. Ciclos y límites de ejecución

| Ejecución de TEO | Condición de entrada | Resultados posibles |
|---|---|---|
| **Ciclo 1** | TINA v2 | APROBADO · RECHAZADO (→ Ciclo 2) · BLOQUEADO |
| **Ciclo 2** | TINA v3 con órdenes del Ciclo 1 | APROBADO · BLOQUEADO |
| **Reingreso** | TINA v4 tras rescate de TATA y datos del autor | APROBADO · BLOQUEADO (final) |

- Máximo tres ejecuciones de TEO por caso. No existe un cuarto intento.
- `RECHAZADO` sólo puede darse en Ciclo 1.
- TATA se ejecuta como máximo una vez por caso en rescate, y una vez en preventiva.
- TITO se ejecuta una vez por versión v1. Se repite sólo si cambia el borrador v1 o la rúbrica.

## 12. Causa del BLOQUEADO y ruta

| Causa del bloqueo | Ruta |
|---|---|
| Brecha de contenido tipo K, E o M | TATA (rescate) → autor completa datos → TINA v4 → TEO Reingreso |
| Falta de archivo visual o de formato no verificable en texto | Autor entrega el archivo final (docx/pdf). TATA no se activa. |
| Rúbrica contradictoria | Docente o autor aclara la rúbrica. TATA no se activa. |

## 13. Etiquetas de salida

| Agente | Etiqueta |
|---|---|
| TITO, TATA, TEO, orquestador | `[BACKSTAGE]` |
| TINA: informe entregable | `[ESTUDIANTIL]` |
| TINA: bitácora y marcadores | `[BACKSTAGE]` |

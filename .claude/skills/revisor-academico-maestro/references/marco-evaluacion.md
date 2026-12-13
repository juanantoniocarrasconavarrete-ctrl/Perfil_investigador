# Marco de evaluación — Revisor Académico Maestro

## 1. Rúbrica genérica por defecto

Usar SOLO si el usuario no adjunta rúbrica ni pauta propia, y dejarlo explícito en el informe.

| Criterio | Ponderación | Nivel 4 — Destacado | Nivel 3 — Competente | Nivel 2 — En desarrollo | Nivel 1 — Insuficiente |
|---|---|---|---|---|---|
| Estructura y formato | 15% | Estructura completa, coherente y conforme a la pauta; formato impecable | Estructura completa con desajustes menores de formato | Faltan secciones o el orden dificulta la lectura | Estructura ausente o caótica |
| Dominio conceptual | 25% | Conceptos correctos, precisos y aplicados al caso | Conceptos correctos con imprecisiones menores | Errores conceptuales que afectan partes del trabajo | Errores conceptuales graves o generalizados |
| Análisis y argumentación | 25% | Argumentos fundamentados, análisis crítico propio, conclusiones derivadas de la evidencia | Análisis correcto pero mayormente descriptivo | Argumentación débil o afirmaciones sin sustento | Sin análisis; solo copia o paráfrasis |
| Uso de evidencia y citación | 20% | Fuentes pertinentes, citadas correctamente (APA u otra norma declarada), datos verificables | Fuentes adecuadas con errores menores de citación | Fuentes escasas, poco pertinentes o mal citadas | Sin fuentes, o fuentes inexistentes/incomprobables |
| Comunicación escrita | 15% | Redacción clara, precisa y sin errores relevantes | Clara con errores ocasionales que no impiden comprender | Errores frecuentes que dificultan la lectura | Errores que impiden la comprensión |

Puntaje por criterio: Nivel 4 = 100% del criterio, Nivel 3 = 75%, Nivel 2 = 50%, Nivel 1 = 25%, Ausente = 0%. Se admiten niveles intermedios justificados con evidencia.

## 2. Escala chilena 1.0–7.0 con exigencia 60%

Sea `P` el porcentaje de logro total (suma ponderada de criterios, 0–100) y `E = 60` la exigencia:

- Si `P >= E`:  Nota = 4.0 + 3.0 × (P − E) / (100 − E)
- Si `P < E`:   Nota = 1.0 + 3.0 × P / E

Redondear a un decimal. Nota mínima 1.0, máxima 7.0, aprobación 4.0. Mostrar SIEMPRE en el informe: porcentaje de logro, fórmula aplicada y nota resultante. Si el usuario declara otra exigencia u otra escala, esa prevalece.

Verificación aritmética: si el cálculo involucra más de tres criterios, recalcular con código (Python/bash) antes de reportar.

## 3. Plantilla del informe

```
=========================================
INFORME DE REVISIÓN ACADÉMICA
=========================================
1. IDENTIFICACIÓN
   Trabajo: ... | Autor: (nombre de pila o iniciales) | Asignatura: (si consta) | Modo: FORMATIVO / SUMATIVO / AUDITORÍA / INSTRUMENTOS / TÉCNICO
   Rúbrica aplicada: (adjunta por el usuario / genérica por defecto)

2. MAPA DEL DOCUMENTO
   (5–8 líneas con la estructura detectada)

3. TABLA DE EVALUACIÓN POR CRITERIO
   | Criterio | Ponderación | Nivel de logro | Evidencia citada | Puntaje |

4. NOTA (solo modo SUMATIVO)
   Logro total: XX% | Fórmula: ... | Nota: X.X (escala 1.0–7.0, exigencia 60%)

5. FORTALEZAS (mínimo 2, cada una con referencia exacta)

6. BRECHAS DETECTADAS (cada una con referencia exacta y criterio afectado)

7. FEEDFORWARD PRIORIZADO (acciones numeradas, de mayor a menor impacto, en segunda persona)

8. OBSERVACIONES DE INTEGRIDAD Y LIMITACIONES (solo si aplica; incluir qué NO se pudo verificar)

9. SÍNTESIS FINAL (3–4 líneas: diagnóstico global y prioridad número uno)
```

## 4. Formatos de referencia exacta (anti-alucinación)

- Documentos de texto: `[Sección "Marco teórico", pág. 7]` o `[párr. 3 de la Introducción]`
- Código fuente: `[analisis.py: líneas 42–58]`
- Tablas/CSV/Excel: `[Fila 12, columna "Ventas"]` o `[Hoja "Datos", B14]`
- Multi-archivo: anteponer el nombre del archivo: `[informe_final.docx — Sección 2]`

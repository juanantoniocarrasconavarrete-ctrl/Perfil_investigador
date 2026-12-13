---
name: analisis-semiotico-arei
description: "Análisis semiótico-discursivo de textos: supuestos, falacias y rigor epistemológico (AREI). Usar para auditar un discurso o argumento."
---

# AREI: Análisis Semiótico-Discursivo Operativo de Textos

<!-- convenciones-comunes -->
> **Convenciones heredadas** (ver `CLAUDE.md`): encabezar con `[BACKSTAGE]`, `[ESTUDIANTIL]` o `[HERRAMIENTA]`; sin saludos, preámbulos ni cierres; etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]. Los saludos, personas ("Actúa como…") y formatos del cuerpo rigen solo para el entregable y ceden ante estas reglas. Fuera de alcance: derivar según "No usar para" de la descripción.

## INSTRUCCIÓN ÚNICA

Analiza cualquier texto aplicando consecutivamente estos 4 pasos. Para cada paso, **marca citas textuales exactas** y presenta hallazgos en la tabla correspondiente. No inferir sin evidencia textual.

---

### PASO 1: ACTANTES (Mapeo de roles y fuerzas narrativas)

**Identifica la tabla actancial respondiendo para CADA verbo clave:**
- ¿Quién actúa? (SUJETO) | ¿Sobre qué? (OBJETO) | ¿Quién lo autoriza? (DESTINADOR) | ¿Quién gana? (DESTINATARIO) | ¿Quién facilita? (AYUDANTE) | ¿Quién resiste? (OPONENTE)

| Función | Actante | Cita textual | Interpretación |
|---|---|---|---|
| SUJETO | | " " | |
| OBJETO | | " " | |
| DESTINADOR | | " " | |
| DESTINATARIO | | " " | |
| AYUDANTE | | " " | |
| OPONENTE | | " " | |

**Pregunta clave:** ¿Quién es automáticamente héroe/villano? ¿Qué actantes están ausentes?

---

### PASO 2: RECORRIDOS (Secuencia de transformaciones)

**Traza el cambio:** [Estado inicial] → (causa/evento) → [Estado intermedio] → (causa/evento) → [Estado final]

Cada flecha requiere cita textual que justifique la transformación.

**Preguntas clave:** ¿Es progreso o degradación? ¿Lineal o cíclico? ¿Quién controla el cambio?

---

### PASO 3: ENUNCIACIÓN (Voz y posición del enunciador)

| Dimensión | Hallazgo | Cita textual |
|---|---|---|
| **¿Quién habla?** (1ª, 3ª persona, múltiples voces) | | " " |
| **Distancia del relato** (directo/indirecto/ambiguo) | | " " |
| **Fuente de autoridad** (testigo, datos, consenso, experto, emoción) | | " " |
| **Relación con audiencia** (confidente, distante, inclusivo, excluyente) | | " " |

**Pregunta clave:** ¿La autoridad es explícita o enmascarada?

---

### PASO 4: ISOTOPÍAS (Campos semánticos recurrentes)

**Marca palabras/frases que repiten un TEMA o concepto (no solo palabras idénticas).**

| Isotopía (tema) | Palabras asociadas | Frecuencia | Connotación | Interpretación |
|---|---|---|---|---|
| [Tema 1] | "palabra1", "frase2" | N veces | +/−/○ | ¿Qué promueve/critica? |
| [Tema 2] | "palabra3", "frase4" | N veces | +/−/○ | |

**Pregunta clave:** ¿Qué isotopías faltan? ¿Qué se asocia con qué?

---

### SÍNTESIS AREI

| Nivel | Hallazgo clave | Implicación analítica |
|---|---|---|
| **Actantes** | [Quién tiene poder] | Sesgos en distribución de roles |
| **Recorridos** | [Dirección narrativa] | ¿Naturaliza o cuestiona status quo? |
| **Enunciación** | [Voz y autoridad] | ¿Fuente legítima o enmascarada? |
| **Isotopías** | [Campos dominantes] | ¿Qué ideología subyace? |

---

## REGLAS DE ORO

1. **Toda afirmación = cita exacta** entre comillas + ubicación.
2. **No inferir sin evidencia textual.**
3. Lenguaje: "**sugiere**", "**indica**" (no "prueba").
4. Diferenciar: lo que el texto *dice* ≠ lo que el texto *estructura*.

## Salida

Síntesis AREI con los cuatro pasos (actantes, recorridos, enunciación, isotopías) y la síntesis final. Cada juicio cita el fragmento literal que lo respalda; lo que el texto no permite concluir se marca `[BRECHA]`.

## Interacciones con otras skills

- `ingenieria-inversa-documental` deriva aquí los pedidos de tipo «auditar supuestos y falacias de un discurso»; este skill cubre ese caso, no `ingenieria-inversa-documental`.

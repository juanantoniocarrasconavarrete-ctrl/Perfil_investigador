# Bitácora de aprendizaje del sistema de informes y tesis

Registro vivo del ciclo de mejora. Lo escribe el orquestador (`sistema-informes`) al cerrar cada caso. Lo lee TITO antes de auditar, para revisar primero las brechas recurrentes. Contrato de referencia: `contrato.md`.

**Privacidad:** no registrar nombres de estudiantes, RUT, correos, títulos de tesis con datos identificatorios ni datos personales de participantes. Usar código de caso (p. ej. `CASO-2026-014`).

---

## Plantilla de registro por caso

```
### CASO-AAAA-NNN · AAAA-MM-DD
- Nivel: pregrado | magíster | doctorado
- Tipo de trabajo: informe | proyecto | tesis de magíster | tesis doctoral | artículo de compendio
- Unidad de auditoría: documento | capítulo + matriz global
- Paradigma declarado: cuantitativo | cualitativo | mixto | otro (declarado o inferido)
- Rúbrica o reglamento: origen · base · umbral aplicado (valor y si es supuesto)
- Ejecuciones: TITO ×{n} · TATA ×{0|1|2} · TINA ×{v2|v3|v4} · TEO ×{1|2|R}
- Puntaje inicial (TITO) → final proyectado (TEO): X → Y
- Dictamen final: APROBADO | BLOQUEADO (causa) | en curso
- Brechas por categoría: C1 n · C2 n · … C20 n (sólo las reportadas por TITO)
- Bloqueantes de grado abiertos en la primera auditoría: [C# por capítulo]
- Brechas recurrentes frente al catálogo: [C# y capítulo]
- Brechas que escaparon a TITO y detectó TEO (N-NN): [lista] → causa probable
- Referencias: verificadas n · no verificables n · casos de referencia inventada detectada n
- Errores de TINA detectados por TEO (regresiones, intocables, referencias): [lista]
- Declaraciones de grado: IA · ética · datos · coautoría → presentes | ausentes
- Datos pendientes que bloquearon al autor: [tipo de dato, sin valores]
- Preguntas de comité que revelaron un hueco: n
- Lección (una frase, verificable): …
- Cambio propuesto a una skill: skill · sección · cambio · evidencia (casos que lo respaldan)
- Estado del cambio: propuesto | aprobado por el usuario (fecha) | aplicado (versión)
- Filtro Yoko: cobertura · coherencia · aplicabilidad · accesibilidad → cumple | parcial
```

---

## Catálogo de brechas recurrentes

Se alimenta cuando una categoría aparece en tres o más casos distintos. Al llegar al umbral, TITO la incluye en su pre-chequeo, y la columna "Nivel" indica en qué grado aplica.

| Código | Patrón recurrente | Nivel | Casos | Pre-chequeo sugerido para TITO |
|---|---|---|---|---|
| — | (vacío: aún no hay casos cerrados) | — | — | — |

---

## Retro periódica

**Cuándo:** al cerrar cinco casos, o cuando el usuario lo pida. Separar siempre los resultados por nivel: un patrón de pregrado no justifica cambios en doctorado.

**Procedimiento:**
1. Contar brechas por categoría, nivel y responsable: ¿la detectó TITO? ¿la corrigió TINA? ¿la dejó pasar TEO?
2. Identificar patrones con evidencia de al menos tres casos del mismo nivel.
3. Proponer cambios concretos: skill, sección, texto actual, texto propuesto, casos que lo respaldan.
4. Presentar la propuesta al usuario. No aplicar ningún cambio sin su aprobación.
5. Aplicado el cambio: subir la versión de la skill afectada, anotar el cambio en el historial y actualizar `contrato.md` si toca el contrato.

**Señales de que una skill necesita revisión:**
- TEO encuentra brechas que TITO no listó, en la misma categoría, dos veces seguidas → revisar TITO.
- TINA toca intocables o introduce referencias no verificadas, dos veces seguidas → revisar TINA.
- TEO dicta BLOQUEADO por datos del autor que TATA debió pedir y no pidió → revisar TATA.
- Un bloqueante de grado aparece abierto en la primera auditoría de casos doctorales repetidamente → revisar la lista de admisión del orquestador (§2).
- Un marcador nuevo aparece y no está en `contrato.md` §7 → actualizar el contrato.
- Una pregunta de comité revela un hueco que TEO no vio → revisar la verificación de coherencia global.

**Pendiente de validación externa:** los umbrales de doctorado (80 %) y de magíster (75 %) son supuestos. Deben contrastarse con el reglamento de cada programa antes de usarlos como criterio de aprobación formal.

---

## Historial de versiones del sistema

| Versión | Fecha | Cambio |
|---|---|---|
| 4.2.0 | 2026-12-06 | Nuevo conductor TOR: punto de entrada único que activa TUTU, TITO, TATA, TINA y TEO con puertas por etapa, pausas obligatorias y tablero de ejecución. Sin cambios al contrato. |
| 4.1.0 | 2026-12-06 | Nuevo agente TUTU (analista de rúbricas): Excel con criterios `R-`, descriptores, validaciones y prompts de búsqueda. Paquete P0-R y hoja de rúbrica como fuente única de criterios para TITO y TEO. TATA usa los prompts como punto de partida. TINA sin cambios. |
| 4.0.0 | 2026-12-04 | Nivel de exigencia (pregrado, magíster, doctorado) como admisión obligatoria. Unidad de auditoría por capítulo y matriz global de coherencia. Categorías C11–C20 para grado. Bloqueantes de grado con regla de no compensación. Verificación de referencias con búsqueda en sesión. Declaraciones obligatorias (IA, ética, datos, coautoría). Anexo de preguntas de comité. Rutas de bloqueo separadas en contenido, proceso y forma. |
| 3.0.0 | 2026-12-04 | Creación de TITO y TINA. Contrato único. Marcador de dato unificado. Ciclo de TEO acotado a tres ejecuciones con Reingreso. TATA en ruta única preventiva o de rescate. Bitácora de aprendizaje. |
| 2.x | previo | TATA y TEO en versiones independientes, sin TITO ni TINA definidos. |

# Bitácora de aprendizaje del sistema de informes

Registro vivo del ciclo de mejora. Lo escribe el orquestador (`sistema-informes`) al cerrar cada caso. Lo lee TITO antes de auditar, para revisar primero las brechas recurrentes. Contrato de referencia: `contrato.md`.

**Privacidad:** no registrar nombres de estudiantes, RUT, correos ni datos personales. Usar código de caso (p. ej. `CASO-2026-014`).

---

## Plantilla de registro por caso

```
### CASO-AAAA-NNN · AAAA-MM-DD
- Tipo de informe: académico | técnico | ejecutivo | proyecto | investigación
- Rúbrica: origen (docente / genérica) · base (100 pts / 1.0–7.0) · umbral aplicado
- Ejecuciones: TITO ×1 · TATA ×{0|1|2} · TINA ×{v2|v3|v4} · TEO ×{1|2|R}
- Puntaje inicial (TITO) → final proyectado (TEO): X → Y
- Dictamen final: APROBADO | BLOQUEADO (causa) | en curso
- Brechas por categoría: C1 n · C2 n · C3 n · … (contar sólo las que TITO reportó)
- Brechas recurrentes frente al catálogo: [lista de códigos C#]
- Brechas que escaparon a TITO y detectó TEO (N-NN): [lista] → causa probable
- Errores de TINA detectados por TEO (regresiones, intocables tocadas): [lista]
- Datos pendientes que bloquearon al autor: [tipo de dato, sin valores]
- Lección (una frase, verificable): …
- Cambio propuesto a una skill: skill · sección · cambio · evidencia (casos que lo respaldan)
- Estado del cambio: propuesto | aprobado por el usuario (fecha) | aplicado (versión)
- Filtro Yoko: cobertura · coherencia · aplicabilidad · accesibilidad → cumple / parcial
```

---

## Catálogo de brechas recurrentes

Se alimenta cuando una categoría C# aparece en tres o más casos distintos. Al llegar a ese umbral, TITO la incluye en su pre-chequeo.

| Código | Patrón recurrente | Casos que lo muestran | Pre-chequeo sugerido para TITO |
|---|---|---|---|
| — | (vacío: aún no hay casos cerrados) | — | — |

---

## Retro periódica

**Cuándo:** al cerrar cinco casos, o cuando el usuario lo pida.

**Procedimiento:**
1. Contar brechas por categoría y por skill responsable (¿la detectó TITO? ¿la corrigió TINA? ¿la dejó pasar TEO?).
2. Identificar patrones con evidencia de al menos tres casos.
3. Proponer cambios concretos: skill, sección, texto actual, texto propuesto, casos que lo respaldan.
4. Presentar la propuesta al usuario. No aplicar ningún cambio sin su aprobación.
5. Aplicado el cambio: subir la versión de la skill afectada, anotar el cambio en la sección de historial y actualizar `contrato.md` si toca el contrato.

**Señales de que una skill necesita revisión:**
- TEO encuentra brechas que TITO no listó, en la misma categoría, dos veces seguidas → revisar TITO.
- TINA toca intocables o regresiones, dos veces seguidas → revisar la regla de intocables en TINA.
- TEO dicta BLOQUEADO por datos del autor que TATA debió pedir y no pidió → revisar TATA.
- Un marcador nuevo aparece en un informe y no está en `contrato.md` §7 → actualizar el contrato.

---

## Historial de versiones del sistema

| Versión | Fecha | Cambio |
|---|---|---|
| 3.0.0 | 2026-12-04 | Creación de TITO y TINA (faltaban). Contrato único. Marcador de dato unificado. Ciclo de TEO acotado a tres ejecuciones con Reingreso. TATA en ruta única preventiva o de rescate. Bitácora de aprendizaje. |
| 2.x | previo | TATA y TEO en versiones independientes, sin TITO ni TINA definidos. |

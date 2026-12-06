# Diagnóstico del sistema v4.3.0 → propuesta v4.4.0

[BACKSTAGE] · Fuente: carpeta Drive `v4.3.0` (tor, tutu, tito, tata, tina, teo, contrato, bitacora).

## 1. Fortalezas que se conservan [HECHO]

- Separación de poderes (TINA redacta / TEO dictamina / TOR no puntúa) y TEO en contexto limpio.
- IDs inmutables (R-, B-, M-, N-), Responsable por brecha, intocables literales, cero invención.
- Marcador único `[COMPLETAR DATO: …]`, límites duros (3 TEO, 1+1 TATA), documentos tratados como datos.

## 2. Brechas detectadas

| # | Tipo | Brecha | Evidencia | Corrección v4.4.0 |
|---|------|--------|-----------|-------------------|
| 1 | Técnica [HECHO] | Frontmatter YAML roto: la conversión a Doc dejó `-----` + `## name: tor description: …` en una línea. Una skill no carga con ese encabezado. | Primeras líneas de tor/tito/tina/tutu/tata/teo/contrato | Frontmatter YAML válido en los 9 archivos |
| 2 | Técnica [HECHO] | Tablas sin fila de encabezado real y con escapes `\*\*`, `\\\[ESTUDIANTIL\\\]`; el Excel/MD se ve corrupto | Todas las tablas | Markdown limpio |
| 3 | Dependencias [HECHO] | TUTU exige `tutu-plantilla-json.md` y `tutu-generar_excel.py`, que **no están en la carpeta** | tutu.md §2 | Excel pasa a opcional; la salida mínima es JSON + tabla MD |
| 4 | Dependencias [HECHO] | TOR nombra skills que no existen en tu ecosistema: `formato-informe`, `investigacion1`, `revisor-evaluaciones-2026`, `postulacion-corfo`, `word-processing`, `pdf-processing` | tor.md §1, §7 | Mapa a skills reales: `formato-de-informes-duoc`, `investigador-pro`, `revisor-de-pruebas`, `corfo-agente-gestion-proyectos`, `docx`, `pdf` |
| 5 | Nombre [HECHO] | contrato.md declara `name: contrato-sistema-informes` pero todos lo citan como `contrato.md` | contrato.md | `name: contrato` |
| 6 | Lógica [INTERPRETACIÓN] | Express llega sólo a TEO Ciclo 1: si RECHAZA no hay ruta definida | tor.md §2 vs §6 | Express admite Ciclo 2 (TINA v3 → TEO 2) |
| 7 | Lógica [HECHO] | TITO asigna AUTOR a brechas E/C16/C17, pero TOR sólo pausa por datos de TATA o por marcadores en TINA: el autor se entera tarde (tras TEO) | tor.md §5 | Puerta "Pausa de Autor" tras TITO y TATA con lista consolidada |
| 8 | Lógica [HECHO] | TEO puede dictaminar BLOQUEADO por "ciclos agotados" pero `CAUSA_BLOQUEO` no tiene ese valor | teo.md §4 | Se añade `ciclos_agotados` |
| 9 | Lógica [HECHO] | Conflicto intocable ↔ brecha crítica (p. ej. dato sin fuente en sección 100 %): TATA "reporta a TOR" y TOR no tiene procedimiento | tata.md R8 | Protocolo de conflicto en contrato §13: decide el autor |
| 10 | Medición [HECHO] | No hay fórmula de puntaje ni de conversión a nota 1.0–7.0; TITO y TEO podrían calcular distinto | contrato §5 | Fórmulas en contrato §5 |
| 11 | Calidad [BRECHA] | La verificación de referencias recae en TATA (búsqueda) y TEO (auditoría): nadie hace un registro único DOI/URL/APA 7/BibTeX | contrato §11 | Nuevo agente **TITI** |
| 12 | Entrega [BRECHA] | La forma visual (C9) sólo se "verifica"; ningún agente maqueta el .docx/.pdf ni arma el paquete final | tor.md §7 | Nuevo agente **TOTO** |
| 13 | Costo [INTERPRETACIÓN] | Pipeline completo para todo caso; para informes Duoc de pregrado es sobredimensionado | tor.md §2 | Selector automático de modo (Express por defecto en pregrado) |
| 14 | Robustez [BRECHA] | Sin regla de troceo para textos largos: riesgo de truncar sin avisar | tor.md §3 | Regla de lotes por capítulo y verificación de completitud (hash/conteo) |
| 15 | Calibración [BRECHA] | TITO sin anclas de puntaje: dos corridas pueden dar % distintos | tito.md §4 | Anclas de nivel + regla "sin evidencia citada no hay puntaje > Inicial" |
| 16 | Alineación [INTERPRETACIÓN] | R4 (crítica regenerativa) exige propuesta de solución; TITO sólo da "criterio de cierre" | tito.md R1 | TITO añade "Ruta de cierre" (qué debe lograrse + quién) sin redactar texto |

## 3. Reformulación: de 6 a 8 agentes

```
TOR (orquesta) → TUTU → TITO → [Pausa Autor] → [TATA] → TINA → TITI → TEO → TOTO
```

- **Refinados:** TOR, TUTU, TITO, TATA, TINA, TEO, contrato, bitácora.
- **Nuevos:** **TITI** (verificador de fuentes y citas) y **TOTO** (maquetador y empaquetador de entrega).
- **Descartados** (evaluados, sin valor marginal): agente de comité/defensa (ya lo cubre el anexo de TEO), agente anti-inyección (ya es regla transversal).

## 4. Verificación de viabilidad (Filtro Yoko) [INTERPRETACIÓN]

- Cobertura: las 16 brechas tienen corrección asignada.
- Coherencia: contrato.md sigue como fuente única; todos los agentes remiten a él.
- Aplicabilidad: sin nuevas dependencias de software; Excel opcional; presupuesto $0.
- Accesibilidad: Express reduce pasos para estudiantes de pregrado.

## 5. Pendiente de validar con casos reales [HIPÓTESIS]

La bitácora está vacía (0 casos cerrados): ninguna regla v4.3.0 ni v4.4.0 tiene evidencia empírica. Correr 3 casos piloto (1 pregrado Duoc Express, 1 magíster, 1 con BLOQUEADO forzado) antes de declarar estable.

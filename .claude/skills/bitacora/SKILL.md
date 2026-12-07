---
name: bitacora
description: Bitácora de aprendizaje del sistema de informes y tesis (v4.4.1). Registro vivo escrito por TOR al cerrar cada caso y leído por TITO para el pre-chequeo de brechas recurrentes.
version: 4.4.1
---

# Bitácora de Aprendizaje (v4.4.1)

**Privacidad:** prohibido registrar nombres, RUT, correos o títulos identificatorios. Sólo CASO-AAAA-NNN.

## 1. Plantilla por caso

```
### CASO-AAAA-NNN · AAAA-MM-DD
- Nivel · Modo TOR (Completo|Express|Diagnóstico|Capítulo) · Tipo de trabajo · Paradigma (declarado|inferido)
- Rúbrica: origen · umbral (supuesto sí/no)
- Ejecuciones: TUTU×n · TITO×n · TATA×{0|1|2} · TINA×{v2|v3|v4} · TITI×n · TEO×{1|2|R} · TOTO×{0|1}
- Puntaje TITO → TEO: X → Y (nota equivalente)
- Dictamen final: APROBADO | BLOQUEADO (causa) | cerrado en manos del autor
- Brechas por categoría: C1 n … C20 n
- Bloqueantes abiertos en primera auditoría: [C# por capítulo]
- N-NN que escaparon a TITO: [lista] → causa probable
- Referencias: verificadas n · no verificables n · fantasma n (TITI) · discrepancias en muestreo de TEO n
- Errores de TINA detectados por TEO: [regresiones | intocables | citas]
- Pausas de autor: n (tiempo de espera aproximado)
- Filtro Yoko: cobertura · coherencia · aplicabilidad · accesibilidad
- Lección verificable (1 frase) · Cambio propuesto a skill (skill · sección · cambio · casos · estado)
```

## 2. Catálogo de brechas recurrentes (≥3 casos del mismo nivel)

| Código | Patrón | Nivel | Casos | Pre-chequeo sugerido |
|---|---|---|---|---|
| — | (vacío: sin casos cerrados) | — | — | — |

## 3. Reglas de retroalimentación (cada 5 casos o a petición)

- Separar por nivel. Señales de alerta: TEO detecta N-NN omitidos por TITO en la misma categoría 2 veces → revisar `tito.md`; TINA altera intocables o cita sin verificar 2 veces → `tina.md`; BLOQUEADO por datos que TATA debió anticipar → `tata.md`; TEO halla fantasma que TITI aprobó → `titi.md`.
- **Casos piloto requeridos antes de declarar estable v4.4.0:** (1) pregrado Duoc Express, (2) magíster Completo, (3) caso con BLOQUEADO forzado.
- Ningún cambio a una skill se aplica sin aprobación explícita del usuario.

## 4. Historial

| Versión | Fecha | Cambio |
|---|---|---|
| 4.4.1 | 2026-12-07 | Mejora tras la prueba de operatividad: precondición de TEO con script (`tools/gate_check.py`), ajuste de citas TINA v2.1, estado *Verificada-listado*, matriz de paquetes por agente y gestión de estado en TOR, dependencias en TITO, sin paráfrasis de memoria en TATA, dictamen rápido y no duplicación en TEO, pauta de respaldo y verificación de contenido en TOTO. |
| 4.4.0 | 2026-12-06 | Agentes nuevos **TITI** (fuentes) y **TOTO** (entrega). Selector automático de modo; Pausa de Autor consolidada; recomendación de ruta en TITO; fórmulas de puntaje/nota y anclas; muestreo de TEO sobre P5; Express con Ciclo 2; causa `ciclos_agotados`; protocolo de conflicto de intocables; frontmatter YAML corregido; dependencias a skills reales; Excel opcional. |
| 4.3.0 | 2026-12-06 | TOR único orquestador, Express/Capítulo, prevención de colisión de IDs, pausa temprana, Snapshot. |
| 4.2.0 | 2026-12-06 | TOR con puertas, pausas y tablero. |
| 4.1.0 | 2026-12-06 | TUTU. |
| 4.0.0 | 2026-12-04 | Niveles, C11–C20, bloqueantes de grado. |

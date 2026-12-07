# Prueba de operatividad · agentes v4.4.0 · 2026-12-07

Caso sintético con fallas puestas a propósito (cifra sin fuente, cita huérfana, conclusión sobreafirmada). Cada agente se ejecutó como subagente real (`informes-*`).

| Agente | Resultado | Evidencia | Observación |
|---|---|---|---|
| TUTU | OK | P0-R.md/.json: 5 criterios, pesos 100/100 | Con Bash y Write lee y guarda (primer intento falló por definición antigua cargada en sesión) |
| TITO | OK | P1.md: 15 brechas, 52,5/100, ruta recomendada | P0 no traía "huella del texto"; la estimó él |
| TATA | OK | P3.md: no inventó respaldo del 80 % ni de "Smith, 2019" | Verificó 1 fuente; paráfrasis "de memoria" quedó marcada para TITI |
| TINA | OK | informe_v2.md, P4.md: 18 entradas de trazabilidad, 0 invenciones | Dejó 6 [COMPLETAR DATO] |
| TITI | OK con límite | P5.md | doi.org y Crossref bloqueados en la red de la sesión: verificó por listados (Mentzer = Parcial) |
| TEO | OK | DICTAMEN.md: BLOQUEADO (contenido), 52,5 → 62,5 | Bloqueó correctamente; creó N-01..N-03 |
| TOTO | OK | informe_final.docx generado y verificado con LibreOffice | `formato-de-informes-duoc` no es visible para subagentes: aplicó pauta de respaldo |
| TOR | NO PROBADO | — | Es skill orquestadora; falta un caso de punta a punta |

## Pendientes
1. Habilitar `doi.org` y `api.crossref.org` en la red del entorno para que TITI cierre referencias como Verificada.
2. Copiar la pauta Duoc real al repositorio (o referenciarla) para TOTO.
3. TOR debe incluir la huella del texto (palabras y capítulos) en P0.
4. Decisión de diseño: una referencia real cuyo DOI no se puede abrir hoy cuenta como C3 crítica (N-01). Revisar si en pregrado basta con ≥2 listados concordantes.

## Ronda 2 (v4.4.1) — verificación de mejoras
- `tools/gate_check.py puerta-teo`: detecta 1 marcador abierto → `ejecutar_teo: false` (no se consume ciclo de TEO). OK.
- `tools/gate_check.py pesos P0-R.json`: suma 100 → ok. OK.
- `tools/sync_agentes.py`: regenera `.claude/skills` y `.claude/agents` desde la fuente única; TITI ahora con Write. OK.
- Pendiente: re-ejecutar agentes en sesión nueva (las definiciones se recargan al iniciar) y prueba end-to-end de TOR.

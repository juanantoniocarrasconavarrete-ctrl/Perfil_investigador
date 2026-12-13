# Auditoría final de cambios en skills

[BACKSTAGE] Verificado el 13-12-2026 sobre la rama `claude/trusting-darwin-cibesv`.

## Verificaciones que pasan [HECHO]

| Verificación | Resultado |
|:---|:---|
| Frontmatter válido, `name` = carpeta, descripción ≥ 12 palabras, ≤ 600 caracteres | 28/28 |
| Referencias a `references/…` existentes y derivaciones «→ skill» a skills reales | 0 fallos |
| Frontmatter residual dentro de cuerpos | 0 (se eliminaron 5 en la ronda previa) |
| Rutas de scripts citadas en skills, CLAUDE.md y docs | 3/3 existen |
| Enrutamiento simulado (28 frases) | 28/28 vs. 14/26 con descripciones originales |
| `validar_handoff.py` y `verificar_v2.py` desde la raíz del repo | OK en caso válido; 5 fallos detectados en el caso mutado |
| Árbol de trabajo | limpio, todo subido a la rama |

## Defectos hallados y corregidos en esta auditoría

1. `references/plantilla-rubrica.md` ordenaba activar `revisor-rubrica-academica` (skill inexistente, heredada de `agente`). Ahora apunta a `revisor-academico-maestro`.
2. `REGISTRO-SKILLS.md` declaraba «41 skills» y «41 → 31»: el conteo real es 40 → 34 (28 en el repo + 6 sin cambios en la cuenta). Corregido y bloque de descripciones regenerado desde los SKILL.md reales.
3. El cuaderno de Drive decía que TITO y TINA no estaban instaladas y afirmaba interacciones sin respaldo. Se corrigió y las no verificadas quedaron rotuladas [INTERPRETACIÓN] o «sin interacción definida».

## Límites que siguen abiertos [BRECHA]

- El enrutamiento se simuló por similitud léxica, no con el enrutador real de Claude.
- El flujo TITO→TEO se probó con un caso sintético y con un solo contexto en los cuatro roles.
- `verificar_v2.py` es heurístico: no detecta afirmaciones falsas sin cifras ni nombres propios, ni una v2 idéntica a v1 con bitácora que declare cambios.
- Los cuerpos de las skills fusionadas y renombradas se conservaron sin editar; no se auditó línea a línea su contenido original.
- **Conflicto de operación pendiente:** las 8 skills originales retiradas y los nombres antiguos siguen activos en la cuenta de claude.ai y compiten con las del repo hasta que se desactiven. Esto solo puede hacerlo el usuario.

# Instrucciones de activación · Sistema de Informes y Tesis v4.4.0

[BACKSTAGE]

## 1. Requisito

Los agentes viven en `.claude/skills/` y `.claude/agents/` de la rama `claude/jolly-dirac-yxjg39`. Funcionan en Claude Code, en una sesión abierta sobre este repositorio y esa rama. Para tenerlos en todas las sesiones nuevas, la rama debe fusionarse a la principal. En el chat normal de Claude no se ven: habría que subirlos como skills desde `sistema-informes-v4.4.0/`.

## 2. Activación general (punto de entrada único: TOR)

```text
/tor
Nivel: pregrado
Trabajo: <texto pegado, ruta del archivo, o "léelo de Drive: nombre">
Rúbrica: <pauta pegada, su ruta, o "no hay">
Formato de entrega: Duoc UC + APA 7
```

También sirve: "Usa la skill tor para revisar este informe".

TOR: (1) valida nivel y texto, y pide lo que falte en un solo mensaje; (2) asigna `CASO-AAAA-NNN` y propone el modo (Express para pregrado Duoc, Completo para posgrado), que se confirma en una línea; (3) llama a cada agente con su paquete y guarda el avance en `casos/CASO-AAAA-NNN/`; (4) se detiene en cada pausa donde necesita algo del autor.

Para retomar un caso: `/tor Reanudar CASO-2026-001`.

## 3. Activación en particular

| Agente | Úsalo solo para… | Cómo pedirlo |
|---|---|---|
| tutu | Convertir una rúbrica en criterios R-NN con pesos | `/tutu` + la rúbrica |
| tito | Solo puntaje y brechas | `/tor Modo diagnóstico` + trabajo y rúbrica |
| tata | Resolver un vacío de fondo puntual | "Usa tata para el marco teórico del capítulo 2" + brechas |
| tina | Reescribir cerrando brechas ya listadas | "Usa tina con este informe de brechas" (requiere brechas de TITO u órdenes de TEO) |
| titi | Verificar citas y cifras de un documento | `/titi` + documento y referencias |
| teo | Auditar una versión ya corregida | Mejor desde TOR; solo, requiere v1, informe de TITO y versión corregida |
| toto | Maquetar un texto ya aprobado | `/toto` + texto aprobado y formato exigido |

Subagentes con nombre único (para evitar el choque con skills antiguas): `informes-tutu`, `informes-tito`, `informes-tata`, `informes-tina`, `informes-titi`, `informes-teo`, `informes-toto`.

Casos frecuentes:
- Solo verificar fuentes de un informe terminado: `/titi`.
- Revisar un informe de pregrado de punta a punta: `/tor` en Express.
- Ver el puntaje antes de corregir: `/tor Modo diagnóstico`.

## 4. Advertencias

- **Nombres repetidos:** `anthropic-skills:tata` y `anthropic-skills:teo` (versión anterior) se llaman igual que las nuevas. Usar `informes-tata` / `informes-teo`, o renombrar o dar de baja las antiguas.
- **TEO aislado:** sin subagentes, TOR trabaja en un solo hilo y avisa del riesgo de autoaprobación; en entregas de grado, repetir la última auditoría en una conversación nueva.
- **Sin validar:** la bitácora tiene 0 casos. Correr los tres pilotos (Express Duoc, magíster, bloqueo forzado) antes de usar en entregas reales.

## 5. Mapa de archivos

- `.claude/skills/{tor,tutu,tito,tata,tina,titi,teo,toto,contrato,bitacora}/SKILL.md`
- `.claude/agents/informes-*.md`
- `casos/` · un directorio por caso (tablero y paquetes P0–P6)
- `sistema-informes-v4.4.0/` · fuentes, diagnóstico, `flujo_v4.4.0.png`

# Piloto promptfoo — skill `segundo-cerebro`

Mide la calidad de **salida** del skill (la estructura y el enrutamiento ya los cubren las pruebas estáticas).

| Comando | Qué hace | Requiere |
|---|---|---|
| `npm install` | Instala promptfoo localmente | red a npm |
| `PROMPTFOO_DISABLE_TELEMETRY=1 npm run eval:mock` | Valida el arnés con salidas simuladas (bueno debe pasar 5/5, malo fallar) | nada |
| `npm run eval` | Evalúa Sonnet y Haiku; juez Opus para las rúbricas | `ANTHROPIC_API_KEY` |

Casos (sintéticos, sin datos reales): nota con trampa de afirmación sin datos, sin pendientes, registro corrupto (debe detenerse), archivo vacío que no detiene, límite de lote.

Comprobaciones deterministas (`assert/`): plantilla completa, frontmatter y sha256, estatus válidos por idea, etiquetas sin tildes, Metodología "No declarada" + [BRECHA], cifras del cuerpo presentes en la fuente (ignora enteros ≤ 2), informe final con sus 9 campos y estado correcto.
Comprobaciones por juez (`llm-rubric`): hipótesis no promovida a hecho; sin conocimiento externo; detención sin reparar por cuenta propia.

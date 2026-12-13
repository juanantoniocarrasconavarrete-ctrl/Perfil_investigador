# Prueba con un informe de gestión real (Drive del usuario)

Documento: informe de control de gestión con Cuadro de Mando Integral, 47 páginas, trabajo de estudiantes de una asignatura de Control de Gestión. **Por privacidad, el documento, los nombres, los extractos y los archivos de trabajo (`mapa.json`, `dictamen.json`) permanecen solo en el scratchpad de la sesión; este registro contiene únicamente resultados agregados.**

## Corridas
| Skill / script | Resultado sobre el informe real | Caso negativo (extractos o estatus falsos) |
|---|---|---|
| ingenieria-inversa-documental · `validar_mapa.py --texto` | 4 extractos de esqueleto, 3 argumentos, 1 omisión (con expectativa fuente), 1 intención como hipótesis con alternativa; 0 datos a corregir | Excluyó el argumento con extracto inventado y 2 intenciones con <2 indicios; no afirmó ninguna intención sin respaldo |
| evaluador-academico-metodologico-pro · `validar_dictamen.py --texto` | 5/5 dimensiones válidas; dictamen derivado por regla: «Aceptable» (3 dimensiones en Medio, 2 en Alto) | Excluyó dimensión con extracto inventado, señal de integridad como acusación, y dejó el dictamen «no derivable» |
| verificador-de-referencias · `verificar_refs.py` | 5 referencias; 0 citas en el texto → 5 avisos «referencia sin cita» (hallazgo real: bibliografía sin citación autor-año) | — |
| Recómputo numérico (aparte, sin skill) | Los 3 cálculos del informe (variación de ingresos, margen EBITDA 2 períodos, variación de costos) coinciden con sus cifras de entrada | — |

## Defectos de las skills detectados por la prueba y corregidos
1. `verificar_refs.py` solo aceptaba un encabezado Markdown «Referencias»: con un PDF («9 Bibliografía») devolvía error. Ahora acepta Referencias/Bibliografía/Fuentes, con o sin numeración, usa el último encabezado (el índice repite el título), corta en «Anexos», une referencias partidas en varias líneas, ignora pies de página y acepta autores corporativos sin coma («Empresa S.A. (2026a)»). La coincidencia cita–referencia ahora compara todas las palabras del autor.
2. Los extractos tomados de celdas de tabla fallan con `pdftotext -layout` (columnas intercaladas) y funcionan con el texto sin `-layout`: los validadores literales se alimentan con texto en orden de lectura.
3. Pruebas nuevas en `revision_referencias.py` (3 casos) para lo anterior.

## [BRECHA]
- No se ejecutó la cadena TITO→TATA→TINA→TEO: no hay rúbrica explícita para este informe y sin ella la revisión estricta no puede correr.
- Las cifras públicas de la empresa y de las fuentes citadas no se verificaron contra los originales (sin acceso); solo la coherencia interna.
- El juicio de los niveles (Alto/Medio) y de las intenciones es del analista (esta sesión), no del autor ni del docente; el dictamen «Aceptable» sale de la regla de la skill, que se solapa y fue señalada antes.

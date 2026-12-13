# Prueba con caso real (Drive del usuario)

[BACKSTAGE] Insumos: una rúbrica institucional de evaluación (parte «Informe», 4 indicadores de 25 % c/u, niveles 100/80/60/30/0) y un informe grupal de proyecto de innovación (plataforma SaaS financiera para MiPymes) hallados en carpetas de Drive del usuario. Por privacidad, **el texto del informe, los nombres de estudiantes y del proyecto no se guardan en el repo**; los archivos de trabajo quedaron solo en el entorno temporal. Un solo contexto ejecutó TITO, TATA, TINA y TEO (sin independencia).

## Resultado paso a paso

| Paso | Resultado |
|:---|:---|
| TITO | 67,5 / 100 (mínimo 70 por defecto). 6 brechas: 2 críticas, 3 moderadas, 1 menor. `validar_handoff.py`: OK |
| Verificación aritmética previa | Tabla de flujo de caja sin errores (ingresos, costos variables, flujo, saldos y totales recalculados). KPIs citados (margen de contribución 92,3 %, margen mes 12 72,5 %, punto de equilibrio 272 empresas, ROI 701 %) reproducibles |
| Brechas críticas | B-01 ausencia de estrategias de cambio (indicador 2.2, puntaje 30 %). B-02 datos de validación (SUS, NPS, universo de MiPymes) sin fuente; el «NPS 84,6 % con nota 10/10» confunde NPS con porcentaje de notas 10 |
| TATA/TINA v2 | Sección de estrategias de cambio con contenido tomado del propio informe; escenario de sensibilidad con cancelación 8 % (HIPÓTESIS); mezcla de planes implícita 2/3–1/3; fórmula del ROI; punto de equilibrio del semestre 2 (515); 11 marcadores `[COMPLETAR DATO]` |
| `verificar_v2.py` | OK (intocable S1 idéntico, 6 IDs tratados, cifras nuevas con respaldo en bitácora, 11 marcadores listados) |
| TEO, Ciclo 1 | **BLOQUEADO - REQUIERE INSUMOS DEL AUTOR**. Puntaje 67,5 ➔ 75,0 (+7,5): indicador 2.2 sube de 30 % a 60 %; los demás se mantienen en 80 % |

## Hallazgo N-01 de TEO (defecto de la propia cadena)

La tabla de estrategias asignó «Responsable» (integrantes A, B y C) a E1–E3. La matriz RACI de v1 no asigna esas responsabilidades; solo C figura como aprobadora de procesos de cambio. [HECHO] Es una atribución inventada, severidad crítica. Orden para TINA: reemplazar por `[COMPLETAR DATO: responsable]`. Recálculo independiente de TEO: base mes 12 = 1.815, saldo final = 27.975.063, mínimo = 1.152.777, punto de equilibrio semestre 2 = 515, ROI = 701 %: coinciden.

## Defectos de las skills que la prueba reveló y se corrigieron

1. `verificar_v2.py` no detectaba atribuciones inventadas. Ahora emite `AVISO` por cada línea nueva con «Integrante», «Responsable», «a cargo», «encargado» o «lidera». Es advertencia, no fallo.
2. `tina`, `tata` y `teo` prohíben ahora, además de cifras y citas, inventar **responsables, roles o plazos**.
3. `tito` asumía una escala propia de 4 niveles. Ahora usa los niveles de la rúbrica cuando existen, audita solo la parte que corresponde (Informe), declara la reconstrucción de rúbricas de PDF con columnas mezcladas y aplica 70 % si no hay mínimo.
4. Los scripts se volvieron a probar con el caso sintético: pasa el válido y detecta 5 fallos en el mutado.

## Límites [BRECHA]

- No se ejecutó el Ciclo 2: faltan datos que solo posee el equipo (fuentes de SUS y NPS, universo, costos fijos, tratamiento tributario, metas y responsables).
- La puntuación por nivel es un juicio mío con los descriptores de la rúbrica; la extracción del PDF venía desordenada y los descriptores de los indicadores 2.1 y 2.2 se reconstruyeron parcialmente.
- Formato (páginas, tipografía, PDF) no verificable desde el texto.
- Contexto único: la independencia de TEO no se probó.

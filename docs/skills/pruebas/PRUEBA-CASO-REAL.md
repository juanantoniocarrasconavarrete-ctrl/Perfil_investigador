# [BACKSTAGE] Prueba con informe y rúbrica reales (anonimizada) — regla «solo rúbrica explícita»

Fuente: informe estudiantil real y rúbrica institucional de Evaluación Parcial N°3 (Canvas y análisis financiero; 4 indicadores × 25 %, niveles 100/80/60/30/0; la rúbrica no declara mínimo → sin umbral, no se juzga aprobado/reprobado por puntaje). Nombres, proyecto y texto del informe **no** se guardan en el repo; los archivos de trabajo quedaron fuera de él. Los descriptores de IE 2.1 e IE 2.2 vienen de una extracción de PDF desordenada: [BRECHA] verificar contra el PDF.

## Corrida 1 (descartada): sobrepenalización
[HECHO] TITO puntuó IE 2.2 en 30 % aunque el informe sí incluía estrategias de mitigación (correspondía ~60 %) y levantó brechas que la rúbrica no exige (IVA/renta, desglose de costos fijos, mezcla de planes, fórmula de ROI, universo de mercado). Un TEO independiente se detuvo porque el paquete se basaba en brechas no rubricadas.
[INTERPRETACIÓN] Sin anclaje literal al descriptor, el evaluador «alucina espacios».

## Corrección (instrucción del usuario: «contra rúbrica explícita, sin alucinar espacios»)
- `validar_handoff.py --rubrica`: cada brecha cita `descriptor_no_cumplido` literal (de un nivel superior al asignado) o `exigencia_explicita`; puntaje = ponderación × nivel; CRITICA solo si nivel ≤ 30 %.
- Lo sin descriptor va a `observaciones_fuera_de_rubrica` (sin ID, sin puntaje, sin bloqueo).
- TEO regla 0: bloquea/puntúa solo por descriptor literal o falla de integridad.
- TINA: solo cambios que cierran un descriptor citado; pendientes solo en bitácora.

## Corrida 2 (estricta)
| Etapa | Resultado |
|---|---|
| TITO | 75/100 (IE2.1 80 %, IE2.2 60 %, IE2.3 80 %, IE4.2 80 %); 4 MODERADA + 1 MENOR; 0 CRITICA; 0 intocables; 5 observaciones fuera de rúbrica. Validador OK |
| Prueba negativa | Brecha con descriptor inventado, CRITICA con nivel 60 % y brecha sin descriptor: 4 errores, rechazadas (ver `caso-microproyecto/handoff_negativo.json`, versión sintética) |
| TINA v2 | Reorganiza cifras ya existentes en sección «KPIs financieros», conecta KPIs con estrategias, rotula estrategias con bloques del Canvas. Sin cifras, entidades ni responsables nuevos |
| TEO independiente (subagente) | Puntaje 75 confirmado; RECHAZADO solo por N-01 (integridad): TINA dejó un bloque «Pendientes para el autor» dentro del informe |
| Defecto detectado | [HECHO] el verificador no lo detectaba y la regla 7b era ambigua. Corregido: 7b prohíbe pendientes en el cuerpo; `verificar_v2.py` falla ante ese bloque (falla en v2, OK en v3) |
| TINA v3 | Elimina solo ese bloque; diff v2→v3 = esa eliminación; verificador OK |

[BRECHA] El ciclo 2 no se re-auditó con un TEO independiente nuevo (solo diff + script). El TEO indicó que, retirado el bloque, el resultado sería APROBADO 75/100; falta esa confirmación independiente.
[HIPÓTESIS] B-01 (análisis de usuarios) y B-04 (justificación de la curva de clientes) requieren datos del autor; quedan abiertas como mejora opcional (MODERADA no bloquea).

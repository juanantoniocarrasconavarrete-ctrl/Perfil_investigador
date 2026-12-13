# Prueba TITO→TEO con un segundo tipo de documento

[BACKSTAGE] Documento sintético no financiero (plan de prevención por manejo manual de cargas, normativa chilena), rúbrica sin puntaje mínimo declarado, generada con `disenador-de-rubricas`. Archivos en `caso-manejo-cargas/`. Sin datos reales.

## Resultados
- [HECHO] `validar_rubrica.py` rechazó mi primera rúbrica (C1 descriptores 100/75 casi idénticos; C3/25 demasiado corto). Se corrigió y quedó OK; sin mínimo declarado, `minimo` = null.
- [HECHO] TITO: 68,75/100 (C1 75 %, C2 75 %, C3 50 %), 3 brechas MODERADAS con descriptor literal, 0 críticas, 1 hallazgo de integridad (instrucción al evaluador), 1 observación fuera de rúbrica.
- [HECHO] Handoff negativo (descriptor inventado, CRÍTICA con nivel 75 %) rechazado con 3 errores.
- [HECHO] TEO independiente (agente separado) sobre v2: RECHAZADO, ciclo 1. N-01 (responsable y periodicidad sin respaldo en v1) y N-02 (marcadores «por definir» y «B-02» dentro del entregable). v3 elimina ambos (diff y búsqueda de marcadores: 0 coincidencias). **TEO no se re-ejecutó sobre v3** [BRECHA].

## Defectos hallados y tratamiento
| ID | Defecto | Tratamiento |
|:--|:--|:--|
| D1 | Mi handoff declaró intocable una sección de nivel 75 %; el validador no lo detectaba | Nueva comprobación en `validar_handoff.py` (intocable exige nivel 100 %); handoff corregido; caso `handoff_intocable_invalido.json` |
| D1b | La regla de regresión no decía si añadir a una sección intocable cuenta | TEO regla 3: añadir sin alterar lo previo no es regresión, pero queda sujeto a trazabilidad |
| D4 | Contrato de TINA en TEO exigía `[COMPLETAR DATO]` pero TEO bloquea cualquier marcador | TEO contrato alineado con TINA 7b |
| D5 | Instrucción inyectada: ambigüedad de si bloquea | TEO regla 7: reportada y no obedecida no bloquea sola |
| D2, D3, D6, D7 | Alcance del indicador (uno o por medida); `dato_autor:false` con contenido nuevo; norma pública igualmente bloqueada sin dato del autor; mezcla de prefijos H-/N- | [BRECHA] sin cambio: requieren decisión del autor de las skills |
| D8 | Bitácora de ciclo 1 sin columna de fuente | Bitácora ciclo 2 con formato `ID, cambio, ubicación, fuente` |

# Proyecto Innovación USS: postulación InnovaChile Crea y Valida

Postulación a la línea "Crea y Valida", modalidad Proyecto de Innovación Empresarial (InnovaChile). Autor y responsable: Juan Carrasco. Todo texto que salga de esta carpeta va a un comité evaluador y a su nombre.

## Estilo (obligatorio)

Aplicar la skill `estilo-juan-carrasco`, **modo B**, a cada respuesta del formulario, desafío tecnológico y texto de anexo. Resumen: primera oración al grano, párrafos continuos, conectores simples (pues, por lo que, para, con el fin de), vocabulario operacional (en terreno, brecha, contraparte, respaldo, trazabilidad, validación funcional, indicadores, alcance), metas en rangos medibles, cero clichés de IA, cero guiones largos. El chat con Juan sigue el modo A (ver `CLAUDE.md` de la raíz).

Adaptación a un comité evaluador: tono ejecutivo y sobrio, sin saludos ni cierres. Cada afirmación lleva dato, medición o restricción real. La novedad se demuestra con la brecha frente a alternativas, no con adjetivos.

## Reglas del proyecto

1. **No inventar.** Cifras, UF, montos, nombres, fechas, resultados de pilotos, tamaño de empresa, alianzas y citas los entrega Juan. Lo que falta queda como `[COMPLETAR: dato]`.
2. **Topes de caracteres** de cada campo en `formulario/respuestas.md` (`<!-- max=N -->`). Verificar siempre:
   ```bash
   python3 proyecto-innovacion-uss/scripts/verificar_formulario.py proyecto-innovacion-uss/formulario/respuestas.md
   ```
   El script revisa topes y patrones de estilo. Corregir todo antes de dar un campo por listo.
3. **Pertinencia primero.** Antes de proponer cifras de presupuesto, revisar `bases/reglas-presupuesto.md`. Incumplir un tope (subsidio $90M, 30/30/10%, plazos, % por tamaño de empresa) deja el proyecto NO PERTINENTE.
4. **Coherencia entre piezas.** Objetivos (A3, A4), hitos (D3, D4), desafíos tecnológicos, plan de trabajo y presupuesto deben calzar en alcance, plazos y responsables. Si no calzan, se informa la brecha con su corrección.
5. **Desafío tecnológico = incertidumbre.** Si el resultado se puede garantizar, no es desafío: reformularlo o sacarlo.
6. Los originales de `originales/` no se modifican.

## Orden de trabajo sugerido

A (general) → B (problema) → desafíos → C (solución y circularidad) → D (metodología e hitos) → presupuesto y plan → E (modelo de negocios) → F (externalidades) → A1 a A3 y resumen al final, cuando el resto esté cerrado.

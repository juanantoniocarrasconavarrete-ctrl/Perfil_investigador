# Proyecto Innovación USS

| Carpeta | Contenido |
|---|---|
| `originales/` | Formato oficial recibido: formulario, desafíos tecnológicos, instrucciones y planillas de presupuesto (RRHH, administración). No editar. |
| `bases/reglas-presupuesto.md` | Reglas de pertinencia y topes, extraídas de las instrucciones. |
| `formulario/respuestas.md` | 36 campos del formulario, con tope de caracteres donde corresponde. |
| `formulario/desafios-tecnologicos.md` | Tabla de desafíos con sus criterios. |
| `presupuesto/` | Reservada para las planillas completadas (RRHH, administración, inversión, plan de trabajo). |
| `scripts/verificar_formulario.py` | Revisa topes de caracteres y estilo. |

## Pendientes que condicionan el resto

- Tamaño de la empresa beneficiaria por ventas anuales: define el % máximo de subsidio (70%, 50% o 35%).
- Si el proyecto tiene ciclos biológicos: cambia los plazos máximos (36/24 meses en vez de 24/18).
- Sector económico: el formulario original trae "Minera metálica" como valor residual, confirmar si es el sector real.
- El formulario original tiene notas sueltas sin sentido claro ("hcv" en títulos de sección, "¡!" en presupuesto y plan de trabajo). Se omitieron en `respuestas.md`; confirmar que no eran instrucciones.
- Faltan las planillas de inversión y el plan de trabajo: solo se recibieron RRHH y administración.

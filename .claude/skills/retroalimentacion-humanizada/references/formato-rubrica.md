# Formato normalizado de rúbrica

Antes de redactar, convierte la rúbrica del docente a este JSON. Es la única fuente de criterios y niveles que puede citar el feedback.

```json
{
  "asignatura": "texto libre, opcional",
  "exigencia_base": 0.7,
  "niveles": ["Inicial", "Básico", "Competente", "Avanzado"],
  "criterios": [
    {
      "nombre": "Análisis de costos",
      "ponderacion": 0.25,
      "descriptores": {
        "Inicial": "texto literal del descriptor",
        "Básico": "texto literal del descriptor",
        "Competente": "texto literal del descriptor",
        "Avanzado": "texto literal del descriptor"
      }
    }
  ]
}
```

## Reglas de normalización

- `nombre` y `descriptores` se copian **literales** de la rúbrica del docente. No se resumen ni se reformulan.
- `niveles` va ordenado de menor a mayor. Si la rúbrica usa otros nombres de nivel, úsalos tal cual.
- `ponderacion` y `exigencia_base` son opcionales. Si la rúbrica no los trae, omítelos; no los estimes.
- Si un criterio no tiene descriptor para algún nivel, deja la clave fuera y anótalo como **[BRECHA]** en `[BACKSTAGE]`. No lo redactes tú.
- Si la rúbrica viene como tabla, imagen o PDF, extrae el contenido y muéstrale al docente el JSON resultante cuando haya cualquier duda de lectura, antes de redactar.

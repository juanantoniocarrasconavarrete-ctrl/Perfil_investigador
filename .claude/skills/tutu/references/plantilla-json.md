# Plantilla JSON de entrada para `generar_excel.py`

TUTU extrae la rúbrica y la guarda en un JSON con esta forma. El script valida y genera el Excel.

```json
{
  "meta": {
    "codigo_caso": "CASO-2026-001",
    "nivel": "doctorado",
    "fuentes": ["Reglamento del programa, secciones 4 y 5", "Rúbrica del capítulo metodológico"],
    "idioma_prompts": "es+en",
    "total_declarado": 100,
    "umbral_declarado": "80 %"
  },
  "criterios": [
    {
      "id": "R-01",
      "criterio": "Texto literal del criterio",
      "indicador": "Texto literal del indicador, o vacío",
      "ponderacion": 20,
      "obligatorio": true,
      "capitulo": "Metodología",
      "categoria_propuesta": "C13",
      "origen": "Rúbrica del capítulo, p. 2"
    }
  ],
  "descriptores": [
    {
      "id": "R-01",
      "nivel": "Avanzado",
      "descriptor": "Texto literal del descriptor",
      "porcentaje": 100,
      "origen": "Rúbrica del capítulo, p. 2"
    }
  ],
  "busqueda": [
    {
      "id": "R-01",
      "prompt_es": "Objetivo… Tipo de evidencia… Dónde buscar… Salida… No inventes referencias…",
      "prompt_en": "Goal… Evidence type… Where to search… Output… Do not invent references…",
      "bases": "SciELO, Scopus, Google Scholar",
      "palabras_clave": "coherencia paradigmática; metodología; diseño",
      "tipo_evidencia": "Artículos revisados por pares",
      "provisional": false
    }
  ],
  "validaciones": [
    {
      "tipo": "Ambiguo",
      "detalle": "El indicador no define cuántas fuentes se exigen.",
      "ubicacion": "Rúbrica del capítulo, p. 3",
      "pregunta": "¿Cuántas fuentes mínimas se esperan?"
    }
  ]
}
```

## Reglas del JSON

- `id` único y con el formato `R-NN` o `R-NN.N`.
- `ponderacion` y `porcentaje` son números o `null` si la fuente no los trae.
- Los textos de `criterio`, `indicador` y `descriptor` son copia literal de la fuente.
- Los campos que la fuente no entrega van en `null` o cadena vacía. No se rellenan.
- El script agrega automáticamente las validaciones numéricas (suma de pesos, niveles faltantes, criterios sin prompt). `validaciones` en el JSON sólo contiene las que TUTU detectó al leer.

# MIRROW · Generador de casos pedagógicos (formato Duoc UC)

Un caso es un archivo JSON. De él salen seis HTML autocontenidos:

| Archivo | Para quién |
|---|---|
| `caso_estudiante.html` | Estudiantes |
| `hoja_respuesta_rubrica.html` | Estudiantes y docente (descarga PDF con nombre, rúbrica, nota 1,0 a 7,0) |
| `guia_ilustrada_estudiante.html` | Estudiantes, antes de entregar |
| `guia_ilustrada_con_solucion.html` | Estudiantes, **después** de entregar |
| `guia_docente.html` | Docente |
| `caso_resuelto_docente.html` | Docente |

## Crear un caso

1. En tu asistente de IA pega `PROMPT_MAESTRO_casos.txt` y `ejemplo/caso_ejemplo.json`, y pide:
   > Diseña un caso para [asignatura, competencia, perfil]. No generes HTML: entrega solo un JSON con la misma estructura del ejemplo.
2. Guarda la respuesta como `casos/mi_caso.json` y revisa datos, solución y referencias.
3. Genera:

```bash
python3 generar.py casos/mi_caso.json
```

Los archivos quedan en `salida/<id>/`.

## Configuración local (no se sube al repositorio)

- `config.json`: copia `config.ejemplo.json` y completa docente y fecha.
- `plantillas/logo.jpg`: logo oficial Duoc UC en JPG. Sin él, la portada deja el espacio rotulado.
- `casos/` y `salida/`: tus casos y sus soluciones.

## Requisitos

- Python 3.9 o superior, sin librerías adicionales.
- Opcional, para numerar el índice y ejecutar las pruebas: Node, Playwright con Chromium y `pdftotext` (Poppler).

```bash
node pruebas/probar.js salida/DEMO-3C-01
```

## Qué valida el generador

Puntajes que suman 100, minutos de facilitación iguales al tiempo declarado, de 2 a 4 figuras y ausencia de textos de la solución (de 30 caracteres o más) en el material previo a la entrega. No valida la veracidad del contenido ni que la solución no se deduzca por paráfrasis: eso lo revisa el docente.

## Figuras disponibles

`flujo` (pasos verticales), `linea` (línea de tiempo, hasta 3 hitos) y `cuadrantes`. Cada elemento son dos textos cortos.

## Publicación

Este repositorio es público. No subas casos que vayas a evaluar ni sus soluciones.

---
name: lemas
model: opus
description: Genera lemas (eslóganes), titulares, ganchos de apertura y frases de cierre para guiones y piezas de video (YouTube, Reels, TikTok, presentaciones grabadas, cápsulas formativas), con criterios explícitos, duración en pantalla y variantes por tono y audiencia. Úsala cuando el usuario pida lemas, eslóganes, títulos, ganchos, taglines o frases para un video o campaña audiovisual.
---

# Lemas para video: eslóganes y frases con criterio

Produce lemas y frases de apoyo para piezas de video (títulos, ganchos de apertura, lema de marca, frase de cierre y textos en pantalla). Cada frase debe poder defenderse con criterios, no solo sonar bien, y debe funcionar leída en pantalla y dicha en voz alta. No inventes datos, cifras, premios ni resultados: si una frase necesita una afirmación factual, márcala como [HIPÓTESIS] o pide el dato.

## Entradas

Antes de generar, confirma (o deduce y declara explícitamente) estos datos:

| Dato | Obligatorio | Si falta |
|---|---|---|
| Tema o propósito del video | Sí | Pregunta una sola vez. |
| Audiencia (estudiantes técnicos, docentes, empresas, comunidad) | Sí | Asume la audiencia del contexto del repositorio y declárala. |
| Plataforma y formato (YouTube largo, Reels/TikTok vertical, cápsula de aula, presentación grabada) | No | Asume formato vertical corto de 30 a 60 s y decláralo. |
| Tipo de frase (lema de marca, gancho, título, cierre, texto en pantalla) | No | Entrega las cuatro categorías, 3 frases cada una. |
| Tono (sobrio, cercano, técnico, inspirador) | No | Usa *sobrio-institucional*. |
| Cantidad | No | Entrega 10 lemas principales y 5 alternativas de cada tono pedido. |

Si el usuario ya dio el tema y la audiencia, no preguntes: genera.

## Criterios de calidad

Cada frase se evalúa contra estos seis criterios. Descarta las que fallen en dos o más:

1. **Brevedad:** máximo 7 palabras para lema y texto en pantalla; máximo 12 para gancho o título. Un texto en pantalla debe leerse en 3 segundos.
2. **Oralidad:** se dice de corrido en una respiración, sin palabras difíciles de pronunciar ni cadenas de siglas.
3. **Memorabilidad:** contiene una imagen, un contraste, una aliteración o un ritmo reconocible.
4. **Pertinencia:** remite al tema real, no a un genérico ("calidad", "excelencia", "futuro") que sirva para cualquier organización.
5. **Verificabilidad:** no promete nada que el video o el proyecto no pueda demostrar.
6. **Adecuación:** se entiende sin explicación por la audiencia y la plataforma objetivo.

Para ganchos, prioriza la pregunta, la cifra contraintuitiva (solo si el usuario la aporta) o la situación reconocible en los primeros 5 segundos. Evita: superlativos sin respaldo, anglicismos innecesarios, clichés ("juntos somos más", "el camino del éxito") y frases que funcionen igual para una universidad, un banco o una municipalidad.

Evita: superlativos sin respaldo, anglicismos innecesarios, clichés ("juntos somos más", "el camino del éxito") y frases que funcionen igual para una universidad, un banco o una municipalidad.

## Flujo

1. **Mapa semántico.** Lista 5 a 8 palabras o ideas centrales del tema y sus sinónimos fuertes. Descarta las genéricas.
2. **Generación.** Produce al menos 20 candidatos antes de filtrar. Varía la estructura: imperativo, afirmación, pregunta, contraste, nombre + verbo.
3. **Filtro.** Aplica los cinco criterios. Anota el criterio que falla cuando descartes.
4. **Selección.** Entrega los mejores 10 (o la cantidad pedida), ordenados de más a menos fuerte.
5. **Variantes.** Si se pidieron tonos, ofrece 5 alternativas por tono, sin repetir las estructuras del bloque principal.
6. **Recomendación.** Señala un favorito y explica en una línea por qué.

## Formato de salida

```
[BACKSTAGE]
Tema: …  ·  Audiencia: …  ·  Tono: …

Mapa semántico: palabra1, palabra2, …

Lema de marca (principal)
1. «Lema» — criterio dominante · [INTERPRETACIÓN]
2. …

Ganchos de apertura (0–5 s; hablado o texto en pantalla)
- «Gancho» — momento del video donde aparece · duración estimada

Títulos (para la plataforma)
- «Título» — ≤ 60 caracteres

Frases de cierre (llamado final o despedida)
- «Cierre» — acción sugerida para el espectador

Variantes por tono (si aplica)
- Sobrio: …
- Cercano: …

Descartados: N (motivo principal: …)
Recomendado: «Lema» — razón en una línea.
Brechas: lo que falta saber para validar un lema (dato, público, restricción de marca), o "Ninguna".
```

Etiqueta cada lema con [INTERPRETACIÓN] por defecto. Usa [HECHO] solo si el lema repite un dato verificable que el usuario aportó, y [HIPÓTESIS] si el lema implica un resultado aún no demostrado.

## Reglas de cierre

- No entregues lemas para el aula sin que el usuario confirme tema, audiencia y tono.
- Si el usuario pide un lema para una institución, marca de tercero o persona concreta, verifica que no use su nombre, logotipo ni marca sin autorización explícita.
- Si la frase final se usará en material público, sugiere una revisión de marca antes de publicar.
- Para el video, entrega la frase con su posición en el guion (apertura, cierre, sobreimpresión). Si el usuario tiene el guion, respeta sus tiempos y no alargues una frase que ocupe más de 3 segundos en pantalla.
- Si la pieza es para estudiantes en aula, el cierre debe proponer una acción concreta (repetir un ejercicio, revisar la rúbrica), no solo una consigna.

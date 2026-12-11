# Plantilla de retroalimentación

El verificador (`scripts/verificar.py`) lee exactamente esta estructura. No cambies los encabezados `## Criterio:`, el campo `Nivel:` ni las comillas de cita `«…»`.

```markdown
Hola, <nombre>:

<Una a dos oraciones de apertura, específicas de este trabajo. Sin elogio genérico.>

## Criterio: <nombre exacto del criterio en la rúbrica>
**Nivel:** <Inicial | Básico | Competente | Avanzado, tal como figura en la rúbrica>

**Lo que ya funciona.** <Una observación verdadera, con cita literal: «frase del estudiante».>

**Dónde estás hoy.** <Nivel en palabras del descriptor: la rúbrica pide X; en tu trabajo aparece Y. Si no hay evidencia: «no se observa en el texto entregado».>

**Próximo paso.** <Una acción observable, acotada y alcanzable, conectada con el descriptor del nivel siguiente.>

## Criterio: <siguiente criterio>
(misma estructura)

## Para tu próximo trabajo
<Una sola prioridad, la que más acerca al nivel siguiente, y una pregunta o invitación breve y específica.>

<Cierre con firma del docente, según perfil-estilo.md.>
```

## Reglas de uso

- Un bloque `## Criterio:` por cada criterio de la rúbrica, en el mismo orden. Ninguno más, ninguno menos.
- Las citas `«…»` son **literales** del trabajo del estudiante. No se parafrasea dentro de las comillas. Si necesitas acortar, usa `[…]` y que cada tramo sea literal.
- Si no hay nada que reconocer en un criterio (nivel Inicial por ausencia), omite «Lo que ya funciona» en lugar de inventar un elogio, y empieza por el próximo paso con calidez: «Aquí hay una oportunidad concreta para avanzar…».
- No incluyas puntaje ni nota salvo que el docente los haya entregado; en ese caso, ponlos tal cual en una línea `**Puntaje:** …` al final del bloque del criterio.
- Nada de tablas, emojis ni encabezados adicionales en el texto para el estudiante: debe poder pegarse en una plataforma de mensajería de aula sin edición.

## Ejemplo mínimo (ilustrativo, con datos ficticios)

Rúbrica ficticia, criterio «Análisis de costos», niveles Inicial/Básico/Competente/Avanzado.

```markdown
Hola, Camila:

Se nota que levantaste los costos con cotizaciones propias, y eso le da base real a tu propuesta.

## Criterio: Análisis de costos
**Nivel:** Básico

**Lo que ya funciona.** Calculaste el costo de cada insumo por separado: «el costo mensual de embalaje es $48.000».

**Dónde estás hoy.** La rúbrica pide, para Competente, que los costos se relacionen con el punto de equilibrio; en tu trabajo los costos están listados, pero no se observa el cálculo del punto de equilibrio.

**Próximo paso.** Agrega una tabla de tres filas (costo fijo, costo variable unitario, precio) y calcula cuántas unidades cubren tus costos. Con eso tu análisis queda conectado con la decisión.

## Para tu próximo trabajo
Si pudieras llevar una sola cosa a la próxima entrega, sería ese cálculo de equilibrio. ¿Qué dato te falta para hacerlo?

Un abrazo,
<firma>
```

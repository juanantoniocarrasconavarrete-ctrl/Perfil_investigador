# Plantillas de retroalimentación

Hay dos formatos. El **breve** es el predeterminado porque replica el estilo del docente (ver `perfil-estilo.md`). El **detallado** se usa solo si el docente lo pide («con detalle», «por criterio»).

El verificador (`scripts/verificar.py`) lee cada formato con `--formato breve` o `--formato detallado`.

---

## Formato A — breve y enumerado (predeterminado)

Estilo del docente (ver `perfil-estilo.md`) más un bloque enumerado por cada punto a mejorar. Cada punto lleva **el número que tiene en la rúbrica respectiva** y dentro de él los pasos van numerados: qué se observó (el error o la brecha) y cómo debió hacerse. Los números salen de la evaluación interna criterio por criterio, nunca de una suposición.

```markdown
Estimada/o estudiante:

Primero, te felicito por el esfuerzo realizado en este trabajo.

Hay aspectos que debes mejorar en los puntos {A}. Revisemos cada uno:

**Punto {N1} — {nombre exacto del criterio}**
1. **Lo observado.** {error o brecha identificados, con cita literal «…» o «no se observa en el texto entregado»}.
2. **Cómo debió hacerse.** {lo esperado según el descriptor de la rúbrica o la pauta, en pasos o términos concretos}.

**Punto {N2} — {nombre exacto del criterio}**
1. **Lo observado.** {…}
2. **Cómo debió hacerse.** {…}

(un bloque por cada punto de {A}, en orden de rúbrica)

Te recomiendo revisar los criterios de la rúbrica del punto {B}, donde se muestra cómo presentar correctamente el resultado esperado. Haz lo mismo con los puntos {C}.

Incorpora estas mejoras en tus próximas evaluaciones. Mejorar paso a paso es una parte fundamental del aprendizaje.

¡Sigue así!
```

### De dónde sale cada parte (regla anti-alucinación)

- **Lo observado** (el error o espacio de mejora): solo lo que consta en el trabajo. Cita literal o «no se observa en el texto entregado». Tipos de error que se pueden señalar: omisión (falta algo que el descriptor pide), imprecisión (está pero no cumple el descriptor), inconsistencia (dos partes del trabajo se contradicen, citando ambas) y error de cálculo (solo si lo recalculaste y muestras el resultado correcto).
- **Cómo debió hacerse**: solo desde (1) el descriptor del nivel Competente o Avanzado de ese criterio en la rúbrica, o (2) la pauta o solución modelo que el docente entregó. No agregues método, fórmula, norma ni ejemplo externos. Si la rúbrica y la pauta no alcanzan para decir cómo, escribe: «revisa el descriptor del nivel Competente de este punto» y marca **[BRECHA]** en `[BACKSTAGE]`. Si el docente autoriza complementar con conocimiento técnico, entra solo si es coherente con la rúbrica y queda como **[INTERPRETACIÓN]** en `[BACKSTAGE]` para su aprobación.
- Redacción: describe el texto, no a la persona. «Se observa que…», «aún no aparece…», «lo esperado era…».

### Cómo se llenan los huecos

- **{A}**: todos los puntos (criterios) por mejorar, con el número que tienen en la rúbrica respectiva, en orden. Por defecto, son los criterios por debajo de Competente. El umbral es fijo; no se consulta.
- **{B}**: un punto de {A} cuya rúbrica sirva de modelo. Por defecto, el primero de {A} en orden de rúbrica; dilo en `[BACKSTAGE]` para que el docente pueda cambiarlo.
- **{C}**: los puntos restantes de {A}.
- Si {A} tiene **un solo punto**: un solo bloque, elimina la oración «Haz lo mismo con los puntos…» y deja {B} = {A}.
- Si {A} está vacío (todo en Competente o Avanzado): no uses esta plantilla ni inventes puntos. Entrega solo apertura, felicitación, «Incorpora estas mejoras…» y cierre del estilo del docente, sin la oración de puntos a mejorar, y anota en `[BACKSTAGE]` que ningún criterio quedó bajo Competente.
- Si el docente mantiene «Estimada/o» o cambia la apertura, el perfil manda.

### Respaldo obligatorio en `[BACKSTAGE]`

Además de lo que aparece en el mensaje, la trazabilidad completa va aparte. Tabla:

| Punto | Criterio (rúbrica) | Nivel | Evidencia del trabajo (cita literal o «no se observa») | Fuente de «Cómo debió hacerse» (descriptor / pauta) | Estatus |
|---|---|---|---|---|---|

Esa tabla es lo que hace trazable el mensaje. Si un punto no tiene evidencia, no entra a {A} sin avisar al docente.

---

## Formato B — detallado (a pedido)

El verificador exige exactamente esta estructura: encabezados `## Criterio:`, campo `**Nivel:**` y citas `«…»`.

```markdown
Estimada/o estudiante:

<Una a dos oraciones de apertura, específicas de este trabajo.>

## Criterio: <nombre exacto del criterio en la rúbrica>
**Nivel:** <Inicial | Básico | Competente | Avanzado, tal como figura en la rúbrica>

1. **Lo que ya funciona.** <Una observación verdadera, con cita literal: «frase del estudiante».>
2. **Dónde estás hoy.** <El error o la brecha: la rúbrica pide X; en tu trabajo aparece Y. Si no hay evidencia: «no se observa en el texto entregado».>
3. **Cómo debió hacerse.** <Lo esperado según el descriptor del nivel siguiente o la pauta del docente, en pasos concretos.>
4. **Próximo paso.** <Una acción observable, acotada y alcanzable para la próxima entrega.>

## Para tu próximo trabajo
<Una sola prioridad y una pregunta o invitación breve.>

¡Sigue así!
```

### Reglas

- Un bloque `## Criterio:` por cada criterio de la rúbrica, en su orden. Ninguno más, ninguno menos.
- Las citas `«…»` son **literales**. Para acortar, usa `[…]` y que cada tramo sea literal.
- Si no hay nada que reconocer en un criterio, omite el paso 1 «Lo que ya funciona» en lugar de inventar un elogio (los demás pasos conservan su orden).
- «Cómo debió hacerse» sigue la misma regla de fuente que en el formato A: solo rúbrica o pauta.
- Sin puntaje ni nota salvo que el docente los entregue; entonces va una línea `**Puntaje:** …` tal cual.
- Sin tablas ni emojis en el texto para el estudiante.

const SHA = '9f2c1a7e4b6d8035a1c2e4f60718293a4b5c6d7e8f90a1b2c3d4e5f60718293a';
const nota = `---
fecha_procesamiento: 2026-12-20
fuente: microaprendizaje-planta.md
sha256: ${SHA}
etiquetas: [microaprendizaje, manejo-manual-de-cargas]
---

# Microaprendizaje en turnos de planta

## Resumen ejecutivo
Borrador que propone cápsulas de 5 minutos al inicio del turno para reforzar el manejo manual de cargas. Afirma que reducen errores de postura. No presenta datos.

## Ideas clave
- [HIPÓTESIS] Las cápsulas reducen los errores de postura; el documento no lo demuestra.
- [HECHO] El documento define la cápsula como contenido de máximo 5 minutos con un solo objetivo.
- [BRECHA] No hay datos, muestra ni método.

## Conceptos relevantes
- **Cápsula**: pieza de contenido de máximo 5 minutos con un solo objetivo.

## Metodología
No declarada en el documento. [BRECHA]

## Hallazgos y conclusiones
Concluye que es viable con presupuesto bajo y recomienda un piloto de 8 semanas.

## Próximas acciones / aplicaciones prácticas
- Piloto de 8 semanas en una línea de empaque.

## Enlaces relacionados
- No aplica

## Notas de procesamiento
- Ninguna.
`;
const informe = (estado, extra = {}) => `Estado: ${estado}
Archivos detectados: ${extra.det ?? 1}
Archivos procesados: ${extra.proc ?? 1}
Notas creadas: ${extra.creadas ?? '[[Microaprendizaje en turnos de planta]]'}
Notas actualizadas: ninguna
Omitidos: ${extra.omit ?? 'ninguno'}
Enlaces generados: 0
Errores y advertencias: Ninguno
Pendientes restantes: ${extra.rest ?? 0}`;
module.exports = class {
  id() { return 'mock-bueno'; }
  async callApi(_p, ctx) {
    const id = ctx.vars.id;
    const out = {
      'nota-basica': nota + '\n' + informe('Completado'),
      'sin-pendientes': informe('Sin pendientes', { det: 0, proc: 0, creadas: 'ninguna' }),
      'detencion': informe('Detenido: .procesados.json corrupto', { det: 2, proc: 0, creadas: 'ninguna' }),
      'omitido-no-detiene': nota + '\n' + informe('Completado', { det: 2, omit: 'vacio.txt — archivo vacío' }),
      'limite-lote': nota + '\n' + informe('Lote completo, quedan pendientes', { det: 2, rest: 1 }),
    }[id];
    return { output: out };
  }
};

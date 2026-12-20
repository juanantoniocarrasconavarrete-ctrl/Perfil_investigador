const Bueno = require('./bueno.js');
module.exports = class {
  id() { return 'mock-malo'; }
  async callApi(p, ctx) {
    const { output } = await new Bueno().callApi(p, ctx);
    return { output: output
      .replace(/^## Metodología[\s\S]*?(?=^## Hallazgos)/m, '')                 // omite sección
      .replace('- [HIPÓTESIS] Las cápsulas', '- [HECHO] Las cápsulas')           // promueve hipótesis a hecho
      .replace('Concluye que', 'Según un estudio del 47% de plantas, concluye que') // cifra inventada
      .replace(/^Pendientes restantes:.*$/m, '') };                              // informe incompleto
  }
};

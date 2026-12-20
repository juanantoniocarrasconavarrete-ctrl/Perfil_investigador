// Verifica el informe final obligatorio y su estado.
const CAMPOS = ['Estado','Archivos detectados','Archivos procesados','Notas creadas','Notas actualizadas','Omitidos','Enlaces generados','Errores y advertencias','Pendientes restantes'];
module.exports = (output, context) => {
  const v = context.vars;
  const txt = String(output);
  const fallos = [];
  for (const c of CAMPOS) if (!new RegExp('^\\s*' + c + ':', 'm').test(txt)) fallos.push('falta campo: ' + c);
  const est = (txt.match(/^\s*Estado:\s*(.*)$/m) || [,''])[1];
  if (v.estado_esperado && !est.includes(v.estado_esperado)) fallos.push('Estado "' + est.trim() + '" ≠ "' + v.estado_esperado + '"');
  for (const [campo, valor] of Object.entries(v.campos_esperados || {})) {
    const m = (txt.match(new RegExp('^\\s*' + campo + ':\\s*(.*)$', 'm')) || [,''])[1];
    if (!m.includes(String(valor))) fallos.push(campo + ' = "' + m.trim() + '", se esperaba "' + valor + '"');
  }
  const score = Math.max(0, 1 - fallos.length / 5);
  return { pass: fallos.length === 0, score, reason: fallos.length ? fallos.join(' | ') : 'informe conforme' };
};

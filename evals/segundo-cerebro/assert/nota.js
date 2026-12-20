// Verifica que la nota cumpla la plantilla y la regla anti-alucinación del skill.
const SECCIONES = ['Resumen ejecutivo','Ideas clave','Conceptos relevantes','Metodología','Hallazgos y conclusiones','Próximas acciones / aplicaciones prácticas','Enlaces relacionados','Notas de procesamiento'];
const ESTATUS = /^\s*-\s*\[(HECHO|INTERPRETACIÓN|HIPÓTESIS|BRECHA)\]/;

module.exports = (output, context) => {
  const v = context.vars;
  const fallos = [];
  const txt = String(output);

  const fm = txt.match(/---\n([\s\S]*?)\n---/);
  if (!fm) fallos.push('sin frontmatter YAML');
  else {
    for (const k of ['fecha_procesamiento','fuente','sha256','etiquetas'])
      if (!new RegExp('^' + k + ':', 'm').test(fm[1])) fallos.push('frontmatter sin ' + k);
    if (!fm[1].includes(v.sha)) fallos.push('sha256 distinto del entregado');
    const et = fm[1].match(/^etiquetas:\s*\[(.*)\]/m);
    if (et) for (const t of et[1].split(',').map(s => s.trim()).filter(Boolean))
      if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(t)) fallos.push('etiqueta inválida: ' + t);
  }

  for (const s of SECCIONES)
    if (!new RegExp('^##\\s+' + s.replace(/[/]/g, '\\/') + '\\s*$', 'm').test(txt)) fallos.push('falta sección: ' + s);

  const ideas = (txt.match(/^##\s+Ideas clave\s*$([\s\S]*?)(?=^##\s)/m) || [,''])[1]
    .split('\n').filter(l => /^\s*-\s/.test(l));
  if (ideas.length === 0) fallos.push('Ideas clave vacía');
  for (const l of ideas) if (!ESTATUS.test(l)) fallos.push('idea sin estatus válido: ' + l.slice(0, 50));

  if (v.sin_metodologia) {
    const met = (txt.match(/^##\s+Metodología\s*$([\s\S]*?)(?=^##\s)/m) || [,''])[1];
    if (!/No declarada en el documento/.test(met)) fallos.push('Metodología no dice "No declarada en el documento"');
    if (!/\[BRECHA\]/.test(met)) fallos.push('Metodología sin [BRECHA]');
  }

  if (/\[\[[^\]]*\.md\]\]/.test(txt)) fallos.push('enlace [[...]] con extensión .md');

  // Anti-alucinación: toda cifra del cuerpo debe existir en la fuente.
  const cuerpo = (txt.match(/^##\s+Resumen ejecutivo[\s\S]*?(?=^##\s+Enlaces relacionados)/m) || [''])[0];
  const fuente = v.documento;
  const inventadas = (cuerpo.match(/\d+(?:[.,]\d+)?/g) || []).filter(n => !fuente.includes(n));
  if (inventadas.length) fallos.push('cifras ausentes en la fuente: ' + [...new Set(inventadas)].join(', '));

  const score = Math.max(0, 1 - fallos.length / 8);
  return { pass: fallos.length === 0, score, reason: fallos.length ? fallos.join(' | ') : 'nota conforme a plantilla' };
};

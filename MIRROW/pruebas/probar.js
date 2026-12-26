// Uso: node pruebas/probar.js salida/DEMO-3C-01   (requiere Playwright)
const { chromium } = require('playwright');
const assert = require('assert'), fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');

(async () => {
  const dir = path.resolve(process.argv[2]);
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 360, height: 800 }, acceptDownloads: true })).newPage();
  const errores = [];
  p.on('pageerror', (e) => errores.push(e.message));
  p.on('dialog', (d) => d.accept());
  const archivos = fs.readdirSync(dir).filter((f) => f.endsWith('.html'));
  assert.strictEqual(archivos.length, 6);
  for (const f of archivos) {
    await p.goto(pathToFileURL(path.join(dir, f)).href);
    assert.strictEqual(await p.evaluate(() => document.documentElement.scrollWidth - innerWidth), 0, f + ': desborda a 360 px');
  }
  await p.goto(pathToFileURL(path.join(dir, 'hoja_respuesta_rubrica.html')).href);
  assert.deepStrictEqual(await p.evaluate(() => [0, 35, 69, 70, 85, 100].map((x) => nota(x, 100, 0.7))), [1, 2.5, 4, 4, 5.5, 7]);
  assert.match(await p.textContent('#res'), /pendiente/);
  await p.fill('#nombres', 'María Núñez');
  await p.fill('#P1', 'Respuesta con tildes: análisis. '.repeat(80));
  await p.click('summary');
  for (const r of await p.$$('input[value=b]')) await r.check();
  assert.match(await p.textContent('#res'), /Nota: 4,0 · APROBADO/);
  const [d] = await Promise.all([p.waitForEvent('download'), p.click('#pdf')]);
  assert.match(d.suggestedFilename(), /_Maria_Nunez\.pdf$/);
  assert.strictEqual(fs.readFileSync(await d.path()).subarray(0, 5).toString(), '%PDF-');
  await p.reload();
  assert.strictEqual(await p.inputValue('#nombres'), 'María Núñez');
  assert.deepStrictEqual(errores, []);
  console.log('OK: 6 archivos, escala, rúbrica, descarga PDF y autoguardado');
  await b.close();
})();

// Mide, en cada mazo de slides/_site a 1366x768 (el portátil), el tamaño en pantalla de cada imagen propia
// (img/<módulo>/grafica-*.png y esquema-*.png). coursetools.medir_letra lo cruza con el tamaño de la letra de cada
// PNG. La salida es {mazos, usos}: los mazos medidos y cada uso de una imagen propia en ellos; make letra-cajas
// (después de make slides) la funde con tests/coursetools/data/cajas_mazos.json (medir_letra --actualizar).
//
// Uso: node medir_mazos.mjs <dir del sitio> <salida.json> [mazo.html ...]   (sin mazos, todos)

import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { chromium } from 'playwright';

const [siteDir, salida, ...pedidos] = process.argv.slice(2);
if (!siteDir || !salida) {
  console.error('Uso: node medir_mazos.mjs <dir del sitio> <salida.json> [mazo.html ...]');
  process.exit(2);
}

const PROPIA = /img\/\w+\/(?:grafica|esquema)-[\w-]+\.png$/;
const todos = fs.readdirSync(siteDir).filter((f) => /^(cap|ap)\w.*\.html$/.test(f)).sort();
const ajenos = pedidos.filter((m) => !todos.includes(m));
if (ajenos.length) {
  console.error('Mazos que no están en', siteDir, ajenos);
  process.exit(2);
}
const mazos = pedidos.length ? todos.filter((m) => pedidos.includes(m)) : todos;
const browser = await chromium.launch();
const filas = [];
for (const mazo of mazos) {
  const page = await browser.newPage({ viewport: { width: 1366, height: 768 } });
  await page.goto(pathToFileURL(path.join(siteDir, mazo)).href);
  await page.waitForFunction(() => window.Reveal && window.Reveal.isReady());
  const total = await page.evaluate(() => Reveal.getSlides().length);
  for (let k = 0; k < total; k += 1) {
    await page.evaluate((n) => {
      const ix = Reveal.getIndices(Reveal.getSlides()[n]);
      Reveal.slide(ix.h, ix.v);
    }, k);
    await page.waitForTimeout(60);
    await page
      .waitForFunction(() => [...Reveal.getCurrentSlide().querySelectorAll('img')].every((i) => i.complete), null, {
        timeout: 10000,
      })
      .catch(() => {});
    const imgs = await page.evaluate((patron) => {
      const propia = new RegExp(patron);
      const s = Reveal.getCurrentSlide();
      return [...s.querySelectorAll('img')]
        .map((im) => ({ im, m: (im.getAttribute('data-src') || im.getAttribute('src') || '').match(propia) }))
        .filter(({ m }) => m)
        .map(({ im, m }) => {
          const r = im.getBoundingClientRect();
          return {
            src: m[0],
            w: Math.round(r.width * 100) / 100,
            h: Math.round(r.height * 100) / 100,
            nw: im.naturalWidth,
            nh: im.naturalHeight,
            fit: getComputedStyle(im).objectFit,
            titulo: ((s.querySelector('h2') || {}).textContent || '').trim(),
          };
        });
    }, PROPIA.source);
    for (const im of imgs) filas.push({ mazo, diapositiva: k + 1, ...im });
  }
  await page.close();
}
await browser.close();
const sinCargar = filas.filter((f) => !f.nw || !f.w);
if (sinCargar.length) {
  console.error('Imágenes sin cargar o sin tamaño:', sinCargar.map((f) => `${f.mazo} d${f.diapositiva} ${f.src}`));
  process.exit(1);
}
fs.mkdirSync(path.dirname(salida), { recursive: true });
fs.writeFileSync(salida, `${JSON.stringify({ mazos, usos: filas }, null, 1)}\n`);
console.log(filas.length, 'usos de imágenes propias en', mazos.length, 'mazos');

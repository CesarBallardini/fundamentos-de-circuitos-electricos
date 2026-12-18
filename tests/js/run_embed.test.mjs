// Pruebas de las fórmulas en la salida de «Ejecutar» (renderMath de docs/assets/js/run-embed.js) y de su inversa,
// textoOriginal (tools/texto_original.mjs), que usa tools/check_ejecutar.mjs para comparar con la corrida local.
//
// Corren en Chromium (Playwright) con el KaTeX de tools/node_modules, servidos desde un servidor local: sin red.
// Playwright se carga desde tools/node_modules (npm ci en tools/), no desde esta carpeta.
// Uso: make test-js (o node --test tests/js/*.test.mjs).

import assert from 'node:assert/strict';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { createRequire } from 'node:module';
import { after, before, test } from 'node:test';
import { fileURLToPath } from 'node:url';

import { instalarTextoOriginal } from '../../tools/texto_original.mjs';

const { chromium } = createRequire(new URL('../../tools/package.json', import.meta.url))('playwright');
const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css' };
const PAGINA = `<!DOCTYPE html><html><head><meta charset="utf-8">
<script src="/tools/node_modules/katex/dist/katex.min.js"></script>
<script src="/tools/node_modules/katex/dist/contrib/auto-render.min.js"></script>
<script type="module">
  import { renderMath } from '/docs/assets/js/run-embed.js';
  window.renderMath = renderMath;
</script></head><body></body></html>`;

let server;
let browser;
let page;

before(async () => {
  server = http.createServer((req, res) => {
    const url = new URL(req.url, 'http://x').pathname;
    if (url === '/') return res.writeHead(200, { 'content-type': 'text/html' }).end(PAGINA);
    const file = path.join(repo, decodeURIComponent(url));
    if (!file.startsWith(repo) || !fs.existsSync(file)) return res.writeHead(404).end();
    res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
    return fs.createReadStream(file).pipe(res);
  });
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  browser = await chromium.launch();
  const context = await browser.newContext();
  await context.addInitScript(instalarTextoOriginal);
  page = await context.newPage();
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(() => typeof window.renderMath === 'function');
});

after(async () => {
  await browser?.close();
  server?.close();
});

/** Arma la salida con el HTML dado, le aplica renderMath `veces` veces y devuelve lo que se ve y el texto original. */
function convertir(html, veces = 1) {
  return page.evaluate(
    ([h, n]) => {
      const pre = document.createElement('pre');
      pre.innerHTML = h;
      document.body.replaceChildren(pre);
      for (let i = 0; i < n; i += 1) window.renderMath(pre);
      return {
        formulas: pre.querySelectorAll('.katex').length,
        visible: [...pre.childNodes].filter((c) => c.nodeType === Node.TEXT_NODE).map((c) => c.textContent).join(''),
        texto: window.textoOriginal(pre),
        html: pre.innerHTML,
      };
    },
    [html, veces],
  );
}

const SALIDA = 'R_eq = 4 Ω\nvC(t) = $15e^{-2.5t}$ V\nix(t) = $0.75e^{-2.5t}$ A\nix(0) = 0.75 A\n';

test('cada fórmula entre signos $ se muestra con KaTeX y sin los signos', async () => {
  const r = await convertir(SALIDA);
  assert.equal(r.formulas, 2);
  assert.ok(!r.visible.includes('$'));
  assert.ok(r.visible.includes('R_eq = 4 Ω'));
});

test('textoOriginal devuelve exactamente lo que escribió el programa', async () => {
  const r = await convertir(SALIDA);
  assert.equal(r.texto, SALIDA);
});

test('volver a convertir no cambia nada', async () => {
  const una = await convertir(SALIDA, 1);
  const dos = await convertir(SALIDA, 2);
  assert.equal(dos.html, una.html);
});

test('la salida de error queda como texto', async () => {
  const r = await convertir('<span class="run-embed__stderr">error: $x$ indefinido\n</span>ok = $1$\n');
  assert.equal(r.formulas, 1);
  assert.equal(r.texto, 'error: $x$ indefinido\nok = $1$\n');
});

test('convierte dentro de un <pre> anidado, como el de la consola de Octave', async () => {
  const r = await convertir('<pre>vo = $\\dfrac{R_2}{R_1}(v_2-v_1)$\n</pre>');
  assert.equal(r.formulas, 1);
  assert.equal(r.texto, 'vo = $\\dfrac{R_2}{R_1}(v_2-v_1)$\n');
});

test('una salida sin signos $ queda igual', async () => {
  const r = await convertir('vx(0) = 9 V\n');
  assert.equal(r.formulas, 0);
  assert.equal(r.html, 'vx(0) = 9 V\n');
});

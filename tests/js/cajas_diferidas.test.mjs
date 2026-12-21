// Pruebas de las cajas que se cargan al abrirlas (docs/assets/js/cajas-diferidas.js) con el desarrollo de una
// respuesta: al traerlo, sus fórmulas se renderizan con el KaTeX de la página (docs/javascripts/katex.js).
//
// Corren en Chromium (Playwright) con el KaTeX de tools/node_modules, servidos desde un servidor local: sin red.
// Uso: make test-js (o node --test tests/js/*.test.mjs).

import assert from 'node:assert/strict';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { createRequire } from 'node:module';
import { after, before, test } from 'node:test';
import { fileURLToPath } from 'node:url';

const { chromium } = createRequire(new URL('../../tools/package.json', import.meta.url))('playwright');
const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css' };

function caja(titulo, href) {
  return `<details class="note"><summary>${titulo}</summary>
<p class="caja-diferida"><a href="${href}">Ver el desarrollo</a></p></details>`;
}

const PAGINA = `<!DOCTYPE html><html><head><meta charset="utf-8">
<script src="/tools/node_modules/katex/dist/katex.min.js"></script>
<script src="/tools/node_modules/katex/dist/contrib/auto-render.min.js"></script>
<script src="/docs/javascripts/katex.js"></script>
<script type="module" src="/docs/assets/js/cajas-diferidas.js"></script>
</head><body>
<p><span class="arithmatex">\\(a = b\\)</span></p>
${caja('Desarrollo del problema 3.1', '/cajas/desarrollo-problema-3-1.html')}
${caja('Desarrollo del problema 3.2', '/cajas/no-existe.html')}
</body></html>`;

const DESARROLLO = `<!DOCTYPE html>
<meta charset="utf-8">
<title>Desarrollo del problema 3.1</title>
<p><em>Planteo.</em> Por la ley de Ohm, <span class="arithmatex">\\(v = i\\,R\\)</span>:</p>
<div class="arithmatex">\\[v = 2 \\cdot 5 = 10\\ \\text{V}\\]</div>
`;

let server;
let browser;
let page;

before(async () => {
  server = http.createServer((req, res) => {
    const url = new URL(req.url, 'http://x').pathname;
    if (url === '/') return res.writeHead(200, { 'content-type': 'text/html' }).end(PAGINA);
    if (url === '/cajas/desarrollo-problema-3-1.html') {
      return res.writeHead(200, { 'content-type': 'text/html' }).end(DESARROLLO);
    }
    const file = path.join(repo, decodeURIComponent(url));
    if (!file.startsWith(repo) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
      return res.writeHead(404).end();
    }
    res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
    return fs.createReadStream(file).pipe(res);
  });
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  browser = await chromium.launch();
  page = await browser.newPage();
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  // La fórmula de la página ya está renderizada: KaTeX y katex.js cargaron.
  await page.waitForSelector('body > p .katex');
});

after(async () => {
  await browser?.close();
  server?.close();
});

test('al abrir el desarrollo se traen el texto y sus fórmulas, renderizadas', async () => {
  const details = page.locator('details').nth(0);
  await details.locator('summary').click();
  await page.waitForFunction(() => document.querySelectorAll('details')[0].dataset.cajaDiferida === 'lista');
  assert.equal(await details.locator('p.caja-diferida').count(), 0);
  assert.equal(await details.locator('.katex').count(), 2);
  assert.equal(await details.locator('.katex-display').count(), 1);
  // El texto fuente de las fórmulas ya no queda a la vista.
  assert.doesNotMatch(await details.innerText(), /\\\(|\\\[/);
  assert.match(await details.innerText(), /Planteo\. Por la ley de Ohm/);
});

test('si el desarrollo no llega, la caja lo dice y deja el enlace', async () => {
  const details = page.locator('details').nth(1);
  await details.locator('summary').click();
  const aviso = details.locator('p.caja-diferida');
  await page.waitForFunction(() =>
    document.querySelectorAll('details')[1].querySelector('p.caja-diferida')?.textContent.startsWith('No se pudo'),
  );
  assert.match(await aviso.innerText(), /^No se pudo cargar el desarrollo \(HTTP 404\)\. Ver el desarrollo$/);
  assert.equal(await aviso.locator('a').getAttribute('href'), '/cajas/no-existe.html');
});

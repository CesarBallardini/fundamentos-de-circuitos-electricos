// Pruebas de los botones que ocultan el índice del curso y el índice de la página (docs/assets/js/ocultar-indices.js
// y docs/assets/stylesheets/ocultar-indices.css), sobre una página con el marcado de Material for MkDocs.
//
// Corren en Chromium (Playwright), servidas desde un servidor local: sin red.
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
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };

function pagina(conIndice) {
  const indice = conIndice ? '<a class="md-nav__link" href="#a">Sección</a>' : '';
  return `<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="/docs/assets/stylesheets/ocultar-indices.css">
</head><body>
<header><nav class="md-header__inner">
<label class="md-header__button" for="__drawer">menú</label>
<div class="md-header__title">Título</div>
<form class="md-header__option">tema</form>
<label class="md-header__button" for="__search">buscar</label>
</nav></header>
<div class="md-sidebar md-sidebar--primary"><nav><a class="md-nav__link" href="/">Inicio</a></nav></div>
<div class="md-sidebar md-sidebar--secondary"><nav>${indice}</nav></div>
<script src="/docs/assets/js/ocultar-indices.js"></script>
</body></html>`;
}

let server;
let browser;
let contexto;
let base;

before(async () => {
  server = http.createServer((req, res) => {
    const url = new URL(req.url, 'http://x').pathname;
    if (url === '/' || url === '/sin-indice/') {
      return res.writeHead(200, { 'content-type': 'text/html' }).end(pagina(url === '/'));
    }
    const file = path.join(repo, decodeURIComponent(url));
    if (!file.startsWith(repo) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
      return res.writeHead(404).end();
    }
    res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
    return fs.createReadStream(file).pipe(res);
  });
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  base = `http://127.0.0.1:${server.address().port}`;
  browser = await chromium.launch();
});

after(async () => {
  await browser?.close();
  server?.close();
});

async function abrir(ancho, ruta = '/') {
  contexto = await browser.newContext({ viewport: { width: ancho, height: 768 } });
  const page = await contexto.newPage();
  await page.goto(base + ruta);
  return page;
}

const visible = (page, selector) => page.locator(selector).isVisible();

test('cada botón oculta y vuelve a mostrar su costado, y dice qué hará', async () => {
  const page = await abrir(1366);
  const curso = page.locator('.fce-ocultar-indice--izquierda');
  const pagina = page.locator('.fce-ocultar-indice--derecha');
  assert.equal(await curso.getAttribute('title'), 'Ocultar el índice del curso');
  assert.equal(await pagina.getAttribute('title'), 'Ocultar el índice de la página');
  assert.ok(await visible(page, '.md-sidebar--primary'));

  await curso.click();
  assert.equal(await visible(page, '.md-sidebar--primary'), false);
  assert.ok(await visible(page, '.md-sidebar--secondary'));
  assert.equal(await curso.getAttribute('title'), 'Mostrar el índice del curso');
  assert.equal(await curso.getAttribute('aria-pressed'), 'true');

  await pagina.click();
  assert.equal(await visible(page, '.md-sidebar--secondary'), false);
  await curso.click();
  assert.ok(await visible(page, '.md-sidebar--primary'));
  assert.equal(await curso.getAttribute('title'), 'Ocultar el índice del curso');
  await contexto.close();
});

test('la elección se mantiene en la página siguiente', async () => {
  const page = await abrir(1366);
  await page.locator('.fce-ocultar-indice--derecha').click();
  await page.goto(`${base}/`);
  assert.equal(await visible(page, '.md-sidebar--secondary'), false);
  assert.equal(await page.locator('.fce-ocultar-indice--derecha').getAttribute('title'), 'Mostrar el índice de la página');
  await contexto.close();
});

test('sin índice de la página no hay botón para él; en pantallas angostas no hay botones', async () => {
  let page = await abrir(1366, '/sin-indice/');
  assert.ok(await visible(page, '.fce-ocultar-indice--izquierda'));
  assert.equal(await visible(page, '.fce-ocultar-indice--derecha'), false);
  await contexto.close();

  page = await abrir(800);
  assert.equal(await visible(page, '.fce-ocultar-indice--izquierda'), false);
  assert.equal(await visible(page, '.fce-ocultar-indice--derecha'), false);
  await contexto.close();
});

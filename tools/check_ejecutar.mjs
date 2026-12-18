// Corre en un navegador real los bloques de Python y Octave de unas páginas del sitio, con sus propios botones
// «Ejecutar» (docs/assets/js/run-embed.js), y compara cada salida con la del mismo código corrido en la máquina.
//
// Uso: node tools/check_ejecutar.mjs <dir del sitio> <página> [<página> ...] [--solo-python | --solo-octave]
//   p. ej. node tools/check_ejecutar.mjs site respuestas/cap02-leyes-basicas/ apuntes/cap02-leyes-basicas/
//
// - El código que se corre localmente es el de la página (el texto del bloque), escrito en una carpeta temporal:
//   Python con `uv run --frozen python -I -X utf8`, Octave con octave-cli (del PATH o, en Windows, la instalación de
//   Chocolatey).
// - Las salidas se comparan exactas, salvo los fines de línea y los espacios al final de cada línea. La página muestra
//   con KaTeX las fórmulas que el programa escribe entre signos $: para comparar se toma el texto original, que KaTeX
//   guarda en cada fórmula (textoOriginal).
// - Python: los bloques corren de a uno en la misma página (Pyodide se carga una vez). Octave: cada bloque abre su
//   consola (un núcleo nuevo, unos 4 s) y la cierra al terminar.
// - Las cajas «Código del …» se cargan al abrirlas (docs/assets/js/cajas-diferidas.js): se abren todas antes de
//   buscar los bloques.
// - Necesita el sitio construido con Octave en el navegador (make docs) y Playwright (npm ci en tools/).
// Sale con 1 si algún bloque falla o difiere.

import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import http from 'node:http';
import os from 'node:os';
import path from 'node:path';
import { chromium } from 'playwright';

const args = process.argv.slice(2);
const soloPython = args.includes('--solo-python');
const soloOctave = args.includes('--solo-octave');
const [siteDir, ...pages] = args.filter((a) => !a.startsWith('--'));
if (!siteDir || !pages.length) {
  console.error('Uso: node tools/check_ejecutar.mjs <dir del sitio> <página> [<página> ...] [--solo-python | --solo-octave]');
  process.exit(2);
}
const languages = soloPython ? ['python'] : soloOctave ? ['octave'] : ['python', 'octave'];

// ---------------------------------------------------------------- servidor del sitio

const TYPES = {
  '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.wasm': 'application/wasm', '.png': 'image/png', '.svg': 'image/svg+xml', '.ico': 'image/x-icon',
  '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.webmanifest': 'application/manifest+json',
};
const root = path.resolve(siteDir);
const server = http.createServer((req, res) => {
  let file = path.join(root, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (file.startsWith(root) && fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  if (!file.startsWith(root) || !fs.existsSync(file)) {
    res.writeHead(404).end();
    return;
  }
  res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});
await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
const base = `http://127.0.0.1:${server.address().port}/`;

// ---------------------------------------------------------------- corridas locales

function octaveCli() {
  const names = process.platform === 'win32' ? ['octave-cli.exe'] : ['octave-cli'];
  for (const dir of (process.env.PATH || '').split(path.delimiter)) {
    for (const n of names) if (dir && fs.existsSync(path.join(dir, n))) return path.join(dir, n);
  }
  if (process.platform === 'win32') {
    const top = 'C:\\Program Files\\GNU Octave';
    const found = fs.existsSync(top) ? fs.readdirSync(top).filter((d) => d.startsWith('Octave-')).sort() : [];
    if (found.length) return path.join(top, found.at(-1), 'mingw64', 'bin', 'octave-cli.exe');
  }
  throw new Error('No se encontró octave-cli');
}

const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'check-ejecutar-'));
function runLocal(language, filename, code) {
  const file = path.join(tmp, filename);
  fs.writeFileSync(file, `${code}\n`);
  if (language === 'python') {
    return execFileSync('uv', ['run', '--frozen', 'python', '-I', '-X', 'utf8', file], { encoding: 'utf8' });
  }
  const name = filename.replace(/\.m$/, '');
  const dir = tmp.replace(/\\/g, '/');
  return execFileSync(octaveCli(), ['--no-gui', '--quiet', '--no-init-file', '--eval', `cd('${dir}'); ${name}`], { encoding: 'utf8' });
}

// ---------------------------------------------------------------- corridas en el navegador

// Texto que escribió el programa: cada fórmula de KaTeX vuelve a ser `$fuente$`. Se instala en cada página y en cada
// consola (addInitScript, más abajo) como window.textoOriginal.
function instalarTextoOriginal() {
  window.textoOriginal = (o) => {
    const c = o.cloneNode(true);
    for (const k of c.querySelectorAll('.katex')) k.replaceWith(`$${k.querySelector('annotation').textContent}$`);
    return c.textContent;
  };
}

async function runPython(page, root) {
  await root.evaluate((r) => r.querySelector('.run-embed__run').click());
  await root.locator('.spice-status[data-state="ok"], .spice-status[data-state="error"]').waitFor({ state: 'attached', timeout: 180000 });
  return {
    state: await root.locator('.spice-status').getAttribute('data-state'),
    out: await root.locator('.run-embed__output').evaluate((o) => window.textoOriginal(o)),
  };
}

// Terminado: la consola tiene salida y no cambió durante 1 s (la barra de la consola, angosta dentro del iframe, no
// muestra el estado del núcleo).
async function runOctave(page, root) {
  await root.evaluate((r) => r.querySelector('.run-embed__run').click());
  const frame = await (await root.locator('iframe').elementHandle({ timeout: 30000 })).contentFrame();
  const t0 = Date.now();
  let prev = null;
  let quietSince = 0;
  let result = { state: 'timeout', out: '' };
  while (Date.now() - t0 < 180000) {
    const s = await frame
      .evaluate(() => {
        const outs = [...document.querySelectorAll('.jp-CodeConsole-content .jp-OutputArea-output')];
        return {
          text: outs.map(window.textoOriginal).join(''),
          stderr: outs.some((o) => o.matches('[data-mime-type="application/vnd.jupyter.stderr"]') || o.querySelector('[data-mime-type="application/vnd.jupyter.stderr"]')),
        };
      })
      .catch(() => null);
    if (!s || !s.text || s.text !== prev) quietSince = Date.now();
    else if (Date.now() - quietSince >= 1000) {
      result = { state: s.stderr ? 'error' : 'ok', out: s.text };
      break;
    }
    prev = s && s.text;
    await page.waitForTimeout(250);
  }
  await root.evaluate((r) => [...r.querySelectorAll('button')].find((b) => b.textContent === 'Cerrar consola').click());
  return result;
}

// ---------------------------------------------------------------- recorrido

const norm = (s) => s.replace(/\r\n/g, '\n').replace(/[ \t]+$/gm, '').replace(/\n+$/, '');
const browser = await chromium.launch();
const context = await browser.newContext();
await context.addInitScript(instalarTextoOriginal);
let total = 0;
const failed = [];
try {
  for (const url of pages) {
    const page = await context.newPage();
    page.on('pageerror', (e) => console.log(`  excepción en ${url}: ${e.message}`));
    await page.goto(base + url, { waitUntil: 'load' });
    await page.evaluate(() => {
      for (const marcador of document.querySelectorAll('details > p.caja-diferida')) marcador.parentElement.open = true;
    });
    await page.waitForFunction(() => !document.querySelector('details > p.caja-diferida'), null, { timeout: 120000 });
    for (const language of languages) {
      const roots = page.locator(`[data-run-embed="${language}"]`);
      const n = await roots.count();
      for (let i = 0; i < n; i += 1) {
        const root = roots.nth(i);
        const { filename, code } = await root.evaluate((r) => {
          const block = r.previousElementSibling;
          return { filename: block.querySelector('span.filename').textContent.trim(), code: block.querySelector('code').textContent.replace(/\n$/, '') };
        });
        const t0 = Date.now();
        const got = language === 'python' ? await runPython(page, root) : await runOctave(page, root);
        const ms = Date.now() - t0;
        let local;
        try {
          local = runLocal(language, filename, code);
        } catch (e) {
          local = `(falló localmente: ${e.message})`;
        }
        const ok = got.state === 'ok' && norm(got.out) === norm(local);
        total += 1;
        console.log(`${ok ? 'ok   ' : 'FALLA'} ${url} ${filename} (${got.state}, ${(ms / 1000).toFixed(1)} s)`);
        if (!ok) {
          failed.push(`${url} ${filename}`);
          console.log(`  navegador:\n${got.out}\n  local:\n${local}`);
        }
      }
    }
    await page.close();
  }
} finally {
  await browser.close();
  server.close();
  fs.rmSync(tmp, { recursive: true, force: true });
}
console.log(`\n${total} bloques, ${total - failed.length} idénticos a la corrida local${failed.length ? `, fallan: ${failed.join(', ')}` : ''}`);
if (!total) console.log('Ningún bloque de Python ni de Octave en esas páginas.');
process.exit(failed.length || !total ? 1 : 0);

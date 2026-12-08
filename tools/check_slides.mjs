// Verifica las diapositivas HTML (slides/_site) en un navegador real, en tres tamaños de pantalla.
//
// Uso (dentro de la imagen fundamentos/playwright, con el sitio montado en /site y la salida en /out):
//   node check_slides.mjs /site /out [--cada-diapositiva] [mazo.html ...]
//
// --cada-diapositiva guarda además una captura de cada diapositiva en tableta y portátil (/out/<mazo>-<tamaño>-NN.png)
// y una por pantalla en el teléfono (/out/<mazo>-telefono-NNN.png).
//
// Por cada mazo y tamaño: sin errores de consola ni pedidos fallidos, reveal.js inicializado, las fórmulas
// renderizadas por KaTeX y sin errores de KaTeX, notas del presentador presentes, y en el teléfono la vista de
// desplazamiento activa. En el portátil, además, la extensión de las notas: 20 a 60 palabras en las diapositivas de
// título de sección y 60 a 200 en las demás (la portada no lleva notas). Guarda capturas en /out/<mazo>-<tamaño>.png. Sale con 1 si algo falla.

import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { chromium } from 'playwright';

const args = process.argv.slice(2);
const everySlide = args.includes('--cada-diapositiva');
const [siteDir, outDir, ...only] = args.filter((a) => !a.startsWith('--'));
if (!siteDir || !outDir) {
  console.error('Uso: node check_slides.mjs <dir del sitio> <dir de capturas> [--cada-diapositiva] [mazo.html ...]');
  process.exit(2);
}

const VIEWPORTS = {
  telefono: { width: 390, height: 844, isMobile: true, hasTouch: true, deviceScaleFactor: 2 },
  tableta: { width: 820, height: 1180, isMobile: true, hasTouch: true, deviceScaleFactor: 2 },
  portatil: { width: 1366, height: 768, isMobile: false, hasTouch: false, deviceScaleFactor: 1 },
};
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png',
  '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.json': 'application/json' };

const root = path.resolve(siteDir);
const server = http.createServer((req, res) => {
  const file = path.join(root, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
    res.writeHead(404).end();
    return;
  }
  res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});
await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
const base = `http://127.0.0.1:${server.address().port}/`;

const decks = only.length ? only : fs.readdirSync(root).filter((f) => /^(cap|ap)\w*.*\.html$/.test(f)).sort();
fs.mkdirSync(outDir, { recursive: true });
const browser = await chromium.launch();
let failures = 0;

// Un pedido a un servidor externo (el CDN de KaTeX) puede fallar por la red y no por el mazo: esa verificación se
// repite, hasta INTENTOS veces en total, antes de darla por fallida.
const INTENTOS = 3;

async function revisar(deck, size, viewport) {
  const context = await browser.newContext({ viewport: { width: viewport.width, height: viewport.height }, ...viewport });
  const page = await context.newPage();
  const problems = [];
  let red = false;
  page.on('console', (m) => m.type() === 'error' && problems.push(`consola: ${m.text()}`));
  page.on('pageerror', (e) => problems.push(`excepción: ${e.message}`));
  page.on('requestfailed', (req) => {
    problems.push(`pedido fallido: ${req.url()}`);
    if (!req.url().startsWith(base)) red = true;
  });
  page.on('response', (r) => r.status() >= 400 && problems.push(`HTTP ${r.status()}: ${r.url()}`));
  await page.goto(base + deck, { waitUntil: 'networkidle' });
  await page.waitForFunction(() => window.Reveal && window.Reveal.isReady(), null, { timeout: 15000 });
  await page.waitForTimeout(500);
  // En la vista de desplazamiento (teléfono) reveal.js carga las imágenes al acercarse a la pantalla: se recorre la
  // página entera antes de verificar, y se vuelve al principio para la captura.
  if (await page.evaluate(() => window.Reveal.isScrollView && window.Reveal.isScrollView())) {
    // El contenedor que se desplaza es .reveal-viewport, no la ventana.
    const desplazar = (top) => {
      const el = document.querySelector('.reveal-viewport') || document.scrollingElement;
      if (top === null) return el.scrollHeight;
      el.scrollTop = top;
      return el.scrollHeight;
    };
    const alto = await page.evaluate(desplazar, null);
    for (let y = 0; y < alto; y += viewport.height / 2) {
      await page.evaluate(desplazar, y);
      await page.waitForTimeout(80);
    }
    await page.waitForLoadState('networkidle');
    await page.evaluate(desplazar, 0);
    await page.waitForTimeout(300);
  } else {
    // En tableta y portátil reveal.js carga las imágenes de las diapositivas cercanas a la actual: se pasa por todas
    // antes de verificar, para que una imagen sin cargar no cuente como rota.
    const total = await page.evaluate(() => window.Reveal.getTotalSlides());
    for (let k = 0; k < total; k += 1) {
      await page.evaluate((i) => {
        const { h, v } = window.Reveal.getIndices(window.Reveal.getSlides()[i]);
        window.Reveal.slide(h, v);
      }, k);
    }
    await page.waitForLoadState('networkidle');
    // Con las imágenes ya cargadas, se mide hasta dónde llega el contenido de cada diapositiva, en unidades de la
    // diapositiva (1280×720): lo que pasa del borde superior del pie de página se mete en él.
    for (let k = 0; k < total; k += 1) {
      const medida = await page.evaluate((i) => {
        const slide = window.Reveal.getSlides()[i];
        const { h, v } = window.Reveal.getIndices(slide);
        window.Reveal.slide(h, v);
        const escala = window.Reveal.getScale();
        const caja = document.querySelector('.reveal .slides').getBoundingClientRect();
        const arriba = caja.top;
        let fondo = 0;
        let derecha = 0;
        for (const el of slide.querySelectorAll('*')) {
          // La copia MathML de KaTeX está oculta (recortada a 1 px), pero sus hijos informan cajas enormes.
          if (el.closest('aside.notes, .katex-mathml') || ['STYLE', 'SCRIPT'].includes(el.tagName)) continue;
          // Las llaves y flechas estirables de KaTeX son un SVG muy ancho que su contenedor recorta.
          if (el instanceof SVGElement && el.closest('.katex')) continue;
          const r = el.getBoundingClientRect();
          if (r.height > 0) fondo = Math.max(fondo, (r.bottom - arriba) / escala);
          if (r.width > 0) derecha = Math.max(derecha, (r.right - caja.left) / escala);
        }
        const titulo = slide.querySelector('h1, h2');
        const pie = document.querySelector('.reveal .footer');
        // En la tableta vertical sobra pantalla debajo de la diapositiva: el límite es el pie, donde esté.
        const limite = pie && pie.textContent.trim() ? (pie.getBoundingClientRect().top - arriba) / escala : window.Reveal.getConfig().height;
        const ancho = window.Reveal.getConfig().width;
        return { fondo, limite, derecha, ancho, titulo: titulo ? titulo.textContent.trim() : '' };
      }, k);
      if (medida.derecha > medida.ancho + 1) {
        problems.push(`el contenido llega a ${Math.round(medida.derecha)} de ${medida.ancho} de ancho (queda cortado) en la diapositiva ${k + 1} «${medida.titulo}»`);
      }
      if (medida.fondo > medida.limite + 1) {
        problems.push(`el contenido llega a ${Math.round(medida.fondo)} y el pie empieza en ${Math.round(medida.limite)} en la diapositiva ${k + 1} «${medida.titulo}»`);
      }
    }
    await page.evaluate(() => window.Reveal.slide(0, 0));
    await page.waitForTimeout(300);
  }
  const info = await page.evaluate(() => ({
    slides: window.Reveal.getTotalSlides(),
    scroll: typeof window.Reveal.isScrollView === 'function' && window.Reveal.isScrollView(),
    mathSource: document.querySelectorAll('span.math').length,
    katex: document.querySelectorAll('.katex').length,
    katexErrors: document.querySelectorAll('.katex-error').length,
    notes: document.querySelectorAll('aside.notes').length,
    brokenImages: [...document.images].filter((i) => i.complete && i.naturalWidth === 0).map((i) => i.src || i.dataset.src || '(sin src)'),
  }));
  if (info.mathSource && info.katex < info.mathSource) problems.push(`KaTeX: ${info.katex} de ${info.mathSource} fórmulas`);
  if (info.katexErrors) problems.push(`KaTeX: ${info.katexErrors} fórmulas con error`);
  if (!info.notes) problems.push('sin notas del presentador');
  if (size === 'telefono' && !info.scroll) problems.push('la vista de desplazamiento no se activó en el teléfono');
  if (size !== 'telefono' && info.scroll) problems.push('vista de desplazamiento activa fuera del teléfono');
  for (const src of info.brokenImages) problems.push(`imagen rota: ${src}`);
  if (size === 'portatil') {
    const notas = await page.evaluate(() =>
      window.Reveal.getSlides().map((slide, k) => {
        const aside = slide.querySelector('aside.notes');
        const titulo = slide.querySelector('h1, h2');
        return {
          numero: k + 1,
          titulo: titulo ? titulo.textContent.trim() : '',
          portada: slide.id === 'title-slide',
          seccion: Boolean(slide.querySelector('h1')) && slide.id !== 'title-slide',
          // Quarto agrega un <style> dentro de cada aside.notes: se cuentan sólo las palabras de la nota.
          palabras: aside ? [...aside.children].filter((e) => e.tagName !== 'STYLE').map((e) => e.textContent).join(' ').trim().split(/\s+/).filter(Boolean).length : 0,
        };
      }),
    );
    for (const n of notas) {
      if (n.portada) continue;
      const [min, max] = n.seccion ? [20, 60] : [60, 200];
      if (n.palabras < min || n.palabras > max) {
        problems.push(`notas de ${n.palabras} palabras (se piden ${min} a ${max}) en la diapositiva ${n.numero} «${n.titulo}»`);
      }
    }
  }
  if (everySlide && !info.scroll) {
    // Tableta y portátil: una captura por diapositiva.
    for (let k = 0; k < info.slides; k += 1) {
      await page.evaluate((i) => {
        const { h, v } = window.Reveal.getIndices(window.Reveal.getSlides()[i]);
        window.Reveal.slide(h, v);
      }, k);
      await page.waitForTimeout(150);
      const nombre = `${path.basename(deck, '.html')}-${size}-${String(k + 1).padStart(2, '0')}.png`;
      await page.screenshot({ path: path.join(outDir, nombre) });
    }
    await page.evaluate(() => window.Reveal.slide(0, 0));
  } else if (everySlide) {
    // Teléfono (vista de desplazamiento): una captura por pantalla, bajando por .reveal-viewport. Una captura de
    // página completa no sirve, porque la ventana no se desplaza: sólo mostraría la portada.
    const desplazar = (top) => {
      const el = document.querySelector('.reveal-viewport') || document.scrollingElement;
      el.scrollTop = top;
      return el.scrollHeight;
    };
    const alto = await page.evaluate(desplazar, 0);
    for (let y = 0, k = 1; y < alto; y += viewport.height, k += 1) {
      await page.evaluate(desplazar, y);
      await page.waitForTimeout(150);
      const nombre = `${path.basename(deck, '.html')}-${size}-${String(k).padStart(3, '0')}.png`;
      await page.screenshot({ path: path.join(outDir, nombre) });
    }
    await page.evaluate(desplazar, 0);
  }
  const shot = path.join(outDir, `${path.basename(deck, '.html')}-${size}.png`);
  await page.screenshot({ path: shot });
  await context.close();
  return { problems, info, red };
}

for (const deck of decks) {
  for (const [size, viewport] of Object.entries(VIEWPORTS)) {
    let resultado = await revisar(deck, size, viewport);
    for (let intento = 2; resultado.red && intento <= INTENTOS; intento += 1) {
      console.log(`      ${deck} [${size}]: falló un pedido externo; intento ${intento} de ${INTENTOS}`);
      resultado = await revisar(deck, size, viewport);
    }
    const { problems, info } = resultado;
    const status = problems.length ? 'FALLA' : 'ok';
    console.log(`${status.padEnd(5)} ${deck} [${size}] ${info.slides} diapositivas, ${info.katex} fórmulas, ${info.notes} notas`);
    for (const p of problems) console.log(`      ${p}`);
    failures += problems.length ? 1 : 0;
  }
}

await browser.close();
server.close();
process.exit(failures ? 1 : 0);

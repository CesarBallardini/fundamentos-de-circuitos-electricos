// Ejecutar en el navegador los bloques de Python y Octave de Material for MkDocs.
//
// Busca los bloques con título de archivo (```python title="problema_2_1.py"
// y ```matlab title="problema_2_1.m", que pymdownx.highlight renderiza como
// <div class="highlight"><span class="filename">…</span><pre><code>…) y les
// agrega debajo una barra con «Ejecutar», «Editar» y «Restaurar original»:
//
// - .py: corre el archivo con Pyodide (CPython en WebAssembly) en un Web
//   Worker, como __main__, y muestra stdout y stderr. Pyodide se descarga al
//   primer «Ejecutar» y se comparte entre todos los bloques de la página; NumPy
//   y SciPy se bajan sólo si el código los importa.
// - .m: abre debajo una consola de JupyterLite con GNU Octave en WebAssembly
//   (xeus-octave), que escribe el archivo en su carpeta temporal y llama a la
//   función. La consola queda abierta para seguir escribiendo órdenes. El sitio
//   de JupyterLite está en <sitio>/octave/ (coursetools.construir_octave_lite y
//   coursetools.hooks.octave_lite).
//
// «Editar» cambia el bloque resaltado por un editor; «Ejecutar» corre lo que
// muestra el editor (Ctrl+Enter también).
//
// Se carga como módulo ES (extra_javascript con type: module); funciona con
// navigation.instant (document$) y con cargas normales. Las URL propias se
// resuelven respecto de este archivo (import.meta.url).

// Pyodide con versión fija, desde jsDelivr (como KaTeX). Para alojarlo en el
// sitio, apuntar esta URL a la carpeta copiada (con la barra final).
const PYODIDE_VERSION = '314.0.6';
const PYODIDE_INDEX = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

// Sitio de JupyterLite con el núcleo xeus-octave, en <sitio>/octave/.
const LITE_ROOT = new URL('../../octave/', import.meta.url);

// Lo que baja la primera vez (medido en el sitio publicado, con la compresión de
// GitHub Pages, diciembre de 2026): Python 6 MB, más 3 MB con NumPy y 17 MB con
// NumPy y SciPy; Octave 74 MB. Después queda en la caché del navegador.
const LOADING_PYTHON = 'Cargando Python (unos 6 MB la primera vez)…';
const LOADING_OCTAVE = 'Cargando Octave (unos 75 MB la primera vez)…';

function packagesStatus(text) {
  const size = /scipy/i.test(text) ? ' (unos 17 MB la primera vez)' : /numpy/i.test(text) ? ' (unos 3 MB la primera vez)' : '';
  if (/^Loading /.test(text)) return `${text.replace(/^Loading /, 'Cargando ').replace(/\.*$/, '')}${size}…`;
  return text.replace(/^Loaded /, 'Cargado ');
}

// ---------------------------------------------------------------- utilidades

function el(tag, attrs = {}, children = []) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === null || v === undefined || v === false) continue;
    if (k === 'class') node.className = v;
    else if (k === 'text') node.textContent = v;
    else node.setAttribute(k, v === true ? '' : v);
  }
  for (const c of [].concat(children)) {
    if (c !== null && c !== undefined) node.append(c);
  }
  return node;
}

function seconds(ms) {
  return `${(ms / 1000).toLocaleString('es', { maximumFractionDigits: 1, minimumFractionDigits: 1 })} s`;
}

// ---------------------------------------------------------------- cliente de Pyodide

class PyClient {
  constructor() {
    this.worker = null;
    this.nextId = 1;
    this.handlers = new Map();
    this.queue = Promise.resolve();
  }

  start() {
    const url = new URL('./run-embed/py-worker.js', import.meta.url);
    url.searchParams.set('index', PYODIDE_INDEX);
    this.worker = new Worker(url, { type: 'module' });
    this.worker.addEventListener('message', (ev) => {
      const data = ev.data || {};
      const h = this.handlers.get(data.id);
      if (!h) return;
      if (data.type === 'status') h.onStatus(data.phase, data.text);
      else if (data.type === 'stream') h.onStream(data.stream, data.text);
      else if (data.type === 'done') {
        this.handlers.delete(data.id);
        h.resolve({ ok: data.ok, elapsedMs: data.elapsedMs });
      }
    });
    this.worker.addEventListener('error', (ev) => {
      const message = `No se pudo iniciar el worker de Python: ${ev.message || 'error desconocido'}`;
      this.stop(message);
    });
  }

  /** Corre un archivo; las corridas se atienden de a una (un solo intérprete). */
  run(code, filename, onStatus, onStream) {
    const job = this.queue.then(
      () =>
        new Promise((resolve) => {
          if (!this.worker) this.start();
          const id = this.nextId;
          this.nextId += 1;
          this.handlers.set(id, { resolve, onStatus, onStream });
          this.worker.postMessage({ type: 'run', id, code, filename });
        }),
    );
    this.queue = job.catch(() => {});
    return job;
  }

  /** Termina el worker (Detener): la próxima corrida vuelve a cargar Python. */
  stop(message = 'Ejecución detenida; Python se vuelve a cargar en la próxima corrida.') {
    if (this.worker) this.worker.terminate();
    this.worker = null;
    for (const h of this.handlers.values()) {
      h.onStream('stderr', `${message}\n`);
      h.resolve({ ok: false, elapsedMs: 0, stopped: true });
    }
    this.handlers.clear();
  }
}

let pyClient = null;
function getPyClient() {
  if (!pyClient) pyClient = new PyClient();
  return pyClient;
}

// ---------------------------------------------------------------- bloque con editor

// Lo común a los dos lenguajes: el editor, los botones y la píldora de estado.
// Cada subclase agrega sus botones (extraButtons), su zona de salida (outputArea)
// y run().
class Runner {
  constructor(block, filename, idleText) {
    this.block = block;
    this.filename = filename;
    this.idleText = idleText;
    this.original = block.querySelector('code').textContent.replace(/\n$/, '');
    this.build();
    block.after(this.root);
  }

  build() {
    this.editor = el('textarea', {
      class: 'spice-editor run-embed__editor',
      spellcheck: 'false',
      autocapitalize: 'off',
      autocomplete: 'off',
      wrap: 'off',
      'aria-label': `Código de ${this.filename} (editable)`,
      rows: String(Math.min(30, Math.max(6, this.original.split('\n').length + 1))),
      hidden: true,
    });
    this.editor.value = this.original;
    this.editor.addEventListener('keydown', (ev) => {
      if ((ev.ctrlKey || ev.metaKey) && ev.key === 'Enter') {
        ev.preventDefault();
        this.run();
      }
    });
    this.runBtn = el('button', { type: 'button', class: 'md-button md-button--primary run-embed__run', text: 'Ejecutar' });
    this.editBtn = el('button', { type: 'button', class: 'md-button spice-reset run-embed__edit', text: 'Editar' });
    this.resetBtn = el('button', { type: 'button', class: 'md-button spice-reset', text: 'Restaurar original', hidden: true });
    this.status = el('span', { class: 'spice-status', 'data-state': 'idle', role: 'status', text: this.idleText });
    this.runBtn.addEventListener('click', () => this.run());
    this.editBtn.addEventListener('click', () => this.toggleEditor());
    this.resetBtn.addEventListener('click', () => {
      this.editor.value = this.original;
      this.editor.focus();
    });
    this.root = el('div', { class: 'spice-embed run-embed', 'data-run-embed': this.language }, [
      this.editor,
      el('div', { class: 'spice-embed__toolbar' }, [this.runBtn, this.editBtn, this.resetBtn, ...this.extraButtons(), this.status]),
      this.outputArea(),
    ]);
  }

  /** El código a correr: el del editor si está abierto, si no el original. */
  code() {
    return this.editor.hidden ? this.original : this.editor.value;
  }

  toggleEditor() {
    const editing = this.editor.hidden;
    this.editor.hidden = !editing;
    this.block.hidden = editing;
    this.resetBtn.hidden = !editing;
    this.editBtn.textContent = editing ? 'Ver resaltado' : 'Editar';
    if (editing) this.editor.focus();
  }

  setStatus(state, text) {
    this.status.dataset.state = state;
    this.status.textContent = text;
  }
}

// ---------------------------------------------------------------- fórmulas en la salida

// Los programas escriben las funciones del tiempo en LaTeX entre signos $ (las mismas cadenas que usan las páginas de
// respuestas). La salida las muestra con KaTeX, que el sitio ya carga (mkdocs.yml). Repetir la llamada no cambia
// nada: lo ya convertido no conserva los signos $. Se exporta para tests/js/run_embed.test.mjs. `node` puede ser
// del documento de la consola de Octave, que escribe la salida dentro de un <pre>: por eso ignoredTags no lo
// incluye, como hace KaTeX por omisión.
export function renderMath(node) {
  if (typeof window.renderMathInElement !== 'function' || !node.textContent.includes('$')) return;
  window.renderMathInElement(node, {
    delimiters: [{ left: '$', right: '$', display: false }],
    ignoredTags: ['script', 'noscript', 'style', 'textarea', 'code', 'option'],
    ignoredClasses: ['run-embed__stderr'],
    throwOnError: false,
  });
}

// ---------------------------------------------------------------- bloque de Python

class PythonRunner extends Runner {
  constructor(block, filename) {
    super(block, filename, 'Python en el navegador');
  }

  get language() {
    return 'python';
  }

  extraButtons() {
    this.stopBtn = el('button', { type: 'button', class: 'md-button spice-reset', text: 'Detener', hidden: true });
    this.stopBtn.addEventListener('click', () => getPyClient().stop());
    return [this.stopBtn];
  }

  outputArea() {
    this.output = el('pre', { class: 'run-embed__output', hidden: true, 'aria-live': 'polite' });
    return this.output;
  }

  async run() {
    if (this.runBtn.disabled) return;
    this.runBtn.disabled = true;
    this.stopBtn.hidden = false;
    this.output.hidden = false;
    this.output.replaceChildren();
    this.setStatus('running', LOADING_PYTHON);
    const result = await getPyClient().run(
      this.code(),
      this.filename,
      (phase, text) => {
        if (phase === 'packages') this.setStatus('running', packagesStatus(text));
        else if (phase === 'engine') this.setStatus('running', LOADING_PYTHON);
        else this.setStatus('running', text);
      },
      (stream, text) => {
        if (stream === 'stderr') this.output.append(el('span', { class: 'run-embed__stderr', text }));
        else this.output.append(text);
      },
    );
    this.runBtn.disabled = false;
    this.stopBtn.hidden = true;
    renderMath(this.output);
    if (!this.output.textContent) this.output.append(el('span', { class: 'run-embed__hint', text: '(sin salida)' }));
    if (result.ok) this.setStatus('ok', `Correcto · ${seconds(result.elapsedMs)}`);
    else this.setStatus('error', result.stopped ? 'Detenido' : `Error · ${seconds(result.elapsedMs)}`);
  }
}

// ---------------------------------------------------------------- bloque de Octave

// ¿Está el sitio de Octave? (Falta en una copia local sin make octave-lite.)
let litePromise = null;
function liteAvailable() {
  if (!litePromise) {
    litePromise = fetch(new URL('repl/index.html', LITE_ROOT), { method: 'HEAD' })
      .then((r) => r.ok)
      .catch(() => false);
  }
  return litePromise;
}

// Orden de Octave que escribe el archivo en la carpeta temporal del núcleo y
// llama a la función: así corre el texto del editor, no una copia guardada.
// En una cadena entre comillas dobles, Octave interpreta \\, \" y \n.
//
// Los avisos de matriz singular quedan encendidos, como en la máquina: el
// Octave de tools/octave-lite está compilado con todo LAPACK en -O1, porque
// flang 20.1.7 compila mal DZSUM1 e IZMAX1 con -O2 y -O3 y con ellas rcond de
// toda matriz compleja de 2×2 o más daba basura (tools/RESPUESTAS.md).
function octaveCommand(name, source) {
  const text = source.replace(/\\/g, '\\\\').replace(/"/g, '\\"').replace(/\r?\n/g, '\\n');
  return `cd(tempdir); fid = fopen('${name}.m', 'w'); fputs(fid, "${text}\\n"); fclose(fid); clear ${name}; ${name}`;
}

// La hoja de estilos de KaTeX de la página, también en el documento de la consola.
function shareKatexStyles(doc) {
  if (doc.querySelector('link[data-run-embed-katex]')) return;
  const link = document.querySelector('link[rel="stylesheet"][href*="katex"]');
  if (link) doc.head.append(el('link', { rel: 'stylesheet', href: link.href, 'data-run-embed-katex': '' }));
}

class OctaveRunner extends Runner {
  constructor(block, filename) {
    super(block, filename, 'Octave en el navegador');
    this.name = filename.replace(/\.m$/, '');
  }

  get language() {
    return 'octave';
  }

  extraButtons() {
    this.closeBtn = el('button', { type: 'button', class: 'md-button spice-reset', text: 'Cerrar consola', hidden: true });
    this.closeBtn.addEventListener('click', () => this.closeConsole());
    return [this.closeBtn];
  }

  outputArea() {
    this.frameBox = el('div', { class: 'run-embed__frame', hidden: true });
    return this.frameBox;
  }

  // Cada «Ejecutar» abre una consola nueva (un núcleo nuevo) con el código actual.
  async run() {
    if (this.runBtn.disabled) return;
    this.runBtn.disabled = true;
    this.setStatus('running', LOADING_OCTAVE);
    if (!(await liteAvailable())) {
      this.runBtn.disabled = false;
      this.setStatus('error', 'Octave en el navegador no está disponible en esta copia del sitio');
      return;
    }
    const url = new URL('repl/index.html', LITE_ROOT);
    url.searchParams.set('kernel', 'xoctave');
    url.searchParams.set('toolbar', '1');
    url.searchParams.set('showBanner', '0');
    url.searchParams.set('hideCodeInput', '1');
    url.searchParams.set('code', octaveCommand(this.name, this.code()));
    this.frame = el('iframe', {
      class: 'run-embed__iframe',
      src: url.href,
      title: `Consola de Octave con ${this.filename}`,
      loading: 'eager',
    });
    this.frameBox.replaceChildren(this.frame);
    this.frameBox.hidden = false;
    this.closeBtn.hidden = false;
    this.watchOutput(performance.now());
  }

  // La consola es del mismo origen: se mira su DOM para saber cuándo aparece la
  // primera salida (o un error) y mostrarlo en la píldora de estado. Mientras la
  // consola está abierta, las fórmulas de cada salida se convierten cuando el
  // texto deja de cambiar (la salida llega por partes, y una parte puede cortar
  // una fórmula).
  watchOutput(t0) {
    clearInterval(this.timer);
    let reported = false;
    let previous = '';
    this.timer = setInterval(() => {
      const doc = this.frame && this.frame.contentDocument;
      const outs = doc ? [...doc.querySelectorAll('.jp-OutputArea-output')] : [];
      if (!outs.length) return;
      const stderr = '[data-mime-type="application/vnd.jupyter.stderr"]';
      const isError = (out) => out.matches(stderr) || out.querySelector(stderr);
      if (!reported) {
        reported = true;
        this.runBtn.disabled = false;
        const failed = isError(outs[0]);
        this.setStatus(failed ? 'error' : 'ok', `${failed ? 'Error' : 'Correcto'} · ${seconds(performance.now() - t0)}`);
      }
      const text = outs.map((out) => out.textContent).join('');
      if (text === previous) {
        shareKatexStyles(doc);
        for (const out of outs) if (!isError(out)) renderMath(out);
      }
      previous = text;
    }, 250);
  }

  closeConsole() {
    clearInterval(this.timer);
    this.frame = null;
    this.frameBox.replaceChildren();
    this.frameBox.hidden = true;
    this.closeBtn.hidden = true;
    this.runBtn.disabled = false;
    this.setStatus('idle', this.idleText);
  }
}

// ---------------------------------------------------------------- inicialización

export function initRunEmbeds(root = document) {
  for (const label of root.querySelectorAll('div.highlight > span.filename')) {
    const block = label.parentElement;
    if (block.dataset.runEmbed === 'done') continue;
    const filename = label.textContent.trim();
    const Kind = filename.endsWith('.py') ? PythonRunner : filename.endsWith('.m') ? OctaveRunner : null;
    if (!Kind) continue;
    block.dataset.runEmbed = 'done';
    // eslint-disable-next-line no-new
    new Kind(block, filename);
  }
}

function boot() {
  initRunEmbeds(document);
  const doc$ = window.document$;
  if (doc$ && typeof doc$.subscribe === 'function' && !window.__runEmbedSubscribed) {
    window.__runEmbedSubscribed = true;
    doc$.subscribe(() => initRunEmbeds(document));
  }
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', boot, { once: true });
} else {
  boot();
}

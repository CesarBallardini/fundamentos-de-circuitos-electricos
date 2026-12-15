// Worker de Pyodide para run-embed.js: corre un archivo .py como __main__.
//
// - Es un worker de módulo; la URL de Pyodide llega en el parámetro ?index= de
//   la URL del worker (la fija run-embed.js).
// - Pyodide se carga al primer mensaje 'run', no al crear el worker.
// - Antes de cada corrida carga los paquetes que el código importa (NumPy,
//   SciPy…) con loadPackagesFromImports; los ya cargados no se vuelven a bajar.
// - stdout y stderr se reenvían a medida que llegan.
//
// Mensajes recibidos: {type: 'run', id, code, filename}.
// Mensajes enviados: {type: 'status', id, phase, text}, {type: 'stream', id,
// stream: 'stdout'|'stderr', text}, {type: 'done', id, ok, elapsedMs}.

const INDEX_URL = new URL(self.location.href).searchParams.get('index');

let pyodidePromise = null;
let currentId = null;
const decoders = { stdout: new TextDecoder(), stderr: new TextDecoder() };

function post(message) {
  self.postMessage(message);
}

function streamWriter(stream) {
  return {
    write(buffer) {
      const text = decoders[stream].decode(buffer, { stream: true });
      if (text) post({ type: 'stream', id: currentId, stream, text });
      return buffer.length;
    },
  };
}

function loadEngine() {
  if (!pyodidePromise) {
    pyodidePromise = (async () => {
      const { loadPyodide } = await import(`${INDEX_URL}pyodide.mjs`);
      const pyodide = await loadPyodide({ indexURL: INDEX_URL });
      pyodide.setStdout(streamWriter('stdout'));
      pyodide.setStderr(streamWriter('stderr'));
      pyodide.runPython(RUNNER);
      return pyodide;
    })();
    pyodidePromise.catch(() => {
      pyodidePromise = null;
    });
  }
  return pyodidePromise;
}

// Corre el archivo como lo haría `python archivo.py`: espacio de nombres nuevo,
// __name__ == '__main__', sys.argv[0] con su ruta. El traceback de un error
// muestra sólo los marcos del archivo, no los de runpy ni los de este runner.
const RUNNER = `
import os, runpy, sys, traceback

def _run_embed(path):
    sys.argv = [path]
    try:
        runpy.run_path(path, run_name='__main__')
        return True
    except SystemExit as e:
        return e.code in (None, 0)
    except BaseException as e:
        te = traceback.TracebackException.from_exception(e)
        te.stack = traceback.StackSummary.from_list(
            [f for f in te.stack if f.filename == path])
        sys.stderr.write(''.join(te.format()))
        return False
    finally:
        sys.stdout.flush()
        sys.stderr.flush()
`;

self.addEventListener('message', async (event) => {
  const data = event.data || {};
  if (data.type !== 'run') return;
  currentId = data.id;
  const t0 = performance.now();
  let ok = false;
  try {
    post({ type: 'status', id: data.id, phase: 'engine', text: 'Cargando Python…' });
    const pyodide = await loadEngine();
    await pyodide.loadPackagesFromImports(data.code, {
      messageCallback: (msg) => post({ type: 'status', id: data.id, phase: 'packages', text: msg }),
      errorCallback: (msg) => post({ type: 'stream', id: data.id, stream: 'stderr', text: `${msg}\n` }),
    });
    post({ type: 'status', id: data.id, phase: 'running', text: 'Ejecutando…' });
    const dir = '/home/pyodide';
    const path = `${dir}/${data.filename || 'programa.py'}`;
    pyodide.FS.writeFile(path, data.code);
    pyodide.FS.chdir(dir);
    const run = pyodide.globals.get('_run_embed');
    try {
      ok = run(path);
    } finally {
      run.destroy();
    }
  } catch (e) {
    post({ type: 'stream', id: data.id, stream: 'stderr', text: `${e && e.message ? e.message : e}\n` });
  }
  post({ type: 'done', id: data.id, ok, elapsedMs: Math.round(performance.now() - t0) });
});

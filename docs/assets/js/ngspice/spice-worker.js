// Web Worker (módulo ES) que ejecuta ngspice compilado a WebAssembly.
//
// Se crea con: new Worker(new URL('./spice-worker.js', import.meta.url), { type: 'module' })
//
// Protocolo:
//   al arrancar, el worker carga el motor y publica {type: 'ready'} o
//   {type: 'init-error', error};
//   el hilo principal envía {id, netlist};
//   el worker responde {id, result}, donde result es el objeto que devuelve
//   NgspiceSession.run() (ver spice-core.js).
//
// ngspice se ejecuta de forma síncrona con el comando "run" (no hay pthreads
// en esta compilación, así que bg_run no existe). Mientras simula, el worker
// no atiende otros mensajes; el cliente impone el límite de tiempo.

import createNgspice from './ngspice.js';
import { NgspiceSession } from './spice-core.js';

let sessionPromise = null;

function getSession() {
  if (!sessionPromise) {
    sessionPromise = NgspiceSession.create(createNgspice, {
      // ngspice.wasm vive junto a este archivo, cualquiera sea la ruta del sitio.
      locateFile: (path) => new URL(path, import.meta.url).href,
    });
    // Si la carga falla se permite reintentar en la próxima solicitud.
    sessionPromise.catch(() => {
      sessionPromise = null;
    });
  }
  return sessionPromise;
}

function failure(message, logs = []) {
  return {
    ok: false,
    plot: '',
    analysis: null,
    vectors: [],
    logs,
    errors: [message],
    warnings: [],
    status: '',
    elapsedMs: 0,
  };
}

self.addEventListener('message', async (event) => {
  const { id, netlist } = event.data || {};
  if (id === undefined) return;
  let session;
  try {
    session = await getSession();
  } catch (e) {
    self.postMessage({ id, result: failure(`No se pudo cargar ngspice: ${e && e.message ? e.message : e}`) });
    return;
  }
  try {
    const result = session.run(String(netlist ?? ''));
    if (session.dead) {
      // ngspice pidió ser descargado: la próxima simulación usa un motor nuevo.
      sessionPromise = null;
    }
    self.postMessage({ id, result });
  } catch (e) {
    // Un trap de WebAssembly (abort, acceso fuera de memoria) deja el módulo
    // en un estado inválido: se descarta y se recrea en la próxima solicitud.
    sessionPromise = null;
    const logs = session.lines ? session.lines.map((l) => l.line) : [];
    self.postMessage({ id, result: failure(`El motor ngspice falló: ${e && e.message ? e.message : e}`, logs) });
  }
});

getSession().then(
  () => self.postMessage({ type: 'ready' }),
  (e) => self.postMessage({ type: 'init-error', error: String(e && e.message ? e.message : e) }),
);

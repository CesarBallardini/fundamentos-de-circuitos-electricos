// Cliente del hilo principal para spice-worker.js.
//
// - Crea el worker de forma perezosa (en la primera simulación) y lo comparte
//   entre todos los widgets de la página.
// - Atiende las solicitudes de a una: ngspice no es reentrante.
// - Límite de seguridad: si una simulación no responde en 5 s, termina el
//   worker con terminate(), crea uno nuevo y resuelve la solicitud con un
//   error. La carga inicial del motor (descarga y compilación del .wasm) no
//   cuenta para ese límite: tiene su propio plazo, más amplio.

const SIMULATION_TIMEOUT_MS = 5000;
const LOAD_TIMEOUT_MS = 60000;
const TIMEOUT_MESSAGE = 'La simulación superó 5 s y se reinició el motor';

function errorResult(message, elapsedMs = 0) {
  return {
    ok: false,
    plot: '',
    analysis: null,
    vectors: [],
    logs: [],
    errors: [message],
    warnings: [],
    status: '',
    elapsedMs,
  };
}

export class SpiceClient {
  /**
   * @param {object} [options]
   * @param {string|URL} [options.workerUrl] URL de spice-worker.js
   * @param {number} [options.timeoutMs] límite por simulación (5000 por omisión)
   * @param {number} [options.loadTimeoutMs] límite para cargar el motor
   */
  constructor(options = {}) {
    this.workerUrl = options.workerUrl || new URL('./spice-worker.js', import.meta.url);
    this.timeoutMs = options.timeoutMs ?? SIMULATION_TIMEOUT_MS;
    this.loadTimeoutMs = options.loadTimeoutMs ?? LOAD_TIMEOUT_MS;
    this.worker = null;
    this.ready = null;
    this.nextId = 1;
    this.queue = Promise.resolve();
  }

  /** Crea el worker y espera su mensaje {type: 'ready'}. */
  startWorker() {
    const worker = new Worker(this.workerUrl, { type: 'module' });
    this.worker = worker;
    this.ready = new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        cleanup();
        reject(new Error('El motor ngspice tardó demasiado en cargarse'));
      }, this.loadTimeoutMs);
      const onMessage = (ev) => {
        const data = ev.data || {};
        if (data.type === 'ready') {
          cleanup();
          resolve();
        } else if (data.type === 'init-error') {
          cleanup();
          reject(new Error(`No se pudo cargar ngspice: ${data.error}`));
        }
      };
      const onError = (ev) => {
        cleanup();
        reject(new Error(`No se pudo iniciar el worker de ngspice: ${ev.message || 'error desconocido'}`));
      };
      const cleanup = () => {
        clearTimeout(timer);
        worker.removeEventListener('message', onMessage);
        worker.removeEventListener('error', onError);
      };
      worker.addEventListener('message', onMessage);
      worker.addEventListener('error', onError);
    });
    // Si la carga falla, la próxima simulación vuelve a intentarlo.
    this.ready.catch(() => this.discardWorker());
    return this.ready;
  }

  discardWorker() {
    if (this.worker) this.worker.terminate();
    this.worker = null;
    this.ready = null;
  }

  ensureWorker() {
    return this.ready || this.startWorker();
  }

  /**
   * Simula un netlist. Nunca rechaza: los fallos vuelven como {ok: false, errors}.
   * @param {string} netlist
   * @param {(fase: string) => void} [onPhase] recibe 'cargando' y 'simulando'
   */
  simulate(netlist, onPhase) {
    const run = () => this.runOne(netlist, onPhase);
    const p = this.queue.then(run, run);
    this.queue = p.catch(() => {});
    return p;
  }

  async runOne(netlist, onPhase) {
    if (!this.ready && onPhase) onPhase('cargando');
    try {
      await this.ensureWorker();
    } catch (e) {
      return errorResult(e.message);
    }
    if (onPhase) onPhase('simulando');

    const worker = this.worker;
    const id = this.nextId++;
    const t0 = performance.now();
    return new Promise((resolve) => {
      const timer = setTimeout(() => {
        worker.removeEventListener('message', onMessage);
        // El worker sigue ocupado en código síncrono: sólo se puede matar.
        this.discardWorker();
        this.startWorker().catch(() => {});
        resolve(errorResult(TIMEOUT_MESSAGE, Math.round(performance.now() - t0)));
      }, this.timeoutMs);
      const onMessage = (ev) => {
        const data = ev.data || {};
        if (data.id !== id) return;
        clearTimeout(timer);
        worker.removeEventListener('message', onMessage);
        resolve(data.result);
      };
      worker.addEventListener('message', onMessage);
      worker.postMessage({ id, netlist });
    });
  }
}

let sharedClient = null;

/** Cliente único compartido por todos los widgets de la página. */
export function getSharedClient(options) {
  if (!sharedClient) sharedClient = new SpiceClient(options);
  return sharedClient;
}

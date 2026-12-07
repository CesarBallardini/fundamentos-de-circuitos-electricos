// Lógica pura de una sesión de ngspice compilado a WebAssembly.
//
// Este módulo no depende del DOM ni de Web Workers: lo usan tanto
// spice-worker.js (en el navegador) como wasm-build/test/node-smoke.mjs (en
// Node), de modo que la prueba ejercita exactamente el mismo código.
//
// Uso:
//   import createNgspice from './ngspice.js';
//   import { NgspiceSession } from './spice-core.js';
//   const sesion = await NgspiceSession.create(createNgspice);
//   const resultado = sesion.run('divisor\nV1 1 0 10\nR1 1 2 1k\nR2 2 0 1k\n.op\n.end');
//
// Notas sobre la memoria: las vistas HEAP* del módulo se reemplazan cuando la
// memoria de WebAssembly crece. Por eso nunca se guardan en variables: se
// leen de nuevo desde el módulo (mod.HEAPU32, mod.HEAPF64, ...) después de
// cada llamada a una función de ngspice.

// Desplazamientos de struct vector_info en wasm32 (sharedspice.h de ngspice-47):
//   char *v_name @0; int v_type @4; short v_flags @8;
//   double *v_realdata @12; ngcomplex_t *v_compdata @16; int v_length @20
const VI_NAME = 0;
const VI_TYPE = 4;
const VI_FLAGS = 8;
const VI_REALDATA = 12;
const VI_COMPDATA = 16;
const VI_LENGTH = 20;

// Banderas de dvec.h.
const VF_REAL = 1;
const VF_COMPLEX = 2;

// enum simulation_types de sim.h, con la unidad cuando la hay.
const VECTOR_TYPES = [
  ['notype', ''],
  ['time', 's'],
  ['frequency', 'Hz'],
  ['voltage', 'V'],
  ['current', 'A'],
  ['voltage-density', 'V/√Hz'],
  ['current-density', 'A/√Hz'],
  ['sqr-voltage-density', 'V²/Hz'],
  ['sqr-current-density', 'A²/Hz'],
  ['sqr-voltage', 'V²'],
  ['sqr-current', 'A²'],
  ['pole', ''],
  ['zero', ''],
  ['s-param', ''],
  ['temperature', '°C'],
  ['resistance', 'Ω'],
  ['impedance', 'Ω'],
  ['admittance', 'S'],
  ['power', 'W'],
  ['phase', '°'],
  ['decibel', 'dB'],
  ['capacitance', 'F'],
  ['charge', 'C'],
];

// Análisis reconocidos a partir del nombre del plot ("op1", "tran2", ...).
const ANALYSES = ['op', 'dc', 'ac', 'tran', 'noise', 'tf', 'disto', 'pz', 'sens', 'sp', 'pss'];

// Líneas de stderr que se consideran errores (no meras advertencias).
const ERROR_PATTERNS = [
  /^\s*error\b/i,
  /\berror\b/i,
  /\bfatal\b/i,
  /timestep too small/i,
  /singular matrix/i,
  /simulation\(s\) aborted/i,
  /\bno such vector\b/i,
  /unknown (subckt|model|device|parameter)/i,
  /could not find/i,
  /no circuit loaded/i,
  /iteration limit reached/i,
  /gmin stepping failed/i,
  /source stepping failed/i,
];

// Líneas de stderr que ngspice emite sin que haya un error real.
const BENIGN_PATTERNS = [
  /^\s*warning\b/i,
  /^\s*note\b/i,
  /using spinit file/i,
];

// Advertencias de ngspice que, para quien escribe el netlist, son errores:
// la línea se descarta y el circuito simulado no es el que se escribió.
const IGNORED_LINE_PATTERNS = [
  /is not a valid .* line, ignored/i,
  /could not be set up properly, ignored/i,
  /unknown parameter/i,
];

function classifyStderr(line) {
  if (IGNORED_LINE_PATTERNS.some((re) => re.test(line))) return 'error';
  if (BENIGN_PATTERNS.some((re) => re.test(line))) {
    return /^\s*warning\b/i.test(line) ? 'warning' : 'info';
  }
  return ERROR_PATTERNS.some((re) => re.test(line)) ? 'error' : 'info';
}

/** Deduce el tipo de análisis a partir del nombre del plot de ngspice. */
export function analysisFromPlot(plotName) {
  const base = String(plotName || '').toLowerCase().replace(/\d+$/, '');
  return ANALYSES.includes(base) ? base : base || 'desconocido';
}

/** Prepara el texto del netlist: normaliza fin de línea y asegura ".end". */
export function netlistLines(netlist) {
  const lines = String(netlist).replace(/\r\n?/g, '\n').split('\n');
  while (lines.length && lines[lines.length - 1].trim() === '') lines.pop();
  if (lines.length === 0) {
    throw new Error('El netlist está vacío');
  }
  const hasEnd = lines.some((l) => /^\s*\.end\s*$/i.test(l));
  if (!hasEnd) lines.push('.end');
  return lines;
}

/** Indica si el netlist trae su propia sección .control (que ya ejecuta comandos). */
export function hasControlSection(lines) {
  return lines.some((l) => /^\s*\.control\b/i.test(l));
}

export class NgspiceSession {
  /**
   * Crea el módulo WebAssembly, registra los callbacks e inicializa ngspice.
   * @param {Function} createNgspice fábrica exportada por ngspice.js
   * @param {object} [moduleArgs] argumentos para la fábrica (p. ej. locateFile)
   */
  static async create(createNgspice, moduleArgs = {}) {
    const mod = await createNgspice({
      print: () => {},
      printErr: () => {},
      ...moduleArgs,
    });
    const session = new NgspiceSession(mod);
    session.init();
    return session;
  }

  constructor(mod) {
    this.mod = mod;
    this.lines = [];
    this.lastStatus = '';
    this.exitInfo = null;
    // Cuando ngspice pide ser descargado (error fatal o "quit") el estado
    // interno ya no es confiable: quien use la sesión debe crear otra.
    this.dead = false;
    this.callbacks = [];
  }

  init() {
    const mod = this.mod;
    const add = (fn, sig) => {
      const ptr = mod.addFunction(fn, sig);
      this.callbacks.push(ptr);
      return ptr;
    };

    // int SendChar(char *texto, int id, void *usuario)
    const sendChar = add((strPtr) => {
      this.pushOutput(mod.UTF8ToString(strPtr));
      return 0;
    }, 'iiii');

    // int SendStat(char *estado, int id, void *usuario)
    const sendStat = add((strPtr) => {
      this.lastStatus = mod.UTF8ToString(strPtr);
      return 0;
    }, 'iiii');

    // int ControlledExit(int estado, bool descargar, bool salir, int id, void *usuario)
    const controlledExit = add((status, unload, quit) => {
      this.exitInfo = { status, unload: !!unload, quit: !!quit };
      this.dead = true;
      return 0;
    }, 'iiiiii');

    // int SendData(pvecvaluesall, int cantidad, int id, void *usuario)
    // Los resultados se leen al terminar con ngGet_Vec_Info; aquí no se copia nada.
    const sendData = add(() => 0, 'iiiii');

    // int SendInitData(pvecinfoall, int id, void *usuario)
    const sendInitData = add(() => 0, 'iiii');

    // int BGThreadRunning(bool corriendo, int id, void *usuario)
    // Sin pthreads nunca se usa bg_run, pero ngspice exige el callback.
    const bgRunning = add(() => 0, 'iiii');

    const rc = mod._ngSpice_Init(sendChar, sendStat, controlledExit, sendData, sendInitData, bgRunning, 0);
    if (rc !== 0) {
      throw new Error(`ngSpice_Init devolvió ${rc}`);
    }
  }

  pushOutput(text) {
    // ngspice antepone "stdout " o "stderr " a cada línea que envía.
    let stream = 'stdout';
    let line = text;
    const m = /^(stdout|stderr) ?/.exec(text);
    if (m) {
      stream = m[1];
      line = text.slice(m[0].length);
    }
    this.lines.push({ stream, line });
  }

  /** Ejecuta un comando de ngspice. Devuelve true si ngspice no informó error. */
  command(cmd) {
    const mod = this.mod;
    const size = mod.lengthBytesUTF8(cmd) + 1;
    const ptr = mod._malloc(size);
    try {
      mod.stringToUTF8(cmd, ptr, size);
      return mod._ngSpice_Command(ptr) === 0;
    } finally {
      mod._free(ptr);
    }
  }

  /** Carga el netlist con ngSpice_Circ (char** terminado en NULL). */
  loadCircuit(lines) {
    const mod = this.mod;
    const ptrs = [];
    const arr = mod._malloc(4 * (lines.length + 1));
    try {
      for (const line of lines) {
        const size = mod.lengthBytesUTF8(line) + 1;
        const p = mod._malloc(size);
        mod.stringToUTF8(line, p, size);
        ptrs.push(p);
      }
      // HEAPU32 se lee después de todos los _malloc: alguno pudo hacer crecer la memoria.
      const heap = mod.HEAPU32;
      ptrs.forEach((p, i) => {
        heap[(arr >> 2) + i] = p;
      });
      heap[(arr >> 2) + ptrs.length] = 0;
      return mod._ngSpice_Circ(arr) === 0;
    } finally {
      for (const p of ptrs) mod._free(p);
      mod._free(arr);
    }
  }

  /** Lee todos los vectores del plot actual. */
  readVectors() {
    const mod = this.mod;
    const plotPtr = mod._ngSpice_CurPlot();
    const plot = plotPtr ? mod.UTF8ToString(plotPtr) : '';
    const vectors = [];
    if (!plotPtr || plot === 'const') {
      return { plot, vectors };
    }

    // char** propiedad de ngspice: no se libera.
    const listPtr = mod._ngSpice_AllVecs(plotPtr);
    const names = [];
    if (listPtr) {
      for (let i = 0; ; i += 1) {
        const p = mod.HEAPU32[(listPtr >> 2) + i];
        if (!p) break;
        names.push(mod.UTF8ToString(p));
      }
    }

    for (const name of names) {
      const size = mod.lengthBytesUTF8(name) + 1;
      const namePtr = mod._malloc(size);
      let info = 0;
      try {
        mod.stringToUTF8(name, namePtr, size);
        info = mod._ngGet_Vec_Info(namePtr);
      } finally {
        mod._free(namePtr);
      }
      if (!info) continue;

      const heap32 = mod.HEAP32;
      const heapU32 = mod.HEAPU32;
      const vType = heap32[(info + VI_TYPE) >> 2];
      const vFlags = mod.HEAP16[(info + VI_FLAGS) >> 1];
      const realPtr = heapU32[(info + VI_REALDATA) >> 2];
      const compPtr = heapU32[(info + VI_COMPDATA) >> 2];
      const length = heap32[(info + VI_LENGTH) >> 2];
      const vName = mod.UTF8ToString(heapU32[(info + VI_NAME) >> 2]) || name;
      const [type, unit] = VECTOR_TYPES[vType] || ['notype', ''];

      const vec = { name: vName, type, unit, length };
      const f64 = mod.HEAPF64;
      if ((vFlags & VF_COMPLEX) && compPtr) {
        // ngcomplex_t = { double re; double im; } => pares re/im intercalados.
        const start = compPtr >> 3;
        vec.complex = Array.from(f64.subarray(start, start + 2 * length));
      } else if ((vFlags & VF_REAL) && realPtr) {
        const start = realPtr >> 3;
        vec.real = Array.from(f64.subarray(start, start + length));
      } else {
        vec.real = [];
      }
      vectors.push(vec);
    }
    return { plot, vectors };
  }

  /**
   * Simula un netlist completo y devuelve un resultado serializable.
   * @param {string} netlist texto SPICE; la primera línea es el título
   */
  run(netlist) {
    const t0 = (typeof performance !== 'undefined' ? performance : Date).now();
    const errors = [];
    let plot = '';
    let vectors = [];
    let lines;

    if (this.dead) {
      return this.result({ ok: false, errors: ['El motor ngspice fue descargado; hay que crear una sesión nueva'], t0 });
    }
    try {
      lines = netlistLines(netlist);
    } catch (e) {
      return this.result({ ok: false, errors: [e.message], t0 });
    }

    // Limpieza del estado anterior. Si no había nada cargado ngspice se
    // queja; esos mensajes se descartan junto con el resto de la limpieza.
    this.command('destroy all');
    this.command('remcirc');
    this.lines = [];
    this.lastStatus = '';
    this.exitInfo = null;

    const loaded = this.loadCircuit(lines);
    if (!loaded) {
      errors.push('ngspice no pudo cargar el circuito');
    }

    // Un netlist con sección .control ya ejecutó sus comandos al cargarse.
    if (loaded && !this.dead && !hasControlSection(lines)) {
      if (!this.command('run')) {
        errors.push('ngspice interrumpió la simulación');
      }
    }

    if (!this.dead) {
      ({ plot, vectors } = this.readVectors());
    }

    const logs = this.lines.map((l) => (l.stream === 'stderr' ? `[stderr] ${l.line}` : l.line));
    const warnings = [];
    for (const { stream, line } of this.lines) {
      if (stream !== 'stderr') continue;
      const kind = classifyStderr(line);
      if (kind === 'error') errors.push(line.trim());
      else if (kind === 'warning') warnings.push(line.trim());
    }
    if (this.dead) {
      if (this.exitInfo && this.exitInfo.quit) {
        errors.push('El netlist ejecutó «quit»: ngspice se detuvo y el motor se reiniciará');
      } else {
        const st = this.exitInfo ? this.exitInfo.status : '?';
        errors.push(`ngspice terminó con un error fatal (estado ${st}); el motor se reiniciará`);
      }
    }
    if (!this.dead && errors.length === 0 && vectors.length === 0) {
      errors.push('La simulación no produjo vectores (¿falta una línea de análisis como .op, .dc, .ac o .tran?)');
    }

    return this.result({
      ok: errors.length === 0,
      plot,
      vectors,
      logs,
      errors: [...new Set(errors)],
      warnings,
      t0,
    });
  }

  result({ ok, plot = '', vectors = [], logs = [], errors = [], warnings = [], t0 }) {
    const now = (typeof performance !== 'undefined' ? performance : Date).now();
    return {
      ok,
      plot,
      analysis: plot ? analysisFromPlot(plot) : null,
      vectors,
      logs,
      errors,
      warnings,
      status: this.lastStatus,
      elapsedMs: Math.round((now - t0) * 10) / 10,
    };
  }
}

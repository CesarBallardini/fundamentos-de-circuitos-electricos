// Prueba de humo de ngspice en WebAssembly, ejecutada con Node (>= 18).
//
// Importa el mismo ngspice.js y la misma lógica (spice-core.js) que usa el
// worker del navegador, simula circuitos conocidos y compara con valores
// calculados a mano. Termina con código 1 si algo falla.
//
// Uso, desde la raíz del repositorio:
//   node wasm-build/test/node-smoke.mjs

import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';

const here = path.dirname(fileURLToPath(import.meta.url));
const engineDir = path.resolve(here, '../../docs/assets/js/ngspice');
const toUrl = (f) => pathToFileURL(path.join(engineDir, f)).href;

const { default: createNgspice } = await import(toUrl('ngspice.js'));
const { NgspiceSession } = await import(toUrl('spice-core.js'));

let failures = 0;
function check(label, cond, detail = '') {
  console.log(`${cond ? 'OK   ' : 'FALLA'} ${label}${detail ? `  ${detail}` : ''}`);
  if (!cond) failures += 1;
}

function vec(result, name) {
  return result.vectors.find((v) => v.name.toLowerCase() === name.toLowerCase());
}

const t0 = performance.now();
const session = await NgspiceSession.create(createNgspice);
console.log(`Motor cargado en ${(performance.now() - t0).toFixed(0)} ms`);

// 1. Divisor de tensión: 10 V sobre dos resistencias iguales => V(2) = 5 V.
const op = session.run(`divisor de tensión
V1 1 0 DC 10
R1 1 2 1k
R2 2 0 1k
.op
.end`);
check('.op ok', op.ok, JSON.stringify(op.errors));
check('.op análisis detectado', op.analysis === 'op', op.plot);
const v2 = vec(op, 'v(2)') || vec(op, '2');
check('.op V(2) = 5 V (±1e-9)', v2 && Math.abs(v2.real[0] - 5) < 1e-9, v2 ? `V(2) = ${v2.real[0]}` : 'sin vector');
const i1 = vec(op, 'v1#branch');
check('.op I(V1) = -5 mA (±1e-12)', i1 && Math.abs(i1.real[0] + 5e-3) < 1e-12, i1 ? `I(V1) = ${i1.real[0]}` : 'sin vector');
console.log(`   ${op.vectors.length} vectores, ${op.elapsedMs} ms`);

// 2. RC con escalón: R = 1 kΩ, C = 1 µF, tau = 1 ms; V(out)(t) = 1 - exp(-t/tau).
const tran = session.run(`RC escalón
V1 in 0 PWL(0 0 1n 1)
R1 in out 1k
C1 out 0 1u
.tran 10u 5m
.end`);
check('.tran ok', tran.ok, JSON.stringify(tran.errors));
check('.tran análisis detectado', tran.analysis === 'tran', tran.plot);
const time = vec(tran, 'time');
const vout = vec(tran, 'v(out)') || vec(tran, 'out');
check('.tran vectores time y v(out)', !!(time && vout && time.length === vout.length && time.length > 10));
if (time && vout) {
  let maxErr = 0;
  for (let k = 0; k < time.length; k += 1) {
    const t = time.real[k];
    if (t < 1e-5) continue;
    const expected = 1 - Math.exp(-(t - 1e-9) / 1e-3);
    maxErr = Math.max(maxErr, Math.abs(vout.real[k] - expected));
  }
  check('.tran |V(out) - (1 - e^(-t/τ))| < 5e-3', maxErr < 5e-3, `error máx = ${maxErr.toExponential(3)}, ${time.length} puntos`);
  const last = vout.real[vout.length - 1];
  check('.tran V(out)(5 ms) ≈ 1 - e^-5 = 0.99326', Math.abs(last - (1 - Math.exp(-5))) < 2e-3, `V(out) = ${last}`);
}
check('.tran unidades', time && time.unit === 's' && vout && vout.unit === 'V');
console.log(`   ${tran.vectors.length} vectores, ${tran.elapsedMs} ms`);

// 3. .ac de un pasabajos RC: en f = 1/(2πRC) la ganancia es 1/√2 y la fase -45°.
const ac = session.run(`pasabajos RC
V1 in 0 AC 1
R1 in out 1k
C1 out 0 1u
.ac dec 10 10 100k
.end`);
check('.ac ok', ac.ok, JSON.stringify(ac.errors));
check('.ac análisis detectado', ac.analysis === 'ac', ac.plot);
const freq = vec(ac, 'frequency');
const vac = vec(ac, 'v(out)') || vec(ac, 'out');
check('.ac v(out) complejo', !!(vac && vac.complex && vac.complex.length === 2 * vac.length));
if (freq && vac) {
  const fc = 1 / (2 * Math.PI * 1e3 * 1e-6);
  let k = 0;
  for (let j = 0; j < freq.length; j += 1) {
    // frequency también es complejo en ngspice (parte imaginaria nula).
    const fj = freq.complex ? freq.complex[2 * j] : freq.real[j];
    const fk = freq.complex ? freq.complex[2 * k] : freq.real[k];
    if (Math.abs(Math.log(fj / fc)) < Math.abs(Math.log(fk / fc))) k = j;
  }
  const f = freq.complex ? freq.complex[2 * k] : freq.real[k];
  const re = vac.complex[2 * k];
  const im = vac.complex[2 * k + 1];
  const w = 2 * Math.PI * f * 1e-3;
  const expRe = 1 / (1 + w * w);
  const expIm = -w / (1 + w * w);
  check('.ac H(jω) = 1/(1 + jωRC) (±1e-9)', Math.abs(re - expRe) < 1e-9 && Math.abs(im - expIm) < 1e-9, `f = ${f.toFixed(2)} Hz, H = ${re.toFixed(6)} ${im < 0 ? '-' : '+'} j${Math.abs(im).toFixed(6)}`);
}

// 4. Barrido .dc: V(2) = Vin/2 en cada punto.
const dc = session.run(`barrido dc
V1 1 0 DC 0
R1 1 2 1k
R2 2 0 1k
.dc V1 0 10 1
.end`);
check('.dc ok', dc.ok, JSON.stringify(dc.errors));
check('.dc análisis detectado', dc.analysis === 'dc', dc.plot);
const sweep = vec(dc, 'v-sweep') || vec(dc, 'v1');
const vdc = vec(dc, 'v(2)') || vec(dc, '2');
check('.dc 11 puntos con V(2) = Vin/2', !!(sweep && vdc && vdc.length === 11 && vdc.real.every((v, j) => Math.abs(v - sweep.real[j] / 2) < 1e-9)));

// 5. Errores de sintaxis: deben informarse en errors, sin romper el motor.
const bad = session.run(`netlist roto
V1 1 0 DC 10
R1 1 2
.op
.end`);
check('línea inválida informada como error', !bad.ok && bad.errors.length > 0, JSON.stringify(bad.errors.slice(0, 2)));
const bad2 = session.run(`subcircuito inexistente
V1 1 0 DC 10
R1 1 2 1k
X1 2 0 nosub
.op
.end`);
check('subcircuito desconocido informado', !bad2.ok && bad2.errors.some((e) => /unknown subckt/i.test(e)), JSON.stringify(bad2.errors.slice(0, 2)));

// 6. El motor sigue sirviendo después de los errores.
const again = session.run(`otra vez
V1 1 0 DC 3
R1 1 0 1k
.op
.end`);
const i3 = vec(again, 'v1#branch');
check('el motor se recupera tras un error', again.ok && i3 && Math.abs(i3.real[0] + 3e-3) < 1e-12, i3 ? `I(V1) = ${i3.real[0]}` : JSON.stringify(again.errors));

// 7. "quit" en una sección .control descarga ngspice: la sesión queda marcada
//    y una sesión nueva (lo que hace el worker) vuelve a funcionar.
const quit = session.run(`quit
V1 1 0 1
R1 1 0 1
.control
quit
.endc
.end`);
check('quit marca la sesión como descargada', !quit.ok && session.dead, JSON.stringify(quit.errors));
const fresh = await NgspiceSession.create(createNgspice);
const after = fresh.run(`sesión nueva
V1 1 0 DC 2
R1 1 0 1k
.op
.end`);
const i4 = vec(after, 'v1#branch');
check('una sesión nueva funciona después de quit', after.ok && i4 && Math.abs(i4.real[0] + 2e-3) < 1e-12, i4 ? `I(V1) = ${i4.real[0]}` : JSON.stringify(after.errors));

console.log(failures ? `\n${failures} verificaciones fallaron` : '\nTodas las verificaciones pasaron');
process.exit(failures ? 1 : 0);

"""Pruebas de las soluciones del capítulo 7: completitud y dos comprobaciones independientes de cada transitorio.

1. ngspice: cada circuito se vuelve a escribir como netlist, con las llaves como interruptores controlados por una
   fuente PWL que cambia en t = 1 ns (así el valor inicial sale del punto de operación que calcula el simulador) y las
   funciones escalón como fuentes PWL. Se corre un análisis .tran y se mide cada señal en varios instantes. La mayoría
   de las netlists lleva una línea .op (que el fixture `spice` reemplaza) y un bloque .control propio con `let`,
   `tran` y `meas`, cuyas líneas «nombre = valor» el fixture recoge; las de las constantes de tiempo y del 7.85 usan
   la forma directa del fixture, con líneas .tran y .meas tran.
2. SciPy: la ecuación diferencial del circuito después de la maniobra, escrita con la LCK o la LTK, se integra con
   solve_ivp desde un valor inicial calculado aparte (análisis de cd del circuito anterior a la maniobra).

En los dos casos se compara con la función numérica senales_7_N()[señal](t) del módulo de soluciones.
"""

import inspect
import math
import pathlib
import re

import numpy as np
import pytest
import soluciones_cap07 as s
from scipy.integrate import quad, solve_ivp

RAIZ = pathlib.Path(__file__).resolve().parents[4]
AQUI = RAIZ / 'src' / 'course' / 'respuestas' / 'cap07'
LLAVE = '.model llave sw(vt=0.5 vh=0.1 ron=1e-6 roff=1e12)'


def par(*resistencias):
    """Resistencia equivalente en paralelo (repetida aquí para no depender del módulo)."""
    return 1.0 / sum(1.0 / x for x in resistencias)


def abre(nombre, a, b):
    """Interruptor entre a y b, cerrado hasta t = 0 y abierto desde t = 1 ns."""
    return [f'Sw{nombre} {a} {b} ctl{nombre} 0 llave', f'Vctl{nombre} ctl{nombre} 0 PWL(0 1 1n 0)']


def cierra(nombre, a, b):
    """Interruptor entre a y b, abierto hasta t = 0 y cerrado desde t = 1 ns."""
    return [f'Sw{nombre} {a} {b} ctl{nombre} 0 llave', f'Vctl{nombre} ctl{nombre} 0 PWL(0 0 1n 1)']


def escalon(antes, despues, t0=0.0):
    """Valores de una fuente PWL que pasa de antes a despues en t0 (flanco de 1 ns)."""
    if t0 == 0:
        return f'PWL(0 {antes} 1n {despues})'
    return f'PWL(0 {antes} {t0} {antes} {t0 + 1e-9} {despues})'


def simular(spice, tmp_path, nombre, lineas, sondas, instantes, paso, fin, uic=False):
    """Corre un .tran y mide cada expresión de sondas ({clave: expresión}) en los instantes; {clave: [valores]}."""
    control = ['.control', f'tran {paso} {fin} 0 {paso}{" uic" if uic else ""}']
    for k, expresion in enumerate(sondas.values()):
        control.append(f'let s{k} = {expresion}')
        control += [f'meas tran m{k}x{j} find s{k} at={t}' for j, t in enumerate(instantes)]
    control.append('.endc')
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, *lineas, LLAVE, '.op', *control, '.end', '']), encoding='utf-8')
    v = spice(ruta)
    return {clave: [v[f'm{k}x{j}'] for j in range(len(instantes))] for k, clave in enumerate(sondas)}


def integrar(f, x0, instantes, cortes=()):
    """Integra dx/dt = f(t, x) desde t = 0 con solve_ivp, por tramos entre los cortes; x en cada instante.

    Dentro de cada tramo el tiempo que ve f se limita al tramo, para que una fuente que cambia en el corte no se
    adelante en la última evaluación del paso.
    """
    bordes = [0.0, *cortes, max(instantes)]
    x = np.atleast_1d(np.asarray(x0, dtype=float))
    valores = {}
    for a, b in zip(bordes[:-1], bordes[1:], strict=True):
        margen = 1e-9 * (b - a)

        def g(t, y, a=a, b=b, margen=margen):
            return f(min(max(t, a + margen), b - margen), y)

        sol = solve_ivp(g, (a, b), x, method='LSODA', rtol=1e-10, atol=1e-12, dense_output=True)
        for t in instantes:
            if a <= t <= b:
                valores[t] = sol.sol(t)
        x = sol.y[:, -1]
    return np.array([valores[t] for t in instantes])


def escalon_numerico(t, t0=0.0):
    """u(t − t0) para las ecuaciones de las pruebas."""
    return 1.0 if t >= t0 else 0.0


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_7_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 93))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_7_{n}')()
    assert resultado['metodo']
    assert [k for k in resultado if k not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '|' not in str(valor)
        if isinstance(valor, float):
            assert math.isfinite(valor)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


def evaluar_formula(texto, t):
    """Evalúa una fórmula KaTeX de la forma «A + Be^{-kt}», «-e^{-(t-1)/5}» o «0.02 + 0.2t» en el instante t."""
    expresion = re.sub(r'\\times 10\^\{(-?\d+)\}', r'e\1', texto.strip('$'))
    expresion = re.sub(r'(\d)e\^\{', r'\1*exp(', expresion).replace('e^{', 'exp(').replace('}', ')')
    expresion = re.sub(r'(\d)(t|\()', r'\1*\2', expresion)
    return eval(expresion, {'exp': math.exp, 't': t})  # noqa: S307 (texto propio del módulo)


def test_formulas_coinciden_con_las_funciones():
    """Cada fórmula de las respuestas reproduce, con 4 cifras, la función numérica con la que se calculó."""
    revisadas = 0
    for n in s.PROBLEMAS:
        senales = getattr(s, f'senales_7_{n}', dict)()
        for clave, f in senales.items():
            if not isinstance(f, s.Exponencial):
                continue
            for k in (0.0, 0.3, 1.0, 2.5):
                t = f.t0 + k * f.tau
                escala = max(abs(f.inicial), abs(f.final))
                assert evaluar_formula(f.latex(), t) == pytest.approx(float(f(t)), rel=1e-3, abs=1e-3 * escala), (
                    n,
                    clave,
                )
            revisadas += 1
    assert revisadas > 60
    assert evaluar_formula(s.problema_7_70()['vo(t) [V]'], 0.5) == pytest.approx(float(s.senales_7_70()['vo'](0.5)))


# --- Primera comprobación: ngspice .tran ---

# clave: (problema, líneas de la netlist, {señal: expresión ngspice}, instantes, paso, fin, uic)
CASOS_SPICE = {
    '4': (4, ['V1 s 0 40', 'R5 s ca 5k', *abre('a', 'c', 'ca'), *cierra('b', 'c', 'cb'), 'R2 cb 0 2k',
              'C1 c 0 10u'], {'v': 'v(c)'}, [0.005, 0.02, 0.06], 20e-6, 0.1, False),
    '5': (5, ['V1 s 0 24', 'R2 s k 2', *abre('', 'k', 'a'), 'R5 a m 5', 'C1 m 0 0.333333333333', 'R4 a 0 4'],
          {'i': 'v(a)/4', 'vC': 'v(m)'}, [0.5, 3.0, 8.0], 3e-3, 12.0, False),
    '6': (6, ['V1 s 0 24', *abre('', 's', 'k'), 'R10 k a 10k', 'R2 a 0 2k', 'C1 a 0 40u'], {'v': 'v(a)'},
          [0.02, 0.08, 0.2], 80e-6, 0.4, False),
    '7': (7, ['V1 s 0 12', 'R20 s T 20k', 'C1 T 0 2m', *abre('a', 'T', 'A'), 'R40 A 0 40k', *cierra('b', 'T', 'B'),
              'R30 B 0 30k'], {'vo': 'v(T)'}, [5.0, 24.0, 60.0], 24e-3, 100.0, False),
    '9': (9, ['V1 s 0 6', 'R2 s k 2k', *abre('', 'k', 'a'), 'R4 a 0 4k', 'C1 a 0 3m'], {'vo': 'v(a)'},
          [2.0, 12.0, 30.0], 12e-3, 50.0, False),
    '10': (10, ['V1 s 0 36', *abre('', 's', 'k'), 'R9 k a 9k', 'R3 a 0 3k', 'C1 a 0 20u'], {'vo': 'v(a)'},
           [0.01, 0.06, 0.15], 60e-6, 0.3, False),
    '11': (11, ['V1 s 0 24', 'R3 s k 3', *abre('', 'k', 'a'), 'R4 a 0 4', 'L1 a b 4', 'Vm b b2 0', 'R8 b2 0 8'],
           {'io': 'i(Vm)'}, [0.1, 1 / 3, 1.0], 0.3e-3, 1.5, False),
    '12': (12, ['V1 s 0 12', *abre('', 's', 'k'), 'R3 k a 3', 'R4 a 0 4', 'Vm a a2 0', 'L1 a2 0 2'],
           {'i': 'i(Vm)'}, [0.1, 0.5, 1.5], 0.5e-3, 2.5, False),
    '17': (17, ['V0 s 0 0', 'R1 s a 1', 'R3 a m 3', 'Vm m m2 0', 'L1 m2 0 0.25 IC=2'],
           {'vo': 'v(a)', 'i': 'i(Vm)'}, [0.01, 0.0625, 0.15], 50e-6, 0.3, True),
    '18': (18, ['V0 s 0 0', 'R2 s b 2', 'Vm s s2 0', 'L1 s2 b 0.4 IC=1', 'R3 b 0 3'],
           {'vo': 'v(b)', 'i': 'i(Vm)'}, [0.05, 1 / 3, 1.0], 0.3e-3, 1.5, True),
    '19': (19, ['R10 a 0 10', 'Vm a a2 0', 'L1 a2 b 6 IC=2', 'F1 b 0 Vm 0.5', 'R40 b 0 40'], {'i': 'i(Vm)'},
           [0.05, 0.2, 0.6], 0.2e-3, 1.0, True),
    '22': (22, ['R5 t 0 5', 'Vm t t2 0', 'L1 t2 m 2 IC=10', 'R1 m 0 1', 'R20 t 0 20'],
           {'i': 'i(Vm)', 'v': 'v(t)'}, [0.1, 0.4, 1.0], 0.4e-3, 2.0, True),
    '23': (23, ['R1 a 0 1', 'R3 a b 3', 'Vm b b2 0', 'L1 b2 0 0.333333333333 IC=-1.5', 'R2 b 0 2'],
           {'vo': 'v(b)', 'vx': 'v(a)'}, [0.05, 0.25, 0.6], 0.25e-3, 1.0, True),
    '39a': (39, ['V1 s 0 20', 'R4 s a 4', 'C1 a 0 2', 'R1 a k 1', *abre('', 'k', '0')], {'a) v': 'v(a)'},
            [2.0, 8.0, 20.0], 8e-3, 40.0, False),
    '39b': (39, ['V12 sp q 12', 'R3 q 0 3', 'C1 sp m 2', *cierra('', 'm', '0'), 'R4 m 0 4', 'I1 0 m 2'],
            {'b) v': 'v(sp)-v(m)'}, [1.0, 6.0, 15.0], 6e-3, 30.0, False),
    '40a': (40, ['V12 s 0 12', 'R3 s x 3', *abre('a', 'x', 'c2'), *cierra('b', 'y', 'c2'), 'V4 y 0 4', 'R2 c2 c 2',
                 'C1 c 0 3'], {'a) v': 'v(c)'}, [1.0, 6.0, 15.0], 6e-3, 30.0, False),
    '40b': (40, ['I1 0 a 6', 'R2 a 0 2', 'R4 a b 4', *cierra('', 'a', 'b'), 'C1 b 0 5'], {'b) v': 'v(b)'},
            [1.0, 5.0, 15.0], 10e-3, 20.0, False),
    '41': (41, ['V1 s 0 12', 'R6 s k 6', *cierra('', 'k', 'a'), 'R30 a 0 30', 'C1 a 0 1'], {'v': 'v(a)'},
           [1.0, 5.0, 12.0], 5e-3, 25.0, False),
    '42a': (42, ['V1 s 0 12', 'R2 s k 2', *cierra('', 'k', 'a'), 'R4 a 0 4', 'C1 a 0 3'], {'a) vo': 'v(a)'},
            [1.0, 4.0, 10.0], 4e-3, 20.0, False),
    '42b': (42, ['V1 s 0 12', 'R2 s k 2', *abre('', 'k', 'a'), 'R4 a 0 4', 'C1 a 0 3'], {'b) vo': 'v(a)'},
            [2.0, 12.0, 30.0], 12e-3, 50.0, False),
    '43': (43, ['V1 s 0 80', 'R40 s k 40', *abre('', 'k', 'a'), 'C1 a 0 3', 'F1 0 a Vm 0.5', 'R30 a b 30',
                'Vm b b2 0', 'R50 b2 0 50'], {'i': 'i(Vm)'}, [100.0, 480.0, 1200.0], 0.5, 2000.0, False),
    '44': (44, ['Va sa 0 30', 'Vb sb 0 12', *abre('a', 'sa', 'c'), *cierra('b', 'sb', 'c'), 'R6 c n 6', 'R3 n 0 3',
                'Vm n n2 0', 'C1 n2 0 2'], {'i': 'i(Vm)', 'v': 'v(n)'}, [0.5, 4.0, 10.0], 4e-3, 20.0, False),
    '45': (45, ['Vs s 0 ' + escalon(0, 6), 'R20 s a 20k', 'R40 a 0 40', 'R10 a b 10k', 'C1 b 0 3u IC=1'],
           {'vo': 'v(b)'}, [0.005, 0.03, 0.08], 30e-6, 0.15, True),
    '46': (46, ['I1 0 a ' + escalon(0, 5), 'R6 a 0 6', 'R2 a b 2', 'C1 b 0 0.25'], {'v': 'v(b)'},
           [0.5, 2.0, 5.0], 2e-3, 10.0, False),
    '47': (47, ['I1 0 l ' + escalon(0, 3, 1.0), 'R2 l 0 2', 'C1 l r 0.1', 'R8 r 0 8', 'I2 r 0 ' + escalon(0, 3)],
           {'v': 'v(l)-v(r)'}, [0.5, 0.999, 1.5, 3.0], 1e-3, 5.0, False),
    '48': (48, ['I1 0 a ' + escalon(1, 0), 'R10 a 0 10', 'R20 a b 20', 'Vm b b2 0', 'C1 b2 0 0.1'],
           {'v': 'v(b)', 'i': 'i(Vm)'}, [0.5, 3.0, 8.0], 3e-3, 15.0, False),
    '50': (50, ['I1 0 a ' + escalon(0, 0.03), 'R1 a 0 1k', 'R2 a b 1k', 'C1 b 0 0.25m', 'R3 b 0 2k'],
           {'ix': 'v(a)/1k'}, [0.05, 0.25, 0.8], 0.25e-3, 1.5, False),
    '52': (52, ['V1 s 0 20', 'R10 s a 10', *cierra('', 'a', 'k'), 'R40 k 0 40', 'Vm a a2 0', 'L1 a2 0 5'],
           {'i': 'i(Vm)'}, [0.1, 0.6, 2.0], 0.6e-3, 3.0, False),
    '53a': (53, ['V1 s 0 25', 'R3 s a 3', *cierra('', 'a', '0'), 'R2 a b 2', 'Vm b b2 0', 'L1 b2 0 4'],
            {'a) i': 'i(Vm)'}, [0.5, 2.0, 5.0], 2e-3, 10.0, False),
    '53b': (53, ['I1 0 a 6', 'R4 a 0 4', *abre('', 'a', 'b'), 'R2 b 0 2', 'Vm b b2 0', 'L1 b2 0 3'],
            {'b) i': 'i(Vm)'}, [0.3, 1.5, 4.0], 1.5e-3, 8.0, False),
    '54a': (54, ['I1 0 a 2', 'R4 a 0 4', 'R12 a k 12', *cierra('', 'k', '0'), 'R4b a m 4', 'Vm m m2 0',
                 'L1 m2 0 3.5'], {'a) i': 'i(Vm)'}, [0.1, 0.5, 1.5], 0.5e-3, 3.0, False),
    '54b': (54, ['V10 t p 10', 'R2 p 0 2', 'V24 t q 24', *cierra('', 'q', 'r'), 'R6 r 0 6', 'Vm t t2 0',
                 'L1 t2 m 2', 'R3 m 0 3'], {'b) i': 'i(Vm)'}, [0.1, 0.4444, 1.5], 0.4e-3, 3.0, False),
    '55': (55, ['V24 x 0 24', 'R3 A x 3', 'Vio P pa 0', *abre('a', 'pa', 'A'), 'H1 P 0 Vio 4', *cierra('b', 'P', 'B'),
                'R8 B y 8', 'V20 y 0 20', 'L1 P Q 0.5', 'R2 Q 0 2'], {'v': 'v(Q)'}, [0.05, 0.25, 0.6],
           0.25e-3, 1.2, False),
    '56': (56, ['I1 0 a 2', 'R12 a 0 12', *abre('', 'a', 'b'), 'R20 b 0 20', 'R6 b c 6', 'L1 c 0 0.5', 'R5 b d 5',
                'V20 d 0 20'], {'v': 'v(c)', 'i': '(v(b)-v(c))/6'}, [0.01, 0.05, 0.15],
           0.05e-3, 0.3, False),
    '57': (57, ['I1 0 t 5', 'R6 t 0 6', *cierra('', 't', '0'), 'R5 t m1 5', 'Vm1 m1 x1 0', 'L1 x1 0 2.5',
                'R20 t m2 20', 'Vm2 m2 x2 0', 'L2 x2 0 4'], {'i1': 'i(Vm1)', 'i2': 'i(Vm2)'}, [0.1, 0.2, 0.5, 1.2],
           0.2e-3, 2.5, False),
    '58': (58, ['V1 s 0 ' + escalon(0, 20), 'R1 s a 1', 'R3 a m 3', 'Vm m m2 0', 'L1 m2 0 0.25 IC=10'],
           {'vo': 'v(a)', 'i': 'i(Vm)'}, [0.01, 0.0625, 0.15], 50e-6, 0.3, True),
    '59': (59, ['Vs s 0 ' + escalon(0, 18), 'R6 s a 6', 'R3 a 0 3', 'R4 a b 4', 'L1 b 0 1.5'], {'vo': 'v(b)'},
           [0.05, 0.25, 0.6], 0.25e-3, 1.2, False),
    '60': (60, ['I1 0 a ' + escalon(0, 4), 'R5 a 0 5', 'L1 a 0 8', 'R20 a 0 20'], {'v': 'v(a)'},
           [0.5, 2.0, 5.0], 2e-3, 10.0, False),
    '61': (61, ['I1 0 a ' + escalon(5, 10), 'R4 a 0 4', 'Vm a a2 0', 'L1 a2 0 0.5'], {'i': 'i(Vm)', 'v': 'v(a)'},
           [0.02, 0.125, 0.3], 0.1e-3, 0.6, False),
    '62': (62, ['V1 p 0 ' + escalon(0, 1, 1.0), 'R3 p a 3', 'Vm a a2 0', 'L1 a2 0 2', 'R6 a q 6',
                'V2 q 0 ' + escalon(0, 1)], {'i': 'i(Vm)'}, [0.5, 0.999, 1.5, 4.0], 1e-3, 6.0, False),
    '63': (63, ['V1 s 0 ' + escalon(10, 0), 'R5 s a 5', 'R20 a 0 20', 'Vm a a2 0', 'L1 a2 0 0.5'],
           {'i': 'i(Vm)', 'v': 'v(a)'}, [0.02, 0.125, 0.3], 0.1e-3, 0.6, False),
    '64': (64, ['V10 T M 10', 'R6 T N 6', 'R3 N M 3', 'R2 M 0 2', *cierra('', 'M', '0'), 'L1 N 0 4'],
           {'vo': 'v(N)-v(M)'}, [0.5, 2.0, 5.0], 2e-3, 10.0, False),
    '66': (66, ['Vs s 0 ' + escalon(0, 1), 'R20 s n 20k', 'R50 n o 50k', 'C1 n o 0.5u', 'E1 o 0 0 n 1e6'],
           {'vo': 'v(o)'}, [0.005, 0.025, 0.06], 25e-6, 0.12, False),
    '67': (67, ['E1 o 0 p o 1e6', 'Ra l o 10k', 'Rb l p 10k', 'Rc l 0 10k', 'C1 p 0 1u IC=5'], {'vo': 'v(o)'},
           [0.005, 0.03, 0.08], 30e-6, 0.15, True),
    '68': (68, ['V4 s 0 4', *cierra('', 's', 'p'), 'Rp p 0 1', 'E1 o 0 p n 1e6', 'Ra n 0 10k', 'Rb n o 10k',
                'C1 o 0 25u'], {'vo': 'v(o)'}, [0.001, 0.01, 0.1], 10e-6, 0.2, False),
    '69': (69, ['V4 s 0 4', 'R10 s k 10k', *cierra('', 'k', 'n'), 'R20 n m 20k', 'R100 m o 100k', 'C1 n o 25m',
                'E1 o 0 0 n 1e6'], {'vo': 'v(o)'}, [500.0, 3000.0, 6000.0], 3.0, 9000.0, False),
    '70': (70, ['Vs s 0 0.02', *cierra('', 's', 'p'), 'Rp p 0 1', 'E1 o 0 p n 1e6', 'R20 n 0 20k', 'C1 n o 5u'],
           {'vo': 'v(o)'}, [0.1, 0.5, 1.0], 1e-3, 1.2, False),
    '71': (71, ['Vs p 0 ' + escalon(0, 3), 'E1 o 0 p n 1e6', 'Ra n 0 10k', 'Rb n o 10k', 'R20 o c 20k',
                'C1 c 0 10u'], {'v': 'v(c)'}, [0.05, 0.2, 0.6], 0.2e-3, 1.2, False),
    '72': (72, ['Vs p 0 ' + escalon(0, 3), 'E1 o 0 p o 1e6', 'C1 o c 10u IC=-2', 'Vm c c2 0', 'R1 c2 0 10k'],
           {'io': 'i(Vm)', 'v': 'v(o)-v(c)'}, [0.02, 0.1, 0.3], 0.1e-3, 0.6, True),
    '73': (73, ['Vs s 0 ' + escalon(0, 4), 'R1 s x 10k', 'C1 x n 20u IC=1', 'Rf n o 20k', 'E1 o 0 0 n 1e6'],
           {'vo': 'v(o)', 'v': 'v(x)-v(n)'}, [0.05, 0.2, 0.6], 0.2e-3, 1.2, True),
    '74': (74, ['I1 0 a ' + escalon(0, 10e-6), 'C1 a n 2u', 'R50 a n 50k', 'R10 n o 10k', 'E1 o 0 0 n 1e6'],
           {'vo': 'v(o)'}, [0.01, 0.1, 0.5], 0.1e-3, 1.0, False),
    '75': (75, ['Vs p 0 ' + escalon(0, 4), 'E1 o 0 p n 1e6', 'R20 n 0 20k', 'R10 n x 10k', 'C1 n x 2u IC=1',
                'Vm x o 0'], {'vo': 'v(o)', 'v': 'v(n)-v(x)'}, [0.005, 0.02, 0.06], 20e-6, 0.12, True),
}  # fmt: skip


@pytest.mark.parametrize('clave', list(CASOS_SPICE))
def test_spice_tran(spice, tmp_path, clave):
    n, lineas, sondas, instantes, paso, fin, uic = CASOS_SPICE[clave]
    medidas = simular(spice, tmp_path, f'problema_7_{clave}', lineas, sondas, instantes, paso, fin, uic)
    senales = getattr(s, f'senales_7_{n}')()
    for senal, valores in medidas.items():
        esperados = [float(senales[senal](t)) for t in instantes]
        escala = max(abs(x) for x in esperados)
        assert valores == pytest.approx(esperados, rel=2e-3, abs=2e-3 * escala), (clave, senal)


def test_7_55_llave_en_sentido_contrario_da_otra_respuesta(spice, tmp_path):
    """La otra lectura de la llave del 7.55 (de la rama de 20 V a la de 24 V) daría 96(1 − e^(−4t)): se documenta."""
    lineas = [x.replace('PWL(0 1 1n 0)', 'TMP').replace('PWL(0 0 1n 1)', 'PWL(0 1 1n 0)').replace('TMP',
              'PWL(0 0 1n 1)') for x in CASOS_SPICE['55'][1]]  # fmt: skip
    medidas = simular(spice, tmp_path, 'p755inv', lineas, {'v': 'v(Q)'}, [0.25], 0.25e-3, 1.0)
    assert medidas['v'][0] == pytest.approx(96.0 * (1.0 - math.exp(-1.0)), rel=2e-3)


# --- Primera comprobación: netlists de la sección 7.8 ---


@pytest.mark.parametrize('n', range(76, 82))
def test_netlists_de_la_seccion_7_8(spice, n):
    """Cada medida «<señal>_<k>» de problema-7-N.cir coincide con senales_7_N()[<señal>] en su instante."""
    ruta = AQUI / f'problema-7-{n}.cir'
    medidas = re.findall(r'(?im)^meas tran (\w+)_(\d+) find .+ at=(\S+)$', ruta.read_text(encoding='utf-8'))
    assert medidas
    valores = spice(ruta)
    senales = {k.lower(): f for k, f in getattr(s, f'senales_7_{n}')().items()}
    for senal, k, t in medidas:
        esperado = float(senales[senal.lower()](float(t)))
        assert valores[f'{senal}_{k}'.lower()] == pytest.approx(esperado, rel=2e-3, abs=1e-4), (n, senal, t)


# --- Primera comprobación: constantes de tiempo (descarga desde un valor inicial unitario) ---


def tau_spice(spice, tmp_path, nombre, lineas, sonda, tau, x0=1.0):
    """Mide la sonda en t = τ y 2τ, con el elemento cargado inicialmente (valor inicial x0 de la sonda, fijado con
    IC=); devuelve x(τ)/x0 y x(2τ)/x0.

    Usa la forma directa del fixture: una línea .tran y líneas .meas tran, sin bloque .control. (ngspice no mide en
    t = 0: queda fuera del intervalo; por eso se usa el valor inicial impuesto.)
    """
    ruta = tmp_path / f'{nombre}.cir'
    medidas = [f".meas tran x{k} find par('{sonda}') at={t}" for k, t in ((1, tau), (2, 2 * tau))]
    texto = [nombre, *lineas, f'.tran {tau / 2000} {3 * tau} 0 {tau / 2000} uic', *medidas, '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    v = spice(ruta)
    return np.array([v['x1'], v['x2']]) / x0


@pytest.mark.parametrize(
    ('nombre', 'lineas', 'sonda', 'tau'),
    [
        ('p72', ['R120 a 0 120', 'R80 a 0 80', 'R12 a c 12', 'C1 c 0 0.5m IC=1'], 'v(c)',
         s.problema_7_2()['τ [ms]'] * 1e-3),
        ('p73', ['C1 a 0 100p IC=1', 'R10 a b 10k', 'R40 b 0 40k', 'R20 b c 20k', 'R30 c 0 30k'], 'v(a)',
         s.problema_7_3()['τ [µs]'] * 1e-6),
        ('p714', ['R40 a 0 40k', 'R20 a b 20k', 'Vm b b2 0', 'L1 b2 0 5m IC=1', 'R10 b c 10k', 'R30 c 0 30k'],
         'i(Vm)', s.problema_7_14()['τ [µs]'] * 1e-6),
        ('p715a', ['R10 a b 10', 'R40 a b 40', 'R12 a 0 12', 'Vm b b2 0', 'L1 b2 0 5 IC=1'], 'i(Vm)',
         s.problema_7_15()['a) τ [s]']),
        ('p715b', ['R40 a 0 40', 'R8 a m 8', 'Vm m m2 0', 'L1 m2 0 20m IC=1', 'R160 a 0 160'], 'i(Vm)',
         s.problema_7_15()['b) τ [ms]'] * 1e-3),
        ('p716a', ['R1 a 0 3', 'R2 a m 5', 'Vm m m2 0', 'L1 m2 0 2 IC=1', 'R3 a 0 6'], 'i(Vm)',
         s.tau_7_16a(3.0, 5.0, 6.0, 2.0)),
        ('p716b', ['Vm t t2 0', 'L1 t2 m 2 IC=0.6', 'L2 t m 3 IC=0.4', 'R1 m 0 4', 'R2 m 0 12', 'R3 t 0 7'], 'i(Vm)',
         s.tau_7_16b(4.0, 12.0, 7.0, 2.0, 3.0)),
    ],
)  # fmt: skip
def test_constantes_de_tiempo_spice(spice, tmp_path, nombre, lineas, sonda, tau):
    """Con un solo elemento almacenador cargado, la respuesta cae a e^(−1) en τ y a e^(−2) en 2τ.

    En 7.16 b) las corrientes iniciales de L1 y L2 se reparten en la proporción L2:L1 (0.6 A y 0.4 A), para que no
    quede una corriente que circule sólo entre los dos inductores y no decaiga.
    """
    x0 = 0.6 if nombre == 'p716b' else 1.0
    relaciones = tau_spice(spice, tmp_path, nombre, lineas, sonda, tau, x0)
    assert relaciones == pytest.approx([math.exp(-1.0), math.exp(-2.0)], rel=2e-3)


def test_7_21_energia_en_regimen(spice, tmp_path):
    """Con la R calculada, el inductor lleva 1 A en régimen y guarda 1 J."""
    resistencia = s.problema_7_21()['R [Ω]']
    lineas = ['V1 s 0 60', 'R40 s a 40', 'R80 a 0 80', f'Rx a b {resistencia}', 'Vm b b2 0', 'L1 b2 0 2']
    m = simular(spice, tmp_path, 'p721', lineas, {'i': 'i(Vm)'}, [1.0], 1e-3, 1.5)
    assert 0.5 * 2.0 * m['i'][0] ** 2 == pytest.approx(1.0, rel=1e-4)


def test_7_85_oscilador_de_relajacion(spice, tmp_path):
    """La lámpara de neón se modela como un interruptor con histéresis (enciende a 75 V, apaga a 30 V) de 120 Ω.

    El interruptor de ngspice cambia de estado en el primer paso que cruza el umbral: el capacitor queda unas
    décimas de volt por debajo de 75 V o por encima de 30 V, lo que acorta el período en ~0.1 %; de ahí la
    tolerancia de 0.3 % para el período y de 5 % para el tiempo encendida (0.66 ms con pasos de 20 µs).
    """
    r = s.problema_7_85()
    ruta = tmp_path / 'p785.cir'
    lineas = [
        'p785', 'V1 s 0 120', 'R1 s c 4meg', 'C1 c 0 6u IC=30', 'S1 c 0 c 0 neon',
        '.model neon sw(vt=52.5 vh=22.5 ron=120 roff=1e12)', '.tran 1m 40 0 20u uic',
        '.meas tran t1 when v(c)=74.99 rise=1', '.meas tran t3 when v(c)=74.99 rise=2',
        '.meas tran ta when v(c)=74 fall=1', '.meas tran tb when v(c)=31 fall=1', '.end', '',
    ]  # fmt: skip
    ruta.write_text('\n'.join(lineas), encoding='utf-8')
    v = spice(ruta)
    assert v['t1'] == pytest.approx(r['b) t entre destellos [s]'], rel=1e-3)
    assert v['t3'] - v['t1'] == pytest.approx(r['periodo [s]'], rel=3e-3)
    # La bajada de 74 V a 31 V es una parte de la descarga de 75 V a 30 V, con la misma constante de tiempo.
    fraccion = math.log(74 / 31) / math.log(75 / 30)
    assert (v['tb'] - v['ta']) * 1e3 == pytest.approx(r['a) t encendida [ms]'] * fraccion, rel=0.05)


# --- Segunda comprobación: integración numérica de la ecuación diferencial (SciPy) ---


def dc_7_43():
    """v del nodo a antes de abrir la llave: (80 − v)/40 + 0.5·v/80 − v/80 = 0."""
    return float(np.linalg.solve([[1 / 40 + 1 / 80 - 0.5 / 80]], [80 / 40])[0])


def dc_7_55():
    """i del inductor antes de la maniobra: io = (4io − 24)/3 y la tensión 4io sobre 2 Ω."""
    io = float(np.linalg.solve([[3.0 - 4.0]], [-24.0])[0])
    return 4.0 * io / 2.0


def dc_7_56():
    """Corriente del inductor antes de abrir: nodo único con 2 A, 12, 20, 6 Ω (L en corto) y 5 Ω a 20 V."""
    v = (2.0 + 20.0 / 5.0) / (1 / 12 + 1 / 20 + 1 / 6 + 1 / 5)
    return v / 6.0


def nodo(conductancias_fuentes, inyeccion=0.0):
    """Tensión de un nodo con ramas (G, tensión del otro extremo) y una corriente inyectada."""
    g = sum(c for c, _ in conductancias_fuentes)
    return (inyeccion + sum(c * v for c, v in conductancias_fuentes)) / g


# clave: (problema, {señal: función de (t, x)}, f(t, x), x0, instantes, cortes)
CASOS_EDO = {
    '4': (4, {'v': lambda t, x: x[0]}, lambda t, x: [-x[0] / 2e3 / 10e-6], [40.0], [0.005, 0.02, 0.06], ()),
    '5': (5, {'vC': lambda t, x: x[0], 'i': lambda t, x: x[0] / 9.0}, lambda t, x: [-x[0] / 9.0 * 3.0],
          [24.0 * 4 / 6], [0.5, 3.0, 8.0], ()),
    '6': (6, {'v': lambda t, x: x[0]}, lambda t, x: [-x[0] / 2e3 / 40e-6], [4.0], [0.02, 0.08, 0.2], ()),
    '7': (7, {'vo': lambda t, x: x[0]}, lambda t, x: [((12 - x[0]) / 20e3 - x[0] / 30e3) / 2e-3], [8.0],
          [5.0, 24.0, 60.0], ()),
    '9': (9, {'vo': lambda t, x: x[0]}, lambda t, x: [-x[0] / 4e3 / 3e-3], [4.0], [2.0, 12.0, 30.0], ()),
    '10': (10, {'vo': lambda t, x: x[0]}, lambda t, x: [-x[0] / 3e3 / 20e-6], [9.0], [0.01, 0.06, 0.15], ()),
    '11': (11, {'io': lambda t, x: x[0]}, lambda t, x: [-(4 + 8) * x[0] / 4], [24 / (3 + par(4, 8)) * 4 / 12],
           [0.1, 0.4, 1.0], ()),
    '12': (12, {'i': lambda t, x: x[0]}, lambda t, x: [-4 * x[0] / 2], [12 / 3], [0.1, 0.5, 1.5], ()),
    '17': (17, {'i': lambda t, x: x[0], 'vo': lambda t, x: -1.0 * x[0]}, lambda t, x: [-(3 + 1) * x[0] / 0.25],
           [2.0], [0.01, 0.0625, 0.15], ()),
    '18': (18, {'i': lambda t, x: x[0], 'vo': lambda t, x: nodo([(1 / 2, 0.0), (1 / 3, 0.0)], x[0])},
           lambda t, x: [(0.0 - nodo([(1 / 2, 0.0), (1 / 3, 0.0)], x[0])) / 0.4], [1.0], [0.05, 0.3, 1.0], ()),
    '19': (19, {'i': lambda t, x: x[0]}, lambda t, x: [(-10 * x[0] - 40 * (x[0] - 0.5 * x[0])) / 6], [2.0],
           [0.05, 0.2, 0.6], ()),
    '22': (22, {'i': lambda t, x: x[0], 'v': lambda t, x: nodo([(1 / 5, 0.0), (1 / 20, 0.0)], -x[0])},
           lambda t, x: [(nodo([(1 / 5, 0.0), (1 / 20, 0.0)], -x[0]) - 1 * x[0]) / 2], [10.0], [0.1, 0.4, 1.0], ()),
    '23': (23, {'vo': lambda t, x: nodo([(1 / 2, 0.0), (1 / 4, 0.0)], -x[0]),
                'vx': lambda t, x: nodo([(1 / 2, 0.0), (1 / 4, 0.0)], -x[0]) / 4},
           lambda t, x: [nodo([(1 / 2, 0.0), (1 / 4, 0.0)], -x[0]) / (1 / 3)], [-(1 / 2 + 1 / 4) * 2.0],
           [0.05, 0.25, 0.6], ()),
    '35a': (35, {'a) v': lambda t, x: x[0]}, lambda t, x: [-2 * x[0]], [-1.0], [0.1, 0.5, 2.0], ()),
    '35b': (35, {'b) i': lambda t, x: x[0]}, lambda t, x: [3 * x[0] / 2], [2.0], [0.1, 0.5, 2.0], ()),
    '36a': (36, {'a) v': lambda t, x: x[0]}, lambda t, x: [1.0 - x[0]], [0.0], [0.1, 1.0, 3.0], ()),
    '36b': (36, {'b) v': lambda t, x: x[0]}, lambda t, x: [(3.0 + x[0]) / 2], [-6.0], [0.1, 1.0, 3.0], ()),
    '37': (37, {'v': lambda t, x: x[0]}, lambda t, x: [(10 - x[0]) / 4], [2.0], [1.0, 4.0, 10.0], ()),
    '38': (38, {'i': lambda t, x: x[0]}, lambda t, x: [2 - 3 * x[0]], [0.0], [0.1, 1 / 3, 1.0], ()),
    '39a': (39, {'a) v': lambda t, x: x[0]}, lambda t, x: [(20 - x[0]) / 4 / 2], [20 * 1 / 5], [2.0, 8.0, 20.0],
            ()),
    '39b': (39, {'b) v': lambda t, x: x[0]}, lambda t, x: [(12 - x[0]) / 3 / 2], [12 - 2 * 4], [1.0, 6.0, 15.0],
            ()),
    '40a': (40, {'a) v': lambda t, x: x[0]}, lambda t, x: [(4 - x[0]) / 2 / 3], [12.0], [1.0, 6.0, 15.0], ()),
    '40b': (40, {'b) v': lambda t, x: x[0]}, lambda t, x: [(6 - x[0] / 2) / 5], [6 * 2], [1.0, 5.0, 15.0], ()),
    '41': (41, {'v': lambda t, x: x[0]}, lambda t, x: [((12 - x[0]) / 6 - x[0] / 30) / 1], [0.0],
           [1.0, 5.0, 12.0], ()),
    '42a': (42, {'a) vo': lambda t, x: x[0]}, lambda t, x: [((12 - x[0]) / 2 - x[0] / 4) / 3], [0.0],
            [1.0, 4.0, 10.0], ()),
    '42b': (42, {'b) vo': lambda t, x: x[0]}, lambda t, x: [-x[0] / 4 / 3], [12 * 4 / 6], [2.0, 12.0, 30.0], ()),
    '43': (43, {'i': lambda t, x: x[0] / 80}, lambda t, x: [(0.5 * x[0] / 80 - x[0] / 80) / 3], [dc_7_43()],
           [100.0, 480.0, 1200.0], ()),
    '44': (44, {'v': lambda t, x: x[0], 'i': lambda t, x: (12 - x[0]) / 6 - x[0] / 3},
           lambda t, x: [((12 - x[0]) / 6 - x[0] / 3) / 2], [30 * 3 / 9], [0.5, 4.0, 10.0], ()),
    '45': (45, {'vo': lambda t, x: x[0]},
           lambda t, x: [(nodo([(1 / 20e3, 6.0), (1 / 40, 0.0), (1 / 10e3, x[0])]) - x[0]) / 10e3 / 3e-6], [1.0],
           [0.005, 0.03, 0.08], ()),
    '46': (46, {'v': lambda t, x: x[0]},
           lambda t, x: [(nodo([(1 / 6, 0.0), (1 / 2, x[0])], 5.0) - x[0]) / 2 / 0.25], [0.0], [0.5, 2.0, 5.0], ()),
    '47': (47, {'v': lambda t, x: x[0]},
           lambda t, x: [(2 * 3 * escalon_numerico(t, 1) + 8 * 3 * escalon_numerico(t) - x[0]) / 10 / 0.1], [0.0],
           [0.5, 0.999, 1.5, 3.0], (1.0,)),
    '48': (48, {'v': lambda t, x: x[0], 'i': lambda t, x: -x[0] / 30}, lambda t, x: [-x[0] / 30 / 0.1], [10.0],
           [0.5, 3.0, 8.0], ()),
    '49': (49, {'v': lambda t, x: x[0]},
           lambda t, x: [(nodo([(1 / 4, 0.0), (1 / 6, x[0])], 2 * (escalon_numerico(t) - escalon_numerico(t, 1)))
                          - x[0]) / 6 / 0.5], [0.0], [0.5, 0.999, 1.5, 6.0], (1.0,)),
    '50': (50, {'ix': lambda t, x: nodo([(1 / 1e3, 0.0), (1 / 1e3, x[0])], 0.03) / 1e3},
           lambda t, x: [((nodo([(1 / 1e3, 0.0), (1 / 1e3, x[0])], 0.03) - x[0]) / 1e3 - x[0] / 2e3) / 0.25e-3],
           [0.0], [0.05, 0.25, 0.8], ()),
    '51': (51, {'i': lambda t, x: x[0]}, lambda t, x: [(10 - 5 * x[0]) / 2], [0.5], [0.1, 0.4, 1.2], ()),
    '52': (52, {'i': lambda t, x: x[0]}, lambda t, x: [nodo([(1 / 10, 20.0), (1 / 40, 0.0)], -x[0]) / 5],
           [20 / 10], [0.1, 0.6, 2.0], ()),
    '53a': (53, {'a) i': lambda t, x: x[0]}, lambda t, x: [-2 * x[0] / 4], [25 / 5], [0.5, 2.0, 5.0], ()),
    '53b': (53, {'b) i': lambda t, x: x[0]}, lambda t, x: [-2 * x[0] / 3], [6.0], [0.3, 1.5, 4.0], ()),
    '54a': (54, {'a) i': lambda t, x: x[0]},
            lambda t, x: [(nodo([(1 / 4, 0.0), (1 / 12, 0.0)], 2 - x[0]) - 4 * x[0]) / 3.5], [2 * 4 / 8],
            [0.1, 0.5, 1.5], ()),
    '54b': (54, {'b) i': lambda t, x: x[0]},
            lambda t, x: [(nodo([(1 / 2, 10.0), (1 / 6, 24.0)], -x[0]) - 3 * x[0]) / 2], [10 / 5],
            [0.1, 0.4444, 1.5], ()),
    '55': (55, {'v': lambda t, x: 2 * x[0]}, lambda t, x: [-2 * x[0] / 0.5], [dc_7_55()], [0.05, 0.25, 0.6], ()),
    '56': (56, {'v': lambda t, x: nodo([(1 / 20, 0.0), (1 / 5, 20.0)], -x[0]) - 6 * x[0]},
           lambda t, x: [(nodo([(1 / 20, 0.0), (1 / 5, 20.0)], -x[0]) - 6 * x[0]) / 0.5], [dc_7_56()],
           [0.01, 0.05, 0.15], ()),
    '57': (57, {'i1': lambda t, x: x[0], 'i2': lambda t, x: x[1]}, lambda t, x: [-5 * x[0] / 2.5, -20 * x[1] / 4],
           [nodo([(1 / 6, 0), (1 / 5, 0), (1 / 20, 0)], 5) / 5, nodo([(1 / 6, 0), (1 / 5, 0), (1 / 20, 0)], 5) / 20],
           [0.1, 0.2, 0.5, 1.2], ()),
    '58': (58, {'i': lambda t, x: x[0], 'vo': lambda t, x: 20 - 1 * x[0]}, lambda t, x: [(20 - 4 * x[0]) / 0.25],
           [10.0], [0.01, 0.0625, 0.15], ()),
    '59': (59, {'vo': lambda t, x: nodo([(1 / 6, 18.0), (1 / 3, 0.0)], -x[0]) - 4 * x[0]},
           lambda t, x: [(nodo([(1 / 6, 18.0), (1 / 3, 0.0)], -x[0]) - 4 * x[0]) / 1.5], [0.0], [0.05, 0.25, 0.6],
           ()),
    '60': (60, {'v': lambda t, x: (4 - x[0]) * par(5, 20)}, lambda t, x: [(4 - x[0]) * par(5, 20) / 8], [0.0],
           [0.5, 2.0, 5.0], ()),
    '61': (61, {'i': lambda t, x: x[0], 'v': lambda t, x: 4 * (10 - x[0])}, lambda t, x: [4 * (10 - x[0]) / 0.5],
           [5.0], [0.02, 0.125, 0.3], ()),
    '62': (62, {'i': lambda t, x: x[0]},
           lambda t, x: [nodo([(1 / 3, escalon_numerico(t, 1)), (1 / 6, escalon_numerico(t))], -x[0]) / 2], [0.0],
           [0.5, 0.999, 1.5, 4.0], (1.0,)),
    '63': (63, {'i': lambda t, x: x[0], 'v': lambda t, x: -x[0] * par(5, 20)},
           lambda t, x: [-x[0] * par(5, 20) / 0.5], [10 / 5], [0.02, 0.125, 0.3], ()),
    '64': (64, {'vo': lambda t, x: nodo([(1 / 6, 10.0), (1 / 3, 0.0)], -x[0])},
           lambda t, x: [nodo([(1 / 6, 10.0), (1 / 3, 0.0)], -x[0]) / 4],
           [10 * par(3, 2) / (6 + par(3, 2)) / 2], [0.5, 2.0, 5.0], ()),
    '65': (65, {'i': lambda t, x: x[0]},
           lambda t, x: [nodo([(1 / 5, 10 * (escalon_numerico(t) - escalon_numerico(t, 1))), (1 / 20, 0.0)], -x[0])
                         / 2], [0.0], [0.25, 0.999, 1.5, 3.0], (1.0,)),
    '66': (66, {'vo': lambda t, x: x[0]}, lambda t, x: [-(1 / 20e3 + x[0] / 50e3) / 0.5e-6], [0.0],
           [0.005, 0.025, 0.06], ()),
    '67': (67, {'vo': lambda t, x: x[0]},
           lambda t, x: [(nodo([(1 / 10e3, x[0]), (1 / 10e3, x[0]), (1 / 10e3, 0.0)]) - x[0]) / 10e3 / 1e-6], [5.0],
           [0.005, 0.03, 0.08], ()),
    '69': (69, {'vo': lambda t, x: x[0]}, lambda t, x: [-(4 / 10e3 + x[0] / 120e3) / 25e-3], [0.0],
           [500.0, 3000.0, 6000.0], ()),
    '70': (70, {'vo': lambda t, x: x[0]}, lambda t, x: [0.02 / 20e3 / 5e-6], [0.02], [0.1, 0.5, 1.0], ()),
    '71': (71, {'v': lambda t, x: x[0]}, lambda t, x: [(2 * 3 - x[0]) / 20e3 / 10e-6], [0.0], [0.05, 0.2, 0.6], ()),
    '72': (72, {'v': lambda t, x: x[0], 'io': lambda t, x: (3 - x[0]) / 10e3},
           lambda t, x: [(3 - x[0]) / 10e3 / 10e-6], [-2.0], [0.02, 0.1, 0.3], ()),
    '73': (73, {'v': lambda t, x: x[0], 'vo': lambda t, x: -20e3 * (4 - x[0]) / 10e3},
           lambda t, x: [(4 - x[0]) / 10e3 / 20e-6], [1.0], [0.05, 0.2, 0.6], ()),
    '75': (75, {'v': lambda t, x: x[0], 'vo': lambda t, x: 4 - x[0]},
           lambda t, x: [(-4 / 20e3 - x[0] / 10e3) / 2e-6], [1.0], [0.005, 0.02, 0.06], ()),
    '77': (77, {'v': lambda t, x: x[0]}, lambda t, x: [-(x[0] + 30 * 20 / 25) / (6 + par(20, 5)) / 0.1],
           [5 * par(4, 6) - 30 * 20 / 25], [0.2, 1.0, 3.0], ()),
    '78': (78, {'i': lambda t, x: x[0]},
           lambda t, x: [(nodo([(1 / 3, 108.0), (1 / 6, 0.0)], -x[0]) - 4 * x[0]) / 2],
           [nodo([(1 / 6, 108.0), (1 / 6, 0.0), (1 / 4, 0.0)]) / 4], [0.1, 0.3, 1.0], ()),
    '79': (79, {'io': lambda t, x: x[0]}, lambda t, x: [nodo([(1 / 8, -4.0), (1 / 4, 0.0)], -x[0]) / 0.1],
           [12 / 3], [0.01, 0.0375, 0.1], ()),
    '80': (80, {'iL': lambda t, x: x[0], 'vo': lambda t, x: -x[0] * par(6, 3)},
           lambda t, x: [-x[0] * par(6, 3) / 4], [30 / 10], [0.5, 2.0, 6.0], ()),
}  # fmt: skip


@pytest.mark.parametrize('clave', list(CASOS_EDO))
def test_edo_scipy(clave):
    n, salidas, f, x0, instantes, cortes = CASOS_EDO[clave]
    estados = integrar(f, x0, instantes, cortes)
    senales = getattr(s, f'senales_7_{n}')()
    for senal, salida in salidas.items():
        obtenidos = [salida(t, x) for t, x in zip(instantes, estados, strict=True)]
        esperados = [float(senales[senal](t)) for t in instantes]
        escala = max(abs(x) for x in esperados)
        assert obtenidos == pytest.approx(esperados, rel=1e-6, abs=1e-8 * escala), (clave, senal)


# --- Otras comprobaciones ---


def test_7_1_7_8_7_13_7_20_datos_consistentes():
    """Los R, C y L calculados reproducen las dos funciones dadas en cada enunciado."""
    r = s.problema_7_1()
    resistencia, capacitancia = r['a) R [kΩ]'] * 1e3, r['a) C [µF]'] * 1e-6
    assert 1 / (resistencia * capacitancia) == pytest.approx(200.0) and 56.0 / resistencia == pytest.approx(8e-3)
    r = s.problema_7_8()
    assert 1 / (r['a) R [Ω]'] * r['a) C [mF]'] * 1e-3) == pytest.approx(4.0)
    energia = quad(lambda t: (10 * math.exp(-4 * t)) ** 2 / 50, 0, r['d) t 50 % [ms]'] * 1e-3)[0]
    assert energia == pytest.approx(0.5 * r['c) w(0) [J]'], rel=1e-8)
    r = s.problema_7_13()
    assert r['a) R [kΩ]'] * 1e3 / r['a) L [H]'] == pytest.approx(1000.0)
    w = quad(lambda t: 20 * math.exp(-1000 * t) * 4e-3 * math.exp(-1000 * t), 0, 0.5e-3)[0]
    assert w * 1e6 == pytest.approx(r['b) w [µJ]'], rel=1e-8)
    r = s.problema_7_20()
    w10 = quad(lambda t: 120 * math.exp(-50 * t) * 30 * math.exp(-50 * t), 0, 10e-3)[0]
    assert w10 / r['c) w(0) [J]'] == pytest.approx(r['d) fracción en 10 ms'], rel=1e-8)
    assert r['a) R [Ω]'] / r['a) L [H]'] == pytest.approx(50.0)


@pytest.mark.parametrize('n', [24, 25, 26, 27, 28])
def test_funciones_singulares(n):
    """Las expresiones con u y r coinciden con las señales definidas por tramos, evaluadas lejos de los saltos."""
    tramos = {
        24: {'a) v': [(-1, 0), (1, -5)], 'b) i': [(0.5, 0), (2, -10), (4, 10), (6, 0)],
             'c) x': [(0.5, 0), (1.5, 0.5), (2.5, 1), (3.5, 0.5), (5, 0)], 'd) y': [(-1, 2), (0.5, -5), (2, 0)]},
        25: {'a) i': [(-3, 0), (0, 1), (3, 2)], 'b) v': [(-1, 0), (1.5, 1.5), (4, 3), (6, 7), (9, -1)]},
        26: {'a) v1': [(-2, 0), (-0.5, 1), (0.5, -1), (2, 0)], 'b) v2': [(1, 0), (2.5, 1.5), (3.5, 0.5), (5, 0)],
             'c) v3': [(1, 0), (3, 2), (5, 4), (7, 0)], 'd) v4': [(0.5, 0), (1.5, -1.5), (3, 0)]},
        27: {'v': [(-2, 0), (-0.5, 5), (0.5, 15), (1.5, -10), (3, 5)]},
        28: {'i': [(-1, 0), (0.5, 0.5), (1.5, 1), (2.5, -0.5), (3.5, -1), (5, 0)]},
    }[n]  # fmt: skip
    senales = getattr(s, f'senales_7_{n}')()
    for clave, puntos in tramos.items():
        for t, esperado in puntos:
            assert float(senales[clave](t)) == pytest.approx(esperado), (n, clave, t)


def test_impulsos_e_integrales():
    """7.30–7.33: el impulso se aproxima con una gaussiana angosta y se integra con quad."""

    def delta(t, t0, ancho=1e-4):
        return math.exp(-((t - t0) ** 2) / (2 * ancho**2)) / (ancho * math.sqrt(2 * math.pi))

    def con_impulso(f, t0):
        return quad(lambda t: f(t) * delta(t, t0), t0 - 0.01, t0 + 0.01, points=[t0], limit=200)[0]

    r = s.problema_7_30()
    assert con_impulso(lambda t: 4 * t**2, 1.0) == pytest.approx(r['a)'], rel=1e-6)
    assert con_impulso(lambda t: 4 * t**2 * math.cos(2 * math.pi * t), 0.5) == pytest.approx(r['b)'], rel=1e-5)
    r = s.problema_7_31()
    assert con_impulso(lambda t: math.exp(-4 * t**2), 2.0) == pytest.approx(r['a)'], rel=1e-5)
    b = con_impulso(lambda t: 5 + math.exp(-t) + math.cos(2 * math.pi * t), 0.0)
    assert b == pytest.approx(r['b)'], rel=1e-6)
    r = s.problema_7_32()
    assert quad(lambda t: max(t - 1, 0.0), 0, 4, points=[1])[0] == pytest.approx(r['b)'])
    assert con_impulso(lambda t: (t - 6) ** 2, 2.0) == pytest.approx(r['c)'], rel=1e-6)
    for t in (-0.5, 0.5, 3.0):
        assert quad(lambda x: 1.0 if x > 0 else 0.0, 1, t, points=[0] if t < 0 else None)[0] == pytest.approx(
            t - 1 if t > 0 else -1.0
        )
    corriente = quad(lambda t: 20e-3 * delta(t, 2.0), 1.9, 2.1, points=[2.0], limit=200)[0] / 10e-3
    assert corriente == pytest.approx(float(s.senales_7_33()['i'](3.0)), rel=1e-6)
    assert float(s.senales_7_33()['i'](1.0)) == 0.0


def test_7_34_derivadas_numericas():
    """Las partes regulares de las derivadas coinciden con diferencias finitas; los saltos dan los impulsos."""
    h = 1e-6
    for t in (3.5, 5.0):
        f = (math.sin(4 * (t + h)) - math.sin(4 * (t - h))) / (2 * h)
        assert f == pytest.approx(4 * math.cos(4 * t), rel=1e-6)
    assert math.sin(12.0) == pytest.approx(-0.5366, abs=1e-4)
    assert '-0.5366' in s.problema_7_34()['c)']
    for t in (6.5, 8.0):
        assert (float(s.r(t + h - 6)) - float(s.r(t - h - 6))) / (2 * h) == pytest.approx(1.0)


def test_aplicaciones_por_integracion():
    """7.83, 7.84, 7.86, 7.87, 7.91: el instante o el valor pedido sale de integrar la ecuación con un evento."""

    def instante(f, x0, nivel, fin):
        evento = lambda t, x: x[0] - nivel  # noqa: E731
        evento.terminal = True
        sol = solve_ivp(f, (0, fin), [x0], events=evento, rtol=1e-10, atol=1e-12)
        return sol.t_events[0][0]

    r = s.problema_7_83()
    t = instante(lambda t, x: [(120 - x[0]) / 34e6 / 15e-6], 0.0, 85.6, 5000)
    assert t == pytest.approx(r['t [s]'], rel=1e-6) and 4000 / t == pytest.approx(r['velocidad [m/s]'], rel=1e-6)
    t = instante(lambda t, x: [(1.0 - 8 * x[0]) / 160e-3], 0.0, 0.6 / 8, 1.0)
    assert t * 1e3 == pytest.approx(s.problema_7_84()['t 60 % [ms]'], rel=1e-6)
    r = s.problema_7_86()
    for clave, resistencia in (('t mínimo [s]', 100e3), ('t máximo [s]', 1e6)):
        t = instante(lambda t, x, resistencia=resistencia: [(12 - x[0]) / resistencia / 2e-6], 0.0, 8.0, 10.0)
        assert t == pytest.approx(r[clave], rel=1e-6)
    sol = solve_ivp(lambda t, x: [-(100 + 400) * x[0] / 50], (0, 0.1), [120 / 100], rtol=1e-10, atol=1e-12)
    assert sol.y[0, -1] == pytest.approx(s.problema_7_87()['i 400 Ω en 100 ms [A]'], rel=1e-6)
    resistencia = s.problema_7_91()['R [Ω]']
    sol = solve_ivp(lambda t, x: [-resistencia * x[0] / 2], (0, 5), [12 / 50], rtol=1e-10, atol=1e-12)
    assert sol.y[0, -1] == pytest.approx(10e-3, rel=1e-6)


def test_diseños_de_la_seccion_7_9_y_mayor_extension():
    """7.82, 7.88–7.90 y 7.92: los valores elegidos cumplen las condiciones pedidas."""
    assert s.problema_7_82()['R [Ω]'] * 100e-6 == pytest.approx(3e-3)
    r = s.problema_7_88()
    tau = 300e3 * 200e-12
    assert tau == pytest.approx(0.1 * r['a) T mínimo [µs]'] * 1e-6) and tau == pytest.approx(
        10 * r['b) T máximo [µs]'] * 1e-6
    )
    assert s.problema_7_89()['L máximo [H]'] / 200e3 == pytest.approx(0.1 * 10e-6)
    r = s.problema_7_90()
    rs, cs = r['Rs [kΩ]'] * 1e3, r['Cs [pF]'] * 1e-12
    assert rs / (6e6 + rs) == pytest.approx(0.1) and par(6e6, rs) * cs == pytest.approx(15e-6)
    i = s.senales_7_92()['i']
    tiempos = np.linspace(0, 2e-3, 2001)
    rampa = 10 * tiempos / 2e-3
    assert float(i(1e-3)) == pytest.approx(4e-9 * np.gradient(rampa, tiempos)[1000])
    assert float(i(2.002e-3)) * 1e3 == pytest.approx(s.problema_7_92()['i bajada [mA]'])

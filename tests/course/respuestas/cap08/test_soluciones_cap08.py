"""Pruebas de las soluciones del capítulo 8: completitud y comprobaciones independientes de cada transitorio.

1. ngspice: cada circuito se vuelve a escribir como netlist, con las llaves como interruptores controlados por una
   fuente PWL que cambia en t = 1 ns (así el valor inicial sale del punto de operación que calcula el simulador) y las
   funciones escalón como fuentes PWL. Se usa la forma directa del fixture `spice`: una línea .tran y líneas
   .meas tran que miden cada señal en varios instantes. Las ecuaciones diferenciales dadas sin circuito se simulan con
   un circuito RLC serie análogo (L = 1 H, R = a1, C = 1/a0), cuya tensión del capacitor cumple la misma ecuación.
2. SciPy: las ecuaciones del circuito después de la maniobra, escritas con la LCK y la LTK, se integran con solve_ivp
   desde valores iniciales calculados aparte (análisis de cd del circuito anterior a la maniobra).
3. Amortiguamiento: α y ω0 se calculan aparte (R/2L o 1/2RC y 1/√(LC), o la matriz del sistema de la prueba 2) y se
   comparan con las raíces y el tipo de respuesta del módulo.
4. Dualidad: el circuito original (por nodos, leído de la figura) y el dual del módulo se resuelven con un análisis
   nodal modificado propio, a varias frecuencias complejas s; las corrientes de malla del original deben ser iguales
   a las tensiones de nodo del dual.

En todos los casos se compara con la función numérica senales_8_N()[señal](t) del módulo de soluciones.
"""

import inspect
import math
import pathlib
import re

import numpy as np
import pytest
import soluciones_cap08 as s
from scipy.integrate import solve_ivp

RAIZ = pathlib.Path(__file__).resolve().parents[4]
AQUI = RAIZ / 'src' / 'course' / 'respuestas' / 'cap08'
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


def pasa(nombre, comun, desde, hacia):
    """Llave de dos vías que une el común con «hacia» (≈0.3 ns) antes de soltar «desde» (≈0.8 ns)."""
    return [
        f'Sw{nombre}d {comun} {desde} ctl{nombre}d 0 llave',
        f'Vctl{nombre}d ctl{nombre}d 0 PWL(0 1 0.5n 1 1n 0)',
        f'Sw{nombre}h {comun} {hacia} ctl{nombre}h 0 llave',
        f'Vctl{nombre}h ctl{nombre}h 0 PWL(0 0 0.5n 1)',
    ]


def escalon(antes, despues):
    """Valores de una fuente PWL que pasa de antes a despues en t = 0 (flanco de 1 ns)."""
    return f'PWL(0 {antes} 1n {despues})'


def analogo(a1, a0, x0, dx0, derecha):
    """RLC serie con L = 1 H, R = a1 y C = 1/a0 cuya tensión v(n) cumple x'' + a1x' + a0x = derecha."""
    c = 1.0 / a0
    lineas = [f'V1 s 0 {derecha * c}']
    lineas += [f'R1 s m {a1}', f'L1 m n 1 IC={c * dx0}'] if a1 else [f'L1 s n 1 IC={c * dx0}']
    return [*lineas, f'C1 n 0 {c} IC={x0}']


def simular(spice, tmp_path, nombre, lineas, sondas, instantes, paso, fin, uic=False):
    """Corre un .tran y mide cada expresión de sondas ({clave: expresión}) en los instantes; {clave: [valores]}."""
    medidas = [
        f".meas tran m{k}x{j} find par('{expresion}') at={t}"
        for k, expresion in enumerate(sondas.values())
        for j, t in enumerate(instantes)
    ]
    analisis = f'.tran {paso} {fin} 0 {paso}{" uic" if uic else ""}'
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, *lineas, LLAVE, analisis, *medidas, '.end', '']), encoding='utf-8')
    v = spice(ruta)
    return {clave: [v[f'm{k}x{j}'] for j in range(len(instantes))] for k, clave in enumerate(sondas)}


def integrar(f, x0, instantes):
    """Integra dx/dt = f(t, x) desde t = 0 con solve_ivp (LSODA, tolerancias finas); x en cada instante."""
    sol = solve_ivp(f, (0.0, max(instantes)), np.asarray(x0, dtype=float), method='LSODA', rtol=1e-10, atol=1e-12,
                    dense_output=True)  # fmt: skip
    return [sol.sol(t) for t in instantes]


def todas_las_senales():
    """[(problema, nombre, SegundoOrden)] de todas las funciones senales_8_N del módulo."""
    resultado = []
    for n in s.PROBLEMAS:
        for clave, f in getattr(s, f'senales_8_{n}', dict)().items():
            if isinstance(f, s.SegundoOrden):
                resultado.append((n, clave, f))
    return resultado


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_8_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 84))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_8_{n}')()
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
    """Evalúa una fórmula KaTeX del módulo («2 + e^{-t}(4\\cos(2t) - \\sin(2t))», «(3 - 9t)e^{-5t}») en t."""
    expresion = re.sub(r'\\times 10\^\{(-?\d+)\}', r'*10**(\1)', texto.strip('$'))
    expresion = expresion.replace('\\cos', 'cos').replace('\\sin', 'sin')
    expresion = expresion.replace('e^{', 'exp(').replace('}', ')')
    expresion = re.sub(r'(\d|\)|t)(?=[a-z(])', r'\1*', expresion)
    return eval(expresion, {'exp': math.exp, 'cos': math.cos, 'sin': math.sin, 't': t})  # noqa: S307 (texto propio)


def test_formulas_coinciden_con_las_funciones():
    """Cada fórmula de las respuestas reproduce, con 4 cifras, la función numérica con la que se calculó."""
    revisadas = 0
    for n, clave, f in todas_las_senales():
        rapida = max(abs(r) for r in f.raices)
        lenta = min((abs(r) for r in f.raices if abs(r) > 1e-9 * rapida), default=rapida)
        instantes = [k / rapida for k in (0.0, 0.3, 1.0)] + [k / lenta for k in (0.3, 1.0, 3.0)]
        # El redondeo a 4 cifras de cada constante deja un error relativo a la mayor de ellas.
        escala = max(abs(f.final), abs(f.inicial), *(abs(c) for c in f.coef)) or 1.0
        for t in instantes:
            esperado = float(f(t))
            assert evaluar_formula(f.latex(), t) == pytest.approx(esperado, rel=2e-3, abs=2e-3 * escala), (n, clave)
        revisadas += 1
    assert revisadas > 70


def test_valor_y_derivada_iniciales_de_cada_respuesta():
    """f(0) = x(0+), la derivada numérica coincide con f.derivada() y ésta parte de dx/dt(0+)."""
    for n, clave, f in todas_las_senales():
        assert float(f(0.0)) == pytest.approx(f.inicial, abs=1e-9 * max(1.0, abs(f.inicial))), (n, clave)
        derivada = f.derivada()
        assert float(derivada(0.0)) == pytest.approx(f.derivada0, rel=1e-9, abs=1e-9), (n, clave)
        t = 0.3 / max(abs(r) for r in f.raices)
        h = 1e-6 * t
        numerica = (float(f(t + h)) - float(f(t - h))) / (2 * h)
        escala = max(abs(numerica), abs(f.derivada0), 1e-12)
        assert float(derivada(t)) == pytest.approx(numerica, rel=1e-5, abs=1e-6 * escala), (n, clave)


# --- Primera comprobación: ngspice .tran ---

# clave: (problema, líneas de la netlist, {señal: expresión ngspice}, instantes, paso, fin, uic)
CASOS_SPICE = {
    '1': (1, ['V1 s 0 12', *abre('', 's', 'a'), 'R6 a m 6', 'Vm m m2 0', 'L1 m2 0 2', 'R4 a c 4', 'C1 c 0 0.4'],
          {'i': 'i(Vm)', 'v': 'v(c)'}, [0.2, 1.0, 5.0], 1e-3, 6.0, False),
    '2': (2, ['V1 s 0 80', 'R25 s b 25k', 'R60 b k 60k', *cierra('', 'k', '0'), 'R20 b c 20k', 'Vmc c c2 0',
              'C1 c2 0 1u', 'Vml c l2 0', 'L1 l2 0 2m'],
          {'iR': '(v(s)-v(b))/25000', 'iL': 'i(Vml)', 'iC': 'i(Vmc)'}, [5e-5, 2e-4, 1e-3], 1e-7, 1.2e-3, False),
    '3': (3, ['R10 a 0 10', 'I1 0 a ' + escalon(0, 2), 'C1 a m 0.25', 'V10 m 0 10', 'R40 a b 40', 'Vm b b2 0',
              'L1 b2 0 0.125'], {'iL': 'i(Vm)', 'vC': 'v(a)-v(m)', 'vR': 'v(a)'}, [0.005, 0.5, 3.0], 1e-4, 4.0, False),
    '4': (4, ['V1 s 0 ' + escalon(40, 0), 'R3 s x 3', 'Vm x x2 0', 'L1 x2 a 0.25', 'C1 a 0 0.1', 'R5 a 0 5',
              'I1 0 a ' + escalon(0, 4)], {'v': 'v(a)', 'i': 'i(Vm)'}, [0.05, 0.2, 0.6], 1e-4, 1.0, False),
    '5': (5, ['I1 0 a ' + escalon(0, 4), 'R4 a 0 4', 'C1 a 0 0.25', 'L1 a b 1', 'R6 b 0 6'],
          {'i': 'v(a)/4', 'v': 'v(b)'}, [0.1, 0.5, 2.0], 1e-4, 3.0, False),
    '6': (6, ['Vs s 0 ' + escalon(0, 10), 'Rs s a 2', 'C1 a 0 0.1', 'R1 a b 3', 'L1 b 0 0.5'],
          {'vR': 'v(a)-v(b)', 'vL': 'v(b)'}, [0.05, 0.3, 1.0], 1e-4, 1.5, False),
    '8': (8, analogo(4, 10, 1, 2, 0), {'c) i': 'v(n)'}, [0.2, 0.8, 2.0], 1e-4, 3.0, True),
    '9': (9, analogo(10, 25, 10, 0, 0), {'i': 'v(n)'}, [0.1, 0.3, 1.0], 1e-4, 1.5, True),
    '10': (10, analogo(5, 4, 0, 10, 0), {'v': 'v(n)'}, [0.2, 1.0, 3.0], 1e-4, 4.0, True),
    '11': (11, analogo(2, 1, 10, 0, 0), {'v': 'v(n)'}, [0.5, 2.0, 6.0], 1e-3, 8.0, True),
    '14': (14, ['V1 s 0 20', 'R30 s A 30', *pasa('', 'p', 'A', 'B'), 'Rfuga B 0 1meg', 'C1 B 0 0.25', 'L1 p q 4',
                'R10 q 0 10'], {'v': 'v(B)'}, [0.5, 2.0, 5.0], 1e-3, 6.0, False),
    '16': (16, ['V1 s 0 30', 'R10 s k 10', *abre('', 'k', 'a'), 'R40 a 0 40', 'R60 a x 60', 'Vm x x2 0',
                'C1 x2 y 1m', 'L1 y 0 2.5'], {'i': 'i(Vm)'}, [0.02, 0.05, 0.15], 1e-5, 0.2, False),
    '17': (17, ['I1 0 A 15', 'R4 A 0 4', 'R10 B 0 10', *pasa('', 'p', 'A', 'B'), 'L1 p q 0.25', 'C1 q 0 0.04'],
           {'v': 'v(q)'}, [0.05, 0.3, 1.0], 1e-4, 1.5, False),
    '18': (18, ['V1 s 0 20', 'R5 s k 5', *abre('', 'k', 'a'), 'R1 a 0 1', 'L1 a 0 0.25', 'C1 a 0 1'],
           {'v': 'v(a)'}, [0.5, 2.0, 5.0], 1e-3, 6.0, False),
    '19': (19, ['V1 s 0 120', 'R10 s k 10', *abre('', 'k', 'm'), 'L1 m 0 4', 'C1 0 m 1'], {'v': '0-v(m)'},
           [1.0, 5.0, 12.0], 1e-3, 15.0, False),
    '20': (20, ['Vm l l2 0', 'L1 l2 x 0.5', 'R2 x 0 2', 'V12 l y 12', *abre('', 'y', '0'), 'C1 l 0 0.25'],
           {'i': 'i(Vm)'}, [0.2, 0.8, 2.0], 1e-4, 3.0, False),
    '21': (21, ['V1 s 0 24', 'R12 s k 12', *abre('', 'k', 'a'), 'R60 a 0 60', 'R15 a x 15', 'R25 x 0 25',
                'R6 a m 6', 'L1 m n 3', 'C1 n 0 0.037037037037037'], {'v': 'v(n)'}, [0.1, 0.5, 2.0], 1e-4, 3.0,
           False),
    '24': (24, ['I1 0 A 4', 'R20 A 0 20', *pasa('', 'p', 'A', 'B'), 'Rfuga B 0 1meg', 'C1 B 0 10m', 'R10 p 0 10',
                'Vm p p2 0', 'L1 p2 0 0.25'], {'i': 'i(Vm)'}, [0.05, 0.2, 0.5], 1e-5, 0.6, False),
    '25': (25, ['V1 s 0 30', 'R2 s A 2', *pasa('', 'p', 'A', '0'), 'L1 p o 1', 'R8 o 0 8', 'Vm o c 0',
                'C1 c 0 0.25'], {'vo': 'v(o)', 'io': 'i(Vm)'}, [0.5, 2.0, 5.0], 1e-3, 6.0, False),
    '26': (26, analogo(2, 5, 2, 4, 10), {'i': 'v(n)'}, [0.3, 1.0, 3.0], 1e-4, 4.0, True),
    '27': (27, analogo(4, 8, 0, 0, 24), {'v': 'v(n)'}, [0.3, 1.0, 3.0], 1e-4, 4.0, True),
    '28': (28, analogo(8, 10, 1, 0, 4), {'i': 'v(n)'}, [0.1, 0.5, 2.0], 1e-4, 3.0, True),
    '29a': (29, analogo(0, 4, 0, 2, 12), {'a) v': 'v(n)'}, [0.3, 1.0, 3.0], 1e-4, 4.0, True),
    '29b': (29, analogo(5, 4, -1, 0, 8), {'b) i': 'v(n)'}, [0.3, 1.0, 3.0], 1e-4, 4.0, True),
    '29c': (29, analogo(2, 1, 5, 1, 3), {'c) v': 'v(n)'}, [0.3, 1.0, 3.0], 1e-4, 4.0, True),
    '29d': (29, analogo(2, 5, 4, -2, 10), {'d) i': 'v(n)'}, [0.3, 1.0, 3.0], 1e-4, 4.0, True),
    '31': (31, ['I1 0 a ' + escalon(0, 2), 'Vm a a2 0', 'L1 a2 0 0.5', 'R40 a b 40', 'C1 b 0 1', 'R10 b c 10',
                'V50 c 0 50'], {'vL': 'v(a)', 'vC': 'v(b)'}, [0.01, 0.1, 1.0], 1e-4, 2.0, False),
    '32': (32, ['I1 l r ' + escalon(2, 0), 'L1 l m 1', 'C1 m r 0.04', 'R4 l p 4', 'R2 r 0 2',
                'V50 p 0 ' + escalon(0, 50)], {'v': 'v(m)-v(r)'}, [0.1, 0.5, 1.5], 1e-4, 2.5, False),
    '33': (33, ['I1 0 p 3', 'R10 p 0 10', *abre('', 'p', 'a'), 'C1 a 0 4', 'L1 a b 1', 'R5 b 0 5',
                'I2 0 b ' + escalon(0, 4)], {'v': 'v(a)'}, [0.5, 5.0, 30.0], 1e-3, 40.0, False),
    '34': (34, ['V1 a 0 ' + escalon(20, 0), 'R5 a 0 5', 'C1 a b 0.0625', 'Vm b b2 0', 'L1 b2 0 0.25'],
           {'i': 'i(Vm)'}, [0.05, 0.3, 1.0], 1e-5, 1.2, False),
    '35': (35, ['V8 x 0 8', 'V12 y 0 12', *abre('a', 'x', 'p'), *cierra('b', 'y', 'p'), 'R2 p q 2', 'C1 q r 0.2',
                'L1 r 0 1'], {'v': 'v(q)-v(r)'}, [0.3, 1.0, 3.0], 1e-4, 4.0, False),
    '36': (36, ['I1 0 a ' + escalon(0, 3), 'R5 a 0 5', 'Vm a a2 0', 'L1 a2 x 5', 'R1 x c 1', 'C1 c d 0.2',
                'V20 e d 20', 'R2 e 0 2'], {'v': 'v(c)-v(d)', 'i': 'i(Vm)'}, [0.5, 2.0, 6.0], 1e-3, 8.0, False),
    '37': (37, ['V30 x 0 30', *abre('', 'x', 'P'), 'R6a T P 6', 'R6b T Q 6', 'R6c P Q 6', 'Vm Q q2 0',
                'L1 q2 y 0.5', 'V10 y 0 10', 'C1 T 0 0.125'], {'i': 'i(Vm)'}, [0.1, 0.4, 1.0], 1e-4, 1.5, False),
    '38': (38, ['I1 r x ' + escalon(2, 0), 'C1 x 0 0.333333333333333', 'Vm x x2 0', 'L1 x2 m 0.75', 'R10a m r 10',
                'R5 m 0 5', 'R10b 0 r 10'], {'i': 'i(Vm)'}, [0.2, 1.0, 3.0], 1e-4, 4.0, False),
    '39': (39, ['V60 s 0 ' + escalon(0, 60), 'R30 s a 30', 'R20 a 0 20', 'C1 a b 0.5', 'L1 b c 0.25',
                'V30 c 0 ' + escalon(0, 30)], {'v': 'v(a)-v(b)'}, [0.5, 5.0, 15.0], 5e-4, 20.0, False),
    '40': (40, ['I1 0 lw 4', 'R6 lw 0 6', 'Vm lw l2 0', 'L1 l2 p 2', *pasa('', 'p', 'a', 'b'), 'R2 a 0 2',
                'C1 b x 0.02', 'Rfuga b x 1meg', 'R14 x y 14', 'V12 y 0 12'], {'i': 'i(Vm)'}, [0.1, 0.4, 1.0],
           1e-4, 1.5, False),
    '41': (41, ['V1 s 0 100', 'R20 s p 20', 'R5a p r 5', *cierra('', 'p', 'r'), 'R5b r 0 5', 'Vm r r2 0',
                'L1 r2 q 1', 'C1 q 0 0.04'], {'i': 'i(Vm)'}, [0.2, 0.6, 1.5], 1e-4, 2.0, False),
    '42': (42, ['I1 0 a 4', 'R1 a 0 1', 'R6 a b 6', 'I2 b a 2', *cierra('', 'a', '0'), 'L1 b c 1', 'C1 c 0 0.04'],
           {'v': 'v(c)'}, [0.2, 0.6, 1.5], 1e-4, 2.0, False),
    '45': (45, ['I1 0 a ' + escalon(0, 4), 'R2 a 0 2', 'C1 a 0 0.5 IC=0', 'Vm a a2 0', 'L1 a2 0 1 IC=1'],
           {'i': 'i(Vm)', 'v': 'v(a)'}, [0.5, 2.0, 6.0], 1e-3, 8.0, True),
    '46': (46, ['V1 a 0 ' + escalon(0, 12), 'Vm a a2 0', 'L1 a2 b 8m', 'C1 a b 5u', 'R2k b 0 2k'], {'i': 'i(Vm)'},
           [0.002, 0.01, 0.05], 1e-6, 0.06, False),
    '47': (47, ['I1 0 a 3', 'R5 a 0 5', 'R10 a b 10', *cierra('', 'a', 'b'), 'L1 b 0 1', 'C1 b 0 10m'],
           {'vo': 'v(b)'}, [0.05, 0.1, 0.4], 1e-5, 0.5, False),
    '48': (48, ['R1 tt 0 1', 'Vm tt t2 0', 'L1 t2 m 1', 'R2 m y 2', 'V6 y 0 6', *cierra('', 'm', '0'),
                'C1 tt 0 0.25'], {'v': 'v(tt)', 'i': 'i(Vm)'}, [0.2, 0.8, 2.0], 1e-4, 3.0, False),
    '49': (49, ['V1 s 0 12', 'R4 s k 4', *abre('', 'k', 'a'), 'Vm a a2 0', 'L1 a2 0 5', 'C1 a 0 0.05', 'R5 a 0 5',
                'I1 0 a 3'], {'i': 'i(Vm)'}, [0.2, 1.0, 3.0], 1e-4, 4.0, False),
    '50': (50, ['V1 s 0 30', 'R10 s a 10', 'I1 0 a ' + escalon(0, 6), 'C1 a 0 10m', 'R40 a 0 40', 'Vm a a2 0',
                'L1 a2 0 4'], {'i': 'i(Vm)'}, [0.1, 0.5, 2.0], 1e-4, 2.5, False),
    '51': (51, ['I1 0 p 1', 'R1 p 0 2', *abre('', 'p', 'q'), 'L1 q 0 0.5', 'C1 q 0 0.125'], {'v': 'v(q)'},
           [0.1, 0.5, 1.2], 1e-5, 1.5, False),
    '53': (53, ['V1 s 0 120', 'R80 s a 80', 'C1 a 0 10m', *cierra('', 'a', 'b'), 'Vm b b2 0', 'L1 b2 0 0.25'],
           {'i': 'i(Vm)'}, [0.05, 0.3, 1.0], 1e-5, 1.2, False),
    '54': (54, ['I1 0 A 9', 'R40 A 0 40', 'R20 B 0 20', *pasa('', 'c', 'A', 'B'), 'C1 c 0 10m', 'R50 c d 50',
                'Vm d d2 0', 'L1 d2 0 20m'], {'v': 'v(c)', 'i': 'i(Vm)'}, [0.01, 0.1, 0.4], 1e-5, 0.5, False),
    '55': (55, ['C1 a 0 0.1 IC=4', 'R2 a b 2', 'C2 b x 0.5 IC=8', 'Vm 0 x 0', 'F1 0 a Vm 0.25'], {'v': 'v(a)'},
           [0.05, 0.2, 0.6], 1e-5, 1.0, True),
    '56': (56, ['V1 s 0 20', *cierra('', 's', 'k'), 'R6 k p 6', 'R4 p q 4', 'C1 p q 0.04', 'Vm q q2 0',
                'L1 q2 0 0.25'], {'i': '-i(Vm)'}, [0.05, 0.2, 0.5], 1e-5, 0.6, False),
    '57': (57, ['V1 s 0 16', *abre('', 's', 'a'), 'Vm a a2 0', 'R12 a2 x 12', 'C1 x 0 0.0277777777777778',
                'R8 a y 8', 'L1 y 0 1'], {'ix': 'i(Vm)', 'vR': 'v(a)-v(y)'}, [0.05, 0.3, 1.5], 1e-4, 2.0, False),
    '58': (58, ['V4 y 0 4', 'R8 y A 8', *pasa('', 'c', 'A', 'B'), 'C1 c 0 1', 'L1 B 0 0.25', 'R05 B 0 0.5'],
           {'v': 'v(c)'}, [0.3, 1.0, 3.0], 1e-4, 4.0, False),
    '59': (59, ['V1 s 0 40', 'R4 s A 4', *pasa('', 'p', 'A', 'B'), 'Rfuga B 0 1meg', 'C1 B 0 0.0625', 'L1 p q 4',
                'R16 q 0 16'], {'v': 'v(B)'}, [0.2, 0.5, 2.0], 1e-4, 3.0, False),
    '60': (60, ['I1 0 a ' + escalon(0, 4), 'R2 a 0 2', 'Vm1 a a1 0', 'L1 a1 0 1', 'R3 a b 3', 'Vm2 b b2 0',
                'L2 b2 0 1'], {'i1': 'i(Vm1)', 'i2': 'i(Vm2)'}, [0.1, 0.5, 2.0], 1e-4, 3.0, False),
    '62': (62, ['V1 s 0 ' + escalon(0, 10), 'R3 s a 3', 'C1 a 0 0.0555555555555556', 'L1 a 0 2'],
           {'vR': 'v(s)-v(a)'}, [0.1, 0.4, 1.5], 1e-4, 2.0, False),
    '65': (65, ['R1 o n1 100k', 'C1 n1 o1 1u IC=2', 'E1 o1 0 0 n1 1e6', 'R2 o1 n2 100k', 'C2 n2 o 1u IC=0',
                'E2 o 0 0 n2 1e6'], {'vo': 'v(o)'}, [0.05, 0.1, 0.3], 1e-5, 0.35, True),
    '67': (67, ['Vs v 0 ' + escalon(0, 1), 'R1 v a 10k', 'C2 a n 100u', 'R2 n o 10k', 'C1 a o 100u',
                'E1 o 0 0 n 1e6'], {'vo': 'v(o)'}, [0.5, 1.0, 3.0], 1e-4, 4.0, False),
    '78': (78, ['V1 s 0 12', *abre('a', 'c', 's'), *cierra('b', 'c', 'b'), 'C1 c 0 0.0333333333333333',
                'L1 b 0 60m', 'R3 b 0 3'], {'v': 'v(c)'}, [0.05, 0.12345, 0.3], 1e-5, 0.4, False),
    '82': (82, ['C1 a 0 0.5u IC=60', *cierra('', 'a', 'k'), 'R1 k n 5meg', 'R2 n 0 2.5meg', 'C2 n 0 5u IC=0'],
           {'v': 'v(n)'}, [1.0, 5.0, 20.0], 1e-3, 25.0, True),
}  # fmt: skip


@pytest.mark.parametrize('clave', list(CASOS_SPICE))
def test_spice_tran(spice, tmp_path, clave):
    n, lineas, sondas, instantes, paso, fin, uic = CASOS_SPICE[clave]
    medidas = simular(spice, tmp_path, f'problema_8_{clave}', lineas, sondas, instantes, paso, fin, uic)
    senales = getattr(s, f'senales_8_{n}')()
    for senal, valores in medidas.items():
        esperados = [float(senales[senal](t)) for t in instantes]
        escala = max(abs(x) for x in esperados)
        assert valores == pytest.approx(esperados, rel=2e-3, abs=2e-3 * escala), (clave, senal)


# --- Primera comprobación: netlists de la sección 8.9 ---


@pytest.mark.parametrize('n', range(68, 74))
def test_netlists_de_la_seccion_8_9(spice, n):
    """Cada medida «<señal>_<k>» de problema-8-N.cir coincide con senales_8_N()[<señal>] en su instante."""
    ruta = AQUI / f'problema-8-{n}.cir'
    medidas = re.findall(r'(?im)^\.meas tran (\w+)_(\d+) find .+ at=(\S+)$', ruta.read_text(encoding='utf-8'))
    assert len(medidas) >= 4
    valores = spice(ruta)
    senales = {k.lower(): f for k, f in getattr(s, f'senales_8_{n}')().items()}
    for senal, k, t in medidas:
        esperado = float(senales[senal.lower()](float(t)))
        escala = max(abs(float(senales[senal.lower()](float(x)))) for _, _, x in medidas)
        assert valores[f'{senal}_{k}'.lower()] == pytest.approx(esperado, rel=2e-3, abs=2e-3 * escala), (n, t)


def test_8_73_valores_tabulados():
    """Los valores de vo en 1, 2, 3 y 4 s son los de la función del 8.25."""
    valores = s.problema_8_73()['vo en t = 1, 2, 3, 4 s [V]']
    assert valores == pytest.approx([float(s.senales_8_25()['vo'](t)) for t in (1, 2, 3, 4)])


# --- Segunda comprobación: integración numérica de las ecuaciones del circuito (SciPy) ---


def nodo_8_2(vc):
    """Tensión del nodo b del 8.2 con la llave cerrada, por la LCK: (80 − vb)/25k = vb/60k + (vb − vC)/20k."""
    return (80 / 25e3 + vc / 20e3) / (1 / 25e3 + 1 / 60e3 + 1 / 20e3)


def cd_8_37():
    """P, Q y T en cd antes de abrir (L en corto, C abierto): P = 30, Q = 10, T por la LCK; i y vC."""
    p, q = 30.0, 10.0
    t = (p / 6 + q / 6) / (2 / 6)
    return [(p - q) / 6 + (t - q) / 6, t]


def cd_8_38():
    """2 A por el inductor y luego por 10 Ω en paralelo con 5 + 10 Ω; vC = tensión del 5 Ω."""
    corriente_5 = 2.0 * 10 / (10 + 15)
    return [2.0, 5 * corriente_5]


def cd_8_42():
    """Nodos a y b en cd antes de cerrar: LCK en a (4 + 2 = va + (va − vb)/6) y en b ((va − vb)/6 = 2)."""
    va, vb = np.linalg.solve([[1 + 1 / 6, -1 / 6], [1 / 6, -1 / 6]], [6.0, 2.0])
    return [0.0, vb]


def vb_8_71(vc, il):
    """vb del 8.71 por la LCK del supernodo a–b: 13 = va/6 + vb/20 + iL con va = vb + vC."""
    return (13 - vc / 6 - il) / (1 / 6 + 1 / 20)


# clave: (problema, {señal: función de (t, x)}, f(t, x), x0, instantes)
CASOS_EDO = {
    '1': (1, {'i': lambda t, x: x[0], 'v': lambda t, x: x[1]},
          lambda t, x: [(x[1] - 10 * x[0]) / 2, -x[0] / 0.4], [12 / 6, 12.0], [0.2, 1.0, 5.0]),
    '2': (2, {'iR': lambda t, x: (80 - nodo_8_2(x[0])) / 25e3, 'iL': lambda t, x: x[1],
              'iC': lambda t, x: (nodo_8_2(x[0]) - x[0]) / 20e3 - x[1]},
          lambda t, x: [((nodo_8_2(x[0]) - x[0]) / 20e3 - x[1]) / 1e-6, x[0] / 2e-3], [0.0, 80 / 45e3],
          [5e-5, 2e-4, 1e-3]),
    '3': (3, {'iL': lambda t, x: x[1], 'vC': lambda t, x: x[0], 'vR': lambda t, x: x[0] + 10},
          lambda t, x: [(2 - (x[0] + 10) / 10 - x[1]) / 0.25, (x[0] + 10 - 40 * x[1]) / 0.125], [0.0 - 10, 0.0],
          [0.005, 0.5, 3.0]),
    '4': (4, {'v': lambda t, x: x[0], 'i': lambda t, x: x[1]},
          lambda t, x: [(x[1] + 4 - x[0] / 5) / 0.1, (-3 * x[1] - x[0]) / 0.25], [40 * 5 / 8, 40 / 8],
          [0.05, 0.2, 0.6]),
    '5': (5, {'i': lambda t, x: x[0] / 4, 'v': lambda t, x: 6 * x[1]},
          lambda t, x: [(4 - x[0] / 4 - x[1]) / 0.25, x[0] - 6 * x[1]], [0.0, 0.0], [0.1, 0.5, 2.0]),
    '6': (6, {'vR': lambda t, x: 3 * x[1], 'vL': lambda t, x: x[0] - 3 * x[1]},
          lambda t, x: [((10 - x[0]) / 2 - x[1]) / 0.1, (x[0] - 3 * x[1]) / 0.5], [0.0, 0.0], [0.05, 0.3, 1.0]),
    '8': (8, {'c) i': lambda t, x: x[0]}, lambda t, x: [x[1], -4 * x[1] - 10 * x[0]], [1.0, 2.0], [0.2, 0.8, 2.0]),
    '9': (9, {'i': lambda t, x: x[0]}, lambda t, x: [x[1], -10 * x[1] - 25 * x[0]], [10.0, 0.0], [0.1, 0.3, 1.0]),
    '10': (10, {'v': lambda t, x: x[0]}, lambda t, x: [x[1], -5 * x[1] - 4 * x[0]], [0.0, 10.0], [0.2, 1.0, 3.0]),
    '11': (11, {'v': lambda t, x: x[0]}, lambda t, x: [x[1], -2 * x[1] - x[0]], [10.0, 0.0], [0.5, 2.0, 6.0]),
    '14': (14, {'v': lambda t, x: x[0]}, lambda t, x: [-x[1] / 0.25, (x[0] - 10 * x[1]) / 4], [0.0, 20 / 40],
           [0.5, 2.0, 5.0]),
    '16': (16, {'i': lambda t, x: x[1]}, lambda t, x: [x[1] / 1e-3, (-100 * x[1] - x[0]) / 2.5], [30 * 40 / 50, 0.0],
           [0.02, 0.05, 0.15]),
    '17': (17, {'v': lambda t, x: x[0]}, lambda t, x: [x[1] / 0.04, (-10 * x[1] - x[0]) / 0.25], [15 * 4, 0.0],
           [0.05, 0.3, 1.0]),
    '18': (18, {'v': lambda t, x: x[0]}, lambda t, x: [(-x[0] - x[1]) / 1, x[0] / 0.25], [0.0, 20 / 5],
           [0.5, 2.0, 5.0]),
    '19': (19, {'v': lambda t, x: x[0]}, lambda t, x: [x[1] / 1, -x[0] / 4], [0.0, 120 / 10], [1.0, 5.0, 12.0]),
    '20': (20, {'i': lambda t, x: x[0]}, lambda t, x: [(x[1] - 2 * x[0]) / 0.5, -x[0] / 0.25], [12 / 2, 12.0],
           [0.2, 0.8, 2.0]),
    '21': (21, {'v': lambda t, x: x[0]}, lambda t, x: [x[1] * 27, (-par(60, 40) * x[1] - 6 * x[1] - x[0]) / 3],
           [24 * par(60, 40) / (12 + par(60, 40)), 0.0], [0.1, 0.5, 2.0]),
    '24': (24, {'i': lambda t, x: x[1]}, lambda t, x: [(-x[0] / 10 - x[1]) / 0.01, x[0] / 0.25], [0.0, 4.0],
           [0.05, 0.2, 0.5]),
    '25': (25, {'vo': lambda t, x: x[0], 'io': lambda t, x: x[1] - x[0] / 8},
           lambda t, x: [(x[1] - x[0] / 8) / 0.25, -x[0] / 1], [30 * 8 / 10, 30 / 10], [0.5, 2.0, 5.0]),
    '26': (26, {'i': lambda t, x: x[0]}, lambda t, x: [x[1], 10 - 2 * x[1] - 5 * x[0]], [2.0, 4.0],
           [0.3, 1.0, 3.0]),
    '27': (27, {'v': lambda t, x: x[0]}, lambda t, x: [x[1], 24 - 4 * x[1] - 8 * x[0]], [0.0, 0.0],
           [0.3, 1.0, 3.0]),
    '28': (28, {'i': lambda t, x: x[0]}, lambda t, x: [x[1], (2 - 4 * x[1] - x[0] / 0.2) / 0.5], [1.0, 0.0],
           [0.1, 0.5, 2.0]),
    '29a': (29, {'a) v': lambda t, x: x[0]}, lambda t, x: [x[1], 12 - 4 * x[0]], [0.0, 2.0], [0.3, 1.0, 3.0]),
    '29b': (29, {'b) i': lambda t, x: x[0]}, lambda t, x: [x[1], 8 - 5 * x[1] - 4 * x[0]], [-1.0, 0.0],
            [0.3, 1.0, 3.0]),
    '29c': (29, {'c) v': lambda t, x: x[0]}, lambda t, x: [x[1], 3 - 2 * x[1] - x[0]], [5.0, 1.0], [0.3, 1.0, 3.0]),
    '29d': (29, {'d) i': lambda t, x: x[0]}, lambda t, x: [x[1], 10 - 2 * x[1] - 5 * x[0]], [4.0, -2.0],
            [0.3, 1.0, 3.0]),
    '31': (31, {'vL': lambda t, x: x[1] + 40 * (2 - x[0]), 'vC': lambda t, x: x[1]},
           lambda t, x: [(x[1] + 40 * (2 - x[0])) / 0.5, ((50 - x[1]) / 10 - (x[1] - (x[1] + 40 * (2 - x[0]))) / 40)],
           [50 / 50, 50 - 10 * 50 / 50], [0.01, 0.1, 1.0]),
    '32': (32, {'v': lambda t, x: x[1]}, lambda t, x: [50 - 6 * x[0] - x[1], x[0] / 0.04], [0.0, -2 * 4 - 2 * 2],
           [0.1, 0.5, 1.5]),
    '33': (33, {'v': lambda t, x: x[0]}, lambda t, x: [-x[1] / 4, x[0] - 5 * (4 + x[1])],
           [3 * par(10, 5), 3 * par(10, 5) / 5], [0.5, 5.0, 30.0]),
    '34': (34, {'i': lambda t, x: x[0]}, lambda t, x: [-x[1] / 0.25, x[0] / 0.0625], [0.0, 20.0], [0.05, 0.3, 1.0]),
    '35': (35, {'v': lambda t, x: x[1]}, lambda t, x: [12 - 2 * x[0] - x[1], x[0] / 0.2], [0.0, 8.0],
           [0.3, 1.0, 3.0]),
    '36': (36, {'v': lambda t, x: x[1], 'i': lambda t, x: x[0]},
           lambda t, x: [(5 * (3 - x[0]) - x[0] - x[1] + 20 - 2 * x[0]) / 5, x[0] / 0.2], [0.0, 20.0],
           [0.5, 2.0, 6.0]),
    '37': (37, {'i': lambda t, x: x[0]}, lambda t, x: [(x[1] - par(12, 6) * x[0] - 10) / 0.5, -x[0] / 0.125],
           cd_8_37(), [0.1, 0.4, 1.0]),
    '38': (38, {'i': lambda t, x: x[0]}, lambda t, x: [(x[1] - par(5, 20) * x[0]) / 0.75, -x[0] * 3], cd_8_38(),
           [0.2, 1.0, 3.0]),
    '39': (39, {'v': lambda t, x: x[1]}, lambda t, x: [(24 - 12 * x[0] - x[1] - 30) / 0.25, x[0] / 0.5], [0.0, 0.0],
           [0.5, 5.0, 15.0]),
    '40': (40, {'i': lambda t, x: x[0]}, lambda t, x: [(24 - 6 * x[0] - x[1] - 14 * x[0] - 12) / 2, x[0] / 0.02],
           [4 * 6 / 8, 0.0], [0.1, 0.4, 1.0]),
    '41': (41, {'i': lambda t, x: x[0]}, lambda t, x: [(5 - x[0]) * 4 - x[1], x[0] / 0.04], [0.0, 100 * 5 / 30],
           [0.2, 0.6, 1.5]),
    '42': (42, {'v': lambda t, x: x[1]}, lambda t, x: [-6 * (2 + x[0]) - x[1], x[0] / 0.04], cd_8_42(),
           [0.2, 0.6, 1.5]),
    '45': (45, {'i': lambda t, x: x[0], 'v': lambda t, x: x[1]}, lambda t, x: [x[1], (4 - x[1] / 2 - x[0]) / 0.5],
           [1.0, 0.0], [0.5, 2.0, 6.0]),
    '46': (46, {'i': lambda t, x: x[0]}, lambda t, x: [x[1] / 8e-3, ((12 - x[1]) / 2e3 - x[0]) / 5e-6], [0.0, 0.0],
           [0.002, 0.01, 0.05]),
    '47': (47, {'vo': lambda t, x: x[0]}, lambda t, x: [(3 - x[0] / 5 - x[1]) / 0.01, x[0]], [0.0, 3 * 5 / 15],
           [0.05, 0.1, 0.4]),
    '48': (48, {'v': lambda t, x: x[0], 'i': lambda t, x: x[1]}, lambda t, x: [(-x[0] - x[1]) / 0.25, x[0]],
           [6 * 1 / 3, -6 / 3], [0.2, 0.8, 2.0]),
    '49': (49, {'i': lambda t, x: x[0]}, lambda t, x: [x[1] / 5, (3 - x[1] / 5 - x[0]) / 0.05], [12 / 4 + 3, 0.0],
           [0.2, 1.0, 3.0]),
    '50': (50, {'i': lambda t, x: x[0]}, lambda t, x: [x[1] / 4, ((30 - x[1]) / 10 + 6 - x[1] / 40 - x[0]) / 0.01],
           [30 / 10, 0.0], [0.1, 0.5, 2.0]),
    '51': (51, {'v': lambda t, x: x[1]}, lambda t, x: [x[1] / 0.5, -x[0] / 0.125], [1.0, 0.0], [0.1, 0.5, 1.2]),
    '53': (53, {'i': lambda t, x: x[0]}, lambda t, x: [x[1] / 0.25, ((120 - x[1]) / 80 - x[0]) / 0.01], [0.0, 120.0],
           [0.05, 0.3, 1.0]),
    '54': (54, {'v': lambda t, x: x[0], 'i': lambda t, x: x[1]},
           lambda t, x: [(-x[0] / 20 - x[1]) / 0.01, (x[0] - 50 * x[1]) / 0.02],
           [9 * par(40, 50), 9 * par(40, 50) / 50], [0.01, 0.1, 0.4]),
    '55': (55, {'v': lambda t, x: x[0]},
           lambda t, x: [((x[1] - x[0]) / 2 * (1 + 1 / 4)) / 0.1, -(x[1] - x[0]) / 2 / 0.5], [4.0, 4.0 + 2 * 2],
           [0.05, 0.2, 0.6]),
    '56': (56, {'i': lambda t, x: -x[0]}, lambda t, x: [(20 - 6 * x[0] - x[1]) / 0.25, (x[0] - x[1] / 4) / 0.04],
           [0.0, 0.0], [0.05, 0.2, 0.5]),
    '57': (57, {'ix': lambda t, x: -x[0], 'vR': lambda t, x: 8 * x[0]},
           lambda t, x: [(12 * -x[0] + x[1] - 8 * x[0]) / 1, -x[0] * 36], [16 / 8, 16.0], [0.05, 0.3, 1.5]),
    '58': (58, {'v': lambda t, x: x[0]}, lambda t, x: [-(x[0] / 0.5 + x[1]) / 1, x[0] / 0.25], [4.0, 0.0],
           [0.3, 1.0, 3.0]),
    '59': (59, {'v': lambda t, x: x[0]}, lambda t, x: [-x[1] * 16, (x[0] - 16 * x[1]) / 4], [0.0, 40 / 20],
           [0.2, 0.5, 2.0]),
    '60': (60, {'i1': lambda t, x: x[0], 'i2': lambda t, x: x[1]},
           lambda t, x: [2 * (4 - x[0] - x[1]), 2 * (4 - x[0] - x[1]) - 3 * x[1]], [0.0, 0.0], [0.1, 0.5, 2.0]),
    '62': (62, {'vR': lambda t, x: 10 - x[0]}, lambda t, x: [((10 - x[0]) / 3 - x[1]) * 18, x[0] / 2], [0.0, 0.0],
           [0.1, 0.4, 1.5]),
    '65': (65, {'vo': lambda t, x: x[1]}, lambda t, x: [-x[1] / 0.1, -x[0] / 0.1], [-2.0, 0.0], [0.05, 0.1, 0.3]),
    '67': (67, {'vo': lambda t, x: -x[1]}, lambda t, x: [x[1], 1 - 2 * x[1] - x[0]], [0.0, 0.0], [0.5, 1.0, 3.0]),
    '68': (68, {'v': lambda t, x: x[1]}, lambda t, x: [1 - 2 * x[0] - x[1], x[0]], [0.0, 0.0], [0.5, 2.0, 6.0]),
    '69': (69, {'i': lambda t, x: x[1]}, lambda t, x: [-(x[0] / 1 + x[1]) / 2.5, x[0] / 10], [30.0, 2.0],
           [1.0, 5.0, 20.0]),
    '70': (70, {'v': lambda t, x: x[1]}, lambda t, x: [(24 - 6 * x[0] - x[1]) / 2, (x[0] - x[1] / 3) / 0.4],
           [0.0, 0.0], [0.5, 1.5, 4.0]),
    '71': (71, {'v': lambda t, x: vb_8_71(x[0], x[1])},
           lambda t, x: [(13 - (vb_8_71(x[0], x[1]) + x[0]) / 6) / 0.4, vb_8_71(x[0], x[1]) - 6 * x[1] - 39],
           [0.0, 0.0], [0.1, 1.0, 4.0]),
    '72': (72, {'i': lambda t, x: x[0] / 2e3}, lambda t, x: [(-x[0] / 2e3 - x[1]) / 1e-4, (x[0] - 1e3 * x[1]) / 0.1],
           [10.0, 0.0], [0.01, 0.05, 0.2]),
    '78': (78, {'v': lambda t, x: x[0]}, lambda t, x: [-(x[0] / 3 + x[1]) * 30, x[0] / 0.06], [12.0, 0.0],
           [0.05, 0.12, 0.3]),
    '82': (82, {'v': lambda t, x: x[1]},
           lambda t, x: [-(x[0] - x[1]) / 5e6 / 0.5e-6, ((x[0] - x[1]) / 5e6 - x[1] / 2.5e6) / 5e-6], [60.0, 0.0],
           [1.0, 5.0, 20.0]),
}  # fmt: skip


@pytest.mark.parametrize('clave', list(CASOS_EDO))
def test_edo_scipy(clave):
    n, salidas, f, x0, instantes = CASOS_EDO[clave]
    estados = integrar(f, x0, instantes)
    senales = getattr(s, f'senales_8_{n}')()
    for senal, salida in salidas.items():
        obtenidos = [salida(t, x) for t, x in zip(instantes, estados, strict=True)]
        esperados = [float(senales[senal](t)) for t in instantes]
        escala = max(abs(x) for x in esperados)
        assert obtenidos == pytest.approx(esperados, rel=1e-6, abs=1e-8 * escala), (clave, senal)


# --- Tercera comprobación: tipo de amortiguamiento ---


def tipo(alfa, omega0):
    """Tipo de respuesta según α y ω0 (repetido aquí para no depender del módulo)."""
    if alfa == 0:
        return 'no amortiguado'
    if math.isclose(alfa, omega0, rel_tol=1e-9):
        return 'críticamente amortiguado'
    return 'sobreamortiguado' if alfa > omega0 else 'subamortiguado'


def serie(r, ind, c):
    """α = R/2L y ω0 = 1/√(LC) de un RLC serie."""
    return r / (2 * ind), 1 / math.sqrt(ind * c)


def paralelo(r, ind, c):
    """α = 1/(2RC) y ω0 = 1/√(LC) de un RLC paralelo."""
    return 1 / (2 * r * c), 1 / math.sqrt(ind * c)


# (problema, señal): (α, ω0) con las fórmulas del RLC serie o paralelo que queda después de la maniobra
AMORTIGUAMIENTO = {
    (1, 'i'): serie(10, 2, 0.4), (14, 'v'): serie(10, 4, 0.25), (16, 'i'): serie(100, 2.5, 1e-3),
    (17, 'v'): serie(10, 0.25, 0.04), (18, 'v'): paralelo(1, 0.25, 1), (19, 'v'): serie(0, 4, 1),
    (20, 'i'): serie(2, 0.5, 0.25), (21, 'v'): serie(6 + par(60, 40), 3, 1 / 27), (24, 'i'): paralelo(10, 0.25, 0.01),
    (25, 'vo'): paralelo(8, 1, 0.25), (32, 'v'): serie(4 + 2, 1, 0.04), (33, 'v'): serie(5, 1, 4),
    (34, 'i'): serie(0, 0.25, 1 / 16), (35, 'v'): serie(2, 1, 0.2), (36, 'v'): serie(5 + 1 + 2, 5, 0.2),
    (37, 'i'): serie(par(6, 12), 0.5, 1 / 8), (38, 'i'): serie(par(5, 20), 0.75, 1 / 3),
    (39, 'v'): serie(par(30, 20), 0.25, 0.5), (40, 'i'): serie(6 + 14, 2, 0.02), (41, 'i'): serie(par(20, 5), 1, 0.04),
    (42, 'v'): serie(6, 1, 0.04), (45, 'i'): paralelo(2, 1, 0.5), (46, 'i'): paralelo(2e3, 8e-3, 5e-6),
    (47, 'vo'): paralelo(5, 1, 0.01), (48, 'v'): paralelo(1, 1, 0.25), (49, 'i'): paralelo(5, 5, 0.05),
    (50, 'i'): paralelo(par(10, 40), 4, 0.01), (53, 'i'): paralelo(80, 0.25, 0.01), (57, 'ix'): serie(20, 1, 1 / 36),
    (58, 'v'): paralelo(0.5, 0.25, 1), (59, 'v'): serie(16, 4, 1 / 16), (62, 'vR'): paralelo(3, 2, 1 / 18),
    (68, 'v'): serie(2, 1, 1), (69, 'i'): paralelo(1, 10, 2.5), (78, 'v'): paralelo(3, 60e-3, 1 / 30),
}  # fmt: skip


@pytest.mark.parametrize('clave', list(AMORTIGUAMIENTO))
def test_amortiguamiento_rlc(clave):
    """α y ω0 del RLC serie o paralelo equivalente coinciden con la respuesta del módulo, y con ellos el tipo."""
    n, senal = clave
    alfa, omega0 = AMORTIGUAMIENTO[clave]
    f = getattr(s, f'senales_8_{n}')()[senal]
    assert f.alfa == pytest.approx(alfa, rel=1e-9, abs=1e-12)
    assert f.omega0 == pytest.approx(omega0, rel=1e-9)
    assert f.caso == tipo(alfa, omega0)
    resultado = getattr(s, f'problema_8_{n}')()
    assert resultado.get('caso', f.caso) == f.caso


@pytest.mark.parametrize('clave', list(CASOS_EDO))
def test_raices_de_la_matriz_del_sistema(clave):
    """Los autovalores de la matriz de las ecuaciones de la prueba SciPy son las raíces de la respuesta del módulo."""
    n, salidas, f, x0, instantes = CASOS_EDO[clave]
    origen = np.zeros(2)
    base = np.asarray(f(1.0, origen), dtype=float)
    matriz = np.column_stack([np.asarray(f(1.0, np.eye(2)[k]), dtype=float) - base for k in range(2)])
    autovalores = np.linalg.eigvals(matriz)
    alfa, det = -np.trace(matriz) / 2, np.linalg.det(matriz)
    for senal in salidas:
        g = getattr(s, f'senales_8_{n}')()[senal]
        assert sorted(np.asarray(g.raices, dtype=complex), key=lambda z: (z.real, z.imag)) == pytest.approx(
            sorted(autovalores, key=lambda z: (z.real, z.imag)), rel=1e-6, abs=1e-6 * max(abs(autovalores))
        ), (clave, senal)
        if det > 0:
            assert g.caso == tipo(alfa, math.sqrt(det)), (clave, senal)


def test_problemas_de_tipo_de_amortiguamiento():
    """8.7 y 8.44: raíces de Ls² + Rs + 1/C con numpy; 8.30: dos exponenciales reales distintas."""
    for n, (r, ind, c) in ((7, (10e3, 0.1e-3, 10e-6)), (44, (1e3, 1.0, 10e-9))):
        raices = np.roots([ind, r, 1 / c])
        esperado = 'sobreamortiguado' if np.all(np.isreal(raices)) else 'subamortiguado'
        assert getattr(s, f'problema_8_{n}')()['caso'] == esperado
    assert s.problema_8_7()['caso'] == 'sobreamortiguado' and s.problema_8_44()['caso'] == 'subamortiguado'
    assert s.problema_8_30()['b) caso'] == 'sobreamortiguado'


# --- Otras comprobaciones: datos y diseños ---


def test_8_15_y_8_30_datos_consistentes():
    """Con R, L y C hallados, vC cumple LC·vC'' + RC·vC' + vC = cte e iL = C·dvC/dt."""
    r = s.problema_8_15()
    resistencia, inductancia, capacitancia = r['R [Ω]'], r['L [H]'], r['C [µF]'] * 1e-6
    for t in (0.01, 0.05, 0.2):
        vc = 30 - 10 * math.exp(-20 * t) + 30 * math.exp(-10 * t)
        dvc = 200 * math.exp(-20 * t) - 300 * math.exp(-10 * t)
        d2vc = -4000 * math.exp(-20 * t) + 3000 * math.exp(-10 * t)
        il = (40 * math.exp(-20 * t) - 60 * math.exp(-10 * t)) * 1e-3
        assert capacitancia * dvc == pytest.approx(il)
        assert inductancia * capacitancia * d2vc + resistencia * capacitancia * dvc + vc == pytest.approx(30.0)
    capacitancia = s.problema_8_30()['a) C [µF]'] * 1e-6
    for t in (1e-4, 5e-4):
        dvc = 2e4 * math.exp(-2000 * t) + 4e4 * math.exp(-4000 * t)
        assert capacitancia * dvc == pytest.approx((3 * math.exp(-2000 * t) + 6 * math.exp(-4000 * t)) * 1e-3)


def test_diseños_de_parametros():
    """8.12, 8.13, 8.22, 8.23, 8.43, 8.52, 8.79, 8.80 y 8.81: los valores hallados cumplen lo pedido."""
    c = s.problema_8_12()['C crítico [mF]'] * 1e-3
    alfa = 20 / (2 * 0.6)
    assert alfa == pytest.approx(1 / math.sqrt(0.6 * c))
    resistencia = s.problema_8_13()['R [Ω]']
    assert par(60, resistencia) / (2 * 4) == pytest.approx(1 / math.sqrt(4 * 0.01))
    r = s.problema_8_22()
    capacitancia, inductancia = r['C [µF]'] * 1e-6, r['L [H]']
    assert np.poly(np.roots([1, 1 / (2e3 * capacitancia), 1 / (inductancia * capacitancia)])) == pytest.approx(
        [1, 100, 1e6]
    )
    total = s.problema_8_23()['C [mF]'] * 1e-3 + 10e-3
    assert 1 / (2 * 10 * total) == pytest.approx(1.0) and 1 / math.sqrt(0.5 * total) > 1.0
    r = s.problema_8_43()
    raices = np.roots([0.5, r['R [Ω]'], 1 / (r['C [mF]'] * 1e-3)])
    assert -raices[0].real == pytest.approx(8.0) and abs(raices[0].imag) == pytest.approx(30.0)
    r = s.problema_8_52()
    raices = np.roots([1, 1 / (r['R [Ω]'] * r['C [µF]'] * 1e-6), 1 / (50e-3 * r['C [µF]'] * 1e-6)])
    assert -raices[0].real == pytest.approx(300.0) and abs(raices[0].imag) == pytest.approx(400.0)
    c = s.problema_8_79()['C [µF]'] * 1e-6
    assert 1 / (2 * 12 * c) == pytest.approx(1 / math.sqrt(0.25 * c))
    r = s.problema_8_80()
    raices = sorted(np.roots([r['L [H]'], 50e3, 1 / (r['C [nF]'] * 1e-9)]).real)
    assert [-1 / x for x in raices] == pytest.approx([0.1e-3, 0.5e-3])
    r = s.problema_8_81()
    raices = np.roots([1, 1 / (200 * r['C [µF]'] * 1e-6), 1 / (r['L [µH]'] * 1e-6 * r['C [µF]'] * 1e-6)])
    assert 1 / -raices[0].real == pytest.approx(0.25) and abs(raices[0].imag) == pytest.approx(2 * math.pi * 4e3)


def test_8_6_y_8_51_respuestas_simbolicas():
    """Las expresiones simbólicas coinciden con las respuestas numéricas de ejemplo (que ngspice comprueba)."""
    vs, rs, r, c = 10.0, 2.0, 3.0, 0.1
    senales = s.senales_8_6(vs, rs, r, c, 0.5)
    assert senales['vL'].derivada0 == pytest.approx(vs / (rs * c))
    assert senales['vR'].final == pytest.approx(r * vs / (rs + r))
    assert senales['vR'].inicial == senales['vL'].inicial == senales['vR'].derivada0 == 0.0
    io, ind, c = 1.0, 0.5, 0.125
    v = s.senales_8_51(io, 2.0, ind, c)['v']
    for t in (0.1, 0.4, 1.1):
        assert float(v(t)) == pytest.approx(-io * math.sqrt(ind / c) * math.sin(t / math.sqrt(ind * c)))


def test_8_53_ecuacion_e_integracion():
    """La ecuación dada, integrada desde i(0) = 0 y di/dt(0) = 480 A/s, reproduce i(t)."""
    f = s.senales_8_53()['i']
    assert s.problema_8_53()['ecuación'] == '$\\frac{d^2i}{dt^2} + 1.25\\frac{di}{dt} + 400i = 600$'
    estados = integrar(lambda t, x: [x[1], 600 - 1.25 * x[1] - 400 * x[0]], [0.0, 480.0], [0.1, 0.5])
    assert [x[0] for x in estados] == pytest.approx([float(f(0.1)), float(f(0.5))], rel=1e-6)


def test_8_55_sistema_con_raiz_nula():
    """En 8.55 la corriente se anula y las dos tensiones de capacitor terminan iguales al valor final de v."""
    f = s.senales_8_55()['v']
    estado = integrar(CASOS_EDO['55'][2], CASOS_EDO['55'][3], [20.0])[0]
    assert estado[0] == pytest.approx(f.final, rel=1e-6) and estado[1] == pytest.approx(f.final, rel=1e-6)


def test_8_78_primer_pico(spice, tmp_path):
    """El mínimo de v(c) que mide ngspice entre 50 y 200 ms es el pico del módulo, en el mismo instante."""
    r = s.problema_8_78()
    ruta = tmp_path / 'p878.cir'
    medidas = ['.meas tran vmin min v(c) from=0.05 to=0.2', '.meas tran tmin when v(c)=-6.4 fall=1']
    lineas = ['p878', *CASOS_SPICE['78'][1], LLAVE, '.tran 1e-5 0.3 0 1e-5', *medidas, '.end', '']
    ruta.write_text('\n'.join(lineas), encoding='utf-8')
    v = spice(ruta)
    assert v['vmin'] == pytest.approx(r['v en el pico [V]'], rel=1e-3)
    assert v['tmin'] < r['t primer pico [s]']
    f = s.senales_8_78()['v']
    t = r['t primer pico [s]']
    assert float(f(t)) < min(float(f(t - 1e-3)), float(f(t + 1e-3)))
    assert all(float(f.derivada()(x)) < 0 for x in np.linspace(1e-4, t - 1e-4, 50))


def test_8_83_ecuacion_del_oscilador():
    """Con un diodo de ejemplo iD = v³ − v, la ecuación de segundo orden da la misma v que el sistema (i, v)."""
    r, ind, c, vs = 1.0, 0.5, 0.2, 1.0

    def f(v):
        return v**3 - v

    def df(v):
        return 3 * v**2 - 1

    def primer_orden(t, x):
        i, v = x
        return [(vs - r * i - v) / ind, (i - f(v)) / c]

    def segundo_orden(t, x):
        v, dv = x
        return [dv, (vs - v - r * f(v) - (r * c + ind * df(v)) * dv) / (ind * c)]

    i0, v0 = 0.3, 0.2
    instantes = [0.5, 1.0, 3.0]
    a = integrar(primer_orden, [i0, v0], instantes)
    b = integrar(segundo_orden, [v0, (i0 - f(v0)) / c], instantes)
    assert [x[1] for x in a] == pytest.approx([x[0] for x in b], rel=1e-6)
    assert '(RC + Lf' in s.problema_8_83()['con iD = f(v)']


# --- Ecuaciones de los circuitos con amplificadores operacionales (8.63, 8.64, 8.66), con ngspice ---


def test_8_63_doble_integral(spice, tmp_path):
    """Con R = 1 kΩ, C = 1 mF, L = 1 H y vs = u(t): d²i/dt² = −vs/(RLC) da i = −t²/2."""
    lineas = ['Vs s 0 ' + escalon(0, 1), 'R1 s n 1k', 'C1 n o 1m', 'E1 o 0 0 n 1e6', 'Vm o o2 0', 'L1 o2 0 1']
    m = simular(spice, tmp_path, 'p863', lineas, {'i': 'i(Vm)'}, [0.5, 1.0], 1e-4, 1.2)
    assert m['i'] == pytest.approx([-(0.5**2) / 2, -(1.0**2) / 2], rel=2e-3)


@pytest.mark.parametrize(
    ('n', 'lineas', 'a1', 'a0', 'instantes', 'paso'),
    [
        (64, ['Vs s 0 PWL(0 0 1n 1)', 'R2 s x 2', 'R1 x y 1', 'C1 y 0 1', 'C2 x o 0.5', 'E1 o 0 y o 1e6'], 3.0, 1.0,
         [0.5, 2.0, 6.0], 1e-3),
        (66, ['Vs s 0 PWL(0 0 1p 1)', 'R1 s x 60k', 'R2 x y 60k', 'C2 y 0 20p', 'C1 x o 10p', 'E1 o 0 y o 1e6'],
         2 / (60e3 * 10e-12), 1 / (60e3**2 * 10e-12 * 20e-12), [0.5e-6, 2e-6, 6e-6], 1e-9),
    ],
)  # fmt: skip
def test_ecuaciones_de_filtros_con_seguidor(spice, tmp_path, n, lineas, a1, a0, instantes, paso):
    """La respuesta al escalón unitario de ngspice cumple vo'' + a1·vo' + a0·vo = a0·vs, la ecuación del módulo."""
    ecuacion = getattr(s, f'problema_8_{n}')()['ecuación']
    assert ecuacion == s._edo('v_o', a1, a0, 'v_s' if n == 64 else f'{s._numero(a0)}v_s')
    f = s.SegundoOrden(a1, a0, 0.0, 0.0, 1.0)
    m = simular(spice, tmp_path, f'p8{n}', lineas, {'vo': 'v(o)'}, instantes, paso, 1.2 * max(instantes))
    assert m['vo'] == pytest.approx([float(f(t)) for t in instantes], rel=2e-3)


# --- Cuarta comprobación: dualidad ---


def mna(elementos, s_compleja):
    """Análisis nodal modificado a la frecuencia compleja s: tensiones de nodo {nombre: valor} (referencia '0').

    Elementos: ('R'|'L'|'C', valor, a, b), ('V', valor, mas, menos) e ('I', valor, desde, hacia), con las fuentes
    tomadas como transformadas constantes.
    """
    nodos = sorted({n for _, _, a, b in elementos for n in (a, b)} - {'0'})
    indice = {n: k for k, n in enumerate(nodos)}
    fuentes = [e for e in elementos if e[0] == 'V']
    tamaño = len(nodos) + len(fuentes)
    a = np.zeros((tamaño, tamaño), dtype=complex)
    z = np.zeros(tamaño, dtype=complex)
    for tipo, valor, p, q in elementos:
        if tipo in 'RLC':
            y = {'R': 1 / valor, 'L': 1 / (s_compleja * valor), 'C': s_compleja * valor}[tipo]
            for u, w, signo in ((p, p, 1), (q, q, 1), (p, q, -1), (q, p, -1)):
                if u != '0' and w != '0':
                    a[indice[u], indice[w]] += signo * y
        elif tipo == 'I':
            if q != '0':
                z[indice[q]] += valor
            if p != '0':
                z[indice[p]] -= valor
    for k, (_, valor, p, q) in enumerate(fuentes):
        fila = len(nodos) + k
        for nodo, signo in ((p, 1), (q, -1)):
            if nodo != '0':
                a[indice[nodo], fila] += signo
                a[fila, indice[nodo]] += signo
        z[fila] = valor
    x = np.linalg.solve(a, z)
    return {'0': 0.0, **{n: x[k] for n, k in indice.items()}}


# problema: (circuito original por nodos, leído de la figura; corrientes de malla en sentido horario a partir de
# las tensiones de nodo, con cada malla recorrida por un elemento propio o por diferencia con la vecina)
ORIGINALES = {
    74: ([('V', 9.0, 'a', '0'), ('R', 2.0, 'a', 'b'), ('R', 6.0, 'b', '0'), ('R', 4.0, 'b', 'c'),
          ('R', 1.0, 'c', '0'), ('I', 3.0, '0', 'c')],
         lambda v, s_: (lambda i1, i2: [i1, i2, i2 - v['c'] / 1])((v['a'] - v['b']) / 2, (v['b'] - v['c']) / 4)),
    75: ([('V', 12.0, 'T', 'A'), ('R', 10.0, 'T', 'B'), ('C', 0.5, 'A', 'B'), ('R', 4.0, 'A', '0'),
          ('L', 2.0, 'B', '0'), ('V', 24.0, 'T', '0')],
         lambda v, s_: (lambda i2: (lambda i1: [i1, i2, i1 - (v['T'] - v['B']) / 10])(
             i2 + s_ * 0.5 * (v['B'] - v['A'])))(-v['A'] / 4)),
    76: ([('R', 10.0, 'T', 'L'), ('R', 20.0, 'T', 'M'), ('R', 30.0, 'T', 'R'), ('V', 60.0, 'L', 'M'),
          ('V', 120.0, 'R', 'M'), ('L', 4.0, 'L', '0'), ('C', 1.0, 'M', '0'), ('I', 2.0, '0', 'R')],
         lambda v, s_: (lambda i3: [(v['L'] - v['T']) / 10, (v['T'] - v['R']) / 30, i3, i3 - s_ * 1.0 * v['M']])(
             -v['L'] / (s_ * 4.0))),
    77: ([('C', 1.0, 'P', '0'), ('L', 0.25, 'P', '0'), ('R', 1.0, 'P', '0'), ('I', 5.0, 'P', 'Q'),
          ('R', 2.0, 'P', 'Q'), ('R', 3.0, 'Q', 'S'), ('V', 12.0, 'S', '0')],
         lambda v, s_: (lambda i1: (lambda i2: (lambda i3: [i1, i2, i3, i3 + (v['Q'] - v['P']) / 2])(i2 - v['P']))(
             i1 - v['P'] / (s_ * 0.25)))(-s_ * 1.0 * v['P'])),
}  # fmt: skip


@pytest.mark.parametrize('n', [74, 75, 76, 77])
@pytest.mark.parametrize('s_compleja', [0.7, 1.3 + 0.5j, 2j])
def test_dual_tiene_las_mismas_ecuaciones(n, s_compleja):
    """Las tensiones de nodo del dual (módulo) son las corrientes de malla del original (figura), para cada s."""
    original, corrientes = ORIGINALES[n]
    mallas = corrientes(mna(original, s_compleja), s_compleja)
    tensiones = mna(s.dual(getattr(s, f'MALLAS_8_{n}')), s_compleja)
    assert [tensiones[str(k)] for k in range(1, len(mallas) + 1)] == pytest.approx(mallas, rel=1e-9, abs=1e-12)
    assert getattr(s, f'problema_8_{n}')()['dual'] == s._describir(s.dual(getattr(s, f'MALLAS_8_{n}')))


def test_dual_mallas_con_fuente_de_corriente_y_resultados_del_8_74():
    """La malla de cada fuente de corriente externa lleva su valor; 8.74 resuelto coincide con las mallas."""
    v = mna(ORIGINALES[74][0], 1.0)
    i1, i2, i3 = ORIGINALES[74][1](v, 1.0)
    r = s.problema_8_74()
    assert [r['v1 = i1 [V o A]'], r['v2 = i2 [V o A]'], r['v3 = i3 [V o A]']] == pytest.approx(
        [i1.real, i2.real, -3.0]
    )
    assert i3 == pytest.approx(-3.0)
    mallas = ORIGINALES[76][1](mna(ORIGINALES[76][0], 1.1), 1.1)
    assert mallas[3] == pytest.approx(-2.0)
    v = mna(ORIGINALES[77][0], 0.9)
    mallas = ORIGINALES[77][1](v, 0.9)
    assert mallas[3] == pytest.approx(5.0) and mallas[2] == pytest.approx((v['Q'] - v['S']) / 3)

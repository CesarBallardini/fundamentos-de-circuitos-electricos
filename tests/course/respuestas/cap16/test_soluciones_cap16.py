"""Pruebas de las soluciones del capítulo 16: completitud, forma y una comprobación independiente de cada problema.

1. Circuitos transformados (16.1–16.29, 16.41): cada circuito se vuelve a escribir aquí como netlist de ngspice,
   con las condiciones iniciales como IC= y `uic`, las fuentes exponenciales y cosenoidales como fuentes B, y los
   impulsos como pulsos de 1 µs con el mismo área; un .tran con líneas .meas mide la respuesta en uno o dos
   instantes y se compara con la función del tiempo del módulo. Las condiciones iniciales que salen de un circuito
   de cd anterior (16.14, 16.16) se comprueban con un .op de ese circuito. Los circuitos de ecuaciones simples se
   integran además con solve_ivp, con sus ecuaciones escritas de nuevo aquí.
2. El análisis nodal en s del módulo (Cramer con polinomios) se compara con la solución del mismo sistema evaluado
   en puntos complejos con numpy.linalg.solve, que no pasa por los determinantes ni por las fracciones parciales.
3. Funciones de transferencia (16.30–16.42): la respuesta de scipy.signal (lsim, impulse) de cada H(s) ante la
   entrada del enunciado, o la integral de Laplace calculada con quad; las de circuitos, con un .ac de ngspice.
4. Variables de estado (16.43–16.52): lsim del modelo contra la respuesta cerrada; los modelos de circuitos, contra
   la función de transferencia del circuito y contra un .tran de ngspice; los de ecuaciones, contra solve_ivp de
   la ecuación.
5. Estabilidad y síntesis (16.53–16.62): Routh–Hurwitz y autovalores a ambos lados del límite; la convolución con
   quad; cada red sintetizada, con un .ac de ngspice contra la H(s) pedida.
"""

import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap16 as s
from scipy import signal
from scipy.integrate import quad, solve_ivp

OPCIONES = '.options reltol=1e-7 abstol=1e-14 vntol=1e-10 chgtol=1e-16'
ANCHO = 1e-6  # ancho de los pulsos que reemplazan a los impulsos


def pulso(area):
    """Pulso de ngspice de ANCHO segundos con el área dada (flancos de 1 ns)."""
    return f'PULSE(0 {area / ANCHO!r} 0 1n 1n {ANCHO - 1e-9!r} 100)'


def aprox(x, rel=1e-7, abs=1e-9):
    """Tolerancia de las comprobaciones numéricas."""
    return pytest.approx(x, rel=rel, abs=abs)


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_16_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 63))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_16_{n}')()
    assert resultado['metodo']
    assert [c for c in resultado if c not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '*' not in clave and '_' not in clave
        if clave not in ('metodo', 'nota'):
            assert '|' not in str(valor), (n, clave)
        valores = valor if isinstance(valor, list) else [valor]
        for x in valores:
            assert not isinstance(x, np.generic), (n, clave)
            if isinstance(x, (float, complex)):
                assert np.isfinite(x), (n, clave)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
            assert all(ord(c) >= 32 for c in valor), (n, clave)
            assert '{-}' not in valor and '+ -' not in valor and '- -' not in valor, (n, clave, valor)
            assert not re.search(r'\]\(', valor), (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


# --- Herramientas del módulo ---


def test_inversa_de_pares_de_tabla():
    casos = [
        (s.fr([1], [1, 3]), lambda t: math.exp(-3 * t)),
        (s.fr([1], ([1, 0], 3)), lambda t: t**2 / 2),
        (s.fr([1, 1], [1, 2, 10]), lambda t: math.exp(-t) * math.cos(3 * t)),
        (s.fr([1], ([1, 2], 2)), lambda t: t * math.exp(-2 * t)),
        (s.fr([1], [1, 0], retardo=2), lambda t: 1.0 if t >= 2 else 0.0),
    ]
    for transformada, f in casos:
        senal = s.inversa(transformada)
        for t in (0.3, 1.1, 2.5, 4.2):
            assert senal(t) == aprox(f(t))


def test_suma_de_fracciones_y_cancelacion():
    # 1/(s + 1) + 1/((s + 1)(s + 2)) = 1/(s + 2)·(s + 3)/(s + 1): el denominador común no repite (s + 1).
    num, raices = s.sumar_fracciones([([1], [1, 1]), ([1], [1, 3, 2])])
    assert sorted(r.real for r, _ in raices) == aprox([-2, -1])
    assert num / num[0] == aprox([1, 3])
    # (s + 1)/(s² + 3s + 2) se reduce a 1/(s + 2).
    t = s.racional([1, 1], [1, 3, 2])
    assert s.coeficientes(t)[1] == aprox([1, 2])


def test_determinante_de_polinomios():
    m = [[np.array([1.0, 1.0]), np.array([2.0])], [np.array([3.0]), np.array([1.0, 0.0])]]
    assert s.det_poli(m) == aprox([1, 1, -6])  # (s + 1)s − 6


# --- Análisis nodal en s: Cramer con polinomios contra la solución numérica en puntos complejos ---

SALIDAS = [
    (1, ('i', 'L1')),
    (2, 'x'),
    (3, ('i', 'L1')),
    (4, 'o'),
    (5, ('i', 'A1')),
    (6, '1'),
    (7, 'o'),
    (8, 'o'),
    (10, 'o'),
    (11, ('i', 'A1')),
    (11, ('i', 'L2')),
    (12, 'o'),
    (13, ('i', 'L1')),
    (14, ('i', 'L1')),
    (15, ('v', 'a', 'b')),
    (16, ('i', 'L1')),
    (17, ('i', 'L1')),
    (18, 'o'),
    (19, 'b'),
    (20, 'b'),
    (21, 'b'),
    (22, '1'),
    (22, '2'),
    (23, 'a'),
    (23, ('i', 'L1')),
    (24, 'a'),
    (25, '3'),
    (26, 'o'),
    (27, ('i', 'L1')),
    (27, ('i', 'L2')),
    (28, 'q'),
    (29, ('i', 'T11')),
    (34, 'o'),
    (35, 'n'),
    (37, ('i', 'A1')),
    (38, 'b'),
    (38, ('i', 'A1')),
    (41, ('i', 'L1')),
    (55, 'o'),
    (60, 'o'),
    (62, ('i', 'A3')),
]
PUNTOS_S = (0.37 + 0.81j, 1.9 - 0.4j, -0.23 + 2.7j)


@pytest.mark.parametrize(('n', 'salida'), SALIDAS)
def test_cramer_contra_solucion_numerica(n, salida):
    circuito = getattr(s, f'circuito_16_{n}')()
    transformada = circuito.respuesta(salida)
    for punto in PUNTOS_S:
        directo = circuito.valor(salida, punto)
        assert transformada(punto) == pytest.approx(directo, rel=1e-8, abs=1e-12 * max(1.0, abs(directo)))


@pytest.mark.parametrize('inciso', ['a', 'b'])
def test_impedancias_16_9(inciso):
    z = s.circuito_16_9(inciso).respuesta('a')
    for punto in PUNTOS_S:
        if inciso == 'a':
            serie = punto + 1 / punto
            esperado = 2 * serie / (2 + serie)
        else:
            rama = 2 * (2 / punto + 1) / (2 + 2 / punto + 1)
            esperado = 1 / (1 / punto + 1 / (1 + rama))
        assert z(punto) == pytest.approx(esperado, rel=1e-10)


# --- Primera comprobación de los circuitos: ngspice .tran ---


def tran(spice, tmp_path, nombre, lineas, sondas, instantes, paso, fin):
    """Corre un .tran con uic y mide cada sonda ({clave: expresión de .meas}) en los instantes."""
    medidas = [
        f'.meas tran m{k}x{j} find {expresion} at={t!r}'
        for k, expresion in enumerate(sondas.values())
        for j, t in enumerate(instantes)
    ]
    ruta = tmp_path / f'{nombre}.cir'
    texto = [nombre, OPCIONES, *lineas, f'.tran {paso!r} {fin!r} 0 {paso!r} uic', *medidas, '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    v = spice(ruta)
    return {clave: [v[f'm{k}x{j}'] for j in range(len(instantes))] for k, clave in enumerate(sondas)}


# clave: (problema, netlist, {señal del módulo: sonda}, instantes, paso, fin)
CASOS_TRAN = {
    '1': (1, ['V1 1 0 1', 'R1 1 2 1', 'C1 2 3 1 IC=0', 'L1 3 0 1 IC=0'], {'i': 'i(L1)'}, (1.0, 2.0), 1e-3, 2),
    '2': (
        2,
        ['V1 1 0 4', 'L1 1 x 1 IC=0', 'R1 x 0 2', 'C1 x b 0.125 IC=0', 'R2 b 0 4'],
        {'vx': 'v(x)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '3': (
        3,
        ['I1 0 a 4', f'I2 0 a {pulso(2)}', 'R1 a 0 2', 'R2 a b 1', 'L1 b 0 0.2 IC=0'],
        {'i': 'i(L1)'},
        (0.05, 0.2),
        1e-4,
        0.2,
    ),
    '4': (
        4,
        [f'V1 1 0 {pulso(5)}', 'R1 1 o 2', 'C1 o 0 1 IC=0', 'F1 r o V1 -4', 'R2 r 0 1'],
        {'vo': 'v(o)'},
        (0.2, 1.0),
        1e-3,
        1,
    ),
    '5': (
        5,
        ['B1 0 a I=exp(-2*time)', 'L1 a 0 1 IC=0', 'R1 a 0 2', 'VA a c 0', 'C1 c 0 0.5 IC=0'],
        {'io': 'i(VA)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '6': (6, ['C1 1 0 0.1 IC=20', 'R1 1 0 10'], {'v': 'v(1)'}, (0.5, 2.0), 1e-3, 2),
    '7': (
        7,
        ['V1 1 0 2', 'R1 1 a 1', 'L1 a 0 1 IC=0', 'R2 a o 1', 'C1 o 0 0.5 IC=0', 'I1 0 o 1'],
        {'vo': 'v(o)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '8': (
        8,
        ['V1 1 0 3', 'R1 1 o 1', 'C1 o 0 0.5 IC=-1', 'R2 o 2 1', 'V2 2 0 4'],
        {'vo': 'v(o)'},
        (0.1, 0.5),
        1e-4,
        0.5,
    ),
    '10': (
        10,
        ['B1 1 0 V=10*exp(-2*time)', 'R1 1 o 1', 'C1 o 0 0.25 IC=0', 'L1 o n 1 IC=0', 'R2 n 0 2'],
        {'vo': 'v(o)'},
        (0.5, 1.0),
        1e-3,
        1,
    ),
    '11': (
        11,
        ['V1 1 0 10', 'VA 1 2 0', 'R1 2 a 1', 'L1 a 0 0.25 IC=0', 'R2 a b 4', 'L2 b 0 1 IC=0'],
        {'i1': 'i(VA)', 'i2': 'i(L2)'},
        (0.5,),
        1e-4,
        0.5,
    ),
    '12': (
        12,
        ['B1 1 0 V=10*exp(-time)', 'L1 1 o 1 IC=0', 'C1 o 0 2 IC=0', 'R1 o 0 4', 'I1 0 o 3'],
        {'vo': 'v(o)'},
        (1.0, 3.0),
        1e-3,
        3,
    ),
    '13': (
        13,
        ['B1 0 m I=exp(-2*time)', 'C1 m l 1 IC=0', 'R1 l 0 2', 'L1 m r 2 IC=0', 'R2 r 0 1'],
        {'io': 'i(L1)'},
        (0.5, 1.0),
        1e-3,
        1,
    ),
    '14': (
        14,
        ['V1 1 0 15', 'R1 1 a 1', 'L1 a 0 2 IC=5', 'R2 a c 4', 'C1 c 0 0.25 IC=0'],
        {'io': 'i(L1)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '15': (
        15,
        ['E1 1 0 a b 3', 'L1 1 a 0.25 IC=0', 'C1 a 0 0.2 IC=0', 'R1 a b 10', 'B2 b 0 V=5*exp(-2*time)'],
        {'vx': "par('v(a)-v(b)')"},
        (0.2, 0.5),
        1e-4,
        0.5,
    ),
    '16': (
        16,
        [
            'B1 1 0 V=5*exp(-2*time)',
            'R1 1 a 2',
            'C1 a m 1 IC=2.5',
            'E1 m 0 a b 0.5',
            'R2 a b 1',
            'V2 b c 0',
            'L1 c 0 1 IC=-1',
        ],
        {'io': 'i(L1)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '17': (
        17,
        ['B1 p q V=2*exp(-time)', 'R1 p 0 1', 'R2 q 0 1', 'C1 p m 1 IC=0', 'I1 0 m 4', 'L1 m q 1 IC=0'],
        {'io': 'i(L1)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '18': (
        18,
        ['V1 1 0 PULSE(0 3 0 1n 1n 1 100)', 'L1 1 o 1 IC=0', 'C1 o 0 1 IC=0', 'R1 o 0 2'],
        {'vo': 'v(o)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '19': (
        19,
        ['B1 1 0 V=4*exp(-2*time)', 'R1 1 a 2', 'VL a x 0', 'L1 x 0 1 IC=1', 'H1 b a VL 2', 'C1 b 0 1 IC=2'],
        {'vo': 'v(b)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '20': (
        20,
        ['B1 0 a I=exp(-time)', 'R1 a 0 1', 'C1 a b 1 IC=2', 'R2 b 0 1', 'L1 b 0 1 IC=1'],
        {'vo': 'v(b)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '21': (
        21,
        ['I1 0 x 10', 'R1 x a 1', 'C1 a 0 0.5 IC=0', 'L1 a b 1 IC=0', 'R2 b 0 2', 'C2 b 0 1 IC=0'],
        {'vo': 'v(b)'},
        (1.0, 5.0),
        1e-3,
        5,
    ),
    '22': (
        22,
        ['B1 0 1 I=12*exp(-time)', 'R1 1 0 1', 'L1 1 2 4 IC=0', 'R2 2 0 2', 'C1 2 0 0.333333333333333 IC=0'],
        {'v1': 'v(1)', 'v2': 'v(2)'},
        (1.0,),
        1e-3,
        1,
    ),
    '23': (
        23,
        ['I1 0 a 4', 'R1 a 0 10', 'L1 a 0 4 IC=-2', 'C1 a 0 0.0125 IC=5'],
        {'v': 'v(a)', 'i': 'i(L1)'},
        (0.1,),
        1e-5,
        0.1,
    ),
    '24': (24, ['C1 a 0 0.01 IC=12', 'L1 a 0 0.25 IC=0'], {'v': 'v(a)'}, (0.05, 0.1), 1e-5, 0.1),
    '25': (
        25,
        ['B1 1 0 V=2*cos(4*time)', 'R1 1 2 6', 'L1 2 3 1 IC=0', 'C1 3 0 0.111111111111111 IC=2'],
        {'v': 'v(3)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '26': (
        26,
        ['B1 s 0 V=3*exp(-5*time)', 'R1 s n 20k', 'R2 n o 10k', 'C1 n o 50u IC=0', 'E1 o 0 0 n 1e8'],
        {'vo': 'v(o)'},
        (0.2, 1.0),
        1e-3,
        1,
    ),
    '27': (
        27,
        [
            'B1 1 0 V=10*exp(-3*time)',
            'L1 1 n 2 IC=0',
            'R1 n 0 1',
            'L2 n q 2 IC=0',
            'R2 q 0 1',
            'K1 L1 L2 0.5',
        ],
        {'i1': 'i(L1)', 'i2': 'i(L2)'},
        (0.5,),
        1e-4,
        0.5,
    ),
    '28': (
        28,
        ['V1 1 0 6', 'R1 1 p 1', 'L1 0 p 2 IC=0', 'L2 q 0 1 IC=0', 'K1 L1 L2 0.7071067811865476', 'R2 q 0 2'],
        {'vo': 'v(q)'},
        (0.5, 2.0),
        1e-3,
        2,
    ),
    '29': (
        29,
        [
            'B1 1 0 V=10*exp(-time)',
            'R1 1 r 1',
            'VA r p 0',
            'F1 p 0 VM 2',
            'E1 x 0 p 0 2',
            'VM x q 0',
            'C1 q 0 0.25 IC=0',
            'R2 q 0 8',
        ],
        {'io': 'i(VA)'},
        (0.5, 1.0),
        1e-3,
        1,
    ),
    '41': (41, ['B1 0 a I=2*exp(-time)', 'R1 a 0 4', 'L1 a 0 1 IC=-2'], {'iL': 'i(L1)'}, (0.5, 1.0), 1e-3, 1),
}


@pytest.mark.parametrize('clave', list(CASOS_TRAN))
def test_spice_tran(spice, tmp_path, clave):
    n, lineas, sondas, instantes, paso, fin = CASOS_TRAN[clave]
    medidas = tran(spice, tmp_path, f'problema_16_{clave}', lineas, sondas, instantes, paso, fin)
    senales = getattr(s, f'senales_16_{n}')()
    for senal, valores in medidas.items():
        esperados = [float(senales[senal](t)) for t in instantes]
        escala = max(1.0, *(abs(x) for x in esperados))
        assert valores == pytest.approx(esperados, rel=2e-4, abs=2e-4 * escala), (clave, senal)


def operacion(spice, tmp_path, nombre, lineas):
    """Corre un .op y devuelve {vector: valor}."""
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, *lineas, '.op', '.end', '']), encoding='utf-8')
    return spice(ruta)


def test_condiciones_iniciales_16_14(spice, tmp_path):
    v = operacion(spice, tmp_path, 'p16_14_op', ['V1 1 0 5', 'R1 1 a 1', 'L1 a 0 2', 'R2 a c 4', 'C1 c 0 0.25'])
    assert v['l1#branch'] == pytest.approx(5.0, abs=1e-9)
    assert v['c'] == pytest.approx(0.0, abs=1e-9)
    assert s.senales_16_14()['io'](0.0) == pytest.approx(5.0)


def test_condiciones_iniciales_16_16(spice, tmp_path):
    lineas = ['V1 1 0 0', 'R1 1 a 2', 'C1 a m 1', 'E1 m 0 a b 0.5', 'R2 a b 1', 'V2 b c 3', 'L1 c 0 1']
    v = operacion(spice, tmp_path, 'p16_16_op', lineas)
    assert v['l1#branch'] == pytest.approx(-1.0, abs=1e-9)
    assert v['a'] - v['m'] == pytest.approx(2.5, abs=1e-9)
    assert s.senales_16_16()['io'](0.0) == pytest.approx(-1.0)


# --- Segunda comprobación: solve_ivp de las ecuaciones de estado de los circuitos simples ---


def integrar(f, x0, instantes):
    """Integra dx/dt = f(t, x) desde t = 0 con solve_ivp (DOP853, tolerancias finas); x en cada instante."""
    sol = solve_ivp(f, (0.0, max(instantes)), np.asarray(x0, dtype=float), method='DOP853', rtol=1e-11,
                    atol=1e-13, dense_output=True)  # fmt: skip
    return [sol.sol(t) for t in instantes]


def vb_16_20(t, x):
    """16.20, x = [vx, i]: de is = va + iC, va = vx + vb e iC = vb + i sale vb = (is − vx − i)/2."""
    return (math.exp(-t) - x[0] - x[1]) / 2


def edo_16_20(t, x):
    """16.20: dvx/dt = iC = vb + i (C = 1 F) y di/dt = vb (L = 1 H)."""
    vb = vb_16_20(t, x)
    return [vb + x[1], vb]


# clave: (problema, señal, dx/dt, x0, salida(t, x), instantes)
CASOS_EDO = {
    '1': (1, 'i', lambda t, x: [x[1], 1 - x[0] - x[1]], [0, 0], lambda t, x: x[1], (0.7, 2.5)),
    '8': (8, 'vo', lambda t, x: [2 * (7 - 2 * x[0])], [-1], lambda t, x: x[0], (0.1, 0.5)),
    '13': (
        13,
        'io',
        # x = [vC, iL]: is = iC + iL; la rama RC y la RL ven la misma tensión del nodo m.
        lambda t, x: [math.exp(-2 * t) - x[1], (x[0] + 2 * (math.exp(-2 * t) - x[1]) - x[1]) / 2],
        [0, 0],
        lambda t, x: x[1],
        (0.5, 1.0),
    ),
    '19': (
        19,
        'vo',
        # x = [i, vo]: va = vo − 2i; la corriente del resistor se reparte entre el inductor y el capacitor.
        lambda t, x: [x[1] - 2 * x[0], (4 * math.exp(-2 * t) - (x[1] - 2 * x[0])) / 2 - x[0]],
        [1, 2],
        lambda t, x: x[1],
        (0.5, 2.0),
    ),
    '20': (20, 'vo', lambda t, x: edo_16_20(t, x), [2, 1], lambda t, x: vb_16_20(t, x), (0.5, 2.0)),
    '23': (
        23,
        'v',
        lambda t, x: [80 * (4 - x[0] / 10 - x[1]), x[0] / 4],
        [5, -2],
        lambda t, x: x[0],
        (0.1, 0.3),
    ),
    '25': (
        25,
        'v',
        lambda t, x: [9 * x[1], 2 * math.cos(4 * t) - 6 * x[1] - x[0]],
        [2, 0],
        lambda t, x: x[0],
        (0.5, 2.0),
    ),
    '41': (41, 'iL', lambda t, x: [4 * (2 * math.exp(-t) - x[0])], [-2], lambda t, x: x[0], (0.5, 1.0)),
}


@pytest.mark.parametrize('clave', list(CASOS_EDO))
def test_edo_scipy(clave):
    n, senal, f, x0, salida, instantes = CASOS_EDO[clave]
    estados = integrar(f, x0, instantes)
    obtenidos = [salida(t, x) for t, x in zip(instantes, estados, strict=True)]
    esperados = [float(getattr(s, f'senales_16_{n}')()[senal](t)) for t in instantes]
    assert obtenidos == pytest.approx(esperados, rel=1e-7, abs=1e-9), clave


# --- Sección 16.4: funciones de transferencia ---


def respuesta_lti(num, den, entrada, instantes, fin=None):
    """Salida de H = num/den ante la entrada (función de t) en los instantes, con lsim sobre una malla fina."""
    fin = fin or max(instantes)
    t = np.linspace(0.0, fin, 20001)
    _, y, _ = signal.lsim((num, den), entrada(t), t)
    return [float(np.interp(x, t, y)) for x in instantes]


def laplace(f, s_real, fin=80.0):
    """∫ f(t)e^(−st) dt de 0 a fin con quad por tramos de 1 s."""
    return sum(quad(lambda t: float(f(t)) * math.exp(-s_real * t), a, a + 1, limit=200)[0] for a in range(int(fin)))


def test_16_30_integral_de_laplace():
    y = s.inversa(s.salida_16_30())
    (impulso,) = y.impulsos()
    for punto in (0.5, 1.3, 2.0):
        esperado = punto**2 / (3 * punto + 1) * 4 / (punto + 1 / 3)
        assert laplace(y, punto) + impulso[0] == pytest.approx(esperado, rel=1e-8)


def test_16_31_respuesta_al_escalon():
    num, den = s.coeficientes(s.transferencia_16_31())
    t = (0.4, 1.7, 3.1)
    assert respuesta_lti(num, den, np.ones_like, t) == pytest.approx([10 * math.cos(2 * x) for x in t], abs=1e-4)


def test_16_32_lsim():
    h = ([1, 3], [1, 4, 5])
    y = s.salidas_16_32()
    t = (0.5, 1.0, 2.5)
    assert respuesta_lti(*h, np.ones_like, t) == pytest.approx(s.en(s.inversa(y['a']), *t), abs=1e-6)
    entrada = lambda x: 6 * x * np.exp(-2 * x)  # noqa: E731
    assert respuesta_lti(*h, entrada, t) == pytest.approx(s.en(s.inversa(y['b']), *t), abs=1e-6)


def test_16_33_respuesta_al_escalon():
    num, den = s.coeficientes(s.transferencia_16_33())
    t = (0.3, 1.0, 2.0)
    esperados = [float(s.respuesta_al_escalon_16_33(x)) for x in t]
    assert respuesta_lti(num, den, np.ones_like, t) == pytest.approx(esperados, abs=1e-4)


@pytest.mark.parametrize('n', [36, 42])
def test_respuesta_al_impulso(n):
    if n == 36:
        num, den = s.sumar_fracciones([([5], [1, 1]), ([-3], [1, 2]), ([6], [1, 4])])
        den = s._poli_raices(den)
        h = s.inversa(s.transferencia_16_36())
    else:
        num, den = [1, 4], s.poli_mul([1, 1], [1, 4, 4])
        h = s.inversa(s.transferencia_16_42())
    t = np.linspace(0, 5, 501)
    _, y = signal.impulse((num, den), T=t)
    assert y == pytest.approx(h(t), abs=1e-9)


def ac(spice, tmp_path, nombre, lineas, sondas, frecuencia):
    """Corre un .ac de un punto con la fuente V1 (AC 1) y devuelve {clave: fasor} de las sondas (nombres de spice)."""
    ruta = tmp_path / f'{nombre}.cir'
    texto = [nombre, OPCIONES, *lineas, f'.ac lin 1 {frecuencia!r} {frecuencia!r}', '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    v = spice(ruta)
    return {clave: v[nombre_spice] for clave, nombre_spice in sondas.items()}


F_AC = 0.3  # Hz


def jw(f=F_AC):
    """La frecuencia compleja jω."""
    return 2j * math.pi * f


def test_16_34_ac(spice, tmp_path):
    v = ac(
        spice,
        tmp_path,
        'p16_34',
        ['V1 1 0 0 AC 1', 'R1 1 a 2', 'L1 a o 1', 'R2 o 0 4', 'C1 o 0 0.1'],
        {'o': 'o'},
        F_AC,
    )
    assert v['o'] == pytest.approx(s.circuito_16_34().respuesta('o')(jw()), rel=1e-6)


def test_16_35_ac(spice, tmp_path):
    lineas = ['V1 1 0 0 AC 1', 'VA 1 x 0', 'C1 x m 0.5', 'F1 0 m VA 2', 'L1 m n 1', 'R1 n 0 3']
    v = ac(spice, tmp_path, 'p16_35', lineas, {'o': 'n'}, F_AC)
    assert v['o'] == pytest.approx(s.circuito_16_35().respuesta('n')(jw()), rel=1e-6)


def test_16_37_ac(spice, tmp_path):
    lineas = ['V1 1 0 0 AC 1', 'VA 1 2 0', 'R1 2 x 3', 'C1 x 0 0.5', 'VL x z 0', 'L1 z y 2', 'E1 y 0 x 0 4']
    v = ac(spice, tmp_path, 'p16_37', lineas, {'i1': 'va#branch', 'i2': 'vl#branch', 'vx': 'x'}, F_AC)
    h = s.transferencias_16_37()
    assert v['i1'] == pytest.approx(h['a'](jw()), rel=1e-6)
    assert v['i2'] / v['vx'] == pytest.approx(h['b'](jw()), rel=1e-6)


def test_16_38_ac(spice, tmp_path):
    lineas = ['V1 1 0 0 AC 1', 'VA 1 2 0', 'R1 2 a 1', 'C1 a 0 1', 'L1 a b 1', 'C2 b 0 1', 'VB b c 0', 'R2 c 0 1']
    v = ac(spice, tmp_path, 'p16_38', lineas, {'vo': 'b', 'is': 'va#branch', 'io': 'vb#branch'}, F_AC)
    h = s.transferencias_16_38()
    assert v['vo'] == pytest.approx(h['a'](jw()), rel=1e-6)
    assert v['vo'] / v['is'] == pytest.approx(h['b'](jw()), rel=1e-6)
    assert v['io'] / v['is'] == pytest.approx(h['c'](jw()), rel=1e-6)
    assert v['io'] == pytest.approx(h['d'](jw()), rel=1e-6)
    # Las formas cerradas del método.
    p = jw()
    assert h['a'](p) == pytest.approx(1 / (p**3 + 2 * p**2 + 3 * p + 2))
    assert h['b'](p) == pytest.approx(1 / (p**3 + p**2 + 2 * p + 1))


def test_16_39_ac(spice, tmp_path):
    r, c, f = 1e3, 1e-6, 200.0
    lineas = ['V1 s 0 0 AC 1', 'E1 o 0 s n 1e9', f'R1 o n {r!r}', f'C1 n 0 {c!r}']
    v = ac(spice, tmp_path, 'p16_39', lineas, {'o': 'o'}, f)
    assert v['o'] == pytest.approx(1 + jw(f) * r * c, rel=1e-6)
    assert s.circuito_16_39(r, c).respuesta('o')(jw(f)) == pytest.approx(1 + jw(f) * r * c)


def test_16_40_formulas():
    r, inductancia = 2.0, 0.5
    h = s.inversa(s.circuito_16_40(r, inductancia).respuesta('o'))
    escalon = s.inversa(s.producto(s.circuito_16_40(r, inductancia).respuesta('o'), s.escalon(1)))
    for t in (0.1, 0.4, 1.0):
        assert h(t) == pytest.approx(r / inductancia * math.exp(-r * t / inductancia))
        assert escalon(t) == pytest.approx(1 - math.exp(-r * t / inductancia))


# --- Sección 16.5: variables de estado ---


def lsim(modelo, entradas, instantes, fin=None, x0=None):
    """Salidas de lsim del modelo (A, B, C, D) ante entradas (función de t → arreglo (n, m)) en los instantes."""
    a, b, c, d = (np.asarray(x, dtype=float) for x in modelo)
    fin = fin or max(instantes)
    t = np.linspace(0.0, fin, 20001)
    _, y, _ = signal.lsim(signal.StateSpace(a, b, c, d), entradas(t), t, X0=x0)
    y = np.atleast_2d(y.T).T if y.ndim == 1 else y
    return np.array([[np.interp(x, t, y[:, k]) for k in range(y.shape[1])] for x in instantes])


# (problema, circuito MNA de comparación con fuentes impulso en el orden de las entradas, salidas MNA)
MODELOS_DE_CIRCUITOS = {
    43: lambda: (s.circuito_16_1(), [('i', 'L1')]),
    44: lambda: (s.circuito_16_2(), ['x']),
}


def circuito_16_45_47():
    """La red de 16.45 con v1 y v2 como impulsos (dos fuentes) y un amperímetro en el capacitor."""
    c = s.Circuito()
    c.tension('V1', '1', '0', s.impulso(1))
    c.tension('A1', '1', '2', 0)
    c.capacitor('2', 'o', 0.25)
    c.resistor('o', '0', 2)
    c.inductor('L1', 'o', 'v', 1)
    c.tension('V2', 'v', '0', s.impulso(1))
    return c


def circuito_16_46():
    """La red de 16.46 con vs e is como impulsos."""
    c = s.Circuito()
    c.tension('V1', '1', '0', s.impulso(1))
    c.inductor('L1', '1', 'o', 1)
    c.capacitor('o', '0', 2)
    c.resistor('o', '0', 4)
    c.corriente('0', 'o', s.impulso(1))
    return c


@pytest.mark.parametrize('n', [43, 44, 45, 46, 47])
def test_modelo_de_estado_contra_el_circuito(n):
    a, b, c, d = getattr(s, f'modelo_16_{n}')()
    h = s.transferencias(a, b, c, d)
    if n in (43, 44):
        circuito, salidas = MODELOS_DE_CIRCUITOS[n]()
        # El circuito tiene su fuente escalón: H = respuesta·s.
        esperadas = {(0, 0): lambda p, k=salidas[0]: circuito.valor(k, p) * p / (1 if n == 43 else 4)}
    elif n == 46:
        k = circuito_16_46()
        esperadas = {(0, j): (lambda p, j=j: k_transferencia(k, 'o', j, p)) for j in range(2)}
    else:
        k = circuito_16_45_47()
        salidas = ['o'] if n == 45 else [('i', 'A1'), ('i', 'L1')]
        esperadas = {
            (i, j): (lambda p, i=i, j=j: k_transferencia(k, salidas[i], j, p))
            for i in range(len(salidas))
            for j in range(2)
        }
    for clave, f in esperadas.items():
        for p in PUNTOS_S:
            assert h[clave](p) == pytest.approx(f(p), rel=1e-9, abs=1e-12), (n, clave)


def k_transferencia(circuito, salida, indice, p):
    """Valor de la transferencia de la fuente número indice a la salida, en p."""
    return circuito.transferencia(salida, indice)(p)


def test_respuesta_de_estado_16_43_y_16_44():
    t = (0.5, 1.0, 2.0)
    y43 = lsim(s.modelo_16_43(), lambda x: np.ones_like(x), t)[:, 0]
    assert y43 == pytest.approx(s.en(s.senales_16_1()['i'], *t), abs=1e-6)
    y44 = lsim(s.modelo_16_44(), lambda x: 4 * np.ones_like(x), t)[:, 0]
    assert y44 == pytest.approx(s.en(s.senales_16_2()['vx'], *t), abs=1e-6)


# (problema, netlist con entradas escalón, entradas como función de t, sondas en el orden de las salidas)
CASOS_ESTADO_SPICE = {
    45: (
        ['V1 1 0 1', 'VA 1 2 0', 'C1 2 o 0.25 IC=0', 'R1 o 0 2', 'L1 o v 1 IC=0', 'V2 v 0 2'],
        lambda t: np.column_stack([np.ones_like(t), 2 * np.ones_like(t)]),
        ['v(o)'],
    ),
    46: (
        ['V1 1 0 1', 'L1 1 o 1 IC=0', 'C1 o 0 2 IC=0', 'R1 o 0 4', 'I1 0 o 2'],
        lambda t: np.column_stack([np.ones_like(t), 2 * np.ones_like(t)]),
        ['v(o)'],
    ),
    47: (
        ['V1 1 0 1', 'VA 1 2 0', 'C1 2 o 0.25 IC=0', 'R1 o 0 2', 'L1 o v 1 IC=0', 'V2 v 0 2'],
        lambda t: np.column_stack([np.ones_like(t), 2 * np.ones_like(t)]),
        ['i(VA)', 'i(L1)'],
    ),
}


@pytest.mark.parametrize('n', list(CASOS_ESTADO_SPICE))
def test_modelo_de_estado_contra_spice(spice, tmp_path, n):
    lineas, entradas, sondas = CASOS_ESTADO_SPICE[n]
    instantes = (0.5, 1.5, 3.0)
    medidas = tran(spice, tmp_path, f'estado_16_{n}', lineas, dict(enumerate(sondas)), instantes, 1e-3, 3)
    y = lsim(getattr(s, f'modelo_16_{n}')(), entradas, instantes)
    for k in range(len(sondas)):
        assert medidas[k] == pytest.approx(list(y[:, k]), rel=2e-4, abs=2e-5), (n, sondas[k])


@pytest.mark.parametrize('n', [48, 49, 50])
def test_modelo_de_estado_contra_la_ecuacion(n):
    instantes = (0.7, 1.9, 4.0)
    y = lsim(getattr(s, f'modelo_16_{n}')(), lambda t: np.sin(t), instantes)[:, 0]
    if n == 48:
        f = lambda t, x: [x[1], math.sin(t) - 4 * x[1] - 3 * x[0]]  # noqa: E731
    elif n == 49:
        f = lambda t, x: [x[1], math.cos(t) + math.sin(t) - 5 * x[1] - 6 * x[0]]  # noqa: E731
    else:
        f = lambda t, x: [x[1], x[2], math.sin(t) - 6 * x[2] - 11 * x[1] - 6 * x[0]]  # noqa: E731
    x0 = [0, 0, 0] if n == 50 else [0, 0]
    esperados = [x[0] for x in integrar(f, x0, instantes)]
    assert list(y) == pytest.approx(esperados, abs=1e-6)
    assert s.autovalores(getattr(s, f'modelo_16_{n}')()[0]) == pytest.approx(
        {48: [-3, -1], 49: [-3, -2], 50: [-3, -2, -1]}[n]
    )


def test_16_51_y_16_52_lsim():
    t = (0.25, 0.5, 1.0, 2.0)
    y51 = lsim(s.modelo_16_51(), lambda x: np.ones_like(x), t)[:, 0]
    assert list(y51) == pytest.approx(s.en(s.senales_16_51()['y'], *t), abs=1e-6)
    y52 = lsim(s.modelo_16_52(), lambda x: np.column_stack([np.ones_like(x), 2 * np.ones_like(x)]), t)
    senales = s.senales_16_52()
    assert list(y52[:, 0]) == pytest.approx(s.en(senales['y1'], *t), abs=1e-6)
    assert list(y52[:, 1]) == pytest.approx(s.en(senales['y2'], *t), abs=1e-6)


def test_faddeev_leverrier():
    a = np.array([[1.0, 2.0, 0.5], [-3.0, 0.2, 1.0], [0.0, 4.0, -2.0]])
    car, matrices = s.polinomio_y_adjunta(a)
    assert car == pytest.approx(np.poly(a))
    p = 0.3 + 1.1j
    adj = sum(m * p ** (len(matrices) - 1 - k) for k, m in enumerate(matrices))
    assert adj / np.polyval(car, p) == pytest.approx(np.linalg.inv(p * np.eye(3) - a))


# --- Sección 16.6: estabilidad y síntesis ---


def test_16_53_routh_y_autovalores():
    for r in (0.5, 1.0, 10.0):
        a = s.modelo_16_53(r)[0]
        assert all(x > 0 for x in s.routh([1, 1 / r, 1]))
        assert max(p.real for p in s.autovalores(a)) < 0
    for r in (-0.5, -10.0):
        a = s.modelo_16_53(r)[0]
        assert any(x < 0 for x in s.routh([1, 1 / r, 1]))
        assert max(p.real for p in s.autovalores(a)) > 0
    assert max(abs(p.real) for p in s.autovalores(s.modelo_16_53(1e12)[0])) < 1e-9  # sin pérdidas: sobre el eje
    # La función de transferencia del enunciado, contra el circuito.
    r, inductancia, cap = 2.0, 0.5, 0.25
    c = s.Circuito()
    c.corriente('0', 'a', s.impulso(1))
    c.resistor('a', '0', r)
    c.capacitor('a', '0', cap)
    c.inductor('L1', 'a', '0', inductancia)
    for p in PUNTOS_S:
        esperado = 1 / (inductancia * cap) / (p**2 + p / (r * cap) + 1 / (inductancia * cap))
        assert c.respuesta(('i', 'L1'))(p) == pytest.approx(esperado)
        assert s.transferencias(*s.modelo_16_53(r, inductancia, cap))[(0, 0)](p) == pytest.approx(esperado)


def test_16_54_convolucion():
    h = s.inversa(s.transferencia_16_54())
    for t in (0.3, 1.0, 2.5):
        integral = quad(lambda x, t=t: 3 * math.exp(-x) * math.exp(-4 * (t - x)), 0, t)[0]
        assert h(t) == pytest.approx(integral, rel=1e-9)


def test_16_55_inestable(spice, tmp_path):
    r, c = 1e3, 1e-6
    k = s.circuito_16_55(r, c)
    for p in PUNTOS_S:
        assert k.respuesta('o')(p) == pytest.approx(1 / (p * r * c) ** 2)
    a = [[0, 0], [-1 / (r * c), 0]]  # x = [vo1, vo]: dvo1/dt = −vs/(RC), dvo/dt = −vo1/(RC)
    assert s.autovalores(a) == pytest.approx([0, 0])
    lineas = [
        'V1 s 0 1',
        f'R1 s n1 {r!r}',
        f'C1 n1 o1 {c!r} IC=0',
        'E1 o1 0 0 n1 1e9',
        f'R2 o1 n2 {r!r}',
        f'C2 n2 o {c!r} IC=0',
        'E2 o 0 0 n2 1e9',
    ]
    medidas = tran(spice, tmp_path, 'p16_55', lineas, {'vo': 'v(o)'}, (1e-3, 2e-3, 4e-3), 1e-6, 4e-3)
    assert medidas['vo'] == pytest.approx([t**2 / (2 * (r * c) ** 2) for t in (1e-3, 2e-3, 4e-3)], rel=1e-4)


def h_objetivo(num, den, p):
    """Valor de num/den en p."""
    return np.polyval(num, p) / np.polyval(den, p)


FRECUENCIAS = (0.2, 1.0, 5.0)


def test_16_56_sintesis(spice, tmp_path):
    r = s.problema_16_56()
    for f in FRECUENCIAS:
        lineas = ['V1 1 0 0 AC 1', 'R1 1 2 1k', f'L1 2 0 {r["L [H]"]!r}', f'C1 2 0 {r["C [µF]"] * 1e-6!r}']
        v = ac(spice, tmp_path, 'p16_56', lineas, {'o': '2'}, f)
        assert v['o'] == pytest.approx(h_objetivo([2, 0], [1, 2, 6], jw(f)), rel=1e-6)


def test_16_57_sintesis(spice, tmp_path):
    r = s.problema_16_57()
    for f in (10.0, 300.0, 3000.0):
        lineas = [
            'V1 i 0 0 AC 1',
            f'R1 i n {r["R1 [Ω]"]!r}',
            'C1 i n 10u',
            f'R2 n o {r["R2 [Ω]"]!r}',
            f'C2 n o {r["C2 [µF]"] * 1e-6!r}',
            'E1 o 0 0 n 1e9',
        ]
        v = ac(spice, tmp_path, 'p16_57', lineas, {'o': 'o'}, f)
        assert v['o'] == pytest.approx(h_objetivo([-1, -1000], [2, 8000], jw(f)), rel=1e-6)


def test_16_58_sintesis(spice, tmp_path):
    r = s.problema_16_58()
    for f in FRECUENCIAS:
        lineas = [
            'V1 i 0 0 AC 1',
            f'C2 i n {r["C2 [µF]"] * 1e-6!r}',
            f'C1 n o {r["C1 [µF]"] * 1e-6!r}',
            'R1 n o 1k',
            'E1 o 0 0 n 1e9',
        ]
        v = ac(spice, tmp_path, 'p16_58', lineas, {'o': 'o'}, f)
        assert v['o'] == pytest.approx(h_objetivo([-1, 0], [1, 10], jw(f)), rel=1e-6)


def test_16_59_sintesis(spice, tmp_path):
    r = s.problema_16_59()
    for f in (20.0, 159.0, 400.0):
        lineas = [
            'V1 i 0 0 AC 1',
            'R1 i a 1k',
            f'R2 a b {r["R2 [Ω]"]!r}',
            f'C1 b 0 {r["C1 [nF]"] * 1e-9!r}',
            f'C2 a o {r["C2 [µF]"] * 1e-6!r}',
            'E1 o 0 b o 1e9',
        ]
        v = ac(spice, tmp_path, 'p16_59', lineas, {'o': 'o'}, f)
        assert v['o'] == pytest.approx(h_objetivo([1e6], [1, 100, 1e6], jw(f)), rel=1e-6)


def test_16_60_ac(spice, tmp_path):
    r = s.problema_16_60()
    for f in (5.0, 22.5, 100.0):
        lineas = ['V1 i 0 0 AC 1', 'C1 i a 0.5u', 'R1 a o 10k', 'R2 a n 10k', 'C2 n o 1u', 'E1 o 0 0 n 1e9']
        v = ac(spice, tmp_path, 'p16_60', lineas, {'o': 'o'}, f)
        esperado = h_objetivo([r['a [1/s]'], 0], [1, r['b [1/s]'], r['c [1/s²]']], jw(f))
        assert v['o'] == pytest.approx(esperado, rel=1e-6)


def test_16_61_realizacion(spice, tmp_path):
    lineas = ['V1 1 0 8', 'VA 1 2 0', 'R1 2 3 4', 'R2 3 0 8', 'C1 3 0 0.125 IC=0']
    medidas = tran(spice, tmp_path, 'p16_61', lineas, {'i': 'i(VA)'}, (0.1, 0.5, 1.0), 1e-4, 1)
    i = s.inversa(s.corriente_16_61())
    assert medidas['i'] == pytest.approx(s.en(i, 0.1, 0.5, 1.0), rel=2e-4)
    # 4 + 8/(s + 1) es 1/Y.
    for p in PUNTOS_S:
        assert 1 / (4 + 8 / (p + 1)) == pytest.approx(0.25 * (p + 1) / (p + 3))


def test_16_62_girador(spice, tmp_path):
    r, c = 1e3, 1e-6
    for f in (10.0, 100.0):
        lineas = [
            'V1 i 0 0 AC 1',
            f'R1 i n1 {r!r}',
            f'R2 n1 o1 {r!r}',
            'E1 o1 0 0 n1 1e9',
            f'R3 o1 n2 {r!r}',
            f'C1 n2 o {c!r}',
            'E2 o 0 0 n2 1e9',
            'VA o x 0',
            f'R4 x 0 {r!r}',
        ]
        v = ac(spice, tmp_path, 'p16_62', lineas, {'io': 'va#branch'}, f)
        assert 1 / v['io'] == pytest.approx(jw(f) * c * r**2, rel=1e-6)
    k = s.circuito_16_62(r, c)
    for p in PUNTOS_S:
        assert 1 / k.respuesta(('i', 'A3'))(p) == pytest.approx(p * c * r**2)

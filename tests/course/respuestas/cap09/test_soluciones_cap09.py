"""Pruebas de las soluciones del capítulo 9: completitud, forma y una comprobación independiente de cada problema.

1. Senoides: las expresiones originales se escriben aquí con sen y cos de NumPy y se muestrean; deben coincidir con
   las senoides del módulo. Los adelantos y atrasos se miden con los instantes de los máximos de cada onda.
2. Álgebra de complejos: se recalcula con otra forma (exponenciales, numpy.linalg.det, series de Taylor).
3. Ecuaciones integrodiferenciales: se integran con solve_ivp desde el reposo hasta que el transitorio se apaga, y se
   compara con la respuesta de estado estable del módulo.
4. Circuitos: cada uno se vuelve a escribir como netlist de ngspice, con los valores de los elementos o, cuando la
   figura da impedancias, con ω = 1 rad/s (jX → L = X H, −jX → C = 1/X F). Un análisis .ac de un solo punto devuelve
   las tensiones de nodo complejas; las corrientes se miden con fuentes de 0 V en serie.
"""

import cmath
import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap09 as s
from scipy.integrate import solve_ivp

GRADOS = math.pi / 180


def ang(modulo, angulo_grados):
    """Fasor en forma exponencial (repetido aquí para no depender del módulo)."""
    return modulo * np.exp(1j * angulo_grados * GRADOS)


def aprox(x, rel=1e-6, abs=1e-9):
    """Tolerancia de las simulaciones de ngspice y de las comprobaciones numéricas."""
    return pytest.approx(x, rel=rel, abs=abs)


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_9_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 94))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_9_{n}')()
    assert resultado['metodo']
    assert [k for k in resultado if k not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '|' not in str(valor) and '*' not in clave
        if isinstance(valor, (float, complex)):
            assert cmath.isfinite(valor)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


FORMULA = re.compile(
    r'^(?:(?P<c>-?[\d.]+) \+ )?(?P<a>[\d.]*)\\(?P<f>cos|sin)\('
    r'(?P<w>\\omega |10\^\{\d+\}|[\d.]*)t(?: (?P<s>[+-]) (?P<p>[\d.]+)\^\\circ)?\)$'
)


def evaluar_formula(texto, t):
    """Valor de una fórmula «C + A\\cos(Wt ± P^\\circ)» (o con \\sin) en t; la ω genérica se toma igual a 1."""
    m = FORMULA.match(texto.strip('$'))
    assert m, texto
    w = m['w'].strip()
    omega = 1.0 if w in ('', r'\omega') else 10 ** int(w[4:-1]) if w.startswith('10^') else float(w)
    fase = float(m['p'] or 0) * (-1 if m['s'] == '-' else 1)
    funcion = np.cos if m['f'] == 'cos' else np.sin
    return float(m['c'] or 0) + float(m['a'] or 1) * funcion(omega * t + fase * GRADOS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_formulas_coinciden_con_las_senoides(n):
    """Cada función del tiempo de la página reproduce, con 4 cifras, una senoide calculada en el módulo."""
    resultado = getattr(s, f'problema_9_{n}')()
    candidatas = list(s.senoides(n).values())
    for clave, valor in resultado.items():
        if not isinstance(valor, str) or not re.search(r'\\(cos|sin)\(', valor) or 'frac' in valor:
            continue
        escala = 1e-3 if '[mA]' in clave else 1.0
        t = np.linspace(0, 0.05, 101)
        formula = evaluar_formula(valor, t) * escala
        assert any(
            np.allclose(formula, x(t), rtol=0, atol=2e-3 * (x.amplitud + abs(x.constante))) for x in candidatas
        ), (n, clave)


# --- Sección 9.2: senoides ---

T = np.linspace(0, 3, 3001)


def test_9_1_y_9_2_valores():
    r = s.problema_9_1()
    assert r['b) T [s]'] == aprox(2 * math.pi / 30)
    assert r['c) f [Hz]'] * r['b) T [s]'] == aprox(1.0)
    assert r['d) v(10 ms) [V]'] == aprox(50 * math.cos(30 * 0.01 + 10 * GRADOS))
    r = s.problema_9_2()
    assert r['c) f [Hz]'] == aprox(250.0)
    assert r['d) is(2 ms) [A]'] == aprox(8 * math.cos(500 * math.pi * 2e-3 - 25 * GRADOS))


ORIGINALES = {
    (3, 'a'): lambda t: 4 * np.sin(t - 30 * GRADOS),
    (3, 'b'): lambda t: -2 * np.sin(6 * t),
    (3, 'c'): lambda t: -10 * np.sin(t + 20 * GRADOS),
    (4, 'a'): lambda t: 8 * np.cos(7 * t + 15 * GRADOS),
    (4, 'b'): lambda t: -10 * np.sin(3 * t - 85 * GRADOS),
    (5, 'v1'): lambda t: 20 * np.sin(t + 60 * GRADOS),
    (5, 'v2'): lambda t: 60 * np.cos(t - 10 * GRADOS),
    (6, 'a v'): lambda t: 10 * np.cos(4 * t - 60 * GRADOS),
    (6, 'a i'): lambda t: 4 * np.sin(4 * t + 50 * GRADOS),
    (6, 'b v1'): lambda t: 4 * np.cos(377 * t + 10 * GRADOS),
    (6, 'b v2'): lambda t: -20 * np.cos(377 * t),
    (6, 'c x'): lambda t: 13 * np.cos(2 * t) + 5 * np.sin(2 * t),
    (6, 'c y'): lambda t: 15 * np.cos(2 * t - 11.8 * GRADOS),
    (11, 'a'): lambda t: 21 * np.cos(4 * t - 15 * GRADOS),
    (11, 'b'): lambda t: -8 * np.sin(10 * t + 70 * GRADOS),
    (11, 'c'): lambda t: 120 * np.sin(10 * t - 50 * GRADOS),
    (11, 'd'): lambda t: -60 * np.cos(30 * t + 10 * GRADOS),
    (16, 'a'): lambda t: -10 * np.cos(4 * t + 75 * GRADOS),
    (16, 'b'): lambda t: 5 * np.sin(20 * t - 10 * GRADOS),
    (16, 'c'): lambda t: 4 * np.cos(2 * t) + 3 * np.sin(2 * t),
    (17, 'v'): lambda t: 10 * np.cos(50 * t - math.pi / 3) + 12 * np.cos(50 * t + 30 * GRADOS),
    (18, 'a'): lambda t: np.real(60 * np.exp(1j * 15 * GRADOS) * np.exp(1j * t)),
    (18, 'b'): lambda t: np.real((6 + 8j) * np.exp(1j * 40 * t)),
    (18, 'c'): lambda t: np.real(2.8 * np.exp(-1j * math.pi / 3) * np.exp(1j * 377 * t)),
    (18, 'd'): lambda t: np.real((-0.5 - 1.2j) * np.exp(1j * 1e3 * t)),
    (19, 'a'): lambda t: 3 * np.cos(20 * t + 10 * GRADOS) - 5 * np.cos(20 * t - 30 * GRADOS),
    (19, 'b'): lambda t: 40 * np.sin(50 * t) + 30 * np.cos(50 * t - 45 * GRADOS),
    (19, 'c'): lambda t: 20 * np.sin(400 * t) + 10 * np.cos(400 * t + 60 * GRADOS) - 5 * np.sin(400 * t - 20 * GRADOS),
    (21, 'a'): lambda t: 5 * np.cos(2 * t + 15 * GRADOS) - 4 * np.sin(2 * t - 30 * GRADOS),
    (21, 'b'): lambda t: 8 * np.sin(t) + 4 * np.cos(t + 50 * GRADOS),
    (23, 'a'): lambda t: 50 * np.cos(t + 30 * GRADOS) + 30 * np.cos(t - 90 * GRADOS),
    (23, 'b'): lambda t: 15 * np.cos(t + 45 * GRADOS) - 10 * np.sin(t + 45 * GRADOS),
}


@pytest.mark.parametrize(('n', 'clave'), list(ORIGINALES))
def test_senoides_muestreadas(n, clave):
    """La senoide del módulo coincide punto a punto con la expresión original (ω genérica = 1 rad/s)."""
    x = s.senoides(n)[clave]
    assert x(T) == pytest.approx(ORIGINALES[(n, clave)](T), abs=1e-9 * max(1.0, x.amplitud))


def test_9_21_c_integral_numerica():
    from scipy.integrate import quad

    h = s.senoides(21)['c']
    for t in (0.0, 0.01, 0.07, 0.2):
        integral = quad(lambda u: 10 * np.cos(40 * u) + 50 * np.sin(40 * u), 0, t)[0]
        assert float(h(t)) == aprox(integral, abs=1e-9)


def fase_por_maximo(f, omega):
    """Fase (en grados) de una senoide muestreada: −ω·t del primer máximo en un período."""
    t = np.linspace(0, 2 * math.pi / omega, 720001)
    return math.degrees(-omega * t[np.argmax(f(t))])


def relacion_medida(n1, f1, n2, f2, omega):
    """Quién se adelanta, y cuánto, según los máximos de las dos ondas."""
    d = (fase_por_maximo(f1, omega) - fase_por_maximo(f2, omega) + 180) % 360 - 180
    if abs(abs(d) - 180) < 1e-3:
        return f'{n1} y {n2} en oposición', 180.0
    return (f'{n1} se adelanta a {n2}', d) if d > 0 else (f'{n1} se atrasa de {n2}', -d)


def test_9_5_9_6_9_76_adelantos_medidos():
    casos = [
        (s.problema_9_5(), '', ('v1', ORIGINALES[(5, 'v1')], 'v2', ORIGINALES[(5, 'v2')], 1.0)),
        (s.problema_9_6(), 'a) ', ('i', ORIGINALES[(6, 'a i')], 'v', ORIGINALES[(6, 'a v')], 4.0)),
        (s.problema_9_6(), 'b) ', ('v2', ORIGINALES[(6, 'b v2')], 'v1', ORIGINALES[(6, 'b v1')], 377.0)),
        (s.problema_9_6(), 'c) ', ('y', ORIGINALES[(6, 'c y')], 'x', ORIGINALES[(6, 'c x')], 2.0)),
        (
            s.problema_9_76(),
            'a) ',
            ('v1', lambda t: 10 * np.cos(5 * t - 20 * GRADOS), 'v2', lambda t: 8 * np.sin(5 * t), 5.0),
        ),
        (
            s.problema_9_76(),
            'b) ',
            ('v1', lambda t: 19 * np.cos(2 * t + 90 * GRADOS), 'v2', lambda t: 6 * np.sin(2 * t), 2.0),
        ),
        (
            s.problema_9_76(),
            'c) ',
            ('v1', lambda t: -4 * np.cos(10 * t), 'v2', lambda t: 15 * np.sin(10 * t), 10.0),
        ),
    ]
    for resultado, prefijo, datos in casos:
        texto, desfase = relacion_medida(*datos)
        assert resultado[f'{prefijo}relación'] == texto
        assert resultado[f'{prefijo}desfase [°]'] == pytest.approx(desfase, abs=2e-3)


# --- Sección 9.3: álgebra de complejos ---


def rectangular(texto):
    """Complejo desde «a + jb» o «a − jb» (con el menos tipográfico)."""
    m = re.fullmatch(r'(\S+) ([+−]) j(\S+)', texto)
    return complex(float(m[1].replace('−', '-')), float(m[3]) * (-1 if m[2] == '−' else 1))


def test_9_7_serie_de_taylor():
    for phi in (-2.0, 0.3, 1.0, 3.0):
        serie = sum((1j * phi) ** k / math.factorial(k) for k in range(40))
        assert serie == aprox(math.cos(phi) + 1j * math.sin(phi), abs=1e-12)


def test_9_8_a_9_14_recalculados():
    r = s.problema_9_8()
    assert rectangular(r['a) z']) == pytest.approx(ang(15, 45) / ang(5, -53.130102354) + ang(2, 90), rel=1e-3)
    esperado_b = ang(8, -20) / (ang(5**0.5, 26.565051177) * ang(5, -53.130102354)) + 10 / ang(13, 112.619864948)
    assert rectangular(r['b) z']) == pytest.approx(esperado_b, rel=1e-3)
    assert rectangular(r['c) z']) == pytest.approx(10 + ang(8, 50) * ang(13, -67.380135052), rel=1e-3)
    m = s.problema_9_9()
    assert m['a) z'] == aprox(ang(5, 30) * (6 - 8j + ang(3, 60) * ang(5**-0.5, -26.565051177)))
    assert m['b) z'] == aprox(ang(350, 10) / (-3 + 5j))
    m = s.problema_9_10()
    z1, z2, z3 = ang(10, -53.130102354), ang(10, -30), 8 * np.exp(-2j * math.pi / 3)
    assert m['a) z'] == aprox(z1 + z2 + z3)
    assert m['b) z'] == aprox(ang(12.5, -53.130102354 - 30 + 120))
    m = s.problema_9_12()
    x, y = ang(8, 40), ang(10, -30)
    assert m['a) z'] == aprox((x + y) * ang(8, -40))
    assert m['b) z'] == aprox(np.conj(x) - np.conj(y))
    assert m['c) z'] == aprox(1 + y / x)
    m = s.problema_9_13()
    assert m['b) z'] == aprox(50 / -24)
    assert m['c) z'] == aprox(np.linalg.det(np.array([[2 + 3j, -2j], [-2j, 8 - 5j]])))
    m = s.problema_9_14()
    c = ((10 + 20j) / (3 + 4j)) ** 2
    raiz = m['c) z'] / c
    assert raiz**2 == aprox((10 + 5j) * (16 - 20j))
    assert raiz.real > 0


def test_9_15_determinantes_con_numpy():
    m = s.problema_9_15()
    assert m['a) z'] == aprox(np.linalg.det(np.array([[10 + 6j, 2 - 3j], [-5, -1 + 1j]])))
    assert m['b) z'] == aprox(np.linalg.det(np.array([[ang(20, -30), -ang(4, -10)], [16, ang(3, 45)]])))
    matriz = np.array([[1 - 1j, -1j, 0], [1j, 1, -1j], [1, 1j, 1 + 1j]])
    assert m['c) z'] == aprox(np.linalg.det(matriz))


def test_9_20_cociente():
    assert s.problema_9_20()['Z [Ω]'] == aprox(2.5j)


def derivada_e_integral(x, t, omega):
    """Derivada (diferencias centrales) e integral sin valor medio (trapecios) de una senoide muestreada."""
    h = 1e-6 / omega
    derivada = (x(t + h) - x(t - h)) / (2 * h)
    periodo = 2 * math.pi / omega
    u = np.linspace(0, t[-1], 400001)
    acumulada = np.concatenate([[0], np.cumsum((x(u[1:]) + x(u[:-1])) / 2 * np.diff(u))])
    en_un_periodo = u <= periodo
    media = np.trapezoid(acumulada[en_un_periodo], u[en_un_periodo]) / periodo
    return derivada, np.interp(t, u, acumulada) - media


def test_9_22_derivada_e_integral_numericas():
    v = lambda t: 20 * np.cos(5 * t - 30 * GRADOS)  # noqa: E731
    t = np.linspace(0.5, 3, 7)
    derivada, integral = derivada_e_integral(v, t, 5.0)
    esperado = 10 * v(t) + 4 * derivada - 2 * integral
    assert s.senoides(22)['y'](t) == pytest.approx(esperado, abs=1e-4)


def estado_estable(f, n_estados, fin, senoide, salida=None, pasos=40):
    """Integra y' = f(t, y) desde el reposo hasta fin y compara la salida (por omisión y[0]) con la senoide."""
    omega = senoide.omega
    t_final = np.linspace(fin - 2 * math.pi / omega, fin, pasos)
    sol = solve_ivp(
        f, (0, fin), np.zeros(n_estados), method='LSODA', rtol=1e-10, atol=1e-12, t_eval=t_final, max_step=0.05 / omega
    )
    valores = sol.y[0] if salida is None else salida(t_final, sol.y)
    assert valores == pytest.approx(senoide(t_final), abs=1e-6 * senoide.amplitud)


def ec_9_24a(t, y):
    """v + x = 10 cos t con x' = v: el único estado es x, y x' = 10 cos t − x."""
    return [10 * np.cos(t) - y[0]]


def salida_9_24a(t, y):
    """v = 10 cos t − x."""
    return 10 * np.cos(t) - y[0]


def ec_9_24b(t, y):
    """v' + 5v + 4x = 20 sen(4t + 10°), x' = v."""
    return [20 * np.sin(4 * t + 10 * GRADOS) - 5 * y[0] - 4 * y[1], y[0]]


def ec_9_25a(t, y):
    """2i' + 3i = 4 cos(2t − 45°)."""
    return [(4 * np.cos(2 * t - 45 * GRADOS) - 3 * y[0]) / 2]


def ec_9_25b(t, y):
    """10x + i' + 6i = 5 cos(5t + 22°), x' = i."""
    return [5 * np.cos(5 * t + 22 * GRADOS) - 6 * y[0] - 10 * y[1], y[0]]


def ec_9_26(t, y):
    """i' + 2i + x = cos 2t, x' = i."""
    return [np.cos(2 * t) - 2 * y[0] - y[1], y[0]]


def ec_9_27(t, y):
    """v' + 50v + 100x = 110 cos(377t − 10°), x' = v."""
    return [110 * np.cos(377 * t - 10 * GRADOS) - 50 * y[0] - 100 * y[1], y[0]]


@pytest.mark.parametrize(
    ('ecuacion', 'estados', 'fin', 'n', 'clave'),
    [
        (ec_9_24a, 1, 40.0, 24, 'a'),
        (ec_9_24b, 2, 40.0, 24, 'b'),
        (ec_9_25a, 1, 40.0, 25, 'a'),
        (ec_9_25b, 2, 30.0, 25, 'b'),
        (ec_9_26, 2, 50.0, 26, 'i'),
        (ec_9_27, 2, 12.0, 27, 'v'),
    ],
)
def test_9_24_a_9_27_ecuaciones_integrodiferenciales(ecuacion, estados, fin, n, clave):
    salida = salida_9_24a if ecuacion is ec_9_24a else None
    estado_estable(ecuacion, estados, fin, s.senoides(n)[clave], salida)


# --- Circuitos con ngspice ---


def ac(spice, tmp_path, nombre, lineas, omega):
    """Corre un .ac de un punto a la pulsación dada; devuelve las tensiones de nodo y corrientes de rama."""
    f = omega / (2 * math.pi)
    ruta = tmp_path / f'{nombre}.cir'
    texto = [nombre, '.options rshunt=1e12', *lineas, f'.ac lin 1 {f!r} {f!r}', '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    return spice(ruta)


def impedancia(nombre, a, b, z, omega=1.0):
    """Líneas de una impedancia z entre a y b a la pulsación omega: R en serie con L (X > 0) o C (X < 0)."""
    z = complex(z)
    if abs(z.imag) < 1e-12:
        return [f'R{nombre} {a} {b} {z.real!r}']
    lineas, nodo = [], a
    if abs(z.real) > 1e-12:
        nodo = f'{nombre}m'
        lineas.append(f'R{nombre} {a} {nodo} {z.real!r}')
    if z.imag > 0:
        lineas.append(f'L{nombre} {nodo} {b} {z.imag / omega!r}')
    else:
        lineas.append(f'C{nombre} {nodo} {b} {-1 / (z.imag * omega)!r}')
    return lineas


def red(ramas, omega=1.0):
    """Líneas de una red de impedancias [(a, b, z)]."""
    return [linea for k, (a, b, z) in enumerate(ramas) for linea in impedancia(f'z{k}', a, b, z, omega)]


def zin(spice, tmp_path, nombre, lineas, omega=1.0, nodo='t'):
    """Impedancia vista entre el nodo y tierra: se inyecta 1 A y se lee la tensión."""
    return ac(spice, tmp_path, nombre, [f'Iprueba 0 {nodo} dc 0 ac 1', *lineas], omega)[nodo]


def i(v, fuente):
    """Corriente de una fuente de tensión de la netlist (de su + a su − por dentro de la fuente)."""
    return v[f'{fuente.lower()}#branch']


def test_9_28_a_9_31_elementos(spice, tmp_path):
    v = ac(spice, tmp_path, 'p928', ['Vs a 0 dc 0 ac 110', 'Vm a b 0', 'R1 b 0 8'], 377)
    assert i(v, 'Vm') == aprox(s.senoides(28)['i'].fasor)
    v = ac(spice, tmp_path, 'p929', ['I1 0 a dc 0 ac 4 -65', 'C1 a 0 2u'], 1e6)
    assert v['a'] == aprox(s.senoides(29)['v'].fasor)
    v = ac(spice, tmp_path, 'p930', ['Vs a 0 dc 0 ac 100 20', 'Vr a r 0', 'R1 r 0 40k', 'Vc a c 0', 'C1 c 0 50u'], 60)
    assert i(v, 'Vr') == aprox(s.senoides(30)['iR'].fasor)
    assert i(v, 'Vc') == aprox(s.senoides(30)['iC'].fasor)
    v = ac(spice, tmp_path, 'p931', ['Vs a 0 dc 0 ac 10', 'R1 a b 80', 'L1 b c 240m', 'C1 c 0 5m'], 2)
    assert -i(v, 'Vs') == aprox(s.senoides(31)['i'].fasor)


def test_9_32_a_9_35(spice, tmp_path):
    v = ac(spice, tmp_path, 'p932', ['Vs a 0 dc 0 ac 100', *impedancia('l', 'a', '0', 5 + 4j)], 1)
    assert -i(v, 'Vs') == aprox(s.problema_9_32()['IL [A]'])
    # 9.33: con la respuesta, un RL de 85 Ω y XL = VL Ω lleva 1 A con 110 V: el resistor tiene 85 V.
    vl = s.problema_9_33()['VL [V]']
    v = ac(spice, tmp_path, 'p933', ['Vs a 0 dc 0 ac 110', 'R1 a b 85', f'L1 b 0 {vl!r}'], 1)
    assert abs(v['a'] - v['b']) == aprox(85.0)
    w = s.problema_9_34()['ω [rad/s]']
    v = ac(spice, tmp_path, 'p934', ['Vs a 0 dc 0 ac 50', 'R1 a b 2', 'C1 b c 5m', 'L1 c 0 20m'], w)
    assert abs(v['b']) < 1e-6
    v = ac(spice, tmp_path, 'p935', ['Vs a 0 dc 0 ac 50', 'R1 a b 10', 'C1 b c 5m', 'L1 c 0 20m'], 200)
    assert -i(v, 'Vs') == aprox(s.senoides(35)['i'].fasor)


def test_9_36_a_9_39(spice, tmp_path):
    lineas = ['Vs a 0 dc 0 ac 60 -10', 'R1 a b 2k', 'R2 b 0 1k', 'L1 b c 100m', 'C1 c 0 10u', 'R3 c 0 1k']
    v = ac(spice, tmp_path, 'p936', lineas, 200)
    assert -i(v, 'Vs') == aprox(s.senoides(36)['i'].fasor)
    z = zin(spice, tmp_path, 'p937', ['R1 t 0 4', 'L1 t 0 8', 'C1 t 0 0.1'])
    assert 1 / z == aprox(s.problema_9_37()['Y [S]'])
    v = ac(spice, tmp_path, 'p938a', ['I1 0 a dc 0 ac 10 45', 'Vm a b 0', 'R1 b 0 4', 'C1 a 0 0.1666666666666667'], 3)
    assert i(v, 'Vm') == aprox(s.senoides(38)['a i'].fasor)
    assert v['a'] == aprox(s.senoides(38)['a v'].fasor)
    lineas = ['Vs a 0 dc 0 ac 50', 'Vm a m 0', 'R1 m p 4', 'C1 p 0 0.08333333333333333', 'R2 a n 8', 'L1 n 0 3']
    v = ac(spice, tmp_path, 'p938b', lineas, 4)
    assert i(v, 'Vm') == aprox(s.senoides(38)['b i'].fasor)
    assert v['n'] == aprox(s.senoides(38)['b v'].fasor)
    lineas = ['R1 t b 4', 'L1 b c 2', 'R2 c 0 16', 'C1 c d 0.007142857142857143', 'L2 d 0 2.5']
    z = zin(spice, tmp_path, 'p939', lineas, 10)
    r = s.problema_9_39()
    assert z == aprox(r['Zeq [Ω]'])
    assert 12 / z == aprox(r['I [A]'])


@pytest.mark.parametrize('omega', [1.0, 5.0, 10.0])
def test_9_40(spice, tmp_path, omega):
    v = ac(spice, tmp_path, 'p940', ['Vs a 0 dc 0 ac 4', 'L1 a b 1', 'R1 b 0 2', 'C1 b 0 0.05'], omega)
    assert -i(v, 'Vs') == aprox(s.senoides(40)[omega].fasor)


def test_9_41_a_9_44(spice, tmp_path):
    v = ac(spice, tmp_path, 'p941', ['Vs a 0 dc 0 ac 10', 'R1 a b 1', 'R2 b m 1', 'L1 m 0 1', 'C1 b 0 1'], 1)
    assert v['b'] == aprox(s.senoides(41)['v'].fasor)
    lineas = ['Vs a 0 dc 0 ac 60 -90', 'R1 a b 30', 'R2 b c 50', 'C1 b c 50u', 'L1 c 0 0.1']
    v = ac(spice, tmp_path, 'p942', lineas, 200)
    assert v['c'] == aprox(s.senoides(42)['vo'].fasor)
    lineas = ['Vs a 0 dc 0 ac 60', 'R1 a b 50', *impedancia('l', 'b', '0', 80j), 'R2 b c 100', 'C1 c 0 0.025']
    v = ac(spice, tmp_path, 'p943', lineas, 1)
    assert -i(v, 'Vs') == aprox(s.problema_9_43()['Io [A]'])
    lineas = ['Vs a 0 dc 0 ac 6', 'R1 a b 5', 'R2 b 0 4', 'L1 b 0 10m', 'C1 b c 5m', 'R3 c 0 3']
    v = ac(spice, tmp_path, 'p944', lineas, 200)
    assert -i(v, 'Vs') == aprox(s.senoides(44)['i'].fasor)


def test_9_45_a_9_48(spice, tmp_path):
    lineas = ['I1 0 a dc 0 ac 5', 'R1 a b 2', 'C1 b 0 0.5', 'L1 b c 4', 'C2 c 0 0.5', 'Vm c d 0', 'R2 d 0 2']
    v = ac(spice, tmp_path, 'p945', lineas, 1)
    assert i(v, 'Vm') == aprox(s.problema_9_45()['Io [A]'])
    lineas = ['I1 0 a dc 0 ac 5 40', 'R1 a 0 4', 'L1 a 0 0.2', 'R2 a b 3', 'Vm b c 0', 'C1 c 0 0.1']
    v = ac(spice, tmp_path, 'p946', lineas, 10)
    assert i(v, 'Vm') == aprox(s.senoides(46)['io'].fasor)
    lineas = ['Vs a 0 dc 0 ac 5', 'R1 a b 2', 'C1 b 0 50u', 'L1 b c 2m', 'R2 c 0 20']
    v = ac(spice, tmp_path, 'p947', lineas, 2000)
    assert -i(v, 'Vs') == aprox(s.senoides(47)['is'].fasor)
    lineas = ['Vs a 0 dc 0 ac 20 -130', 'R1 a b 10', 'L1 b 0 0.2', 'R2 b c 30', 'Vm c d 0', 'C1 d 0 0.5m']
    v = ac(spice, tmp_path, 'p948', lineas, 100)
    assert i(v, 'Vm') == aprox(s.senoides(48)['ix'].fasor)


def test_9_49_a_9_52(spice, tmp_path):
    # 9.49: con la vs hallada, la corriente del 1 Ω debe ser 0.5 sen 200t A.
    vs = s.senoides(49)['vs'].fasor
    lineas = [
        f'Vs a 0 dc 0 ac {abs(vs)!r} {math.degrees(cmath.phase(vs))!r}',
        'R1 a b 2',
        'L1 b 0 10m',
        'Vm b c 0',
        'R2 c d 1',
        'C1 d 0 5m',
    ]
    v = ac(spice, tmp_path, 'p949', lineas, 200)
    assert i(v, 'Vm') == aprox(ang(0.5, -90))
    v = ac(spice, tmp_path, 'p950', ['I1 0 a dc 0 ac 5 40', 'C1 a 0 1m', 'L1 a b 0.1', 'R1 b 0 20'], 100)
    assert v['b'] == aprox(s.senoides(50)['vx'].fasor)
    # 9.51 y 9.52: con la fuente hallada, la salida es la dada.
    corriente = s.senoides(51)['is'].fasor
    lineas = [
        f'I1 0 a dc 0 ac {abs(corriente)!r} {math.degrees(cmath.phase(corriente))!r}',
        'R1 a 0 1',
        'C1 a b 0.1',
        'L1 b c 0.5',
        'R2 c 0 2',
    ]
    v = ac(spice, tmp_path, 'p951', lineas, 2)
    assert v['c'] == aprox(10.0)
    corriente = s.problema_9_52()['Is [A]']
    lineas = [
        f'I1 0 a dc 0 ac {abs(corriente)!r} {math.degrees(cmath.phase(corriente))!r}',
        'R1 a 0 10',
        'C1 a b 0.2',
        'R2 b 0 5',
        'L1 b 0 5',
    ]
    v = ac(spice, tmp_path, 'p952', lineas, 1)
    assert v['b'] == aprox(ang(8, 30))


def test_9_53_a_9_55(spice, tmp_path):
    lineas = ['Vs a 0 dc 0 ac 60 -30', 'R1 a b 2', 'C1 b c 0.5', 'L1 c d 6', 'R2 b d 4', 'R3 c 0 8', 'R4 d 0 10']
    v = ac(spice, tmp_path, 'p953', lineas, 1)
    assert -i(v, 'Vs') == aprox(s.problema_9_53()['Io [A]'])
    vs = s.problema_9_54()['Vs [V]']
    lineas = [
        'R1 a 0 2',
        'C1 a b 0.5',
        'L1 b 0 4',
        f'Vs b c dc 0 ac {abs(vs)!r} {math.degrees(cmath.phase(vs))!r}',
        'L2 c 0 2',
        'C2 c d 1',
        'Vm d e 0',
        'R2 e 0 1',
    ]
    v = ac(spice, tmp_path, 'p954', lineas, 1)
    assert i(v, 'Vm') == aprox(2.0)
    z = s.problema_9_55()['Z [Ω]']
    lineas = ['Vs a 0 dc 0 ac 20 -90', 'R1 a b 12', 'C1 b 0 0.25', *impedancia('z', 'b', 'c', z), 'L1 c 0 8']
    v = ac(spice, tmp_path, 'p955', lineas, 1)
    assert v['c'] == aprox(4.0)


def test_9_56_a_9_59(spice, tmp_path):
    z = zin(spice, tmp_path, 'p956', ['R1 t a 12', 'C1 a b 50u', 'L1 b 0 60m', 'R2 b 0 40'], 377)
    assert z == aprox(s.problema_9_56()['Zen [Ω]'])
    z = zin(spice, tmp_path, 'p957', ['R1 t a 1', 'L1 a 0 2', 'R2 a b 2', 'C1 b 0 1'], 1)
    assert 1 / z == aprox(s.problema_9_57()['Yen [S]'])
    z = zin(spice, tmp_path, 'p958', ['R1 t a 400', 'C1 a 0 2u', 'L1 t b 100m', 'R2 b 0 1k'], 1e4)
    assert z == aprox(s.problema_9_58()['Zeq [Ω]'])
    z = zin(spice, tmp_path, 'p959', ['L1 t 0 0.5', 'C1 t a 0.25', 'R1 a 0 5'], 10)
    assert z == aprox(s.problema_9_59()['Zen [Ω]'])


def test_9_60_a_9_62(spice, tmp_path):
    lineas = ['R1 t a 25', 'L1 a b 15', 'C1 b c 0.02', 'R2 c 0 20', 'R3 b d 30', 'L2 d 0 10']
    assert zin(spice, tmp_path, 'p960', lineas) == aprox(s.problema_9_60()['Zen [Ω]'])
    # 9.61: el marco exterior (nodo t) y el centro (nodo 0).
    lineas = red([('t', '0', 1 - 1j), ('t', '0', 1 + 3j), ('t', '0', 1 + 2j), ('t', '0', 5j)])
    assert zin(spice, tmp_path, 'p961', lineas) == aprox(s.problema_9_61()['Zeq [Ω]'])
    # 9.62: v es la tensión del 50 Ω (+ en el terminal); la fuente 2v tiene el + del lado del inductor.
    lineas = ['R1 t a 50', 'L1 a b 2m', 'E1 b c t a 2', 'C1 c 0 1u']
    assert zin(spice, tmp_path, 'p962', lineas, 1e4) == aprox(s.problema_9_62()['Zen [Ω]'])


def test_9_63_puente(spice, tmp_path):
    lineas = [
        'R1 t x 8',
        'C1 x a 0.08333333333333333',
        'C2 a b 0.0625',
        'R2 a m 20',
        'R3 b n 10',
        'R4 m n 10',
        'L1 m 0 15',
        'R5 n p 10',
        'C3 0 p 0.0625',
    ]
    assert zin(spice, tmp_path, 'p963', lineas) == aprox(s.problema_9_63()['ZT [Ω]'])


def test_9_64_a_9_66(spice, tmp_path):
    lineas = ['Vs a 0 dc 0 ac 30 90', 'R1 a b 4', 'C1 b 0 0.1', 'R2 b c 6', 'L1 c 0 8']
    v = ac(spice, tmp_path, 'p964', lineas, 1)
    r = s.problema_9_64()
    assert -i(v, 'Vs') == aprox(r['I [A]'])
    assert v['a'] / -i(v, 'Vs') == aprox(r['ZT [Ω]'])
    lineas = ['Vs a 0 dc 0 ac 120 10', 'R1 a b 2', 'R2 b c 4', 'C1 c 0 0.16666666666666666', 'R3 b d 3', 'L1 d 0 4']
    v = ac(spice, tmp_path, 'p965', lineas, 1)
    r = s.problema_9_65()
    assert -i(v, 'Vs') == aprox(r['I [A]'])
    assert v['a'] / -i(v, 'Vs') == aprox(r['ZT [Ω]'])
    lineas = ['Vs t 0 dc 0 ac 60 90', 'R1 t a 20', 'C1 a 0 0.2', 'L1 t b 10', 'R2 b 0 40']
    v = ac(spice, tmp_path, 'p966', lineas, 1)
    r = s.problema_9_66()
    assert v['t'] / -i(v, 'Vs') == aprox(r['ZT [Ω]'])
    assert v['a'] - v['b'] == aprox(r['Vab [V]'])


def test_9_67_a_9_69(spice, tmp_path):
    r = s.problema_9_67()
    z = zin(spice, tmp_path, 'p967a', ['R1 t a 60', 'L1 a 0 20m', 'R2 a b 60', 'C1 b 0 12.5u'], 1e3)
    assert 1 / z == aprox(r['a) Yen [S]'])
    lineas = ['C1 t a 20u', 'R1 a 0 30', 'R2 a 0 60', 'R3 a b 40', 'L1 b 0 10m']
    assert 1 / zin(spice, tmp_path, 'p967b', lineas, 1e3) == aprox(r['b) Yen [S]'])
    lineas = ['R1 t a 5', 'C1 a 0 0.5', 'R2 t b 3', 'L1 b 0 1', 'C2 t 0 0.25']
    assert 1 / zin(spice, tmp_path, 'p968', lineas) == aprox(s.problema_9_68()['Yeq [S]'])
    # 9.69: cada admitancia y pasa a la impedancia 1/y.
    ramas = [('t', 'a', 1 / 2), ('a', '0', 1 / 5j), ('a', 'm', 1), ('m', 'b', 1 / -3j)]
    ramas += [('b', '0', 1 / 1j), ('b', 'c', 1 / -2j), ('c', '0', 1 / 4)]
    assert 1 / zin(spice, tmp_path, 'p969', red(ramas)) == aprox(s.problema_9_69()['Yeq [S]'])


def test_9_70_a_9_73_redes(spice, tmp_path):
    lineas = ['R1 t a 10', 'L1 a m 15', 'R2 m 0 2', 'C1 t n 0.1', 'R3 m n 5', 'R4 n b 8', 'C2 b 0 0.2']
    assert zin(spice, tmp_path, 'p970', lineas) == aprox(s.problema_9_70()['Zeq [Ω]'])
    lineas = ['L1 t l 4', 'R1 l 0 1', 'C1 l m 1', 'L2 m 0 2', 'R2 m t 2', 'C2 t 0 0.5']
    assert zin(spice, tmp_path, 'p971', lineas) == aprox(s.problema_9_71()['Zeq [Ω]'])
    nueve = 1 / 9
    lineas = [
        'L1 t x 6',
        f'C1 x u {nueve!r}',
        'L2 t p 6',
        'L3 x p 6',
        f'C2 x q {nueve!r}',
        f'C3 u q {nueve!r}',
        'R1 p q 20',
        'R2 p 0 20',
        'R3 q 0 10',
    ]
    assert zin(spice, tmp_path, 'p972', lineas) == aprox(s.problema_9_72()['Zab [Ω]'])
    lineas = ['C1 t d 0.25', 'L1 t 0 6', 'R1 t x 2', 'L2 x 0 8', 'C2 x y 0.16666666666666666']
    lineas += ['L3 y 0 8', 'R2 y d 4', 'L4 d 0 12']
    assert zin(spice, tmp_path, 'p973', lineas) == aprox(s.problema_9_73()['Zeq [Ω]'])


# --- Sección 9.8: aplicaciones ---


def test_9_74_y_9_75_disenos(spice, tmp_path):
    d = s.DISENO_9_74
    lineas = ['Vi i 0 dc 0 ac 1', f'R1 i a {d["R"]}', f'L1 a 0 {d["L"]}', f'R2 a o {d["R"]}', f'L2 o 0 {d["L"]}']
    v = ac(spice, tmp_path, 'p974', lineas, d['omega'])
    assert math.degrees(cmath.phase(v['o'])) == pytest.approx(90.0, abs=1e-6)
    assert v['o'] == aprox(s.problema_9_74()['Vo/Vi'])
    d = s.DISENO_9_75
    # Entrada sen ωt = fasor 1∠−90°; la salida debe ser (1/3) cos ωt = fasor 1/3∠0°.
    lineas = ['Vi i 0 dc 0 ac 1 -90', f'C1 i a {d["C"]}', f'R1 a 0 {d["R"]}', f'C2 a o {d["C"]}', f'R2 o 0 {d["R"]}']
    v = ac(spice, tmp_path, 'p975', lineas, d['omega'])
    assert v['o'] == aprox(1 / 3)


def test_9_77_a_9_80(spice, tmp_path):
    r = s.problema_9_77()
    v = ac(spice, tmp_path, 'p977', ['Vi i 0 dc 0 ac 1', 'R1 i o 5', 'C1 o 0 20n'], 2 * math.pi * 2e6)
    assert math.degrees(cmath.phase(v['o'])) == aprox(r['a) desfase [°]'])
    v = ac(
        spice, tmp_path, 'p977b', ['Vi i 0 dc 0 ac 1', 'R1 i o 5', 'C1 o 0 20n'], 2 * math.pi * r['b) f [MHz]'] * 1e6
    )
    assert math.degrees(cmath.phase(v['o'])) == aprox(-45.0)
    r = s.problema_9_78()
    lineas = [f'R1 t 0 {r["R [Ω]"]!r}', 'R2 t a 8', 'L1 a b 6', f'C1 b 0 {1 / r["X [Ω]"]!r}']
    assert zin(spice, tmp_path, 'p978', lineas) == aprox(5.0)
    r = s.problema_9_79()
    lineas = ['Vi i 0 dc 0 ac 120', 'R1 i a 20', 'L1 a 0 10', 'R2 a b 40', 'L2 b 0 30', 'R3 b o 30', 'L3 o 0 60']
    v = ac(spice, tmp_path, 'p979', lineas, 1)
    assert v['o'] / 120 == aprox(r['Vo/Vi'])
    assert abs(v['o']) == aprox(r['c) |Vo| [V]'])
    assert r['b) tipo'] == 'adelanto' and cmath.phase(v['o']) > 0
    r = s.problema_9_80()
    lineas = []
    for nombre, resistencia in (('a', 100.0), ('b', 0.0), ('c', r['c) R [Ω]'])):
        lineas += [f'V{nombre} i{nombre} 0 dc 0 ac 120', f'R{nombre} i{nombre} m{nombre} {resistencia + 50!r}']
        lineas.append(f'L{nombre} m{nombre} 0 0.2')
    v = ac(spice, tmp_path, 'p980', lineas, 2 * math.pi * 60)
    assert v['ma'] == aprox(r['a) Vo [V]'])
    assert v['mb'] == aprox(r['b) Vo [V]'])
    assert math.degrees(cmath.phase(v['mc'])) == aprox(45.0)


def puente(arriba_izq, abajo_izq, arriba_der, abajo_der):
    """Puente alimentado entre arriba (s) y abajo (0); el medidor va entre los nodos izq y der."""
    return ['Vs s 0 dc 0 ac 1', *arriba_izq, *abajo_izq, *arriba_der, *abajo_der]


@pytest.mark.parametrize('omega', [300.0, 7000.0])
def test_9_81_a_9_84_puentes_equilibrados(spice, tmp_path, omega):
    r = s.problema_9_81()
    lineas = puente(
        ['R1 s izq 400'],
        ['R2 izq c2 600', 'C2 c2 0 0.3u'],
        ['R3 s der 1.2k'],
        [f'Rx der cx {r["Rx [kΩ]"] * 1e3!r}', f'Cx cx 0 {r["Cx [µF]"] * 1e-6!r}'],
    )
    v = ac(spice, tmp_path, 'p981', lineas, omega)
    assert abs(v['izq'] - v['der']) < 1e-7
    cx = s.problema_9_82()['Cx [µF]']
    lineas = puente(['R1 s izq 100'], ['Cs izq 0 40u'], ['R2 s der 2k'], [f'Cx der 0 {cx * 1e-6!r}'])
    v = ac(spice, tmp_path, 'p982', lineas, omega)
    assert abs(v['izq'] - v['der']) < 1e-7
    lx = s.problema_9_83()['Lx [mH]']
    lineas = puente(['R1 s izq 1.2k'], ['Ls izq 0 250m'], ['R2 s der 500'], [f'Lx der 0 {lx * 1e-3!r}'])
    v = ac(spice, tmp_path, 'p983', lineas, omega)
    assert abs(v['izq'] - v['der']) < 1e-7
    r = s.problema_9_84()
    lineas = puente(
        ['R1 s izq 40k', 'Cs s izq 0.45u'],
        ['R2 izq 0 1.6k'],
        ['R3 s der 4k'],
        [f'Lx der x {r["Lx [H]"]!r}', f'Rx x 0 {r["Rx [Ω]"]!r}'],
    )
    v = ac(spice, tmp_path, 'p984', lineas, omega)
    assert abs(v['izq'] - v['der']) < 1e-7


def test_9_85_wien(spice, tmp_path):
    w = s.WIEN_9_85
    f = s.problema_9_85()['ejemplo f [Hz]']
    lineas = puente(
        [f'R1 s izq {w["R1"]}'],
        [f'R2 izq m {w["R2"]}', f'C2 m 0 {w["C2"]}'],
        [f'R3 s der {w["R3"]}'],
        [f'R4 der 0 {w["R4"]}', f'C4 der 0 {w["C4"]}'],
    )
    v = ac(spice, tmp_path, 'p985', lineas, 2 * math.pi * f)
    assert abs(v['izq'] - v['der']) < 1e-7
    v = ac(spice, tmp_path, 'p985b', lineas, 2 * math.pi * f * 1.1)
    assert abs(v['izq'] - v['der']) > 1e-3  # fuera de esa frecuencia el puente se desequilibra


# --- Problemas de mayor extensión ---


def test_9_86_a_9_89(spice, tmp_path):
    lineas = ['R1 t 0 240', 'L1 t 0 95', f'C1 t 0 {1 / 84!r}']
    assert zin(spice, tmp_path, 'p986', lineas) == aprox(s.problema_9_86()['Z [Ω]'])
    lineas = ['R1 t a 50', 'C1 a 0 2u', 'L1 t b 10m', 'R2 b 0 80', 'R3 t 0 100']
    assert zin(spice, tmp_path, 'p987', lineas, 2 * math.pi * 2e3) == aprox(s.problema_9_87()['Z [Ω]'])
    omega = 2 * math.pi * 250
    c, inductancia = 1 / (omega * 20), 30 / omega
    lineas = [f'C1 t a {c!r}', f'L1 a b {inductancia!r}', 'R1 b d 120', f'C2 d 0 {c!r}']
    r = s.problema_9_88()
    assert zin(spice, tmp_path, 'p988a', lineas, omega) == aprox(r['a) Z [Ω]'])
    assert zin(spice, tmp_path, 'p988b', lineas, omega / 2) == aprox(r['b) Z [Ω]'])
    inductancia = s.problema_9_89()['L [mH]'] * 1e-3
    z = zin(spice, tmp_path, 'p989', [f'L1 t 0 {inductancia!r}', 'R1 t a 200', 'C1 a 0 50n'], 2 * math.pi * 50e3)
    assert abs(z.imag) < 1e-6 * abs(z)


def test_9_90_y_9_91(spice, tmp_path):
    r = s.problema_9_90()
    lineas = ['Vs s 0 dc 0 ac 145', 'R1 s a 80', f'R2 a b {r["R [Ω]"]!r}', f'L1 b 0 {r["L [mH]"] * 1e-3!r}']
    v = ac(spice, tmp_path, 'p990', lineas, 2 * math.pi * 60)
    assert abs(v['s'] - v['a']) == aprox(50.0)
    assert abs(v['a']) == aprox(110.0)
    c = s.problema_9_91()['C [pF]'] * 1e-12
    z = zin(spice, tmp_path, 'p991', [f'C1 t a {c!r}', 'R1 a 0 300', 'L1 a 0 20u'], 2 * math.pi * 10e6)
    assert abs(z.imag) < 1e-6 * abs(z)


def test_9_92_linea():
    r = s.problema_9_92()
    zo, gamma = r['a) Zo [Ω]'], r['b) γ']
    assert zo * gamma == aprox(ang(100, 75))
    assert gamma / zo == aprox(ang(450e-6, 48))
    assert zo.real > 0 and gamma.real > 0


def test_9_93(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 115', *red([('s', 'a', 1 + 0.5j), ('a', 'b', 0.4 + 0.3j)])]
    lineas += ['Vm b c 0', *impedancia('carga', 'c', 'd', 23.2 + 18.9j), *impedancia('retorno', 'd', '0', 0.4 + 0.3j)]
    v = ac(spice, tmp_path, 'p993', lineas, 1)
    assert i(v, 'Vm') == aprox(s.problema_9_93()['IL [A]'])

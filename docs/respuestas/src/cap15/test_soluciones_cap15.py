"""Pruebas de las soluciones del capítulo 15: completitud, forma y una comprobación independiente de cada problema.

1. Transformadas directas (15.1–15.23): la integral de la definición, ∫ f(t)e^(−st) dt, calculada con quad por
   tramos en dos valores reales de s, contra F(s); los impulsos suman A·sⁿ·e^(−sT). Cuando F no es periódica,
   además, la inversa por fracciones parciales del módulo devuelve la misma f(t).
2. Inversas (15.27–15.40, 15.47 y las ecuaciones de 15.6): la f(t) obtenida se transforma de nuevo con quad, y,
   si F es racional sin retardos ni impulsos, se compara con una inversión numérica de Talbot (Abate–Valkó) hecha
   aquí, que sólo evalúa F(s) en un contorno del plano complejo.
3. Valores inicial y final (15.24–15.26): con la f(t) en t → 0+ y t grande, y los polos con numpy.roots del
   denominador desarrollado.
4. Convoluciones (15.41–15.49): la integral ∫ x(λ)h(t − λ) dλ con quad por tramos, más los impulsos.
5. Ecuaciones (15.50–15.60): solve_ivp de la ecuación escrita de nuevo aquí, y una simulación .tran de ngspice de
   un circuito RLC serie equivalente (la corriente de lazo cumple a1·i' + a0·i + b·∫i = v con L = a1, R = a0,
   C = 1/b; la tensión del capacitor cumple y'' + b·y' + c·y = x con C = 1 F, L = 1/c, R = b/c y v = x/c).
"""

import cmath
import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap15 as s
from scipy.integrate import quad, solve_ivp

INSTANTES = (0.35, 1.3, 2.7)


def aprox(x, rel=1e-7, abs=1e-9):
    """Tolerancia de las comprobaciones numéricas."""
    return pytest.approx(x, rel=rel, abs=abs)


def bordes(desde, hasta, extra=()):
    """Bordes de integración: los múltiplos de ½ y de π del intervalo, más los dados."""
    puntos = set(np.arange(math.ceil(desde), hasta + 0.5, 0.5)) | set(np.arange(0, hasta, math.pi))
    puntos |= {desde, hasta, *extra}
    return sorted(p for p in puntos if desde <= p <= hasta)


def integral(g, desde, hasta, extra=()):
    """∫ g(t) dt por tramos (las funciones de los problemas son suaves entre múltiplos de ½ y de π)."""
    total = 0.0
    puntos = bordes(desde, hasta, extra)
    for a, b in zip(puntos[:-1], puntos[1:], strict=True):
        if b - a > 1e-12:
            total += quad(g, a, b, limit=200, epsabs=1e-14, epsrel=1e-12)[0]
    return total


def laplace(f, s_real, impulsos=(), fin=60.0):
    """∫ f(t)e^(−st) dt de 0 a fin (e^(−s·fin) despreciable), más Σ A·sⁿ·e^(−sT) de los impulsos."""
    regular = integral(lambda t: float(f(t)) * math.exp(-s_real * t), 0.0, fin)
    return regular + sum(a * s_real**n * math.exp(-s_real * t0) for a, n, t0 in impulsos)


def talbot(transformada, t, sigma=0.0, m=32):
    """Inversión numérica de Talbot de paso fijo (Abate y Valkó, 2004), desplazada sigma si hay polos a la derecha."""
    r = 2 * m / (5 * t)
    total = 0.5 * (transformada(r + sigma) * cmath.exp(r * t)).real
    for k in range(1, m):
        theta = k * math.pi / m
        cot = 1 / math.tan(theta)
        punto = r * theta * complex(cot, 1)
        derivada = complex(1, theta + (theta * cot - 1) * cot)
        total += (cmath.exp(t * punto) * transformada(punto + sigma) * derivada).real
    return math.exp(sigma * t) * r / m * total


def maximo_real(transformada):
    """Mayor parte real de los polos de una Transformada (0 si no tiene polos)."""
    reales = [p.real for t in transformada.terminos() for p, _ in s.polos(t)]
    return max(reales, default=0.0)


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_15_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 61))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_15_{n}')()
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
            assert all(ord(c) >= 32 for c in valor), (n, clave)  # un «\f» mal escapado sería un salto de página
            assert '{-}' not in valor and '+ -' not in valor and '- -' not in valor, (n, clave, valor)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


# --- Herramientas del módulo, con casos de resultado conocido ---


def test_inversa_de_pares_de_tabla():
    casos = [
        (s.fr([1], [1, 3]), lambda t: math.exp(-3 * t)),
        (s.fr([1], ([1, 0], 3)), lambda t: t**2 / 2),
        (s.fr([2], [1, 0, 4]), lambda t: math.sin(2 * t)),
        (s.fr([1, 1], [1, 2, 10]), lambda t: math.exp(-t) * math.cos(3 * t)),
        (s.fr([1], ([1, 2], 2)), lambda t: t * math.exp(-2 * t)),
        (s.fr([2, 0], ([1, 0, 1], 2)), lambda t: t * math.sin(t)),
        (s.fr([1], [1, 0], retardo=2), lambda t: 1.0 if t >= 2 else 0.0),
    ]
    for transformada, f in casos:
        senal = s.inversa(transformada)
        for t in (0.3, 1.1, 2.5, 4.2):
            assert senal(t) == aprox(f(t))


def test_texto_de_la_inversa():
    assert s.inversa(s.fr([2, 26], [1, 0], [1, 4, 13])).tex() == '$2 - e^{-2t}(2\\cos(3t) + 0.6667\\sin(3t))$'
    assert s.inversa(s.fr([3, 1], [1, 4])).tex() == '$3\\delta(t) - 11e^{-4t}$'
    assert s.inversa(s.fr([1], [1, 2], retardo=4)).tex() == '$e^{-2(t - 4)}\\,u(t - 4)$'


# --- Secciones 15.2 y 15.3: transformadas directas ---

DIRECTAS = [(n, inciso) for n in range(1, 24) for inciso in getattr(s, f'pares_15_{n}')()]


@pytest.mark.parametrize(('n', 'inciso'), DIRECTAS)
def test_directa_contra_la_integral_de_definicion(n, inciso):
    par = getattr(s, f'pares_15_{n}')()[inciso]
    for s_real in (par.sigma + 1.3, par.sigma + 3.7):
        assert laplace(par.f, s_real, par.impulsos) == aprox(par.F(s_real).real, rel=1e-8), s_real


def racional(transformada):
    """Si la transformada se invierte por fracciones parciales (no periódica ni trascendente)."""
    return isinstance(transformada, s.Transformada) and not any(periodo for _, periodo in transformada.bloques)


@pytest.mark.parametrize(
    ('n', 'inciso'), [(n, i) for n, i in DIRECTAS if racional(getattr(s, f'pares_15_{n}')()[i].F)]
)
def test_directa_vuelve_con_la_inversa(n, inciso):
    par = getattr(s, f'pares_15_{n}')()[inciso]
    senal = s.inversa(par.F)
    for t in (0.37, 1.43, 2.71, 3.33, 4.61, 6.27):
        assert senal(t) == aprox(float(par.f(t)), rel=1e-8), t
    assert len(senal.impulsos()) == len(par.impulsos)
    for (a, n_, t0), (b, m, t1) in zip(sorted(senal.impulsos()), sorted(par.impulsos), strict=True):
        assert (a, n_, t0) == (aprox(b), m, aprox(t1))


def test_15_5_derivadas_del_impulso():
    """δ^(n) aproximado por una gaussiana estrecha centrada en ε: ∫ g^(n)e^(−st) dt = sⁿ∫ g·e^(−st) dt → sⁿ."""
    ancho, centro = 1e-3, 0.02
    for n, derivada in (
        (1, lambda t: -(t - centro) / ancho**2),
        (2, lambda t: ((t - centro) ** 2 - ancho**2) / ancho**4),
    ):
        for s_real in (1.5, 4.0):

            def integrando(t, derivada=derivada, s_real=s_real):
                gauss = math.exp(-((t - centro) ** 2) / (2 * ancho**2)) / (ancho * math.sqrt(2 * math.pi))
                return derivada(t) * gauss * math.exp(-s_real * t)

            valor = quad(integrando, centro - 12 * ancho, centro + 12 * ancho, limit=200, epsabs=1e-12)[0]
            assert valor * math.exp(s_real * centro) == pytest.approx(s_real**n, rel=1e-4)
    assert s.problema_15_5()['g) F(s)'] == '$s^{n}$'


def test_15_10_la_funcion_es_la_derivada():
    f = s.pares_15_10()[''].f
    h = 1e-6
    for t in (0.4, 1.7, 3.1):
        derivada = ((t + h) * math.exp(-t - h) * math.cos(t + h) - (t - h) * math.exp(-t + h) * math.cos(t - h)) / (
            2 * h
        )
        assert float(f(t)) == pytest.approx(derivada, rel=1e-7)


def test_15_13_c_es_la_integral_de_la_transformada_del_seno():
    beta = s.BETA_MUESTRA
    for s_real in (0.8, 2.5):
        integral_de_f = quad(lambda x: beta / (x**2 + beta**2), s_real, math.inf)[0]
        assert s.pares_15_13()['c'].F(s_real).real == aprox(integral_de_f)


def test_formas_compactas_de_las_periodicas():
    """Los textos escritos a mano de 15.20 a 15.23 valen lo mismo que la suma de bloques (evaluados aquí)."""
    formulas = {
        (20, ''): lambda z: math.pi / ((z**2 + math.pi**2) * (1 - math.exp(-z))),
        (21, ''): lambda z: 1 / (z * (1 - math.exp(-2 * math.pi * z))) - 1 / (2 * math.pi * z**2),
        (22, 'a'): lambda z: 2 / z**2 - 2 * math.exp(-z) / (z * (1 - math.exp(-z))),
        (22, 'b'): lambda z: 1 / z + 2 * (1 - math.exp(-z)) / (z**2 * (1 + math.exp(-z))),
        (23, 'a'): lambda z: (1 - math.exp(-z)) / (z * (1 + math.exp(-z))),
        (23, 'b'): lambda z: (2 - (4 * z**2 + 4 * z + 2) * math.exp(-2 * z)) / (z**3 * (1 - math.exp(-2 * z))),
        (15, ''): lambda z: (5 - 5 * (z + 1) * math.exp(-z)) / (z**2 * (1 - math.exp(-3 * z))),
    }
    for (n, inciso), formula in formulas.items():
        for z in (0.7, 1.9):
            assert getattr(s, f'pares_15_{n}')()[inciso].F(z).real == aprox(formula(z)), (n, inciso)
    escritas = {
        6: lambda z: (2 - (z + 1) * math.exp(-z) - (2 * z + 1) * math.exp(-2 * z)) / z**2,
        14: lambda z: (5 - 7.5 * math.exp(-2 * z) + 2.5 * math.exp(-6 * z)) / z**2,
        16: lambda z: (5 - 3 * math.exp(-z) + 3 * math.exp(-3 * z) - 5 * math.exp(-4 * z)) / z,
        17: lambda z: (2 - math.exp(-z) - math.exp(-2 * z)) / z,
    }
    for n, formula in escritas.items():
        assert getattr(s, f'pares_15_{n}')()[''].F(1.1).real == aprox(formula(1.1)), n


# --- Valores inicial y final (15.24–15.26) ---


def test_15_24_y_15_25_valores_inicial_y_final():
    for n, clave in ((24, ''), (25, '')):
        termino = getattr(s, f'terminos_15_{n}')()[clave]
        senal = s.inversa(s.Transformada(termino))
        resultado = getattr(s, f'problema_15_{n}')()
        inicial = resultado.get('f(0+)', resultado.get('a) f(0+)'))
        final = resultado.get('f(∞)', resultado.get('a) f(∞)'))
        assert inicial == aprox(talbot(termino, 1e-6), rel=1e-4, abs=1e-4)
        assert final == aprox(senal(80.0))
        assert final == aprox(talbot(termino, 25.0), rel=1e-5)
    assert np.all(np.roots(s.terminos_15_24()[''].denominador()).real <= 1e-9)


def test_15_26_polos_en_el_semiplano_derecho():
    r = s.problema_15_26()
    for inciso, termino in s.terminos_15_26().items():
        raices = np.roots(termino.denominador())
        assert max(raices.real) > 0.1
        senal = s.inversa(s.Transformada(termino))
        assert abs(senal(80.0)) > 1e3 * abs(senal(5.0))  # crece sin límite: no hay valor final
        assert senal(1e-9) == aprox(r[f'{inciso}) f(0+)'], abs=1e-6)
        assert r[f'{inciso}) f(∞)'].startswith('no existe')
    assert '0.1607 ± j1.167' in r['a) f(∞)']
    assert 'en 2' in r['b) f(∞)']


# --- Inversas: sección 15.4, 15.47 y las ecuaciones de 15.6 ---

INVERSAS = [
    (n, inciso) for n in [*range(27, 41), 47, *range(50, 61)] for inciso in getattr(s, f'transformadas_15_{n}')()
]


@pytest.mark.parametrize(('n', 'inciso'), INVERSAS)
def test_inversa_transformada_de_nuevo(n, inciso):
    transformada = getattr(s, f'transformadas_15_{n}')()[inciso]
    senal = s.inversa(transformada)
    sigma = max(maximo_real(transformada), 0.0)
    for s_real in (sigma + 1.1, sigma + 2.9):
        valor = laplace(senal, s_real, senal.impulsos())
        assert valor == aprox(transformada(s_real).real, rel=1e-8), s_real


def sin_impulsos_ni_retardos(n, inciso):
    """Si la inversa no tiene impulsos ni retardos (Talbot no converge con ellos; queda la prueba con quad)."""
    transformada = getattr(s, f'transformadas_15_{n}')()[inciso]
    return not s.inversa(transformada).impulsos() and not any(t.retardo for t in transformada.terminos())


@pytest.mark.parametrize(('n', 'inciso'), [c for c in INVERSAS if sin_impulsos_ni_retardos(*c)])
def test_inversa_contra_talbot(n, inciso):
    transformada = getattr(s, f'transformadas_15_{n}')()[inciso]
    senal = s.inversa(transformada)
    sigma = max(maximo_real(transformada), 0.0)
    escala = max(1.0, *(abs(senal(t)) for t in INSTANTES))
    for t in INSTANTES:
        assert senal(t) == aprox(talbot(transformada, t, sigma), rel=1e-6, abs=1e-7 * escala), t


def test_inversas_con_impulsos_y_retardos_por_partes():
    """Las que Talbot no cubre: la parte impulsiva coincide con el límite de F(s) cuando s → ∞."""
    for n, inciso, impulso in ((27, 'b', 3.0), (34, 'a', 11.0), (38, 'a', 1.0)):
        senal = s.inversa(getattr(s, f'transformadas_15_{n}')()[inciso])
        assert senal.impulsos() == [(pytest.approx(impulso), 0, 0.0)]
        assert getattr(s, f'transformadas_15_{n}')()[inciso](1e7).real == pytest.approx(impulso, rel=1e-5)
    f = s.inversa(s.transformadas_15_33()['b'])
    assert f(2.0) == 0.0
    assert f(4.0) == aprox(-math.cos(4.0))


def test_15_40_demostracion():
    r = s.problema_15_40()
    assert r['amplitud del par complejo'] == aprox(math.sqrt(2))
    assert r['fase del par complejo [°]'] == aprox(45.0)
    for t in INSTANTES:
        esperado = math.sqrt(2) * math.exp(-t) * math.cos(2 * t + math.pi / 4) + 3 * math.exp(-2 * t)
        assert s.inversa(s.transformadas_15_40()[''])(t) == aprox(esperado)


# --- Sección 15.5: convoluciones ---


def convolucion_numerica(x, h, t):
    """∫ x(λ)h(t − λ) dλ con quad por tramos, más los impulsos de cada factor."""
    extra = [t - k for k in np.arange(-3, math.ceil(t) + 4, 0.5)]
    regular = integral(lambda lam: float(x.f(lam)) * float(h.f(t - lam)), -3.0, t + 3.0, extra)
    regular += sum(a * float(h.f(t - t0)) for a, t0 in x.impulsos)
    regular += sum(a * float(x.f(t - t0)) for a, t0 in h.impulsos)
    return regular


CONVOLUCIONES = [
    (n, inciso) for n in (41, 42, 43, 44, 45, 46, 48, 49) for inciso in getattr(s, f'convoluciones_15_{n}')()
]


@pytest.mark.parametrize(('n', 'inciso'), CONVOLUCIONES)
def test_convolucion_contra_la_integral(n, inciso):
    x, h = getattr(s, f'convoluciones_15_{n}')()[inciso]
    y = s.inversa(s.convolucion(x, h))
    for t in (-0.6, 0.37, 1.21, 2.63, 3.77, 5.4, 7.15, 9.3, 13.1, 15.2):
        assert y(t) == aprox(convolucion_numerica(x, h, t), rel=1e-8, abs=1e-9), t


def test_15_47_respuesta_al_escalon_es_la_convolucion_con_u():
    h = s.inversa(s.transformadas_15_47()['a'])
    y = s.inversa(s.transformadas_15_47()['b'])
    for t in INSTANTES:
        assert y(t) == aprox(integral(lambda lam: float(h(lam)), 0.0, t))


def test_15_49_a_formula_con_dos_valores_de_a():
    assert s.problema_15_49()['a) t ∗ e^(at)u(t)'] == '$\\frac{e^{at} - 1 - at}{a^{2}}$'
    for a in (-0.7, 0.5):
        for t in INSTANTES:
            numerica = quad(lambda lam, a=a, t=t: lam * math.exp(a * (t - lam)), 0, t)[0]
            assert (math.exp(a * t) - 1 - a * t) / a**2 == aprox(numerica)


def test_valores_tabulados_de_las_convoluciones():
    assert s.problema_15_41()['z(t) en t = 2, 4, 6, 8, 10, 12, 14 s'] == aprox([16, 0, -16, -16, 0, 16, 0])
    assert s.problema_15_42()['f ∗ f en t = 1, 2, 3 s'] == aprox([1, 2, 1])


# --- Sección 15.6: ecuaciones integrodiferenciales ---


def integrar(f, x0, instantes, desde=0.0):
    """Integra dx/dt = f(t, x) con solve_ivp (tolerancias finas); x en cada instante."""
    sol = solve_ivp(f, (desde, max(instantes)), np.asarray(x0, dtype=float), method='LSODA', rtol=1e-11,
                    atol=1e-13, dense_output=True)  # fmt: skip
    return [sol.sol(t) for t in instantes]


# Cada ecuación como sistema de primer orden: (función, estado inicial en 0+, índice de la incógnita).
SISTEMAS = {
    50: (lambda t, x: [x[1], 3 * math.cos(2 * t) - 2 * x[1] - 10 * x[0]], [1, -2], 0),
    51: (lambda t, x: [x[1], 10 * math.exp(-t) - 5 * x[1] - 6 * x[0]], [2, 4], 0),
    # El impulso −δ(t) en la ecuación de i'' cambia i' de 3 (en 0−) a 2 (en 0+).
    52: (lambda t, x: [x[1], -3 * x[1] - 2 * x[0]], [0, 2], 0),
    54: (lambda t, x: [x[1], 2 * math.exp(-2 * t) - 4 * x[1] - 5 * x[0]], [0, 2], 0),
    55: (lambda t, x: [x[1], x[2], math.exp(-t) * math.cos(2 * t) - 6 * x[2] - 8 * x[1]], [0, 0, 0], 0),
    # Integrodiferenciales: estado (y, q) con q = ∫y.
    56: (lambda t, x: [-3 * x[1], x[0]], [2, 0], 0),
    57: (lambda t, x: [math.cos(2 * t) - 9 * x[1], x[0]], [1, 0], 0),
    58: (lambda t, x: [4 - 2 * x[0] - 5 * x[1], x[0]], [-1, 0], 0),
    59: (lambda t, x: [6 * math.exp(-2 * t) - 4 * x[0] - 3 * x[1], x[0]], [-1, 0], 0),
    60: (lambda t, x: [(math.sin(4 * t) - 4 - 5 * x[0] - 3 * x[1]) / 2, x[0]], [1, 0], 0),
}


@pytest.mark.parametrize('n', sorted(SISTEMAS))
def test_ecuacion_con_solve_ivp(n):
    f, x0, k = SISTEMAS[n]
    senal = s.inversa(getattr(s, f'transformadas_15_{n}')()[''])
    instantes = (0.5, 1.0, 2.0, 3.5, 6.0)
    for t, x in zip(instantes, integrar(f, x0, instantes), strict=True):
        assert senal(t) == aprox(x[k], rel=1e-7, abs=1e-8), t
    assert senal(1e-12) == aprox(x0[k], abs=1e-9)


def test_15_52_derivada_inicial():
    assert s.problema_15_52()["i'(0+)"] == aprox(2.0)


def test_15_53_ecuacion_integral_por_cuadratura():
    """Volterra de segunda especie resuelta con la regla del trapecio (paso 1e-3, error del orden de 1e-7)."""
    paso, fin = 1e-3, 3.0
    t = np.arange(0.0, fin + paso / 2, paso)
    x = np.zeros_like(t)
    x[0] = 1.0
    for n in range(1, len(t)):
        nucleo = np.exp(t[:n] - t[n])
        suma = 0.5 * nucleo[0] * x[0] + np.dot(nucleo[1:], x[1:n])
        x[n] = (math.cos(t[n]) + paso * suma) / (1 - paso / 2)
    senal = s.inversa(s.transformadas_15_53()[''])
    for instante in (0.5, 1.0, 2.0, 3.0):
        k = round(instante / paso)
        assert senal(instante) == pytest.approx(x[k], abs=1e-6)


# Circuitos RLC serie equivalentes: (líneas, condiciones iniciales en uic, expresión medida, fin).
CIRCUITOS = {
    50: (['Bv in 0 V=0.3*cos(2*time)', 'R1 in a 0.2', 'L1 a b 0.1 ic=-2', 'C1 b 0 1 ic=1'], 'v(b)'),
    51: (
        [
            'Bv in 0 V=10/6*exp(-time)',
            'R1 in a 0.8333333333333333',
            'L1 a b 0.16666666666666666 ic=4',
            'C1 b 0 1 ic=2',
        ],
        'v(b)',
    ),  # fmt: skip
    # El impulso −δ(t) se aplica como un pulso de área −0.5 V·s (= −1/c) y 1 µs de ancho, con i'(0−) = 3.
    52: (
        ['Vp in 0 pulse(0 -5e5 0 1e-12 1e-12 1e-6 100)', 'R1 in a 1.5', 'L1 a b 0.5 ic=3', 'C1 b 0 1 ic=0'],
        'v(b)',
    ),  # fmt: skip
    54: (['Bv in 0 V=0.4*exp(-2*time)', 'R1 in a 0.8', 'L1 a b 0.2 ic=2', 'C1 b 0 1 ic=0'], 'v(b)'),
    55: (
        [
            'Bv in 0 V=exp(-time)*cos(2*time)/8',
            'R1 in a 0.75',
            'L1 a b 0.125 ic=0',
            'C1 b 0 1 ic=0',
            'By 0 y I=v(b)',
            'Cy y 0 1 ic=0',
        ],
        'v(y)',
    ),  # fmt: skip
    56: (['Vm 0 a 0', 'L1 a b 4 ic=2', 'C1 b 0 0.08333333333333333 ic=0'], 'i(vm)'),
    57: (['Bv in 0 V=cos(2*time)', 'Vm in a 0', 'L1 a b 1 ic=1', 'C1 b 0 0.1111111111111111 ic=0'], 'i(vm)'),
    58: (['Bv in 0 V=4', 'Vm in a 0', 'R1 a c 2', 'L1 c b 1 ic=-1', 'C1 b 0 0.2 ic=0'], 'i(vm)'),
    59: (
        ['Bv in 0 V=6*exp(-2*time)', 'Vm in a 0', 'R1 a c 4', 'L1 c b 1 ic=-1', 'C1 b 0 0.3333333333333333 ic=0'],
        'i(vm)',
    ),  # fmt: skip
    60: (
        ['Bv in 0 V=sin(4*time)-4', 'Vm in a 0', 'R1 a c 5', 'L1 c b 2 ic=1', 'C1 b 0 0.3333333333333333 ic=0'],
        'i(vm)',
    ),  # fmt: skip
}


@pytest.mark.parametrize('n', sorted(CIRCUITOS))
def test_ecuacion_con_ngspice(spice, tmp_path, n):
    lineas, sonda = CIRCUITOS[n]
    instantes = (0.5, 1.0, 2.0, 3.5)
    paso = 1e-4
    medidas = [f'.meas tran m{j} find {sonda} at={t}' for j, t in enumerate(instantes)]
    ruta = tmp_path / f'p15_{n}.cir'
    texto = [f'p15_{n}', *lineas, f'.tran {paso} {max(instantes)} 0 {paso} uic', *medidas, '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    v = spice(ruta)
    senal = s.inversa(getattr(s, f'transformadas_15_{n}')()[''])
    escala = max(abs(senal(t)) for t in instantes)
    for j, t in enumerate(instantes):
        assert v[f'm{j}'] == pytest.approx(senal(t), rel=2e-3, abs=2e-3 * escala), t

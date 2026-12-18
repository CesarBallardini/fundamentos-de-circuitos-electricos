"""Pruebas de las soluciones del capítulo 1: completitud y una comprobación independiente por problema.

Las comprobaciones usan otro camino que el de la solución: derivadas e integrales numéricas contra las fórmulas
derivadas a mano, ngspice para los circuitos, balances de potencia y conversiones de unidades por otra vía.
"""

import inspect
import math
import pathlib
import re

import numpy as np
import pytest
import soluciones_cap01 as s
from scipy import integrate

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'respuestas' / 'cap01'
E = 1.602176634e-19  # carga elemental, C
J_POR_KWH = 3.6e6


def derivada(f, t, h=1e-6):
    """Derivada numérica centrada."""
    return (f(t + h) - f(t - h)) / (2 * h)


def integral(f, a, b, puntos=None):
    """Integral numérica con quad."""
    return integrate.quad(f, a, b, points=puntos, limit=200)[0]


# --- Completitud ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_1_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 40))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_1_{n}')()
    assert resultado['metodo']
    magnitudes = [k for k in resultado if k not in ('metodo', 'nota')]
    assert magnitudes
    for clave, valor in resultado.items():
        assert '$' not in clave and '|' not in str(valor)
        if isinstance(valor, float):
            assert math.isfinite(valor)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)


# --- Sección 1.3 ---


def test_1_1_carga_de_electrones():
    r = s.problema_1_1()
    for inciso, n in {'a': 6.482e17, 'b': 1.24e18, 'c': 2.46e19, 'd': 1.628e20}.items():
        q = r[f'{inciso}) q [C]']
        assert q < 0
        assert -q / E == pytest.approx(n, rel=1e-12)


Q_1_2 = {
    'a': lambda t: (3 * t + 8) * 1e-3,
    'b': lambda t: 8 * t**2 + 4 * t - 2,
    'c': lambda t: (3 * np.exp(-t) - 5 * np.exp(-2 * t)) * 1e-9,
    'd': lambda t: 10 * np.sin(120 * np.pi * t) * 1e-12,
    'e': lambda t: 20 * np.exp(-4 * t) * np.cos(50 * t) * 1e-6,
}


@pytest.mark.parametrize('inciso', list(Q_1_2))
def test_1_2_derivada_numerica(inciso):
    t = np.linspace(0.01, 0.5, 23)
    numerica = derivada(Q_1_2[inciso], t, h=1e-7)
    escala = np.max(np.abs(numerica))
    assert s.corriente_1_2(inciso, t) == pytest.approx(numerica, abs=1e-6 * escala)


I_1_3 = {
    'a': (lambda t: 3.0 + 0 * t, 1.0),
    'b': (lambda t: (2 * t + 5) * 1e-3, 0.0),
    'c': (lambda t: 20 * np.cos(10 * t + np.pi / 6) * 1e-6, 2e-6),
    'd': (lambda t: 10 * np.exp(-30 * t) * np.sin(40 * t), 0.0),
}


@pytest.mark.parametrize('inciso', list(I_1_3))
def test_1_3_integral_numerica(inciso):
    corriente, q0 = I_1_3[inciso]
    for t in (0.0, 0.03, 0.1, 0.7, 2.0):
        esperado = q0 + integral(corriente, 0.0, t)
        assert float(s.carga_1_3(inciso, t)) == pytest.approx(esperado, rel=1e-9, abs=1e-15)


def test_1_4_y_1_5_integrales():
    assert s.problema_1_4()['q [C]'] == pytest.approx(integral(lambda t: 3.2, 0, 20))
    assert s.problema_1_5()['q [C]'] == pytest.approx(integral(lambda t: t / 2, 0, 10))


def test_1_6_gradiente_numerico():
    r = s.problema_1_6()
    q = lambda t: np.interp(t, s.T_1_6, s.Q_1_6)  # noqa: E731
    for clave, t in (('a) i(1 ms) [A]', 1e-3), ('b) i(6 ms) [A]', 6e-3), ('c) i(10 ms) [A]', 10e-3)):
        assert r[clave] == pytest.approx(derivada(q, t, h=1e-7), abs=1e-6)


def test_1_7_la_corriente_reconstruye_la_carga():
    tramos = re.findall(r'(-?\d+) A en (\d+) < t < (\d+) s', s.problema_1_7()['i(t)'])
    assert len(tramos) == 3
    q = 0.0
    for corriente, a, b in tramos:
        q += float(corriente) * (float(b) - float(a))
        assert q == pytest.approx(np.interp(float(b), s.T_1_7, s.Q_1_7))


def test_1_8_area_por_figuras():
    triangulo = 0.5 * 1e-3 * 10e-3
    rectangulo = 1e-3 * 10e-3
    assert s.problema_1_8()['q [μC]'] == pytest.approx((triangulo + rectangulo) * 1e6)


def test_1_9_integral_numerica():
    r = s.problema_1_9()
    i = lambda t: np.interp(t, s.T_1_9, s.I_1_9)  # noqa: E731
    for clave, t in (('a) q(1 s) [C]', 1.0), ('b) q(3 s) [C]', 3.0), ('c) q(5 s) [C]', 5.0)):
        assert r[clave] == pytest.approx(integral(i, 0, t, puntos=s.T_1_9[1:-1]), rel=1e-9)


# --- Secciones 1.4 y 1.5 ---


def test_1_10_1_22_1_33_tiempo_desde_la_carga():
    assert s.problema_1_10()['q [C]'] / 8e3 == pytest.approx(15e-6)
    assert s.problema_1_22()['q [C]'] / 30e3 == pytest.approx(2e-3)
    assert s.problema_1_33()['q [C]'] / 2e3 == pytest.approx(3e-3)


def test_1_11_energia_por_potencia():
    r = s.problema_1_11()
    assert r['q [C]'] == pytest.approx(85e-3 * 43200)
    assert r['W [J]'] == pytest.approx(1.2 * 85e-3 * 12 * 3600)


def test_1_12_integral_numerica():
    def i(t):
        if t < 6:
            return 3 * t
        if t < 10:
            return 18.0
        if t < 15:
            return -12.0
        return 0.0

    for t in (1.0, 6.0, 8.5, 10.0, 13.0, 15.0, 19.0):
        esperado = integral(i, 0, t, puntos=[x for x in (6, 10, 15) if x < t])
        assert float(s.carga_1_12(t)) == pytest.approx(esperado, rel=1e-9)


def test_1_13_derivada_e_integral_numericas():
    def q(t):
        return 10e-3 * np.sin(4 * np.pi * t)

    def v(t):
        return 10 * np.sin(4 * np.pi * t)

    def p(t):
        return v(t) * derivada(q, t, h=1e-7)

    r = s.problema_1_13()
    assert r['a) p(0.3 s) [W]'] == pytest.approx(p(0.3), rel=1e-6)
    assert r['b) W [mJ]'] == pytest.approx(integral(p, 0, 0.6) * 1e3, rel=1e-6)


def test_1_14_integral_numerica():
    r = s.problema_1_14()
    i = lambda t: 10 * (1 - np.exp(-0.5 * t))  # noqa: E731
    assert r['a) q [C]'] == pytest.approx(integral(i, 0, 1), rel=1e-9)
    assert r['b) p(1 s) [W]'] == pytest.approx(5 * np.cos(2) * i(1.0), rel=1e-12)


def test_1_15_derivada_e_integral_numericas():
    r = s.problema_1_15()
    i = lambda t: 3 * np.exp(-2 * t)  # noqa: E731
    p = lambda t: 5 * derivada(i, t) * i(t)  # noqa: E731
    assert r['a) q [C]'] == pytest.approx(integral(i, 0, 2), rel=1e-9)
    assert r['c) W [J]'] == pytest.approx(integral(p, 0, 3), rel=1e-6)
    assert p(0.4) == pytest.approx(-90 * np.exp(-4 * 0.4), rel=1e-6)


def test_1_16_producto_e_integral_numericos():
    p = lambda t: np.interp(t, s.T_1_16, s.I_1_16) * s.tension_1_16(t)  # noqa: E731
    t = np.array([0.5, 1.0, 1.9, 2.1, 3.0, 3.9, 4.5])
    assert s.potencia_1_16(t) == pytest.approx(p(t), abs=1e-12)
    r = s.problema_1_16()
    assert r['W de 0 a 2 s [mJ]'] == pytest.approx(integral(p, 0, 2) * 1e3)
    assert r['W de 2 a 4 s [mJ]'] == pytest.approx(integral(p, 2, 4) * 1e3)
    assert r['b) W [mJ]'] == pytest.approx(integral(p, 0, 4, puntos=[2]) * 1e3, abs=1e-9)


# --- Sección 1.6: circuitos ---


def test_1_17_balance():
    assert -250 + 60 + s.problema_1_17()['p3 [W]'] + 45 + 30 == pytest.approx(0)


def test_1_18_spice_y_balance(spice):
    r = s.problema_1_18()
    potencias = {k: v for k, v in r.items() if k.startswith('p')}
    assert sum(potencias.values()) == pytest.approx(0.0, abs=1e-12)
    v = spice(HERE / 'problema_1_18.cir')
    corriente = v['v2#branch']  # I, de a a b
    assert corriente == pytest.approx(10.0)
    assert v['b'] == pytest.approx(20.0)
    assert v['c'] == pytest.approx(12.0)
    assert r['p1 [W]'] == pytest.approx(v['a'] * v['v1#branch'])
    assert r['p2 [W]'] == pytest.approx((v['a'] - v['b']) * corriente)
    assert r['p3 [W]'] == pytest.approx(v['b'] * 14.0)
    assert r['p4 [W]'] == pytest.approx((v['b'] - v['c']) * v['v4#branch'])
    assert r['p5 [W]'] == pytest.approx(-v['c'] * 0.4 * corriente)


def test_1_19_spice_y_balance(spice):
    corriente = s.problema_1_19()['I [A]']
    v = spice(HERE / 'problema_1_19.cir')
    assert corriente == pytest.approx(v['v3#branch'])
    assert v['n'] == pytest.approx(9.0)
    entregada = 9.0 * 4.0
    assert entregada == pytest.approx(9.0 * 1.0 + 3.0 * corriente + 6.0 * corriente)


def test_1_20_spice_otra_malla_y_balance(spice):
    r = s.problema_1_20()
    vo, v_c = r['Vo [V]'], r['V(C) [V]']
    assert vo == pytest.approx(28.0 + v_c)  # LTK por la malla de los elementos de 28 V
    v = spice(HERE / 'problema_1_20.cir')
    assert v['b'] == pytest.approx(vo)
    assert v['c'] == pytest.approx(v_c)
    assert v['b'] - v['c'] == pytest.approx(28.0)
    absorbidas = [-30 * 6, 12 * 6, vo * 3, 28 * 2, 28 * 1, v_c * 3]
    assert sum(absorbidas) == pytest.approx(0.0)


# --- Sección 1.7 y mayor extensión: conversiones por otra vía (joules → kWh) ---


def kwh(potencia_w, segundos):
    return potencia_w * segundos / J_POR_KWH


def test_1_21_electrones():
    r = s.problema_1_21()
    assert r['q [C]'] * 120 == pytest.approx(60 * 86400)  # W = V·q = P·t
    assert r['electrones'] * E == pytest.approx(r['q [C]'])


@pytest.mark.parametrize(
    'n, clave, esperado',
    [
        (23, 'costo [dólares]', kwh(1800, 15 * 60 * 30) * 0.10),
        (24, 'costo [centavos]', kwh(40, 86400) * 8.5),
        (25, 'costo [centavos]', kwh(1200, 4 * 60 * 30) * 9),
        (28, 'b) costo [dólares]', kwh(30, 365 * 86400) * 0.12),
        (29, 'costo [centavos]', (kwh(1200, 120 * 60) + kwh(1800, 30 * 60)) * 12),
        (31, 'costo [dólares]', (kwh(120, 4 * 3600) + kwh(60, 8 * 3600)) * 365 * 0.12),
        (39, 'costo [centavos]', kwh(600, 4 * 3600) * 10),
    ],
)
def test_costos(n, clave, esperado):
    assert getattr(s, f'problema_1_{n}')()[clave] == pytest.approx(esperado)


def test_1_26_bateria():
    r = s.problema_1_26()
    assert r['a) I [A]'] * 10 == pytest.approx(0.8)
    assert r['c) W [kWh]'] == pytest.approx(kwh(6 * 0.8 / 10, 10 * 3600))


def test_1_27_integral_numerica():
    r = s.problema_1_27()
    p = lambda t_s: 3 * (10 + t_s / 3600 / 2)  # noqa: E731
    w = integral(p, 0, 4 * 3600)
    assert r['a) q [C]'] == pytest.approx(integral(lambda t: 3.0, 0, 4 * 3600))
    assert r['b) W [kJ]'] == pytest.approx(w / 1e3)
    assert r['c) costo [centavos]'] == pytest.approx(w / J_POR_KWH * 9)


def test_1_30_tarifa_escalonada():
    # Todo a la tarifa alta, menos la rebaja de los primeros 250 kWh.
    assert s.problema_1_30()['costo [dólares]'] == pytest.approx(6 + 0.07 * 1218 - (0.07 - 0.02) * 250)


def test_1_32_tiempo():
    r = s.problema_1_32()
    assert r['t [s]'] * 20e-6 == pytest.approx(15)
    assert r['t [días]'] * 86400 == pytest.approx(r['t [s]'])


def test_1_34_integral_numerica():
    def p(t):
        return float(np.asarray(s.P_1_34)[np.searchsorted(s.T_1_34, t, side='right') - 1])

    w = integral(p, 0, 24, puntos=s.T_1_34[1:-1]) / 1000
    r = s.problema_1_34()
    assert r['a) W [kWh]'] == pytest.approx(w)
    assert r['b) P media [W]'] == pytest.approx(w * 1000 / 24)


def test_1_35_en_joules():
    joules = sum(p * 1e6 * 300 for p in s.P_1_35)
    assert s.problema_1_35()['W [MWh]'] == pytest.approx(joules / 3.6e9)


def test_1_36_a_1_38_conversiones():
    r = s.problema_1_36()
    assert r['a) I [A]'] * 40 == pytest.approx(160)
    assert r['b) t [días]'] * 86400 * 1e-3 == pytest.approx(160 * 3600)
    assert s.problema_1_37()['W [J]'] == pytest.approx(12 * 40 * 3600)
    r = s.problema_1_38()
    assert r['W [MJ]'] * 1e6 / J_POR_KWH == pytest.approx(r['W [kWh]'])
    assert r['W [kWh]'] == pytest.approx(7.46 * 0.5)

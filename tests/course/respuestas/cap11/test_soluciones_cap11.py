"""Pruebas de las soluciones del capítulo 11: completitud, forma y una comprobación independiente de cada problema.

1. Circuitos: cada uno se vuelve a escribir como netlist de ngspice, con los valores de los elementos o, cuando la
   figura da impedancias, con ω = 1 rad/s (jX → L = X H, −jX → C = 1/X F). Un análisis .ac de un solo punto devuelve
   las tensiones de nodo y las corrientes de las fuentes de tensión; las fuentes van con su valor de pico (las
   eficaces, multiplicadas por √2) y las potencias se calculan aquí con P = ½Re(V·I*).
2. Máxima transferencia de potencia: en una sola corrida de ngspice van tres copias del circuito (en vacío, en
   cortocircuito y con la carga hallada por el módulo); con la tensión de vacío y la corriente de cortocircuito se
   escribe P(ZL) de la red lineal y SciPy la maximiza numéricamente sobre ZL (o sobre R si la carga es resistiva).
3. Valores eficaces: integración numérica de x² en un período, tramo por tramo.
4. Corrección del factor de potencia y facturación: se recalcula con otra cuenta, escrita aquí.
"""

import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap11 as s
from scipy.integrate import quad
from scipy.optimize import minimize, minimize_scalar

GRADOS = math.pi / 180
RAIZ2 = math.sqrt(2)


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
        if re.fullmatch(r'problema_11_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 98))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_11_{n}')()
    assert resultado['metodo']
    assert [k for k in resultado if k not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '*' not in clave
        if clave not in ('metodo', 'nota'):  # en los textos, el generador escapa la barra («|S|», «|ZTh|»)
            assert '|' not in str(valor), (n, clave)
        assert not isinstance(valor, np.generic), (n, clave)
        if isinstance(valor, (float, complex)):
            assert np.isfinite(valor), (n, clave)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


FORMULA = re.compile(
    r'^\$(?:(?P<c>-?[\d.]+) \+ )?(?P<a>[\d.]+)\\cos\((?P<w>[\d.]+)t(?: (?P<s>[+-]) (?P<p>[\d.]+)\^\\circ)?\)\$$'
)


def evaluar_formula(texto, t):
    """Valor de una fórmula «C + A\\cos(Wt ± P^\\circ)» en t."""
    m = FORMULA.match(texto)
    assert m, texto
    fase = float(m['p'] or 0) * (-1 if m['s'] == '-' else 1)
    return float(m['c'] or 0) + float(m['a']) * np.cos(float(m['w']) * t + fase * GRADOS)


# --- Herramientas de ngspice ---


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


def fuente(nombre, a, b, valor):
    """Fuente independiente de ca (V o I según la primera letra) con el fasor complejo dado."""
    valor = complex(valor)
    return f'{nombre} {a} {b} dc 0 ac {abs(valor)!r} {math.degrees(math.atan2(valor.imag, valor.real))!r}'


def i(v, nombre):
    """Corriente de una fuente de tensión de la netlist (de su + a su − por dentro de la fuente)."""
    return v[f'{nombre.lower()}#branch']


def vab(v, a, b='0'):
    """Tensión entre dos nodos de un resultado de ngspice."""
    return v.get(a.lower(), 0j) - v.get(b.lower(), 0j)


def p_z(v, a, b, z):
    """Potencia promedio de una impedancia z entre a y b, con tensiones de pico: ½Re(V·I*)."""
    tension = vab(v, a, b)
    return 0.5 * (tension * np.conj(tension / z)).real


NODOS = {'R': 2, 'L': 2, 'C': 2, 'V': 2, 'I': 2, 'E': 4, 'G': 4, 'F': 2, 'H': 2}


def renombrar(linea, sufijo):
    """La línea de netlist con el sufijo agregado al nombre, a sus nodos (salvo 0) y a la fuente que la controla."""
    partes = linea.split()
    tipo = partes[0][0].upper()
    cantidad = NODOS[tipo]
    nuevas = [partes[0] + sufijo]
    nuevas += [n if n == '0' else n + sufijo for n in partes[1 : 1 + cantidad]]
    resto = partes[1 + cantidad :]
    if tipo in 'FH':
        resto = [resto[0] + sufijo, *resto[1:]]
    return ' '.join(nuevas + resto)


def maxima_spice(spice, tmp_path, nombre, lineas, a, b, omega, carga):
    """Corre tres copias (vacío, cortocircuito y con la carga entre a y b); devuelve VTh, ZTh y P en la carga."""
    copias = [renombrar(x, '_o') for x in lineas]
    copias += [renombrar(x, '_s') for x in [*lineas, f'Vcc {a} {b} 0']]
    copias += [renombrar(x, '_l') for x in [*lineas, *impedancia('carga', a, b, carga, omega)]]
    v = ac(spice, tmp_path, nombre, copias, omega)
    sufijo = {n: (n if n == '0' else n + '_o') for n in (a, b)}
    vth = vab(v, sufijo[a], sufijo[b])
    zth = vth / i(v, 'vcc_s')
    pcarga = p_z(v, a if a == '0' else a + '_l', b if b == '0' else b + '_l', carga)
    return vth, zth, pcarga


def optimo_libre(vth, zth):
    """Maximiza numéricamente P(ZL) = ½|VTh|²RL/|ZTh + ZL|² sobre RL > 0 y XL; devuelve (ZL, P)."""
    escala = abs(zth)

    def menos_p(x):
        carga = escala * (abs(x[0]) + 1j * x[1])
        return -0.5 * abs(vth) ** 2 * carga.real / abs(zth + carga) ** 2

    r = minimize(menos_p, [1.0, 0.0], method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-14, 'maxiter': 4000})
    return escala * (abs(r.x[0]) + 1j * r.x[1]), -r.fun


def optimo_resistivo(vth, zth):
    """Maximiza numéricamente P(R) sobre R > 0; devuelve (R, P)."""
    escala = abs(zth)

    def menos_p(x):
        return -0.5 * abs(vth) ** 2 * escala * x / abs(zth + escala * x) ** 2

    r = minimize_scalar(menos_p, bounds=(1e-6, 100), method='bounded', options={'xatol': 1e-11})
    return escala * r.x, -r.fun


# --- Sección 11.2: potencia instantánea y promedio ---


def test_11_1_muestreo_e_integral():
    r = s.problema_11_1()
    t = np.linspace(0, 0.2, 2001)
    producto = 160 * np.cos(50 * t) * (-20 * np.sin(50 * t - 30 * GRADOS))
    assert evaluar_formula(r['p(t) [W]'], t) == pytest.approx(producto, abs=1e-9)
    periodo = 2 * math.pi / 50
    promedio = quad(lambda u: 160 * math.cos(50 * u) * (-20 * math.sin(50 * u - 30 * GRADOS)), 0, periodo)[0]
    assert r['P [W]'] == aprox(promedio / periodo)


def test_11_2(spice, tmp_path):
    lineas = ['Cc a 0 0.25', 'Ll a b 1', 'Is 0 b dc 0 ac 2', 'Rr b 0 5']
    v = ac(spice, tmp_path, 'p112', lineas, 1)
    r = s.problema_11_2()
    p5 = p_z(v, 'b', '0', 5)
    assert r['P 5 Ω [W]'] == aprox(p5)
    assert r['P fuente, entregada [W]'] == aprox(0.5 * (v['b'] * np.conj(2)).real)
    assert r['P inductor [W]'] == 0 and r['P capacitor [W]'] == 0


def test_11_3(spice, tmp_path):
    v = ac(spice, tmp_path, 'p113', ['Vs a 0 dc 0 ac 40', 'R1 a 0 60', 'C1 a 0 90u'], 2000)
    assert s.problema_11_3()['P [W]'] == aprox(-0.5 * (v['a'] * np.conj(i(v, 'Vs'))).real)


def test_11_4(spice, tmp_path):
    lineas = [fuente('Vs', 'a', '0', ang(20, 30)), 'R5 a b 5', 'L1 b 0 4', 'R8 b c 8', 'C1 c 0 0.1666666666666667']
    v = ac(spice, tmp_path, 'p114', lineas, 1)
    r = s.problema_11_4()
    assert r['P 5 Ω [W]'] == aprox(p_z(v, 'a', 'b', 5))
    assert r['P 8 Ω [W]'] == aprox(p_z(v, 'b', 'c', 8))
    entregada = -0.5 * (v['a'] * np.conj(i(v, 'Vs'))).real
    assert r['P fuente, entregada [W]'] == aprox(entregada)
    assert entregada == aprox(r['P 5 Ω [W]'] + r['P 8 Ω [W]'])


def test_11_5(spice, tmp_path):
    lineas = [fuente('Vs', 'a', '0', ang(8, -40)), 'R1 a b 1', 'L1 b 0 3', 'R2 b c 2', 'C1 c 0 0.25']
    v = ac(spice, tmp_path, 'p115', lineas, 2)
    r = s.problema_11_5()
    assert r['P 1 Ω [W]'] == aprox(p_z(v, 'a', 'b', 1))
    assert r['P 2 Ω [W]'] == aprox(p_z(v, 'b', 'c', 2))
    assert r['P 3 H [W]'] == aprox(0) and r['P 0.25 F [W]'] == aprox(0)


def test_11_6(spice, tmp_path):
    lineas = ['Is 0 a dc 0 ac 6', 'Vx a m 0', 'R50 m n 50', 'C1 n 0 40u', 'H1 a b Vx 20', 'L1 b p 20m', 'R10 p 0 10']
    v = ac(spice, tmp_path, 'p116', lineas, 1e3)
    assert s.problema_11_6()['P 50 Ω [W]'] == aprox(0.5 * abs(i(v, 'Vx')) ** 2 * 50)


def test_11_7(spice, tmp_path):
    lineas = [
        fuente('Vs', 'a', '0', ang(8, 20)),
        'Vio a m 0',
        'R4 m b 4',
        'E1 b 0 d 0 0.1',
        'F1 c 0 Vio 8',
        'L1 c 0 5',
        'C1 c d 0.2',
        'R10 d 0 10',
    ]
    v = ac(spice, tmp_path, 'p117', lineas, 1)
    assert s.problema_11_7()['P 10 Ω [W]'] == aprox(p_z(v, 'd', '0', 10))


def test_11_8(spice, tmp_path):
    lineas = ['Is 0 a dc 0 ac 6', 'L1 a 0 10', 'Vo a m 0', 'C1 m b 0.05', 'F1 0 b Vo 0.5', 'R40 b 0 40']
    v = ac(spice, tmp_path, 'p118', lineas, 1)
    assert s.problema_11_8()['P 40 Ω [W]'] == aprox(p_z(v, 'b', '0', 40))


def test_11_9(spice, tmp_path):
    lineas = [
        fuente('Vs', 'p', '0', ang(10 * RAIZ2, 30)),
        'E1 o 0 p n 1e9',
        'Rf o f 10k',
        'Lf f n 6k',
        'Rg n g 2k',
        'Lg g 0 4k',
        'Rr o q 20k',
        'Cq q 0 8.333333333333333e-05',
    ]
    v = ac(spice, tmp_path, 'p119', lineas, 1)
    r = s.problema_11_9()
    assert r['P 20 kΩ [W]'] == aprox(p_z(v, 'o', 'q', 20e3))
    assert r['Vo rms [V]'] == aprox(v['o'] / RAIZ2)


def test_11_10(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 3', 'E1 o1 0 s o1 1e9', 'R1 o1 n 1k', 'E2 o2 0 s n 1e9', 'R2 n o2 1k', 'R3 s o2 1k']
    v = ac(spice, tmp_path, 'p1110', lineas, 2 * math.pi * 50)
    total = p_z(v, 'o1', 'n', 1e3) + p_z(v, 'n', 'o2', 1e3) + p_z(v, 's', 'o2', 1e3)
    assert total == aprox(0, abs=1e-12)
    assert s.problema_11_10()['P total resistores [W]'] == 0


def test_11_11_integral_en_el_tiempo():
    r, c, omega = 1e4, 200e-9, 377.0
    z = 1 / (1 / r + 1j * omega * c)  # R ∥ C, otra forma de la Zab dada

    def p(t):
        corriente = 2e-3 * math.sin(omega * t + 22 * GRADOS)
        tension = abs(z) * 2e-3 * math.sin(omega * t + 22 * GRADOS + np.angle(z))
        return tension * corriente

    periodo = 2 * math.pi / omega
    assert s.problema_11_11()['P [W]'] == aprox(quad(p, 0, periodo)[0] / periodo)


# --- Sección 11.3: máxima transferencia de potencia ---


def comprobar_libre(r, vth, zth, pcarga):
    """La carga y la potencia del módulo coinciden con la optimización numérica y con la carga simulada."""
    carga, potencia = optimo_libre(vth, zth)
    assert r['ZTh [Ω]'] == aprox(zth)
    assert r['ZL [Ω]'] == pytest.approx(carga, rel=1e-5, abs=1e-7)
    assert r['Pmáx [W]'] == aprox(potencia)
    assert r['Pmáx [W]'] == aprox(pcarga)


def comprobar_resistiva(r, clave, vth, zth, pcarga):
    """Igual que comprobar_libre, con la carga resistiva."""
    resistencia, potencia = optimo_resistivo(vth, zth)
    assert r['ZTh [Ω]'] == aprox(zth)
    assert r[clave] == pytest.approx(resistencia, rel=1e-5)
    assert r['Pmáx [W]'] == aprox(potencia)
    assert r['Pmáx [W]'] == aprox(pcarga)


MAXIMA = {
    12: (['Vs a 0 dc 0 ac 40', 'L1 a c 2', 'R4 a b 4', 'C1 b c 0.3333333333333333', 'R5 c 0 5'], 'b', '0', 1),
    14: (['Is 0 a dc 0 ac 5', 'L1 a 0 7.5m', 'R12 a 0 12', 'C1 a b 40m', 'R8 b c 8'], 'c', '0', 40),
    15: (['Vs a 0 dc 0 ac 12', 'R1 a b 1', 'L1 b 0 1', 'C1 b c 1', 'G1 0 c b 0 2'], 'c', '0', 1),
    16: (['Vs a 0 dc 0 ac 10', 'R2 a b 2', 'C1 b 0 0.05', 'R4 b c 4', 'L1 c 0 1', 'G1 b c b 0 0.5'], 'c', '0', 4),
    17: (['C1 l t 0.1', 'R30 t r 30', 'R40 l 0 40', 'L1 r 0 20', 'Is 0 t dc 0 ac 5 90'], 'l', 'r', 1),
    18: (
        ['Vs c t dc 0 ac 60', 'Ra t m 40', 'Rb m c 40', 'Rd c r 80', 'C1 t r 0.1', 'L1 m 0 20', 'Is 0 c dc 0 ac 5'],
        'r',
        '0',
        1,
    ),
}


@pytest.mark.parametrize('n', list(MAXIMA))
def test_maxima_transferencia_libre(spice, tmp_path, n):
    lineas, a, b, omega = MAXIMA[n]
    r = getattr(s, f'problema_11_{n}')()
    vth, zth, pcarga = maxima_spice(spice, tmp_path, f'p11{n}', lineas, a, b, omega, r['ZL [Ω]'])
    comprobar_libre(r, vth, zth, pcarga)


def test_11_13_optimizacion():
    r = s.problema_11_13()
    carga, potencia = optimo_libre(110.0, 120 + 60j)
    assert r['ZL [Ω]'] == pytest.approx(carga, rel=1e-5)
    assert r['Pmáx [W]'] == aprox(potencia)


RESISTIVA = {
    19: (['L1 a 0 1', 'R3 a b 3', 'Is 0 b dc 0 ac 4', 'R6 b 0 6', 'C1 b c 0.5'], 'c', 'R [Ω]'),
    20: (
        ['Vs a 0 dc 0 ac 120', 'Vo a m 0', 'R40 m b 40', 'L1 b 0 20', 'C1 b 0 0.1', 'H1 b c Vo 4', 'C2 c 0 0.1'],
        'c',
        'RL [Ω]',
    ),
    21: (
        [fuente('Vs', 'n', '0', ang(120, 60)), 'R100 n m 100', 'R40 m k 40', 'L1 k 0 30', 'C1 m a 0.1']
        + ['R50 a 0 50', 'Is 0 a dc 0 ac 2 90'],
        'a',
        'R [Ω]',
    ),
}


@pytest.mark.parametrize('n', list(RESISTIVA))
def test_maxima_transferencia_resistiva(spice, tmp_path, n):
    lineas, a, clave = RESISTIVA[n]
    r = getattr(s, f'problema_11_{n}')()
    vth, zth, pcarga = maxima_spice(spice, tmp_path, f'p11{n}', lineas, a, '0', 1, r[clave])
    comprobar_resistiva(r, clave, vth, zth, pcarga)


# --- Sección 11.4: valor eficaz ---


def rms_numerico(tramos, periodo):
    """√((1/T)∫x²dt), integrando con quad cada tramo [(t0, t1, x(t))] de un período."""
    return math.sqrt(sum(quad(lambda t, f=f: f(t) ** 2, t0, t1)[0] for t0, t1, f in tramos) / periodo)


ONDAS = {
    22: ('Irms [A]', [(0, math.pi, lambda t: abs(4 * math.sin(t)))], math.pi),
    23: ('Vrms [V]', [(0, 1, lambda t: 10.0), (1, 3, lambda t: 0.0)], 3),
    24: ('Vrms [V]', [(0, 1, lambda t: 5.0), (1, 2, lambda t: -5.0)], 2),
    25: ('Frms', [(0, 1, lambda t: -4.0), (1, 2, lambda t: 0.0), (2, 3, lambda t: 4.0)], 3),
    26: ('Vrms [V]', [(0, 2, lambda t: 5.0), (2, 4, lambda t: 10.0)], 4),
    27: ('Irms [A]', [(0, 5, lambda t: t)], 5),
    28: ('Vrms [V]', [(0, 2, lambda t: 8 * t / 2), (2, 5, lambda t: 0.0)], 5),
    29: (
        'Irms [A]',
        [(0, 5, lambda t: 2 * t), (5, 15, lambda t: 10 - 2 * (t - 5)), (15, 20, lambda t: -10 + 2 * (t - 15))],
        20,
    ),
    30: ('Vrms [V]', [(0, 2, lambda t: t), (2, 4, lambda t: -1.0)], 4),
    31: ('Vrms [V]', [(0, 1, lambda t: 2 * t), (1, 2, lambda t: -4.0)], 2),
    32: ('Irms [A]', [(0, 1, lambda t: 10 * t**2), (1, 2, lambda t: 0.0)], 2),
    33: (
        'Irms [A]',
        [(0, 1, lambda t: 5 * t), (1, 3, lambda t: 5.0), (3, 4, lambda t: 5 * (4 - t)), (4, 6, lambda t: 0.0)],
        6,
    ),
    34: ('Frms', [(0, 2, lambda t: 3 * t), (2, 3, lambda t: 6.0)], 3),
    35: ('Vrms [V]', [(k, k + 1, lambda t, x=x: float(x)) for k, x in enumerate([10, 20, 30, 30, 20, 10])], 6),
}


@pytest.mark.parametrize('n', list(ONDAS))
def test_rms_por_integracion(n):
    clave, tramos, periodo = ONDAS[n]
    assert getattr(s, f'problema_11_{n}')()[clave] == aprox(rms_numerico(tramos, periodo))


def test_11_28_y_11_29_potencias():
    clave, tramos, periodo = ONDAS[28]
    energia = sum(quad(lambda t, f=f: f(t) ** 2 / 2, t0, t1)[0] for t0, t1, f in tramos)
    assert s.problema_11_28()['P 2 Ω [W]'] == aprox(energia / periodo)
    clave, tramos, periodo = ONDAS[29]
    energia = sum(quad(lambda t, f=f: 12 * f(t) ** 2, t0, t1)[0] for t0, t1, f in tramos)
    assert s.problema_11_29()['P 12 Ω [W]'] == aprox(energia / periodo)


def rms_de_funcion(f, periodo):
    """Valor eficaz de una función periódica integrando en un período."""
    return math.sqrt(quad(lambda t: f(t) ** 2, 0, periodo, limit=200)[0] / periodo)


def test_11_36_y_11_37_integracion():
    r = s.problema_11_36()
    assert r['a) Irms [A]'] == aprox(10)
    assert r['b) Vrms [V]'] == aprox(rms_de_funcion(lambda t: 4 + 3 * math.cos(5 * t), 2 * math.pi / 5))
    assert r['c) Irms [A]'] == aprox(rms_de_funcion(lambda t: 8 - 6 * math.sin(2 * t), math.pi))
    assert r['d) Vrms [V]'] == aprox(rms_de_funcion(lambda t: 5 * math.sin(t) + 4 * math.cos(t), 2 * math.pi))

    def suma(t):
        return 8 + 4 * math.sin(t + 10 * GRADOS) + 6 * math.cos(2 * t + 30 * GRADOS)

    assert s.problema_11_37()['Irms [A]'] == aprox(rms_de_funcion(suma, 2 * math.pi))


# --- Sección 11.5: potencia aparente y factor de potencia ---


def test_11_38(spice, tmp_path):
    w = 2 * math.pi * 60
    lineas = ['Vs a 0 dc 0 ac 311.1269837220809', 'R1 a 0 124', *impedancia('b', 'a', '0', 20 - 25j, w)]
    lineas += impedancia('c', 'a', '0', 90 + 80j, w)
    v = ac(spice, tmp_path, 'p1138', lineas, w)
    sv = -0.5 * v['a'] * np.conj(i(v, 'Vs'))
    r = s.problema_11_38()
    assert r['a) P [W]'] == aprox(sv.real)
    assert r['b) Q [VAR]'] == aprox(sv.imag)
    assert r['c) fp'] == aprox(sv.real / abs(sv)) and r['fp es'] == 'adelantado'


def test_11_39_y_11_40_capacitor_corrige():
    w = 2 * math.pi * 60
    r = s.problema_11_39()
    z = 4.2 + 3.6j
    total = 220**2 / np.conj(z) + 220**2 / np.conj(1 / (1j * w * r['b) C [F]']))
    assert total.imag == aprox(0, abs=1e-6)
    assert r['a) fp'] == aprox(math.cos(np.angle(z)))
    r = s.problema_11_40()
    carga = 80e3 + 1j * 80e3 * math.tan(math.acos(0.72))
    total = carga - 1j * w * r['C [F]'] * 220**2
    assert total.real / abs(total) == aprox(0.92)


def test_11_41(spice, tmp_path):
    lineas_a = ['Iprueba 0 t dc 0 ac 1', 'R1 t m 4', 'C1 m 0 0.5', 'L1 m k 5', 'C2 k 0 0.5']
    za = ac(spice, tmp_path, 'p1141a', lineas_a, 1)['t']
    lineas_b = ['Iprueba 0 t dc 0 ac 1', 'R1 t 0 1', 'C1 t m 1', 'L1 m 0 2', 'R2 m k 4', 'L2 k 0 1']
    zb = ac(spice, tmp_path, 'p1141b', lineas_b, 1)['t']
    r = s.problema_11_41()
    assert r['a) Z [Ω]'] == aprox(za) and r['b) Z [Ω]'] == aprox(zb)
    assert r['a) fp'] == aprox(math.cos(np.angle(za))) and r['a) fp es'] == 'adelantado'
    assert r['b) fp'] == aprox(math.cos(np.angle(zb))) and r['b) fp es'] == 'atrasado'


# --- Sección 11.6: potencia compleja ---


def pq_muestreo(v_rms, i_rms, n=4096):
    """P y Q por muestreo de un período: P = ⟨v·i⟩ y Q = ⟨v·iq⟩, con iq la corriente adelantada 90°."""
    t = np.arange(n) * 2 * math.pi / n
    v = RAIZ2 * abs(v_rms) * np.cos(t + np.angle(v_rms))
    corriente = RAIZ2 * abs(i_rms) * np.cos(t + np.angle(i_rms))
    adelantada = RAIZ2 * abs(i_rms) * np.cos(t + np.angle(i_rms) + math.pi / 2)
    return complex(np.mean(v * corriente), np.mean(v * adelantada))


def test_11_42():
    r = s.problema_11_42()
    z = r['d) R [Ω]'] + 1j * 2 * math.pi * 60 * r['d) L [H]']
    s_recalculada = pq_muestreo(110, 110 / z)
    assert abs(s_recalculada) == aprox(120) and s_recalculada.real / 120 == aprox(0.707)
    assert r['a) S [VA]'] == aprox(s_recalculada)
    assert r['b) Irms [A]'] == aprox(abs(110 / z))


def test_11_43_y_11_45_integracion():
    def v43(t):
        return 5 + 3 * math.cos(t + 10 * GRADOS) + math.cos(2 * t + 30 * GRADOS)

    r = s.problema_11_43()
    assert r['a) Vrms [V]'] == aprox(rms_de_funcion(v43, 2 * math.pi))
    assert r['b) P [W]'] == aprox(quad(lambda t: v43(t) ** 2 / 10, 0, 2 * math.pi)[0] / (2 * math.pi))
    periodo = 2 * math.pi / 100

    def v45(t):
        return 20 + 60 * math.cos(100 * t)

    def i45(t):
        return 1 - 0.5 * math.sin(100 * t)

    r = s.problema_11_45()
    assert r['a) Vrms [V]'] == aprox(rms_de_funcion(v45, periodo))
    assert r['a) Irms [A]'] == aprox(rms_de_funcion(i45, periodo))
    assert r['b) P [W]'] == aprox(quad(lambda t: v45(t) * i45(t), 0, periodo)[0] / periodo)


def test_11_44(spice, tmp_path):
    lineas = ['Vs a 0 dc 0 ac 100', 'R30 a b 30', 'C1 b c 40u', 'Vx c m 0', 'L1 m 0 60m', 'R20 c d 20', 'H1 d 0 Vx 4']
    v = ac(spice, tmp_path, 'p1144', lineas, 2000)
    assert s.problema_11_44()['S entregada [VA]'] == aprox(-0.5 * v['a'] * np.conj(i(v, 'Vs')))


def test_11_46_y_11_47_muestreo():
    r = s.problema_11_46()
    pares = {
        'a': (ang(220, 30), ang(0.5, 60)),
        'b': (ang(250, -10), ang(6.2, -25)),
        'c': (ang(120, 0), ang(2.4, -15)),
        'd': (ang(160, 45), ang(8.5, 90)),
    }
    for parte, (v, corriente) in pares.items():
        medida = pq_muestreo(v, corriente)
        assert r[f'{parte}) S [VA]'] == aprox(medida)
        assert r[f'{parte}) |S| [VA]'] == aprox(abs(v) * abs(corriente))
        tipo = 'atrasado' if medida.imag > 0 else 'adelantado'
        assert r[f'{parte}) fp'] == f'{medida.real / abs(medida):.4f}, {tipo}'
    r = s.problema_11_47()
    casos = {
        'a': (ang(112, 10) / RAIZ2, ang(4, -50) / RAIZ2),
        'b': (160 / RAIZ2, ang(4, 45) / RAIZ2),
        'c': (ang(80, 60), ang(80, 60) / ang(50, 30)),
        'd': (ang(10, 60) * ang(100, 45), ang(10, 60)),
    }
    for parte, (v, corriente) in casos.items():
        medida = pq_muestreo(v, corriente)
        assert r[f'{parte}) S [VA]'] == aprox(medida)
        assert r[f'{parte}) P [W]'] == aprox(medida.real) and r[f'{parte}) Q [VAR]'] == aprox(medida.imag)


def test_11_48_a_11_50_datos_recuperados():
    r = s.problema_11_48()
    assert r['a) S [VA]'] == aprox(269 - 150j)
    sb = r['b) S [VA]']
    assert sb.imag == aprox(-2000) and sb.real / abs(sb) == aprox(0.9)
    sc = r['c) S [VA]']
    assert abs(sc) == aprox(600) and sc.imag == aprox(450)
    sd = r['d) S [VA]']
    z = 220**2 / np.conj(sd)
    assert sd.real == aprox(1000) and abs(z) == aprox(40) and z.imag > 0
    r = s.problema_11_49()
    assert r['a) S [VA]'].real == aprox(4000) and r['a) S [VA]'].real / abs(r['a) S [VA]']) == aprox(0.86)
    assert abs(r['b) S [VA]']) == aprox(2000) and r['b) S [VA]'].imag < 0
    assert r['c) S [VA]'] == aprox(pq_muestreo(ang(208, 20), ang(6.5, -50)))
    assert r['d) S [VA]'] == aprox(pq_muestreo(ang(120, 30), ang(120, 30) / (40 + 60j)))
    r = s.problema_11_50()
    sa = pq_muestreo(220, 220 / r['a) Z [Ω]'])
    assert sa.real == aprox(1000) and sa.real / abs(sa) == aprox(0.8) and sa.imag < 0
    corriente = 12.0
    assert pq_muestreo(corriente * r['b) Z [Ω]'], corriente) == aprox(1500 + 2000j)
    assert pq_muestreo(ang(120, 45), ang(120, 45) / r['c) Z [Ω]']) == aprox(ang(4500, 60))


def test_11_51(spice, tmp_path):
    lineas = [
        fuente('Vs', 'a', '0', ang(16 * RAIZ2, 45)),
        'R2 a b 2',
        'R10 b m 10',
        'C1 m 0 0.2',
        'R8 b k 8',
        'L1 k 0 6',
    ]
    v = ac(spice, tmp_path, 'p1151', lineas, 1)
    entregada = -0.5 * v['a'] * np.conj(i(v, 'Vs'))
    r = s.problema_11_51()
    assert r['e) S [VA]'] == aprox(entregada)
    assert r['a) fp'] == aprox(entregada.real / abs(entregada)) and r['fp es'] == 'atrasado'


def test_11_52_y_11_53_corrientes_por_carga():
    """La corriente total es la suma de las corrientes de cada carga, cada una con su |S| y su ángulo."""
    v = ang(120, 45)
    cargas = [(2000 / 0.8, math.acos(0.8)), (3000, -math.acos(0.4)), (abs(1000 + 500j), np.angle(1000 + 500j))]
    total = sum(np.conj(modulo * np.exp(1j * angulo) / v) for modulo, angulo in cargas)
    r = s.problema_11_52()
    assert r['b) I rms [A]'] == aprox(total)
    assert r['a) fp'] == aprox(math.cos(np.angle(v / total))) and r['fp es'] == 'adelantado'
    v = ang(120, 30)
    cargas = [(4000, -math.acos(0.8)), (2400, math.acos(0.6)), (abs(1000 + 500j), np.angle(1000 + 500j))]
    total = sum(np.conj(modulo * np.exp(1j * angulo) / v) for modulo, angulo in cargas)
    r = s.problema_11_53()
    assert r['a) I rms [A]'] == aprox(total)
    assert r['b) fp'] == aprox(math.cos(np.angle(v / total))) and r['fp es'] == 'atrasado'


# --- Sección 11.7: conservación de la potencia ---


def s_z(v, a, b, z):
    """Potencia compleja absorbida por una impedancia, con tensiones de pico: ½V·I*."""
    tension = vab(v, a, b)
    return 0.5 * tension * np.conj(tension / z)


def s_v(v, nombre, a, b='0'):
    """Potencia compleja absorbida por una fuente de tensión de la netlist (corriente de + a − por dentro)."""
    return 0.5 * vab(v, a, b) * np.conj(i(v, nombre))


def test_11_54(spice, tmp_path):
    lineas = [fuente('Vs', 'a', '0', ang(8 * RAIZ2, -20)), 'C1 a m 0.3333333333333333', 'R4 m 0 4', 'L1 a 0 5']
    v = ac(spice, tmp_path, 'p1154', lineas, 1)
    r = s.problema_11_54()
    assert r['S fuente [VA]'] == aprox(s_v(v, 'Vs', 'a'))
    assert r['S −j3 Ω [VA]'] == aprox(s_z(v, 'a', 'm', -3j))
    assert r['S 4 Ω [VA]'] == aprox(s_z(v, 'm', '0', 4))
    assert r['S j5 Ω [VA]'] == aprox(s_z(v, 'a', '0', 5j))
    assert sum(x for k, x in r.items() if k.startswith('S ')) == aprox(0, abs=1e-9)


def test_11_55(spice, tmp_path):
    lineas = [
        f'Va a 0 dc 0 ac {40 * RAIZ2!r}',
        'C1 a b 0.05',
        'R20 b 0 20',
        'L1 b c 10',
        f'Vb c 0 dc 0 ac {50 * RAIZ2!r} 90',
    ]
    v = ac(spice, tmp_path, 'p1155', lineas, 1)
    r = s.problema_11_55()
    assert r['S 40 V [VA]'] == aprox(s_v(v, 'Va', 'a'))
    assert r['S −j20 Ω [VA]'] == aprox(s_z(v, 'a', 'b', -20j))
    assert r['S 20 Ω [VA]'] == aprox(s_z(v, 'b', '0', 20))
    assert r['S j10 Ω [VA]'] == aprox(s_z(v, 'b', 'c', 10j))
    assert r['S 50 V [VA]'] == aprox(s_v(v, 'Vb', 'c'))


def test_11_56(spice, tmp_path):
    lineas = [fuente('Is', '0', 'a', ang(2 * RAIZ2, 30)), 'R5 a 0 5', 'R3 a m 3', 'L1 m b 4', 'C1 b 0 0.5', 'R6 b 0 6']
    v = ac(spice, tmp_path, 'p1156', lineas, 1)
    assert s.problema_11_56()['S entregada [VA]'] == aprox(0.5 * v['a'] * np.conj(ang(2 * RAIZ2, 30)))


def test_11_57(spice, tmp_path):
    lineas = [f'Vs a 0 dc 0 ac {24 * RAIZ2!r}', 'R4 a b 4', 'R1 b 0 1', 'C1 b c 1', 'L1 c 0 2', 'R2 c d 2']
    lineas.append('G1 0 d b 0 2')
    v = ac(spice, tmp_path, 'p1157', lineas, 1)
    entregada = 0.5 * v['d'] * np.conj(2 * v['b'])
    r = s.problema_11_57()
    assert r['S entregada [VA]'] == aprox(entregada)
    assert r['P entregada [W]'] == aprox(entregada.real) and r['Q entregada [VAR]'] == aprox(entregada.imag)


def test_11_58(spice, tmp_path):
    lineas = [f'Vs a 0 dc 0 ac {0.2 * RAIZ2!r}', 'Vio a m 0', 'R500 m 0 500', 'F1 c 0 Vio 20', 'R4k c 0 4k']
    lineas += ['C1 c d 0.0003333333333333333', 'L1 d e 1000', 'R10k e 0 10k']
    v = ac(spice, tmp_path, 'p1158', lineas, 1)
    assert s.problema_11_58()['S 10 kΩ [VA]'] == aprox(s_z(v, 'e', '0', 10e3))


def test_11_59(spice, tmp_path):
    lineas = [f'Vs a 0 dc 0 ac {240 * RAIZ2!r}', 'R50 a b 50', 'C1 b 0 0.05', f'Is 0 b dc 0 ac {4 * RAIZ2!r}']
    lineas += ['L1 b c 30', 'R40 c 0 40']
    v = ac(spice, tmp_path, 'p1159', lineas, 1)
    r = s.problema_11_59()
    assert r['Q inductor [VAR]'] == aprox(s_z(v, 'b', 'c', 30j).imag)
    assert r['Q capacitor [VAR]'] == aprox(s_z(v, 'b', '0', -20j).imag)


def corrientes_de_cargas(v, cargas):
    """Suma de las corrientes eficaces de cargas dadas por (|S|, ángulo) bajo la tensión v."""
    return sum(np.conj(modulo * np.exp(1j * angulo) / v) for modulo, angulo in cargas)


def test_11_60_a_11_64_corrientes():
    r = s.problema_11_60()
    vo = r['Vo rms [V]']
    cargas = [(20e3 / 0.8, math.acos(0.8)), (16e3 / 0.9, math.acos(0.9))]
    assert corrientes_de_cargas(vo, cargas) == aprox(6.0)
    assert r['fp'] == aprox(math.cos(np.angle(vo))) and r['fp es'] == 'atrasado'
    r = s.problema_11_61()
    cargas = [(abs(1200 - 800j), np.angle(1200 - 800j)), (2000, -math.acos(0.707)), (4000 / 0.9, math.acos(0.9))]
    assert r['Io rms [A]'] == aprox(corrientes_de_cargas(100j, cargas))
    r = s.problema_11_63()
    cargas = [(12e3 / 0.866, -math.acos(0.866)), (16e3 / 0.85, math.acos(0.85)), (20e3 / 0.8, math.acos(0.6))]
    assert r['Io rms [A]'] == aprox(corrientes_de_cargas(220, cargas))
    r = s.problema_11_64()
    corriente_fuente_v = np.conj((2500 - 400j) / 120)
    assert r['Is rms [A]'] + corriente_fuente_v == aprox(120 / (8 + 12j))


def test_lectura_con_fasor_de_pico():
    """Con el fasor de la fuente de pico, las potencias son la mitad y, con cargas dadas por potencia, I el doble."""
    mitad = {51: ['b) P [W]', 'c) Q [VAR]', 'd) |S| [VA]', 'e) S [VA]'], 57: ['S entregada [VA]']}
    mitad |= {59: ['Q inductor [VAR]', 'Q capacitor [VAR]']}
    for n, claves in mitad.items():
        r = getattr(s, f'problema_11_{n}')()
        for clave in claves:
            assert r[s.PICO_ + clave] == aprox(r[clave] / 2)
    doble = {53: ('a) I rms [A]', 'a) I [A]'), 61: ('Io rms [A]', 'Io [A]'), 63: ('Io rms [A]', 'Io [A]')}
    for n, (eficaz, pico) in doble.items():
        r = getattr(s, f'problema_11_{n}')()
        assert r[s.PICO_ + pico] == aprox(2 * r[eficaz])


def test_11_62_hacia_adelante():
    """Desde la Vs hallada, las ecuaciones de la red con cargas de potencia constante dan 120∠0° V en la carga."""
    from scipy.optimize import fsolve

    vs = s.problema_11_62()['Vs rms [V]']
    s1 = 10 + 10j * math.tan(math.acos(0.9))
    s2 = 15 - 15j * math.tan(math.acos(0.8))

    def residuo(x):
        v1, v2 = complex(x[0], x[1]), complex(x[2], x[3])
        i1, i2 = np.conj(s1 / v1), np.conj(s2 / v2)
        e1 = vs - (i1 + i2) * (0.2 + 0.04j) - v1
        e2 = v1 - i2 * (0.3 + 0.15j) - v2
        return [e1.real, e1.imag, e2.real, e2.imag]

    x = fsolve(residuo, [vs.real, vs.imag, vs.real, vs.imag], xtol=1e-13)
    assert complex(x[2], x[3]) == aprox(120.0)


def test_11_65_a_11_67_amplificadores(spice, tmp_path):
    lineas = ['Vs a 0 dc 0 ac 4', 'R1 a b 100k', 'C1 b 0 1n', 'E1 o 0 b o 1e9', 'R50k o 0 50k']
    v = ac(spice, tmp_path, 'p1165', lineas, 1e4)
    assert s.problema_11_65()['P 50 kΩ [W]'] == aprox(p_z(v, 'o', '0', 50e3))
    lineas = [fuente('Vs', 'a', '0', ang(4 * RAIZ2, 45)), 'Ri a k 4k', 'Li k n 3k', 'E1 o 0 0 n 1e9']
    lineas += ['Rf n f 2k', 'Lf f o 4k', 'R6k o m 6k', 'C1 m 0 0.0005']
    v = ac(spice, tmp_path, 'p1166', lineas, 1)
    assert s.problema_11_66()['P 6 kΩ [W]'] == aprox(p_z(v, 'o', 'm', 6e3))
    lineas = [fuente('Vs', 'a', '0', ang(0.6, -70)), 'R8 a m 8', 'L1 m n 3', 'E1 o 0 0 n 1e9', 'R10 n o 10']
    lineas += ['C1 n o 0.1', 'R12 o 0 12']
    v = ac(spice, tmp_path, 'p1167', lineas, 2)
    r = s.problema_11_67()
    assert r['a) S fuente [VA]'] == aprox(-s_v(v, 'Vs', 'a'))
    assert r['b) P 12 Ω [W]'] == aprox(p_z(v, 'o', '0', 12))


def test_11_68(spice, tmp_path):
    lineas = ['Is 0 a dc 0 ac 2', 'R1 a b 3', 'L1 b c 0.5', 'C1 c 0 0.1']
    v = ac(spice, tmp_path, 'p1168', lineas, 4)
    assert s.s_11_68(2, 3, 0.5, 0.1, 4) == aprox(0.5 * v['a'] * 2)
    assert r'\omega L - 1/\omega C' in s.problema_11_68()['S [VA]']


# --- Sección 11.8: corrección del factor de potencia ---

W60 = 2 * math.pi * 60
W50 = 2 * math.pi * 50


def fp_con_capacitor(s_carga, c, vrms, omega):
    """Factor de potencia de la carga con el capacitor en paralelo: se suma S = Vrms²/Zc* = −jωCVrms²."""
    total = s_carga + vrms**2 / np.conj(1 / (1j * omega * c))
    return total.real / abs(total), total


def test_11_69_y_11_70_fp_unitario():
    r = s.problema_11_69()
    s_carga = 120**2 / np.conj(10 + 12j)
    assert r['a) fp'] == aprox(10 / abs(10 + 12j)) and r['b) P [W]'] == aprox(s_carga.real)
    assert fp_con_capacitor(s_carga, r['c) C [F]'], 120, W60)[0] == aprox(1.0)
    r = s.problema_11_70()
    s_carga = 880 * np.exp(1j * math.acos(0.8))
    assert fp_con_capacitor(s_carga, r['C [F]'], 220, W50)[0] == aprox(1.0)


def test_11_71(spice, tmp_path):
    r = s.problema_11_71()
    z = r['a) Zeq [Ω]']
    v = ac(spice, tmp_path, 'p1171', [f'Vs a 0 dc 0 ac {120 * RAIZ2!r}', *impedancia('z', 'a', '0', z)], 1)
    entregada = -s_v(v, 'Vs', 'a')
    p1 = 60e3 / math.tan(math.acos(0.85))
    assert entregada == aprox(complex(p1 + 90e3 + 100e3, 60e3 - 50e3))
    assert r['b) fp'] == aprox(entregada.real / abs(entregada))
    assert r['c) I rms [A]'] == aprox(-i(v, 'Vs') / RAIZ2)


def test_11_72_a_11_74_capacitores():
    r = s.problema_11_72()
    s1 = 1500 * (1 + 1j * math.tan(math.acos(0.707)))
    assert s1 + r['a) S2 [VA]'] == aprox(2400 / 0.8 * np.exp(1j * math.acos(0.8)))
    assert r['a) fp2'] == aprox(math.cos(np.angle(r['a) S2 [VA]'])))
    factor, total = fp_con_capacitor(2400 + 1800j, r['b) C [F]'], 120, W60)
    assert factor == aprox(0.9) and total.imag > 0
    r = s.problema_11_73()
    assert r['a) |S| [VA]'] == aprox(math.hypot(10e3, 7e3)) and r['b) I rms [A]'] == aprox(math.hypot(10e3, 7e3) / 240)
    factor, total = fp_con_capacitor(10e3 + 7e3j, r['c) C [F]'], 240, W60)
    assert factor == aprox(0.96) and total.imag > 0
    assert r['d) I rms [A]'] == aprox(abs(total) / 240)
    r = s.problema_11_74()
    s_carga = 24e3 / 0.8 * np.exp(1j * math.acos(0.8)) + 40e3 / 0.95 * np.exp(1j * math.acos(0.95))
    assert r['a) fp'] == aprox(s_carga.real / abs(s_carga))
    assert fp_con_capacitor(s_carga, r['b) C [F]'], 120, W60)[0] == aprox(1.0)


def test_11_75(spice, tmp_path):
    lineas = [f'Vs a 0 dc 0 ac {240 * RAIZ2!r}', *impedancia('a', 'a', '0', 80 - 50j, W50)]
    lineas += [*impedancia('b', 'a', '0', 120 + 70j, W50), 'Rc a 0 60']
    v = ac(spice, tmp_path, 'p1175', lineas, W50)
    entregada = -s_v(v, 'Vs', 'a')
    r = s.problema_11_75()
    assert r['a) S [VA]'] == aprox(entregada)
    assert r['b) fp'] == aprox(entregada.real / abs(entregada)) and r['fp es'] == 'adelantado'


# --- Sección 11.9: aplicaciones ---


def lectura(v, nodo, amperimetro='Vw'):
    """Lectura del wattímetro con valores de pico: ½Re(V·I*), I la corriente de la bobina (fuente de 0 V)."""
    return 0.5 * (v[nodo] * np.conj(i(v, amperimetro))).real


def test_11_76_a_11_79_wattimetros(spice, tmp_path):
    lineas = [f'Vs a 0 dc 0 ac {12 * RAIZ2!r}', 'R4 a m 4', 'C1 m b 0.3333333333333333', 'L1 b 0 2', 'R8 b 0 8']
    lineas += ['Vw b c 0', fuente('Is', '0', 'c', ang(3 * RAIZ2, 30))]
    v = ac(spice, tmp_path, 'p1176', lineas, 1)
    assert s.problema_11_76()['P wattímetro [W]'] == aprox(lectura(v, 'b'))
    lineas = ['Vs a 0 dc 0 ac 120', 'R6 a m 6', 'L1 m b 4', 'Vw b c 0', 'C1 c 0 0.1', 'R15 c 0 15']
    v = ac(spice, tmp_path, 'p1177', lineas, 2)
    assert s.problema_11_77()['P wattímetro [W]'] == aprox(lectura(v, 'c'))
    assert lectura(v, 'c') == aprox(p_z(v, 'c', '0', 15))  # el capacitor no consume
    lineas = ['Vs a 0 dc 0 ac 20', 'R10 a b 10', 'Vw b c 0', 'R5 c d 5', 'L1 d e 1', 'R4 e 0 4', f'C1 e 0 {1 / 12!r}']
    v = ac(spice, tmp_path, 'p1178', lineas, 4)
    assert s.problema_11_78()['P wattímetro [W]'] == aprox(lectura(v, 'c'))
    lineas = ['Vs a 0 dc 0 ac 10', 'R40 a b 40', 'Vw b c 0', 'Vio c p 0', 'R20 p d 20', 'L1 c d 10m']
    lineas += ['F1 c 0 Vio 2', 'C1 d 0 500u']
    v = ac(spice, tmp_path, 'p1179', lineas, 100)
    assert s.problema_11_79()['P wattímetro [W]'] == aprox(lectura(v, 'c'))


def test_11_80_a_11_84_aritmetica():
    r = s.problema_11_80()
    z = 6.4 * np.exp(1j * math.acos(0.825))
    assert r['a) I rms [A]'] == aprox(abs(110 / z))
    assert r['b) P wattímetro [W]'] == aprox((110 * np.conj(110 / z)).real)
    assert s.problema_11_81()['I rms [A]'] * 120 * 0.92 == aprox(600)
    r = s.problema_11_82()
    p, q = 5e3 + 30e3 * 0.82, 30e3 * math.sin(math.acos(0.82))
    assert r['a) |S| [VA]'] == aprox(math.hypot(p, q)) and r['b) Q [VAR]'] == aprox(q)
    factor, total = fp_con_capacitor(complex(p, q), r['d) C [F]'], 240, W60)
    assert factor == aprox(0.9) and total.imag > 0
    assert r['c) Qc [VAR]'] == aprox(W60 * r['d) C [F]'] * 240**2)
    r = s.problema_11_83()
    t = np.arange(4096) * 2 * math.pi / 4096
    p_medida = np.mean(210 * np.cos(t + 60 * GRADOS) * 8 * np.cos(t + 25 * GRADOS))
    assert r['a) P [W]'] == aprox(p_medida) and r['b) |S| [VA]'] == aprox(210 * 8 / 2)
    assert r['d) fp'] == aprox(math.cos(35 * GRADOS)) and r['fp es'] == 'atrasado'
    r = s.problema_11_84()
    cargo_demanda = 2.4e6 / 1e3 * 30
    cargo_energia = 1200 * 1000 * 4 / 100
    assert r['a) costo anual [USD]'] == aprox(cargo_demanda + cargo_energia)
    assert r['b) tarifa única [USD/kWh]'] * 1200 * 1000 == aprox(r['a) costo anual [USD]'])


def test_11_85(spice, tmp_path):
    lineas = [f'V1 A 0 dc 0 ac {120 * RAIZ2!r}', f'V2 0 B dc 0 ac {120 * RAIZ2!r}', 'Rl A 0 10']
    lineas += ['Rh 0 h 10', 'Lh h B 15m', 'Re A B 30']
    v = ac(spice, tmp_path, 'p1185', lineas, W60)
    i1 = -i(v, 'V1') / RAIZ2
    i2 = i(v, 'V2') / RAIZ2
    r = s.problema_11_85()
    assert r['a) I1 rms [A]'] == aprox(i1) and r['a) I2 rms [A]'] == aprox(i2)
    assert r['a) In rms [A]'] == aprox(-(i1 + i2))
    total = -s_v(v, 'V1', 'A') - s_v(v, 'V2', '0', 'B')
    assert r['b) S [VA]'] == aprox(total)
    assert r['c) fp'] == aprox(total.real / abs(total))


# --- Problemas de mayor extensión ---


def test_11_86_optimizacion():
    """Con la antena fija, la impedancia interna que maximiza P es la que hallan Nelder-Mead sobre ZL = ZTh*."""
    omega = 2 * math.pi * 4.12e6
    antena = 75 + 1j * omega * 4e-6
    r = s.problema_11_86()
    carga, _ = optimo_libre(1.0, antena)  # el problema es simétrico: la interna óptima es la conjugada
    assert r['Zint [Ω]'] == pytest.approx(carga, rel=1e-5)
    assert 1 / (1j * omega * r['C equivalente [F]']) == aprox(r['Zint [Ω]'].imag * 1j)


def test_11_87_a_11_94_aritmetica():
    r = s.problema_11_87()
    x = math.sqrt(3e3**2 - r['R [Ω]'] ** 2)
    assert 50e-3 * r['R [Ω]'] == aprox(80) and r['fp'] == aprox(math.cos(math.atan2(x, r['R [Ω]'])))
    r = s.problema_11_88()
    t = np.arange(4096) * 2 * math.pi / 4096
    p = np.mean(110 * RAIZ2 * np.cos(t) * 2 * RAIZ2 * np.cos(t - 55 * GRADOS))
    assert r['a) P [W]'] == aprox(p) and r['b) |S| [VA]'] == aprox(220)
    r = s.problema_11_89()
    assert pq_muestreo(210, 210 / r['b) Z [Ω]']) == aprox(r['a) S [VA]'])
    assert abs(r['a) S [VA]']) == aprox(12e3) and r['a) S [VA]'].real == aprox(12e3 * 0.78)
    r = s.problema_11_90()
    p = 2300e3
    q = 2000e3 * math.tan(math.acos(0.85)) + 300e3 * math.tan(math.acos(0.8))
    assert abs(complex(p, q - r['Qc [VAR]'])) == aprox(2000e3 / 0.85)
    r = s.problema_11_91()
    s_motor = complex(2700, math.sqrt(3300**2 - 2700**2))
    assert fp_con_capacitor(s_motor, r['C [F]'], 220, W60)[0] == aprox(1.0)
    assert r['fp'] == aprox(2700 / 3300)
    r = s.problema_11_92()
    total = complex(80e3, 60e3 * math.sqrt(1 - 0.75**2) / 0.75 - 20e3)
    assert r['a) Q [VAR]'] == aprox(total.imag) and r['c) I [A]'] == aprox(abs(total) / 550)
    r = s.problema_11_93()
    p = 5 * 745.7 + 1200 + 1200 + 1600 * 0.6 / 0.8
    q = 5 * 745.7 * 0.6 / 0.8 - 1600
    assert r['a) P [W]'] == aprox(p) and r['a) Q [VAR]'] == aprox(q)
    assert r['b) fp'] == aprox(p / math.hypot(p, q))
    r = s.problema_11_94()
    q1, q2 = math.sqrt(1000**2 - 700**2), 700 / 0.95 * math.sqrt(1 - 0.95**2)
    assert r['a) capacitores [kVAR]'] == aprox(q1 - q2)
    assert r['a) costo capacitores [USD]'] == aprox(30 * (q1 - q2))
    assert r['b) ahorro [USD]'] == aprox(120 * (1000 - math.hypot(700, q2)))
    assert r['b) ahorro [USD]'] > r['a) costo capacitores [USD]']


def test_11_95_optimizacion_en_frecuencia(spice, tmp_path):
    def potencia(f):
        w = 2 * math.pi * f
        z = 14 + 1j * (w * 80e-3 - 1 / (w * 40e-9))
        return 4.6**2 * 4 / abs(z) ** 2

    optimo = minimize_scalar(lambda f: -potencia(f), bounds=(100, 20000), method='bounded', options={'xatol': 1e-8})
    r = s.problema_11_95()
    assert r['a) f [Hz]'] == pytest.approx(optimo.x, rel=1e-6)
    w = 2 * math.pi * r['a) f [Hz]']
    lineas = [f'Vs a 0 dc 0 ac {4.6 * RAIZ2!r}', 'R10 a b 10', 'C1 b c 40n', 'R4 c d 4', 'L1 d 0 80m']
    v = ac(spice, tmp_path, 'p1195', lineas, w)
    assert r['b) P [W]'] == aprox(p_z(v, 'c', '0', 4 + 1j * w * 80e-3)) == aprox(-optimo.fun)


def test_11_96_optimizacion():
    r = s.problema_11_96()
    carga, potencia = optimo_libre(146 * RAIZ2, 40 + 8j)
    assert r['a) ZL [Ω]'] == pytest.approx(carga, rel=1e-5)
    assert r['b) P [W]'] == aprox(potencia)
    assert 1 / (1j * 2 * math.pi * 300 * r['a) C [F]']) == aprox(-8j)


def test_11_97(spice, tmp_path):
    lineas = [f'Vs a 0 dc 0 ac {240 * RAIZ2!r}', 'R1 a m 0.1', 'L1 m b 1', 'R2 b n 100', 'L2 n c 20']
    lineas += ['R3 c k 0.1', 'L3 k 0 1']
    v = ac(spice, tmp_path, 'p1197', lineas, 1)
    assert s.problema_11_97()['P carga [W]'] == aprox(p_z(v, 'b', 'c', 100 + 20j))

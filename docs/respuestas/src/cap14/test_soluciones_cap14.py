"""Pruebas de las soluciones del capítulo 14: completitud, forma y una comprobación independiente de cada problema.

1. Funciones de transferencia de circuitos: cada circuito se vuelve a escribir a mano como netlist de ngspice y un
   análisis .ac con tres puntos (ω·0.5, ω·1.25 y ω·2, un barrido lineal que pasa exactamente por ellos) da la parte
   real y la imaginaria de la salida con `.meas ac … find vr(x)/vi(x) at=…`, que se comparan con H(jω) del módulo.
   Los circuitos simbólicos se prueban con valores numéricos elegidos aquí.
2. Resonancia y filtros: un barrido fino alrededor de la resonancia y `.meas ac` con `when vp(x)=0` (fase nula),
   `when vdb(x)=…` (media potencia o −3 dB) y `find … at=…` (valor en un punto). ngspice sólo mide tensiones de
   nodo a tierra: las corrientes se llevan a un nodo con una fuente H (transresistencia de 1 Ω) y las diferencias de
   tensión con una fuente E. El amplificador operacional ideal es una fuente E de ganancia 10⁸.
3. Diagramas de Bode: la forma estándar se compara con la función del enunciado, escrita aquí como expresión de
   Python; las esquinas y pendientes, con los ceros y polos de scipy.signal; |H| y la fase en las esquinas, con
   scipy.signal.freqs; y todas las funciones se simulan juntas en ngspice con el bloque s_xfer de XSPICE.
4. Escalamiento: el circuito escalado se simula a Kf·ω y se compara con el original a ω (las impedancias, por Km).
"""

import cmath
import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap14 as s
from scipy import signal
from scipy.optimize import minimize_scalar

FACTORES = (0.5, 1.25, 2.0)
OPAMP = '1e8'
MEDIA = 20 * math.log10(1 / math.sqrt(2))
# ngspice imprime las mediciones (.meas) con 7 cifras en la versión 44 y con 6 en la 47, y ninguna opción lo
# cambia: un nivel en dB medido con ngspice se compara con la tolerancia de 6 cifras.
DB_SPICE = {'rel': 5e-6, 'abs': 1e-5}


def aprox(x, rel=1e-5, abs=1e-12):
    """Tolerancia de las mediciones de ngspice (que imprimen 7 cifras) y de las comprobaciones numéricas."""
    return pytest.approx(x, rel=rel, abs=abs)


def correr(spice, tmp_path, nombre, lineas, analisis, medidas):
    """Corre una netlist con un análisis .ac y líneas .meas ac; devuelve {medida: valor}."""
    ruta = tmp_path / f'{nombre}.cir'
    texto = [nombre, '.options rshunt=1e15', *lineas, *medidas, analisis, '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    return spice(ruta)


def rejilla(frecuencias):
    """Barrido lineal que pasa por las frecuencias dadas (equiespaciadas), con un paso de un décimo de su
    separación y un punto más a cada lado: ngspice da «out of interval» al medir con at= justo en un extremo."""
    if len(frecuencias) == 1:
        return f'.ac lin 3 {frecuencias[0] * (1 - 1e-4)!r} {frecuencias[0] * (1 + 1e-4)!r}'
    separacion = frecuencias[1] - frecuencias[0]
    divisiones = max(10, math.ceil(2 * separacion / frecuencias[0]))
    paso = separacion / divisiones
    puntos = divisiones * (len(frecuencias) - 1) + 3
    return f'.ac lin {puntos} {frecuencias[0] - paso!r} {frecuencias[-1] + paso!r}'


def h_spice(spice, tmp_path, nombre, lineas, salida, omega, factores=FACTORES):
    """Salida compleja en omega·factores (equiespaciados): [(ω, valor)]."""
    frecuencias = [f * omega / (2 * math.pi) for f in factores]
    medidas = []
    for k, f in enumerate(frecuencias):
        medidas += [f'.meas ac re{k} find vr({salida}) at={f!r}', f'.meas ac im{k} find vi({salida}) at={f!r}']
    r = correr(spice, tmp_path, nombre, lineas, rejilla(frecuencias), medidas)
    return [(f * omega, complex(r[f're{k}'], r[f'im{k}'])) for k, f in enumerate(factores)]


def comparar(medidos, h, rel=1e-5):
    """Cada valor medido por ngspice contra la función h(ω) del módulo (o un Racional)."""
    for omega, valor in medidos:
        esperado = h.en(omega) if isinstance(h, s.Racional) else h(omega)
        assert abs(valor - esperado) <= rel * abs(esperado) + 1e-9, (omega, valor, esperado)


def barrido(spice, tmp_path, nombre, lineas, f1, f2, medidas, puntos=2001, escala='lin'):
    """Barrido de ca (lineal o por década) con mediciones."""
    analisis = f'.ac {escala} {puntos} {f1!r} {f2!r}'
    return correr(spice, tmp_path, nombre, lineas, analisis, medidas)


def resonancia(spice, tmp_path, nombre, lineas, salida, omega0, q, pico_db, fase=0.0):
    """ω de fase nula y de media potencia (respecto de pico_db) alrededor de omega0: (ω0, ω1, ω2, valor en ω0)."""
    f0 = omega0 / (2 * math.pi)
    ancho = min(0.9, 4 / q)
    medidas = [
        f'.meas ac f0 when vp({salida})={fase!r}',
        f'.meas ac f1 when vdb({salida})={pico_db + MEDIA!r} cross=1',
        f'.meas ac f2 when vdb({salida})={pico_db + MEDIA!r} cross=2',
        f'.meas ac pico find vdb({salida}) at={f0!r}',
    ]
    r = barrido(spice, tmp_path, nombre, lineas, f0 * (1 - ancho), f0 * (1 + ancho), medidas, puntos=2001)
    return 2 * math.pi * r['f0'], 2 * math.pi * r['f1'], 2 * math.pi * r['f2'], r['pico']


def fuente(nombre, a, b, valor=1):
    """Fuente independiente de ca con amplitud dada."""
    return f'{nombre} {a} {b} dc 0 ac {valor!r}'


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_14_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 105))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_14_{n}')()
    assert resultado['metodo']
    assert [c for c in resultado if c not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '*' not in clave
        valores = valor if isinstance(valor, list) else [valor]
        for x in valores:
            assert not isinstance(x, np.generic), (n, clave)
            if isinstance(x, (float, complex)):
                assert np.isfinite(x), (n, clave)
            if isinstance(x, str):
                assert x.count('$') % 2 == 0, (n, clave)
                assert clave in ('metodo', 'nota') or '|' not in x, (n, clave)
                assert not any(ord(c) < 32 for c in x), (n, clave)  # un «\f» sin escapar rompe KaTeX
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


# --- Herramientas exactas ---


def test_racional_y_red_contra_numpy():
    """La red exacta contra una resolución nodal directa con números complejos."""
    h = s.red_14_3().tension('b')
    for omega in (0.3, 1.0, 7.0):
        y = np.array([[1 / 2 + 0.3j * omega, -0.2j * omega], [-0.2j * omega, 0.2j * omega + 1 / 5]])
        va, vb = np.linalg.solve(y, [1 / 2, 0])
        assert h.en(omega) == aprox(vb, rel=1e-12)


def test_raices_multiples():
    p = s.producto([1, 2], [1, 2], [1, 2], [1, 3], [1, 1, 16])
    raices = sorted((round(r.real, 9), round(r.imag, 9), m) for r, m in p.raices())
    assert raices[0] == (-3, 0, 1)
    assert raices[1] == (-2, 0, 3)
    assert {(x, y) for x, y, _ in raices[2:]} == {
        (-0.5, round(math.sqrt(15.75), 9)),
        (-0.5, -round(math.sqrt(15.75), 9)),
    }


# --- Sección 14.2: función de transferencia ---


def test_14_1(spice, tmp_path):
    r, c = 1e3, 1e-6
    lineas = [fuente('V1', 'in', '0'), 'C1 in o 1u', 'R1 o 0 1k']
    comparar(h_spice(spice, tmp_path, 'p141', lineas, 'o', 1 / (r * c)), lambda w: s.h_14_1(w, r, c))
    assert abs(s.h_14_1(1e-9, r, c)) < 1e-9 and s.h_14_1(1e12, r, c) == aprox(1)


def test_14_2(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'R10 in a 10', 'R2 a b 2', 'C1 b 0 0.125', 'E1 out 0 a b 1']
    h = s.red_14_2().tension('a', 'b')
    assert s.problema_14_2()['H(s)'] == h.latex()
    comparar(h_spice(spice, tmp_path, 'p142', lineas, 'out', 1.0), h)
    comparar([(w, 2j * w / (12j * w + 8)) for w in (0.1, 1, 10)], h, rel=1e-12)


def test_14_3(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'R2 in a 2', 'C1 a 0 0.1', 'C2 a b 0.2', 'R5 b 0 5']
    h = s.red_14_3().tension('b')
    assert s.problema_14_3()['H(s)'] == h.latex()
    comparar(h_spice(spice, tmp_path, 'p143', lineas, 'b', 1.0), h)


def test_14_4(spice, tmp_path):
    r, ind, c = 2.0, 1.0, 0.5
    a = [fuente('V1', 'in', '0'), 'L1 in o 1', 'C1 o 0 0.5', 'R1 o 0 2']
    b = [fuente('V1', 'in', '0'), 'C1 in o 0.5', 'R1 o m 2', 'L1 m 0 1']
    comparar(h_spice(spice, tmp_path, 'p144a', a, 'o', 1.0), lambda w: s.h_14_4(w, r, ind, c, 'a'))
    comparar(h_spice(spice, tmp_path, 'p144b', b, 'o', 1.0), lambda w: s.h_14_4(w, r, ind, c, 'b'))


def test_14_5(spice, tmp_path):
    rs, r, ind, c = 1.0, 2.0, 1.0, 0.5
    a = [fuente('V1', 'in', '0'), 'Rs in o 1', 'R1 o 0 2', 'L1 o 0 1']
    b = [fuente('V1', 'in', '0'), 'L1 in o 1', 'R1 o 0 2', 'C1 o 0 0.5']
    comparar(h_spice(spice, tmp_path, 'p145a', a, 'o', 1.0), lambda w: s.h_14_5(1j * w, rs, r, ind, c, 'a'))
    comparar(h_spice(spice, tmp_path, 'p145b', b, 'o', 1.0), lambda w: s.h_14_5(1j * w, rs, r, ind, c, 'b'))


def test_14_6(spice, tmp_path):
    lineas = [
        fuente('I1', '0', 'a'),
        'R1 a 0 1',
        'L1 a b 1',
        'L2 b 0 1',
        'Vm b m 0',
        'Ro m 0 1',
        'H1 out 0 Vm 1',
    ]
    h = s.red_14_6().corriente('Ro')
    assert s.problema_14_6()['H(s)'] == h.latex()
    comparar(h_spice(spice, tmp_path, 'p146', lineas, 'out', 1.0), h)


# --- Sección 14.3: decibeles ---


def test_14_7():
    r = s.problema_14_7()
    modulos = [r[f'{parte}) |H|'] for parte in 'abc']
    assert [20 * math.log10(x) for x in modulos] == pytest.approx([0.05, -6.2, 104.7], rel=1e-12)


def test_14_8():
    r = s.problema_14_8()
    jw = 1j
    valores = [0.05, 125, 10 * jw / (2 + jw), (12 + 9 * jw) / ((1 + jw) * (2 + jw))]
    assert [r[f'{p}) HdB [dB]'] for p in 'abcd'] == pytest.approx([20 * np.log10(abs(h)) for h in valores])
    fases = [r[f'{p}) fase [°]'] for p in 'abcd']
    assert fases == pytest.approx([np.degrees(np.angle(h)) for h in valores], abs=1e-9)


# --- Sección 14.4: diagramas de Bode ---

# Las funciones del enunciado, tal como están escritas, con s = jω.
ENUNCIADOS = {
    9: lambda s_: 10 / ((1 + s_) * (10 + s_)),
    10: lambda s_: 50 / (s_ * (5 + s_)),
    11: lambda s_: (10 + s_) / (s_ * (2 + s_)),
    12: lambda s_: (s_ + 1) / (s_ * (s_ + 10)),
    13: lambda s_: (s_ + 1) / (s_**2 * (s_ + 10)),
    14: lambda s_: 50 * (s_ + 1) / (s_ * (s_**2 + 10 * s_ + 25)),
    15: lambda s_: 40 * (s_ + 1) / ((s_ + 2) * (s_ + 10)),
    16: lambda s_: 10 / (s_ * (s_**2 + s_ + 16)),
    17: lambda s_: s_ / ((s_ + 2) ** 2 * (s_ + 1)),
    19: lambda s_: 100 * s_ / ((s_ + 10) * (s_ + 20) * (s_ + 40)),
    20: lambda s_: 10 * s_ / ((s_ + 1) * (s_ + 5) ** 2 * (s_ + 40)),
    21: lambda s_: s_ * (s_ + 20) / ((s_ + 1) * (s_**2 + 60 * s_ + 400)),
}
COEFICIENTES = {
    9: ([10], [1, 11, 10]),
    10: ([50], [1, 5, 0]),
    11: ([1, 10], [1, 2, 0]),
    12: ([1, 1], [1, 10, 0]),
    13: ([1, 1], [1, 10, 0, 0]),
    14: ([50, 50], [1, 10, 25, 0]),
    15: ([40, 40], [1, 12, 20]),
    16: ([10], [1, 1, 16, 0]),
    17: ([1, 0], [1, 5, 8, 4]),
    19: ([100, 0], [1, 70, 1400, 8000]),
    20: ([10, 0], [1, 51, 475, 1425, 1000]),
    21: ([1, 20, 0], [1, 61, 460, 400]),
}


def vuelta(grados):
    """Un ángulo llevado a (−180°, 180°], para comparar fases que pueden diferir en vueltas enteras."""
    return float(grados) - 360 * round(float(grados) / 360)


def pendientes_scipy(num, den):
    """Pendientes de la asíntota a partir de los ceros y polos de scipy (cada raíz cuenta ±20 dB/década)."""
    ceros, polos, _ = signal.tf2zpk(num, den)
    raices = [(abs(z), 20) for z in ceros] + [(abs(p), -20) for p in polos]
    inicial = sum(p for r, p in raices if r < 1e-9)
    esquinas = sorted({round(r, 6) for r, _ in raices if r >= 1e-9})
    resultado = [inicial]
    for w in esquinas:
        resultado.append(resultado[-1] + sum(p for r, p in raices if abs(round(r, 6) - w) < 1e-6))
    return esquinas, resultado


@pytest.mark.parametrize('n', sorted(ENUNCIADOS))
def test_bode_14_9_a_14_21(n):
    r = getattr(s, f'problema_14_{n}')()
    num, den = COEFICIENTES[n]
    h = s.h_de(num, den)
    forma = s.Bode.de(h)
    assert r['forma estándar'] == forma.latex()
    for omega in (0.07, 0.9, 3.3, 47.0, 300.0):
        assert forma(omega) == aprox(ENUNCIADOS[n](1j * omega), rel=1e-9)
        assert h.en(omega) == aprox(ENUNCIADOS[n](1j * omega), rel=1e-12)
    esquinas, pendientes = pendientes_scipy(num, den)
    # Un par complejo cuenta una sola esquina, con ±40 dB/década.
    assert r['esquinas [rad/s]'] == pytest.approx(esquinas, rel=1e-6)
    assert r['pendientes de la asíntota [dB/década]'] == pendientes
    _, valores = signal.freqs(num, den, worN=esquinas)
    assert r['|H| en las esquinas [dB]'] == pytest.approx(20 * np.log10(np.abs(valores)), rel=1e-6, abs=1e-9)
    for fase, valor in zip(r['fase en las esquinas [°]'], valores, strict=True):
        assert vuelta(fase - np.degrees(np.angle(valor))) == pytest.approx(0, abs=1e-5)
    # Las pendientes extremas, medidas sobre la curva exacta lejos de las esquinas.
    for omega, pendiente in ((esquinas[0] / 1e4, pendientes[0]), (esquinas[-1] * 1e4, pendientes[-1])):
        medida = 20 * math.log10(abs(ENUNCIADOS[n](10j * omega) / ENUNCIADOS[n](1j * omega)))
        assert medida == pytest.approx(pendiente, abs=0.01)
    # Las fases límite, sobre la curva exacta, con la fase continua desde la de ω → 0.
    baja, alta = r['fase en ω → 0 y en ω → ∞ [°]']
    assert forma.fase(esquinas[0] / 1e6) == pytest.approx(baja, abs=0.01)
    assert forma.fase(esquinas[-1] * 1e6) == pytest.approx(alta, abs=0.01)
    assert vuelta(alta - np.degrees(np.angle(ENUNCIADOS[n](1j * esquinas[-1] * 1e6)))) == pytest.approx(0, abs=0.01)
    assert vuelta(baja - np.degrees(np.angle(ENUNCIADOS[n](1j * esquinas[0] / 1e6)))) == pytest.approx(0, abs=0.01)


def test_bode_en_ngspice(spice, tmp_path):
    """Todas las funciones de la sección 14.4 a la vez, con el bloque s_xfer de XSPICE."""
    lineas = [fuente('V1', 'in', '0')]
    for n, (num, den) in [*COEFICIENTES.items(), (18, ([7, 1, 4], [1, 8, 14, 5]))]:
        lineas += [
            f'a{n} in o{n} f{n}',
            f'.model f{n} s_xfer(num_coeff=[{" ".join(map(str, num))}] den_coeff=[{" ".join(map(str, den))}])',
            f'R{n} o{n} 0 1',
        ]
    frecuencias = [f / (2 * math.pi) for f in FACTORES]
    medidas = []
    for n in [*COEFICIENTES, 18]:
        for k, f in enumerate(frecuencias):
            medidas += [f'.meas ac r{n}x{k} find vr(o{n}) at={f!r}', f'.meas ac i{n}x{k} find vi(o{n}) at={f!r}']
    r = correr(spice, tmp_path, 'bode', lineas, f'.ac lin 3 {frecuencias[0]!r} {frecuencias[-1]!r}', medidas)
    for n in [*COEFICIENTES, 18]:
        num, den = COEFICIENTES.get(n, ([7, 1, 4], [1, 8, 14, 5]))
        for k, omega in enumerate(FACTORES):
            assert complex(r[f'r{n}x{k}'], r[f'i{n}x{k}']) == aprox(s.h_de(num, den).en(omega))


def test_14_18():
    r = s.problema_14_18()
    h = lambda w: (7 * (1j * w) ** 2 + 1j * w + 4) / ((1j * w) ** 3 + 8 * (1j * w) ** 2 + 14j * w + 5)  # noqa: E731
    assert r['H(0)'] == pytest.approx(0.8)
    assert r['|H| [dB]'] == pytest.approx([20 * math.log10(abs(h(w))) for w in r['ω [rad/s]']])
    assert r['fase [°]'] == pytest.approx([math.degrees(cmath.phase(h(w))) for w in r['ω [rad/s]']])
    minimo = minimize_scalar(lambda w: abs(h(w)), bounds=(0.5, 1.0), method='bounded', options={'xatol': 1e-9})
    assert r['ω del mínimo de |H| [rad/s]'] == pytest.approx(minimo.x, rel=1e-4)
    assert r['|H| mínimo [dB]'] == pytest.approx(20 * math.log10(minimo.fun), abs=1e-6)


def asintota(puntos, omega):
    """Recta por tramos en escala logarítmica que pasa por los puntos (ω, dB) leídos de una figura."""
    x = [math.log10(w) for w, _ in puntos]
    return float(np.interp(math.log10(omega), x, [d for _, d in puntos]))


def test_14_22():
    b = s.bode_14_22()
    assert s.problema_14_22()['H(ω)'] == b.latex()
    figura = [(0.01, 20), (2, 20), (20, 40), (100, 40), (1e4, 0)]
    for omega in (0.05, 1, 2, 6.3, 20, 45, 100, 700, 1e4):
        assert b.asintota_db(omega) == pytest.approx(asintota(figura, omega), abs=1e-9)
    assert 20 * math.log10(abs(b(1e-4))) == pytest.approx(20, abs=1e-6)


def test_14_23():
    b = s.bode_14_23()
    assert s.problema_14_23()['H(ω)'] == b.latex()
    figura = [(0.01, -40), (1, 0), (10, 0), (100, -40)]
    for omega in (0.01, 0.1, 0.5, 1, 3, 10, 30, 100):
        assert b.asintota_db(omega) == pytest.approx(asintota(figura, omega), abs=1e-9)


def test_14_24():
    b = s.bode_14_24()
    assert s.problema_14_24()['H(s)'] == b.latex('s')
    # Con los rótulos: −20 dB/década entre 50 y 500 y después de 2122.
    figura = [(1, 40), (50, 40), (500, 20), (2122, 20), (21220, 0)]
    for omega in (1, 50, 158, 500, 1000, 2122, 21220):
        assert b.asintota_db(omega) == pytest.approx(asintota(figura, omega), abs=1e-9)
    # La otra lectura respeta los niveles de la figura: 40 dB en 50 y 0 dB entre 500 y 2122.
    otra = s.bode_14_24('niveles')
    for omega, nivel in ((10, 40), (50, 40), (500, 0), (1000, 0), (2122, 0), (21220, -20)):
        assert otra.asintota_db(omega) == pytest.approx(nivel, abs=1e-9)


# --- Resonancia: valores exactos en ω0, ω1 y ω2 ---


def puntos(spice, tmp_path, nombre, lineas, salida, omegas):
    """dB y fase (en grados) de la salida en una o dos pulsaciones, que son los puntos exactos del barrido."""
    fs = [w / (2 * math.pi) for w in omegas]
    medidas = []
    for k, f in enumerate(fs):
        medidas += [f'.meas ac db{k} find vdb({salida}) at={f!r}', f'.meas ac fa{k} find vp({salida}) at={f!r}']
    r = correr(spice, tmp_path, nombre, lineas, rejilla(fs), medidas)
    return [(r[f'db{k}'], math.degrees(r[f'fa{k}'])) for k in range(len(fs))]


def mitad(omega0, b):
    """Frecuencias de media potencia de un resonante de segundo orden: ∓B/2 + √(ω0² + (B/2)²)."""
    raiz = math.sqrt(omega0**2 + b**2 / 4)
    return raiz - b / 2, raiz + b / 2


def resonante(spice, tmp_path, nombre, lineas, salida, omega0, b, pico_db, fase0=0.0):
    """En ω0 la salida tiene la fase de la resonancia y el valor de pico; en ω1 y ω2, 3.0103 dB menos y ±45°."""
    ((db0, fase),) = puntos(spice, tmp_path, nombre + 'a', lineas, salida, [omega0])
    assert db0 == pytest.approx(pico_db, **DB_SPICE)
    assert vuelta(fase - fase0) == pytest.approx(0, abs=1e-4)
    (d1, f1), (d2, f2) = puntos(spice, tmp_path, nombre + 'b', lineas, salida, mitad(omega0, b))
    assert [d1, d2] == pytest.approx([pico_db + MEDIA] * 2, abs=1e-4)
    assert [vuelta(f1 - fase0), vuelta(f2 - fase0)] == pytest.approx([45, -45], abs=1e-3)


def test_14_25(spice, tmp_path):
    r = s.problema_14_25()
    omega0 = r['ω0 [rad/s]']
    f = omega0 / (2 * math.pi) / 4
    lineas = [fuente('V1', 'in', '0'), 'Vm in a 0', 'R1 a b 2k', 'L1 b c 40m', 'C1 c 0 1u', 'H1 i 0 Vm 1']
    medidas = []
    for k, m in enumerate((1, 2, 4, 8, 16)):
        medidas += [f'.meas ac re{k} find vr(i) at={m * f!r}', f'.meas ac im{k} find vi(i) at={m * f!r}']
    m = correr(spice, tmp_path, 'p1425', lineas, rejilla([k * f for k in range(1, 17)]), medidas)
    for k, z in enumerate(r['Z en ω0/4, ω0/2, ω0, 2ω0, 4ω0 [Ω]']):
        assert 1 / complex(m[f're{k}'], m[f'im{k}']) == aprox(z)


def test_14_26(spice, tmp_path):
    r = s.problema_14_26()
    lineas = [fuente('V1', 'in', '0'), 'R1 in a 3', 'L1 a b 0.1', 'C1 b c 50p', 'R2 c 0 6']
    resonante(spice, tmp_path, 'p1426', lineas, 'c', r['ω0 [rad/s]'], r['B [rad/s]'], 20 * math.log10(6 / 9))
    assert r['Q'] == pytest.approx(r['ω0 [rad/s]'] / r['B [rad/s]'])


@pytest.mark.parametrize('n, omega0, b', [(27, 40, 10), (28, 1000, 20)])
def test_14_27_y_14_28(spice, tmp_path, n, omega0, b):
    r = getattr(s, f'problema_14_{n}')()
    resistencia = r.get('R [Ω]', 10)
    lineas = [fuente('V1', 'in', '0'), f'L1 in a {r["L [H]"]!r}', f'C1 a b {r["C [F]"]!r}', f'R1 b 0 {resistencia!r}']
    resonante(spice, tmp_path, f'p14{n}', lineas, 'b', omega0, b, 0.0)
    assert r['Q'] == pytest.approx(omega0 / b)


def test_14_29(spice, tmp_path):
    r = s.problema_14_29()
    lineas = [fuente('V1', 'in', '0'), 'R1 in a 12k', 'R2 a 0 45k', 'C1 a 0 1u', 'L1 a 0 60m']
    resonante(spice, tmp_path, 'p1429', lineas, 'a', r['ω0 [rad/s]'], r['B [rad/s]'], 20 * math.log10(45 / 57))
    assert r['Q'] == pytest.approx(r['ω0 [rad/s]'] / r['B [rad/s]'])


def test_14_30(spice, tmp_path):
    r = s.problema_14_30()
    omega0 = 2 * math.pi * 15e3
    lineas = [fuente('V1', 'in', '0', 120), 'L1 in a 10m', f'C1 a b {r["C [F]"]!r}', 'R1 b 0 20']
    # En resonancia toda la tensión cae en la resistencia de la bobina: I = V(b)/20 Ω.
    pico = 20 * math.log10(r['I [A eficaces]'] * 20)
    resonante(spice, tmp_path, 'p1430', lineas, 'b', omega0, omega0 / r['Q'], pico)


def paralelo_spice(r, ind, c):
    """RLC en paralelo alimentado con 1 A: la tensión es la impedancia."""
    return [fuente('I1', '0', 'a'), f'R1 a 0 {r!r}', f'L1 a 0 {ind!r}', f'C1 a 0 {c!r}']


def test_14_31(spice, tmp_path):
    r = s.problema_14_31()
    lineas = paralelo_spice(10, r['L [H]'], r['C [F]'])
    resonante(spice, tmp_path, 'p1431', lineas, 'a', 10, r['B [rad/s]'], 20.0)
    assert 10 / r['B [rad/s]'] == pytest.approx(20)


@pytest.mark.parametrize('n, valores', [(32, (60, 1e-3, 50e-6)), (35, (5e3, 8e-3, 60e-6))])
def test_14_32_y_14_35(spice, tmp_path, n, valores):
    r = getattr(s, f'problema_14_{n}')()
    lineas = paralelo_spice(*valores)
    resonante(spice, tmp_path, f'p14{n}', lineas, 'a', r['ω0 [rad/s]'], r['B [rad/s]'], 20 * math.log10(valores[0]))
    assert r['Q'] == pytest.approx(r['ω0 [rad/s]'] / r['B [rad/s]'])


def test_14_33(spice, tmp_path):
    r = s.problema_14_33()
    omega0, q = 6e6, 120
    c = q / omega0
    lineas = paralelo_spice(1, 1 / (omega0**2 * c), c)
    (d1, _), (d2, _) = puntos(spice, tmp_path, 'p1433', lineas, 'a', [r['ω1 [rad/s]'], r['ω2 [rad/s]']])
    assert [d1, d2] == pytest.approx([MEDIA, MEDIA], abs=1e-4)
    assert r['ω2 [rad/s]'] - r['ω1 [rad/s]'] == pytest.approx(r['B [rad/s]'])


def test_14_34(spice, tmp_path):
    r = s.problema_14_34()
    omega0 = 2 * math.pi * 5.6e6
    lineas = paralelo_spice(40e3, r['L [H]'], r['C [F]'])
    resonante(spice, tmp_path, 'p1434', lineas, 'a', omega0, omega0 / 80, 20 * math.log10(40e3))


def test_14_36(spice, tmp_path):
    r = s.problema_14_36()
    lineas = paralelo_spice(r['R [Ω]'], r['L [H]'], r['C [F]'])
    resonante(spice, tmp_path, 'p1436', lineas, 'a', 2e5, r['B [rad/s]'], -20 * math.log10(25e-3))
    assert (r['ω1 [rad/s]'], r['ω2 [rad/s]']) == pytest.approx(mitad(2e5, 2e5 / 80))


def test_14_37(spice, tmp_path):
    r = s.problema_14_37()
    f = r['ω0 [rad/s]'] / (2 * math.pi) / 4
    medidas = []
    for k, m in enumerate((1, 2, 4, 8, 16)):
        medidas += [f'.meas ac re{k} find vr(a) at={m * f!r}', f'.meas ac im{k} find vi(a) at={m * f!r}']
    m = correr(
        spice, tmp_path, 'p1437', paralelo_spice(2e3, 0.04, 1e-6), rejilla([k * f for k in range(1, 17)]), medidas
    )
    for k, z in enumerate(r['Z en ω0/4, ω0/2, ω0, 2ω0, 4ω0 [Ω]']):
        assert complex(m[f're{k}'], m[f'im{k}']) == aprox(z)


def test_14_38(spice, tmp_path):
    omega0 = s.omega_14_38(1, 4, 1)
    lineas = [fuente('I1', '0', 'a'), 'L1 a 0 4', 'C1 a b 1', 'R1 b 0 1']
    ((_, fase),) = puntos(spice, tmp_path, 'p1438', lineas, 'a', [omega0])
    assert fase == pytest.approx(0, abs=1e-4)
    assert omega0 == pytest.approx(1 / math.sqrt(3))


def test_14_39(spice, tmp_path):
    r = s.problema_14_39()
    lineas = [fuente('I1', '0', 'a'), 'L1 a x 40m', 'R1 x 0 50', 'C1 a 0 1u']
    ((db0, fase),) = puntos(spice, tmp_path, 'p1439', lineas, 'a', [r['ω0 [rad/s]']])
    assert fase == pytest.approx(0, abs=1e-4)
    assert db0 == pytest.approx(20 * math.log10(r['Z(ω0) [Ω]']), **DB_SPICE)


def test_14_40(spice, tmp_path):
    r = s.problema_14_40()
    lineas = paralelo_spice(2e3, r['L [H]'], r['C [F]'])
    (d1, _), (d2, _) = puntos(spice, tmp_path, 'p1440', lineas, 'a', [2 * math.pi * 86e3, 2 * math.pi * 90e3])
    assert [d1, d2] == pytest.approx([20 * math.log10(2e3) + MEDIA] * 2, abs=1e-4)
    ((_, fase),) = puntos(spice, tmp_path, 'p1440b', lineas, 'a', [2 * math.pi * r['f0 [Hz]']])
    assert fase == pytest.approx(0, abs=1e-4)
    assert r['Q'] == pytest.approx(2 * math.pi * r['f0 [Hz]'] / r['B [rad/s]'])


def test_14_41(spice, tmp_path):
    r = s.problema_14_41()
    lineas = [fuente('I1', '0', 'a'), 'C1 a 0 20u', 'R1 a 0 25k', 'L1 a b 5m', 'L2 b 0 10m']
    resonante(spice, tmp_path, 'p1441', lineas, 'a', r['ω0 [rad/s]'], r['B [rad/s]'], 20 * math.log10(25e3))
    # b) Con el capacitor agregado en serie, el ancho de banda se duplica (y ω0 sube en √2).
    otra = [fuente('I1', '0', 'a'), 'C1 a x 20u', f'C2 x 0 {r["b) C en serie [F]"]!r}', 'R1 a 0 25k', 'L1 a b 5m']
    otra.append('L2 b 0 10m')
    resonante(
        spice, tmp_path, 'p1441b', otra, 'a', r['ω0 [rad/s]'] * math.sqrt(2), 2 * r['B [rad/s]'], 20 * math.log10(25e3)
    )


def test_14_42(spice, tmp_path):
    r = s.problema_14_42()
    a = [fuente('V1', 'in', '0'), 'R1 in x 2', 'L1 x y 1', 'C1 y z 0.4', 'R2 z 0 6']
    resonante(spice, tmp_path, 'p1442a', a, 'z', r['a) ω0 [rad/s]'], r['a) B [rad/s]'], 20 * math.log10(6 / 8))
    b = [fuente('I1', '0', 'a'), 'L1 a 0 20m', 'R1 a 0 2k', 'C1 a x 3u', 'C2 x 0 6u']
    resonante(spice, tmp_path, 'p1442b', b, 'a', r['b) ω0 [rad/s]'], r['b) B [rad/s]'], 20 * math.log10(2e3))
    assert r['a) Q'] == pytest.approx(r['a) ω0 [rad/s]'] / r['a) B [rad/s]'])
    assert r['b) Q'] == pytest.approx(r['b) ω0 [rad/s]'] / r['b) B [rad/s]'])


def test_14_43(spice, tmp_path):
    a = [fuente('I1', '0', 'a'), 'C1 a 0 1', 'L1 a b 4', 'R1 b 0 1']
    ((_, fase),) = puntos(spice, tmp_path, 'p1443a', a, 'a', [s.omega_14_43(1, 4, 1, 'a')])
    assert fase == pytest.approx(0, abs=1e-4)
    b = [fuente('I1', '0', 'a'), 'R1 a 0 1', 'C1 a b 2', 'L1 b 0 0.5']
    ((db0, _),) = puntos(spice, tmp_path, 'p1443b', b, 'a', [s.omega_14_43(1, 0.5, 2, 'b')])
    assert db0 < -100  # la rama LC en serie cortocircuita la entrada


def test_14_44(spice, tmp_path):
    r = s.problema_14_44()
    lineas = [fuente('I1', '0', 'a'), 'R1 a 0 1', 'L1 a 0 20m', 'C1 a b 9u', 'R2 b 0 0.1']
    ((db0, fase),) = puntos(spice, tmp_path, 'p1444', lineas, 'a', [r['ω0 [rad/s]']])
    assert fase == pytest.approx(0, abs=1e-4)
    assert db0 == pytest.approx(20 * math.log10(r['Zen(ω0) [Ω]']), abs=1e-6)


def test_14_45(spice, tmp_path):
    r = s.problema_14_45()
    lineas = [fuente('V1', 'in', '0'), 'R1 in a 30k', 'C1 a 0 50u', 'L1 a 0 10m', 'R2 a 0 50k']
    resonante(spice, tmp_path, 'p1445', lineas, 'a', r['ω0 [rad/s]'], r['B [rad/s]'], 20 * math.log10(50 / 80))
    assert r['Q'] == pytest.approx(r['ω0 [rad/s]'] / r['B [rad/s]'])


LINEAS_14_46 = [fuente('I1', '0', 'a'), 'R1 a 0 1', 'L1 a 0 1', 'R2 a b 1', 'C1 b 0 1', 'R3 b 0 1']


def test_14_46(spice, tmp_path):
    h = s.red_14_46().tension('b')
    assert s.problema_14_46()['H(s)'] == h.latex()
    comparar(h_spice(spice, tmp_path, 'p1446', LINEAS_14_46, 'b', 1.0), h)
    assert s.problema_14_46()['|H(j1)|'] == pytest.approx(abs(0.5j / (1 + 1j) ** 2))


# --- Sección 14.7: filtros pasivos ---


def corte(spice, tmp_path, nombre, lineas, salida, omega_c, nivel_db=0.0):
    """En ωc la salida está 3.0103 dB por debajo de nivel_db; lo confirman el valor en ωc y un `when vdb`."""
    f = omega_c / (2 * math.pi)
    medidas = [
        f'.meas ac dbc find vdb({salida}) at={f!r}',
        f'.meas ac fc when vdb({salida})={nivel_db + MEDIA!r}',
    ]
    # Cuatro puntos muy juntos que no incluyen a fc: si el nivel cae justo en un punto, `when` no ve el cruce;
    # el valor en fc se interpola entre puntos separados 10⁻⁴·fc, con un error despreciable.
    analisis = f'.ac lin 4 {f * (1 - 1.5e-4)!r} {f * (1 + 1.5e-4)!r}'
    r = correr(spice, tmp_path, nombre, lineas, analisis, medidas)
    assert r['dbc'] == pytest.approx(nivel_db + MEDIA, **DB_SPICE)
    assert r['fc'] == pytest.approx(f, rel=2e-5)


def test_14_47(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'L1 in o 2m', 'R1 o 0 10k']
    corte(spice, tmp_path, 'p1447', lineas, 'o', 2 * math.pi * s.problema_14_47()['fc [Hz]'])


def test_14_48(spice, tmp_path):
    r = s.problema_14_48()
    lineas = [fuente('V1', 'in', '0'), 'L1 in a 1', 'R1 a 0 0.25', 'C1 a 0 1']
    comparar(h_spice(spice, tmp_path, 'p1448', lineas, 'a', 0.3), s.red_14_48().tension('a'))
    corte(spice, tmp_path, 'p1448c', lineas, 'a', r['ωc [rad/s]'])
    assert (r['H(0)'], r['H(∞)']) == (1.0, 0.0)


def test_14_49(spice, tmp_path):
    r = s.problema_14_49()
    lineas = [
        fuente('V1', 'in', '0'),
        'a1 in o filtro',
        '.model filtro s_xfer(num_coeff=[4] den_coeff=[10 2])',
        'R1 o 0 1',
    ]
    corte(spice, tmp_path, 'p1449', lineas, 'o', r['ωc [rad/s]'], 20 * math.log10(2))
    ((db2, fase2),) = puntos(spice, tmp_path, 'p1449b', lineas, 'o', [2.0])
    assert db2 == pytest.approx(r['HdB en ω = 2 [dB]'], **DB_SPICE)
    assert fase2 == pytest.approx(r['fase en ω = 2 [°]'], abs=2e-4)  # ngspice da la fase con 7 cifras, en radianes


def test_14_50(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'R1 in o 200', 'L1 o 0 0.1']
    corte(spice, tmp_path, 'p1450', lineas, 'o', 2 * math.pi * s.problema_14_50()['fc [Hz]'])


def test_14_51_y_14_52(spice, tmp_path):
    r51, r52 = s.problema_14_51()['R [Ω]'], s.problema_14_52()['R [Ω]']
    corte(
        spice, tmp_path, 'p1451', [fuente('V1', 'in', '0'), 'L1 in o 40m', f'R1 o 0 {r51!r}'], 'o', 2 * math.pi * 5e3
    )
    corte(
        spice, tmp_path, 'p1452', [fuente('V1', 'in', '0'), f'R1 in o {r52!r}', 'L1 o 0 40m'], 'o', 2 * math.pi * 1e5
    )


def test_14_53(spice, tmp_path):
    r = s.problema_14_53()
    lineas = [fuente('V1', 'in', '0'), f'L1 in a {r["L [H]"]!r}', 'C1 a b 80p', f'R1 b 0 {r["R [Ω]"]!r}']
    (d1, f1), (d2, f2) = puntos(spice, tmp_path, 'p1453', lineas, 'b', [2 * math.pi * 10e3, 2 * math.pi * 11e3])
    assert [d1, d2] == pytest.approx([MEDIA, MEDIA], abs=1e-4)
    assert [f1, f2] == pytest.approx([45, -45], abs=1e-3)
    assert r['Q'] == pytest.approx(math.sqrt(10e3 * 11e3) / 1e3)


def rechazo(spice, tmp_path, nombre, lineas, salida, omega0, b, nivel_db=0.0):
    """Rechazabanda: nulo en ω0 y 3.0103 dB por debajo del nivel de paso en ω1 y ω2."""
    ((db0, _),) = puntos(spice, tmp_path, nombre + 'a', lineas, salida, [omega0])
    assert db0 < nivel_db - 100
    (d1, _), (d2, _) = puntos(spice, tmp_path, nombre + 'b', lineas, salida, mitad(omega0, b))
    assert [d1, d2] == pytest.approx([nivel_db + MEDIA] * 2, abs=1e-4)


def test_14_54(spice, tmp_path):
    r = s.problema_14_54()
    lineas = [fuente('V1', 'in', '0'), f'R1 in a {r["R [Ω]"]!r}', f'L1 a b {r["L [H]"]!r}', f'C1 b 0 {r["C [F]"]!r}']
    rechazo(spice, tmp_path, 'p1454', lineas, 'a', 10, 10 / 20)


def test_14_55(spice, tmp_path):
    r = s.problema_14_55()
    lineas = [fuente('V1', 'in', '0'), 'L1 in a 25m', 'C1 a b 0.4u', 'R1 b 0 10']
    (d1, _), (d2, _) = puntos(spice, tmp_path, 'p1455', lineas, 'b', [r['ω1 [rad/s]'], r['ω2 [rad/s]']])
    assert [d1, d2] == pytest.approx([MEDIA, MEDIA], abs=1e-4)
    assert (r['f1 [Hz]'], r['f2 [Hz]']) == pytest.approx(
        (r['ω1 [rad/s]'] / (2 * math.pi), r['ω2 [rad/s]'] / (2 * math.pi))
    )
    assert r['Q'] == pytest.approx(1e4 / (r['ω2 [rad/s]'] - r['ω1 [rad/s]']))


def test_14_56(spice, tmp_path):
    b, omega0_2 = 2.0, 2.0  # R = 2 Ω, L = 1 H, C = 0.5 F
    pasa = [fuente('V1', 'in', '0'), 'L1 in a 1', 'C1 a b 0.5', 'R1 b 0 2']
    rechaza = [fuente('V1', 'in', '0'), 'R1 in a 2', 'L1 a b 1', 'C1 b 0 0.5']
    comparar(
        h_spice(spice, tmp_path, 'p1456a', pasa, 'b', 1.0), lambda w: 1j * w * b / (-(w**2) + 1j * w * b + omega0_2)
    )
    comparar(
        h_spice(spice, tmp_path, 'p1456b', rechaza, 'a', 1.0),
        lambda w: (-(w**2) + omega0_2) / (-(w**2) + 1j * w * b + omega0_2),
    )


def test_14_57(spice, tmp_path):
    r = s.problema_14_57()
    a = [fuente('V1', 'in', '0'), 'R1 in a 1', 'C1 a 0 1', 'C2 a b 1', 'R2 b 0 1']
    b = [fuente('V1', 'in', '0'), 'L1 in a 1', 'R1 a 0 1', 'R2 a b 1', 'L2 b 0 1']
    for caso, lineas in (('a', a), ('b', b)):
        comparar(h_spice(spice, tmp_path, f'p1457{caso}', lineas, 'b', 1.0), s.red_14_57(caso).tension('b'))
        resonante(
            spice,
            tmp_path,
            f'p1457{caso}r',
            lineas,
            'b',
            r[f'{caso}) ω0 [rad/s]'],
            r[f'{caso}) B [rad/s]'],
            20 * math.log10(r['H máximo']),
        )


def test_14_58(spice, tmp_path):
    r = s.problema_14_58()
    lineas = [fuente('V1', 'in', '0'), 'R1 in a 2k', 'L1 a b 0.1', 'C1 b 0 40p']
    rechazo(spice, tmp_path, 'p1458', lineas, 'a', r['ω0 [rad/s]'], r['ω2 [rad/s]'] - r['ω1 [rad/s]'])
    assert r['Q'] == pytest.approx(r['ω0 [rad/s]'] / (r['ω2 [rad/s]'] - r['ω1 [rad/s]']))


def test_14_59(spice, tmp_path):
    r = s.problema_14_59()
    lineas = [fuente('V1', 'in', '0'), 'R6 in a 6', 'R4 a 0 4', 'C1 a b 4u', 'L1 b 0 1m']
    comparar(h_spice(spice, tmp_path, 'p1459', lineas, 'a', r['ω0 [rad/s]']), s.red_14_59().tension('a'))
    rechazo(spice, tmp_path, 'p1459r', lineas, 'a', r['ω0 [rad/s]'], r['B [rad/s]'], 20 * math.log10(0.4))


# --- Sección 14.8: filtros activos ---


def amp(nombre, mas, menos, salida):
    """Amplificador operacional ideal como fuente E de ganancia muy alta."""
    return f'{nombre} {salida} 0 {mas} {menos} {OPAMP}'


def test_14_60():
    h = lambda w: 10j * w / (1j * w + 50)  # noqa: E731
    assert abs(h(1e9)) == pytest.approx(10)
    assert abs(h(50)) == pytest.approx(10 / math.sqrt(2))


def test_14_61(spice, tmp_path):
    a = [fuente('V1', 'in', '0'), 'R1 in p 1k', 'C1 p 0 1u', amp('E1', 'p', 'o', 'o')]
    b = [fuente('V1', 'in', '0'), 'C1 in p 1u', 'R1 p 0 1k', amp('E1', 'p', 'o', 'o')]
    comparar(h_spice(spice, tmp_path, 'p1461a', a, 'o', 1e3), lambda w: 1 / (1 + 1j * w * 1e-3))
    comparar(h_spice(spice, tmp_path, 'p1461b', b, 'o', 1e3), lambda w: 1j * w * 1e-3 / (1 + 1j * w * 1e-3))


def test_14_62(spice, tmp_path):
    c = 1 / (2 * math.pi * 1e3 * 1e3)
    lineas = [fuente('V1', 'in', '0', 0.12), f'C1 in p {c!r}', 'R1 p 0 1k', amp('E1', 'p', 'o', 'o')]
    frecuencias = s.FRECUENCIAS_14_62
    medidas = [f'.meas ac v{k} find vm(o) at={f!r}' for k, f in enumerate(frecuencias)]
    r = correr(spice, tmp_path, 'p1462', lineas, rejilla([200.0 * k for k in range(1, 51)]), medidas)
    assert [r[f'v{k}'] for k in range(3)] == pytest.approx(
        s.problema_14_62()['Vo en 200 Hz, 2 kHz y 10 kHz [V]'], rel=1e-5
    )


def test_14_63(spice, tmp_path):
    r = s.problema_14_63()
    lineas = [
        fuente('V1', 'in', '0'),
        f'C1 in x {r["C [F]"]!r}',
        f'R1 x n {r["Ri [Ω]"]!r}',
        f'R2 n o {r["Rf [Ω]"]!r}',
        amp('E1', '0', 'n', 'o'),
    ]
    comparar(h_spice(spice, tmp_path, 'p1463', lineas, 'o', 10.0), lambda w: -100j * w / (1j * w + 10))


def test_14_64(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'Ri in x 1k', 'Ci x n 1u', 'Rf n o 10k', 'Cf n o 10n', amp('E1', '0', 'n', 'o')]
    comparar(h_spice(spice, tmp_path, 'p1464', lineas, 'o', 3e3), lambda w: s.h_14_64(1j * w, 1e3, 1e-6, 1e4, 1e-8))
    assert abs(s.h_14_64(1e-9j, 1e3, 1e-6, 1e4, 1e-8)) < 1e-9 and abs(s.h_14_64(1e12j, 1e3, 1e-6, 1e4, 1e-8)) < 1e-6


def test_14_65(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'C1 in p 1u', 'R1 p 0 1k', 'Rf o n 3k', 'Ri n 0 1k', amp('E1', 'p', 'n', 'o')]
    enunciado = lambda w: (1 + 3) * 1j * w * 1e-3 / (1 + 1j * w * 1e-3)  # noqa: E731
    comparar(h_spice(spice, tmp_path, 'p1465', lineas, 'o', 1e3), enunciado)


def lineas_14_66(r1, r2, r3, r4, c):
    lineas = [fuente('V1', 'in', '0'), f'R1 in n {r1!r}', f'R2 n o {r2!r}', f'C1 n o {c!r}', amp('E1', 'p', 'n', 'o')]
    lineas += [f'R3 in p {r3!r}', f'R4 p 0 {r4!r}'] if r4 else ['R3 p 0 1e-6']
    return lineas


def test_14_66(spice, tmp_path):
    valores = (1e3, 2e3, 3e3, 4e3, 1e-6)
    medidos = h_spice(spice, tmp_path, 'p1466', lineas_14_66(*valores), 'o', 500.0)
    comparar(medidos, lambda w: s.h_14_66(1j * w, *valores))
    # b) Con R1R4 = R2R3 la ganancia de cd se anula: pasaaltas.
    alto = (1e3, 2e3, 2e3, 4e3, 1e-6)
    assert s.h_14_66(0, *alto) == pytest.approx(0, abs=1e-12)
    comparar(h_spice(spice, tmp_path, 'p1466b', lineas_14_66(*alto), 'o', 500.0), lambda w: s.h_14_66(1j * w, *alto))
    # c) Con la entrada no inversora a tierra (R4 = 0): −(R2/R1)/(1 + sR2C), pasabajas.
    comparar(
        h_spice(spice, tmp_path, 'p1466c', lineas_14_66(1e3, 2e3, 0, 0, 1e-6), 'o', 500.0),
        lambda w: -2 / (1 + 1j * w * 2e3 * 1e-6),
    )


def test_14_67(spice, tmp_path):
    r = s.problema_14_67()
    lineas = [
        fuente('V1', 'in', '0'),
        f'Ri in n {r["Ri [Ω]"]!r}',
        f'Rf n o {r["Rf [Ω]"]!r}',
        f'Cf n o {r["Cf [F]"]!r}',
    ]
    lineas.append(amp('E1', '0', 'n', 'o'))
    corte(spice, tmp_path, 'p1467', lineas, 'o', 2 * math.pi * 500, 20 * math.log10(0.25))


def test_14_68(spice, tmp_path):
    r = s.problema_14_68()
    lineas = [
        fuente('V1', 'in', '0'),
        f'Ci in x {r["Ci [F]"]!r}',
        f'Ri x n {r["Ri [Ω]"]!r}',
        f'Rf n o {r["Rf [Ω]"]!r}',
    ]
    lineas.append(amp('E1', '0', 'n', 'o'))
    corte(spice, tmp_path, 'p1468', lineas, 'o', 2 * math.pi * 200, 20 * math.log10(5))


def test_14_69(spice, tmp_path):
    r = s.problema_14_69()
    lineas = [
        fuente('V1', 'in', '0', 4),
        f'R1 in x {r["R [Ω]"]!r}',
        f'C1 x n {r["C [F]"]!r}',
        f'Rf n o {r["Rf [Ω]"]!r}',
    ]
    lineas.append(amp('E1', '0', 'n', 'o'))
    # a) 2 kHz queda 3.0103 dB por debajo de la ganancia de alta frecuencia (10 MHz es 5000 veces la esquina).
    corte(spice, tmp_path, 'p1469', lineas, 'o', 2 * math.pi * 2e3, 20 * math.log10(10))
    # b) En 100 MHz la salida es 10 V de pico con 180° respecto de la entrada.
    ((db8, fase8),) = puntos(spice, tmp_path, 'p1469b', lineas, 'o', [2 * math.pi * 1e8])
    assert db8 == pytest.approx(20, **DB_SPICE)
    assert abs(vuelta(fase8 - 180)) < 0.01


def test_14_70(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'R1 in a 1k', 'R2 a p 2k', 'C2 p 0 0.5u', 'C1 a o 1u', amp('E1', 'p', 'o', 'o')]
    comparar(h_spice(spice, tmp_path, 'p1470', lineas, 'o', 1e3), lambda w: s.h_14_70(1j * w, 1e3, 2e3, 1e-6, 0.5e-6))
    assert s.h_14_70(0, 1, 1, 1, 1) == 1 and abs(s.h_14_70(1e9j, 1, 1, 1, 1)) < 1e-12


# --- Sección 14.9: escalamiento ---


def escalado(spice, tmp_path, nombre, original, escalada, salida, omega, kf, factor=1.0):
    """La red escalada, a Kf·ω, da factor veces la respuesta de la original a ω (factor = Km para impedancias)."""
    antes = h_spice(spice, tmp_path, nombre + 'o', original, salida, omega)
    despues = h_spice(spice, tmp_path, nombre + 'e', escalada, salida, kf * omega)
    for (_, x), (_, y) in zip(antes, despues, strict=True):
        assert y == aprox(factor * x)


def test_14_71(spice, tmp_path):
    r = s.problema_14_71()
    assert (r["L' [H]"], r["C' [F]"]) == pytest.approx((1, 1))
    original = [fuente('I1', '0', 'a'), 'L1 a x 40m', 'R1 x 0 50', 'C1 a 0 1u']
    ind, resistencia, c = r["L' [H]"], r["R' [Ω]"], r["C' [F]"]
    escalada = [fuente('I1', '0', 'a'), f'L1 a x {ind!r}', f'R1 x 0 {resistencia!r}', f'C1 a 0 {c!r}']
    escalado(spice, tmp_path, 'p1471', original, escalada, 'a', 4000.0, r['Kf'], r['Km'])
    ((_, fase),) = puntos(spice, tmp_path, 'p1471f', escalada, 'a', [r["ω0' [rad/s]"]])
    assert fase == pytest.approx(0, abs=1e-4)


def test_14_72_y_14_73():
    r = s.problema_14_72()
    assert 4e-3 * r['Km'] / r['Kf'] == pytest.approx(1)
    assert 20e-6 / (r['Km'] * r['Kf']) == pytest.approx(2)
    r = s.problema_14_73()
    assert (r['R [Ω]'] * 800, r['L [H]'] * 800 / 1000, r['C [F]'] / (800 * 1000)) == pytest.approx(
        (12e3, 40e-6, 300e-9)
    )


@pytest.mark.parametrize(
    'n, km, kf, antes',
    [
        (74, 100, 1e6, {'R1': 3, 'R2': 10, 'L': 2, 'C': 0.1}),
        (75, 10, 1e5, {'R': 20, 'L': 4, 'C': 1}),
        (76, 500, 1e5, {'R': 5e3, 'L': 10e-3, 'C': 20e-6}),
    ],
)
def test_14_74_a_14_76(n, km, kf, antes):
    """Invariantes del escalamiento: ω0 se multiplica por Kf, las impedancias por Km, y Q (o R/ωL) no cambia."""
    r = getattr(s, f'problema_14_{n}')()
    nuevo = {clave.split("'")[0]: valor for clave, valor in r.items() if "'" in clave}
    assert 1 / math.sqrt(nuevo['L'] * nuevo['C']) == pytest.approx(kf / math.sqrt(antes['L'] * antes['C']))
    assert math.sqrt(nuevo['L'] / nuevo['C']) == pytest.approx(km * math.sqrt(antes['L'] / antes['C']))
    for nombre in [k for k in antes if k.startswith('R')]:
        assert nuevo[nombre] / math.sqrt(nuevo['L'] / nuevo['C']) == pytest.approx(
            antes[nombre] / math.sqrt(antes['L'] / antes['C'])
        )


def test_14_77():
    r = s.problema_14_77()
    assert 1 / math.sqrt(r['L [H]'] * r['C [F]']) == pytest.approx(40) and 10 / r['L [H]'] == pytest.approx(5)
    for caso, km, kf in (('a)', 600, 1), ('b)', 1, 1000), ('c)', 40, 1e5)):
        ind, c = r[f"{caso} L' [H]"], r[f"{caso} C' [F]"]
        assert 1 / math.sqrt(ind * c) == pytest.approx(40 * kf)
        assert 10 * km / ind == pytest.approx(5 * kf)


def test_14_78(spice, tmp_path):
    r = s.problema_14_78()
    resistencia, ind, c = r["R' [Ω]"], r["L' [H]"], r["C' [F]"]
    escalada = [fuente('I1', '0', 'a')] + [
        f'R{k} {n} {resistencia!r}' for k, n in ((1, 'a 0'), (2, 'a b'), (3, 'b 0'))
    ]
    escalada += [f'L1 a 0 {ind!r}', f'C1 b 0 {c!r}']
    escalado(spice, tmp_path, 'p1478', LINEAS_14_46, escalada, 'b', 1.0, 1e4, 1000)


def lineas_14_79(r5, r4, c, ind):
    return [
        fuente('I1', '0', 'in'),
        f'R5 in a {r5!r}',
        f'R4 a b {r4!r}',
        'E1 a b c 0 3',
        f'C1 b c {c!r}',
        f'L1 c 0 {ind!r}',
    ]


def test_14_79(spice, tmp_path):
    r = s.problema_14_79()
    z = s.impedancia_entrada(s.elementos_14_79(), 'in')
    assert r['a) Zen(s) [Ω]'] == z.latex()
    comparar([(w, (8 * (1j * w) ** 2 + 5j * w + 10) / (1j * w)) for w in (0.5, 1, 3)], z, rel=1e-12)
    original, escalada = lineas_14_79(5, 4, 0.1, 2), lineas_14_79(50, 40, 1e-4, 0.2)
    comparar(h_spice(spice, tmp_path, 'p1479', original, 'in', 1.0), z)
    escalado(spice, tmp_path, 'p1479s', original, escalada, 'in', 1.0, 100, 10)
    ((_, fase),) = puntos(spice, tmp_path, 'p1479f', escalada, 'in', [r['b) ω0 [rad/s]']])
    assert fase == pytest.approx(0, abs=1e-4)


def test_14_80(spice, tmp_path):
    r = s.problema_14_80()
    c, ind, resistencia = r["a) C' [F]"], r["a) L' [H]"], r["a) R' [Ω]"]
    lineas = [fuente('I1', '0', 'a'), 'Vx a m 0', f'C1 m 0 {c!r}', f'L1 a c {ind!r}', f'R1 c 0 {resistencia!r}']
    lineas.append('F1 0 c Vx 0.5')
    ((_, z),) = h_spice(spice, tmp_path, 'p1480', lineas, 'a', 1e4, factores=(1.0,))
    assert z == aprox(r['b) ZTh [Ω]'])
    original = [fuente('I1', '0', 'a'), 'Vx a m 0', 'C1 m 0 0.5', 'L1 a c 1', 'R1 c 0 2', 'F1 0 c Vx 0.5']
    ((_, z1),) = h_spice(spice, tmp_path, 'p1480o', original, 'a', 1.0, factores=(1.0,))
    assert z == aprox(200 * z1)


def test_14_81(spice, tmp_path):
    r = s.problema_14_81()
    lineas = [
        fuente('I1', '0', 'a'),
        f'C1 a 0 {r["a) C [F]"]!r}',
        f'R1 a x {r["a) R [Ω]"]!r}',
        f'L1 x 0 {r["a) L [H]"]!r}',
    ]
    lineas.append(f'Rg a 0 {1 / r["a) G [S]"]!r}')
    dada = lambda w: 1000 * (1j * w + 1) / ((1j * w + 1 + 50j) * (1j * w + 1 - 50j))  # noqa: E731
    comparar(h_spice(spice, tmp_path, 'p1481', lineas, 'a', 50.0), dada)
    c, ind = r["b) C' [F]"], r["b) L' [H]"]
    escalada = [lineas[0], f'C1 a 0 {c!r}', lineas[2], f'L1 x 0 {ind!r}', lineas[4]]
    escalado(spice, tmp_path, 'p1481s', lineas, escalada, 'a', 50.0, 1000)


def lineas_14_82(ri, rf, cf):
    return [fuente('V1', 'in', '0'), f'Ri in n {ri!r}', f'Rf n o {rf!r}', f'Cf n o {cf!r}', amp('E1', '0', 'n', 'o')]


def test_14_82(spice, tmp_path):
    r = s.problema_14_82()
    original = lineas_14_82(1, 2, 1)
    escalada = lineas_14_82(r["Ri' [Ω]"], r["Rf' [Ω]"], r["Cf' [F]"])
    escalado(spice, tmp_path, 'p1482', original, escalada, 'o', 0.5, 200)
    corte(spice, tmp_path, 'p1482c', escalada, 'o', 0.5 * 200, 20 * math.log10(2))


def lineas_14_83(r1, r2, c1, c2):
    return [
        fuente('V1', 'in', '0'),
        f'R1 in a {r1!r}',
        f'R2 a p {r2!r}',
        f'C2 p 0 {c2!r}',
        f'C1 a o {c1!r}',
        amp('E1', 'p', 'o', 'o'),
    ]


def test_14_83(spice, tmp_path):
    r = s.problema_14_83()
    escalada = lineas_14_83(r["R1' [Ω]"], r["R2' [Ω]"], r["C1' [F]"], r["C2' [F]"])
    escalado(spice, tmp_path, 'p1483', lineas_14_83(10e3, 20e3, 1e-6, 5e-6), escalada, 'o', 100.0, 1e5)


# --- Sección 14.10: barridos de ca ---


def test_14_84(spice, tmp_path):
    r = s.problema_14_84()
    lineas = [fuente('V1', 'in', '0'), 'R1 in a 4k', 'C1 a o 1u', 'R2 o 0 1k']
    comparar(h_spice(spice, tmp_path, 'p1484', lineas, 'o', 200.0), s.red_14_84().tension('o'))
    corte(spice, tmp_path, 'p1484c', lineas, 'o', 2 * math.pi * r['fc [Hz]'], 20 * math.log10(r['H(∞)']))


def test_14_85(spice, tmp_path):
    r = s.problema_14_85()
    lineas = [fuente('I1', '0', 'a'), 'R1 a 0 200', 'C1 a b 10n', 'L1 b 0 30m', 'R2 b 0 100']
    h = s.red_14_85().tension('b')
    comparar(h_spice(spice, tmp_path, 'p1485', lineas, 'b', 1e5), h)
    corte(spice, tmp_path, 'p1485c', lineas, 'b', r['ωc (−3 dB) [rad/s]'], 20 * math.log10(r['H(∞) [Ω]']))
    assert s.Bode.de(h)(3e4) == aprox(h.en(3e4), rel=1e-9)


def test_14_86(spice, tmp_path):
    r = s.problema_14_86()
    lineas = [
        fuente('V1', 'in', '0', 100),
        'R1 in a 1k',
        'C1 a 0 0.5u',
        'R2 a b 1k',
        'G1 0 b a 0 0.1',
        'R3 b c 1k',
        'Vm c x 0',
        'L1 x 0 1m',
        'H1 i 0 Vm 1',
    ]
    for k, f in enumerate(s.FRECUENCIAS_14_86):
        ((_, i),) = h_spice(spice, tmp_path, f'p1486x{k}', lineas, 'i', 2 * math.pi * f, factores=(1.0,))
        assert i == aprox(r['I en 1 Hz, 100 Hz, 1 kHz y 10 kHz [A]'][k])
    assert any(p.real > 0 for p, _ in s.red_14_86().corriente('L1').polos())


def test_14_87(spice, tmp_path):
    r = s.problema_14_87()
    lineas = [fuente('V1', 'in', '0'), 'C1 in a 1', 'R1 a 0 1', 'C2 a b 1', 'R2 b 0 1', 'C3 b c 1', 'R3 c 0 1']
    comparar(h_spice(spice, tmp_path, 'p1487', lineas, 'c', 1.0), s.red_14_87().tension('c'))
    corte(spice, tmp_path, 'p1487c', lineas, 'c', r['ω0 [rad/s]'])


def pico(spice, tmp_path, nombre, lineas, salida, omega, valor_db, delta=1e-2):
    """En omega la salida vale valor_db y es mayor que en omega·(1 ± delta): un máximo local."""
    ((d0, _),) = puntos(spice, tmp_path, nombre + 'a', lineas, salida, [omega])
    (d1, _), (d2, _) = puntos(
        spice, tmp_path, nombre + 'b', lineas, salida, [omega * (1 - delta), omega * (1 + delta)]
    )
    assert d0 == pytest.approx(valor_db, **DB_SPICE)
    assert d1 < d0 and d2 < d0


def test_14_88(spice, tmp_path):
    r = s.problema_14_88()
    lineas = [fuente('V1', 'in', '0'), 'R1 in m 1', 'L1 m a 2', 'C1 a 0 1', 'L2 a 0 1', 'C2 a b 2', 'R2 b 0 1']
    comparar(h_spice(spice, tmp_path, 'p1488', lineas, 'b', 1.0), s.red_14_88().tension('b'))
    (omega,), (valor,) = r['ω de los máximos [rad/s]'], r['|H| en los máximos [dB]']
    pico(spice, tmp_path, 'p1488p', lineas, 'b', omega, valor)


def test_14_89(spice, tmp_path):
    r = s.problema_14_89()
    lineas = [fuente('I1', '0', 'a'), 'R1 a 0 10', 'R2 a b 50', 'C1 a b 10u', 'R3 b 0 20', 'L1 b 0 4m']
    frecuencias = [100.0 * k for k in range(1, 11)]
    medidas = [f'.meas ac v{k} find vm(b) at={f!r}' for k, f in enumerate(frecuencias)]
    m = correr(spice, tmp_path, 'p1489', lineas, rejilla(frecuencias), medidas)
    modulos = [m[f'v{k}'] for k in range(10)]
    assert [modulos[0], modulos[1], modulos[4], modulos[9]] == pytest.approx(
        r['|Vo| en 100, 200, 500 y 1000 Hz [V]'], rel=1e-5
    )
    assert all(a < b for a, b in zip(modulos, modulos[1:], strict=False))


def test_14_90(spice, tmp_path):
    r = s.problema_14_90()
    lineas = [fuente('V1', 'in', '0'), 'R1 in o 100', 'L1 o 0 2m', 'R2 o 0 100']
    comparar(h_spice(spice, tmp_path, 'p1490', lineas, 'o', 25e3), s.red_14_90().tension('o'))
    corte(spice, tmp_path, 'p1490c', lineas, 'o', 2 * math.pi * r['fc [Hz]'], 20 * math.log10(0.5))


def test_14_91(spice, tmp_path):
    r = s.problema_14_91()
    lineas = [fuente('I1', '0', 'a'), 'L1 a x 40m', 'R1 x 0 50', 'C1 a 0 1u']
    ((_, fase),) = puntos(spice, tmp_path, 'p1491', lineas, 'a', [r['ω de fase nula [rad/s]']])
    assert fase == pytest.approx(0, abs=1e-4)
    pico(
        spice,
        tmp_path,
        'p1491p',
        lineas,
        'a',
        r['ω del máximo de |V| [rad/s]'],
        20 * math.log10(r['|V/Io| máximo [Ω]']),
    )


def test_14_92(spice, tmp_path):
    r = s.problema_14_92()
    assert r['ω del máximo [rad/s]'] == pytest.approx(1, rel=1e-7)
    assert (r['ω1 [rad/s]'], r['ω2 [rad/s]']) == pytest.approx((math.sqrt(2) - 1, math.sqrt(2) + 1))
    resonante(spice, tmp_path, 'p1492', LINEAS_14_46, 'b', 1.0, 2.0, 20 * math.log10(r['|H| máximo [Ω]']))


# --- Sección 14.12: aplicaciones ---


def test_14_93(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'R1 in x 1k', 'C1 x 0 1u', 'C2 in y 1u', 'R2 y 0 1k', 'E1 o 0 x y 1']
    todo_paso = lambda w: (1 - 1j * w * 1e-3) / (1 + 1j * w * 1e-3)  # noqa: E731
    medidos = h_spice(spice, tmp_path, 'p1493', lineas, 'o', 1e3)
    comparar(medidos, todo_paso)
    comparar(medidos, s.red_14_93(1000, '1e-6').tension('x', 'y'))
    assert all(abs(v) == pytest.approx(1, rel=1e-5) for _, v in medidos)


def test_14_94(spice, tmp_path):
    r = s.problema_14_94()
    lineas = [fuente('V1', 'in', '0'), 'C1 in x 10p', 'C2 x o 30p', 'R1 o 0 1.8k', 'R2 o 0 3.3k']
    corte(spice, tmp_path, 'p1494', lineas, 'o', 2 * math.pi * r['fc [Hz]'])


def test_14_95(spice, tmp_path):
    r = s.problema_14_95()
    for k, c in enumerate(('360p', '40p')):
        omega0 = 2 * math.pi * r['a) f mínima y máxima [Hz]'][k]
        lineas = [fuente('V1', 'in', '0'), 'L1 in a 240u', f'C1 a b {c}', 'R1 b 0 12']
        resonante(spice, tmp_path, f'p1495x{k}', lineas, 'b', omega0, omega0 / r['b) Q en cada extremo'][k], 0.0)


VALORES_SEPARADOR = (1.0, 1.0, 2.0, 1.0, 1.0)  # Ri, C1, L, C2, RL


def test_14_96(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'Ri in a 1', 'C1 a 0 1', 'L1 a b 2', 'C2 b 0 1', 'RL b 0 1']
    comparar(h_spice(spice, tmp_path, 'p1496', lineas, 'b', 1.0), lambda w: s.h_14_96(1j * w, *VALORES_SEPARADOR))
    ri, c1, ind, c2, rl = VALORES_SEPARADOR
    for w in (0.3, 1.0, 2.0):  # la forma en jω de la respuesta es la misma función
        real = ri + rl - w**2 * ind * (rl * c2 + ri * c1)
        imag = w * (ind + ri * rl * (c1 + c2) - w**2 * ri * rl * ind * c1 * c2)
        assert rl / complex(real, imag) == aprox(s.h_14_96(1j * w, *VALORES_SEPARADOR), rel=1e-12)


def test_14_97(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'Ri in x 1', 'C1 x a 1', 'L1 a 0 2', 'C2 a o 1', 'RL o 0 1']
    comparar(h_spice(spice, tmp_path, 'p1497', lineas, 'o', 1.0), lambda w: s.h_14_97(1j * w, *VALORES_SEPARADOR))


# --- Problemas de mayor extensión ---


def test_14_98():
    assert s.problema_14_98()['f0 [Hz]'] == 20 * (454 - 432)


def test_14_99(spice, tmp_path):
    r = s.problema_14_99()
    omega = 2 * math.pi * 2e6
    lineas = [fuente('V1', 'in', '0'), f'L1 in a {300 / omega!r}', f'C1 a b {1 / (5000 * omega)!r}', 'R1 b 0 100']
    resonante(spice, tmp_path, 'p1499', lineas, 'b', 2 * math.pi * r['f0 [Hz]'], r['B [rad/s]'], 0.0)


def test_14_100_y_14_101(spice, tmp_path):
    r100, r101 = s.problema_14_100()['R [Ω]'], s.problema_14_101()['R [Ω]']
    corte(
        spice,
        tmp_path,
        'p14100',
        [fuente('V1', 'in', '0'), f'R1 in o {r100!r}', 'C1 o 0 0.5u'],
        'o',
        2 * math.pi * 20e3,
    )
    corte(
        spice, tmp_path, 'p14101', [fuente('V1', 'in', '0'), 'C1 in o 10u', f'R1 o 0 {r101!r}'], 'o', 2 * math.pi * 15
    )


def test_14_102(spice, tmp_path):
    r = s.problema_14_102()
    a = [fuente('V1', 'in', '0'), 'R1 in o 4k', 'C1 o 0 40n']
    corte(spice, tmp_path, 'p14102a', a, 'o', 2 * math.pi * r['a) fc [Hz]'])
    b = [fuente('V1', 'in', '0'), 'Rs in a 1k', 'R1 a o 4k', 'C1 o 0 40n', 'RL o 0 5k']
    corte(spice, tmp_path, 'p14102b', b, 'o', 2 * math.pi * r['b) fc [Hz]'], 20 * math.log10(0.5))


def test_14_103(spice, tmp_path):
    lineas = [fuente('V1', 'in', '0'), 'R1 in o 1k', 'C1 in o 1u', 'R2 o 0 2k']
    comparar(h_spice(spice, tmp_path, 'p14103', lineas, 'o', 1e3), lambda w: s.h_14_103(1j * w, 1e3, 2e3, 1e-6))


def test_14_104(spice, tmp_path):
    r = s.problema_14_104()
    lineas = [
        fuente('V1', 'in', '0'),
        'R1 in m 40',
        'L1 m n 1.24m',
        'C1 n a 0.2u',
        'C2 a 0 2u',
        'R2 a q 4',
        'L2 q 0 0.124m',
    ]
    comparar(h_spice(spice, tmp_path, 'p14104', lineas, 'a', 6e4), s.red_14_104().tension('a'))
    (omega,), (valor,) = r['ω de los máximos [rad/s]'], r['|Vo| en los máximos [V]']
    pico(spice, tmp_path, 'p14104p', lineas, 'a', omega, 20 * math.log10(valor))
    (d1, _), (d2, _) = puntos(spice, tmp_path, 'p14104m', lineas, 'a', r['ω de media potencia [rad/s]'])
    assert [d1, d2] == pytest.approx([20 * math.log10(valor) + MEDIA] * 2, abs=1e-4)

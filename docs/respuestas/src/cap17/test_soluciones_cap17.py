"""Pruebas de las soluciones del capítulo 17: completitud, forma y una comprobación independiente de cada problema.

1. Cada forma de onda del módulo (Onda) se integra aquí sobre un período con scipy.integrate.quad, separando las
   integrales en los quiebres, y con numpy.fft sobre una grilla fina de puntos medios; los dos caminos se comparan
   con las fórmulas cerradas de an, bn o cn. El valor eficaz se integra directamente y se compara con la suma de
   Parseval de la serie.
2. Las simetrías que afirman las respuestas (par, impar, media onda) se comprueban en la forma de onda y en los
   coeficientes, y los coeficientes que las respuestas dan por nulos se integran y salen nulos.
3. Circuitos (17.32–17.42, 17.70, 17.71): un .ac de ngspice barre las armónicas y da H(jnω0); un .tran de muchos
   períodos, con la fuente periódica como PWL, PULSE o suma de senoides, llega al régimen estable y las líneas
   .meas integran v·cos y v·sen sobre el último período, con lo que dan los coeficientes de la salida.
   (El análisis .four de ngspice escribe una tabla que el fixture no lee; las integrales .meas lo reemplazan.)
4. Potencias y valores eficaces (17.43–17.49, 17.73–17.82): integración numérica en el tiempo de v², i² o v·i, y
   en 17.45 y 17.48 un .tran de ngspice con mediciones rms.
"""

import cmath
import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap17 as s
from scipy.integrate import quad

OPCIONES = '.options reltol=1e-6 abstol=1e-12 vntol=1e-9'
PI = math.pi
N_FFT = 30720  # divisible por 2, 3, 4, 5 y 6: los quiebres de todas las ondas caen en nodos de la grilla


def aprox(x, rel=1e-7, abs=1e-9):
    """Tolerancia de las comprobaciones numéricas."""
    return pytest.approx(x, rel=rel, abs=abs)


ONDAS = {nombre: o for nombre, o in vars(s).items() if isinstance(o, s.Onda)}


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_17_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 83))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert numeros == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_17_{n}')()
    assert resultado['metodo']
    assert [c for c in resultado if c not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '*' not in clave and '_' not in clave
        if clave not in ('metodo', 'nota'):
            assert '|' not in str(valor), (n, clave)
        valores = valor if isinstance(valor, list) else [valor]
        for x in valores:
            assert not isinstance(x, np.generic), (n, clave)
            assert isinstance(x, (str, int, float, complex)), (n, clave)
            if isinstance(x, (float, complex)):
                assert np.isfinite(x), (n, clave)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
            assert all(ord(c) >= 32 for c in valor), (n, clave)
            assert '+ -' not in valor and '- -' not in valor, (n, clave, valor)
            assert not re.search(r'\]\(', valor), (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto
        assert not re.search(r'\d-\d|\s-\d', texto), texto  # el menos tipográfico, no el guion


# --- 1. Coeficientes: quad, FFT y Parseval contra las fórmulas cerradas ---


def coef_quad(onda, n):
    """cn = (1/T)∫f e^(−jnω0t) dt, con quad por tramos."""
    re_ = im_ = 0.0
    w = n * onda.w0
    for a, b in zip(onda.puntos[:-1], onda.puntos[1:], strict=True):
        medio = (a + b) / 2  # el tramo se evalúa con su propia fórmula, sin depender del módulo en los bordes
        f = next(f for t0, t1, f in onda.tramos if t0 <= medio < t1)
        if w == 0:
            re_ += quad(lambda t, f=f: float(f(t)), a, b, limit=200, epsabs=1e-12)[0]
        else:  # QAWO: cuadratura para integrandos f(t)·cos ωt y f(t)·sen ωt
            re_ += quad(lambda t, f=f: float(f(t)), a, b, weight='cos', wvar=w, limit=200, epsabs=1e-12)[0]
            im_ += quad(lambda t, f=f: float(f(t)), a, b, weight='sin', wvar=w, limit=200, epsabs=1e-12)[0]
    return complex(re_, -im_) / onda.periodo


def coef_fft(onda, n_max):
    """c0…c(n_max) por la FFT de N_FFT muestras en los puntos medios de una grilla que empieza en el origen."""
    h = onda.periodo / N_FFT
    t0 = onda.tramos[0][0]
    t = t0 + h * (np.arange(N_FFT) + 0.5)
    x = np.fft.fft(onda.valor(t)) / N_FFT
    n = np.arange(n_max + 1)
    return x[: n_max + 1] * np.exp(-1j * n * onda.w0 * (t0 + h / 2))


def rms_quad(onda):
    """Valor eficaz por integración directa de f²."""
    total = 0.0
    for t0, t1, f in onda.tramos:
        total += quad(lambda t, f=f: float(f(t)) ** 2, t0, t1, limit=200)[0]
    return math.sqrt(total / onda.periodo)


@pytest.mark.parametrize('nombre', sorted(ONDAS))
def test_coeficientes_con_quad(nombre):
    onda = ONDAS[nombre]
    escala = max(1.0, abs(onda.c0), float(np.max(np.abs(onda.c(np.arange(1, 4))))))
    for n in range(13):
        assert coef_quad(onda, n) == aprox(onda.c(n), rel=1e-8, abs=1e-10 * escala), (nombre, n)
    # c(−n) = conj(cn) para una onda real
    assert coef_quad(onda, -3) == aprox(onda.c(-3), rel=1e-8, abs=1e-10 * escala)


@pytest.mark.parametrize('nombre', sorted(ONDAS))
def test_coeficientes_con_fft(nombre):
    onda = ONDAS[nombre]
    escala = max(1.0, float(np.max(np.abs(onda.valor(np.linspace(0, onda.periodo, 101))))))
    calculado = coef_fft(onda, 12)
    for n in range(13):
        assert calculado[n] == aprox(onda.c(n), rel=0, abs=2e-6 * escala), (nombre, n)


@pytest.mark.parametrize('nombre', sorted(ONDAS))
def test_parseval(nombre):
    onda = ONDAS[nombre]
    assert onda.rms() == aprox(rms_quad(onda), rel=2e-5)


@pytest.mark.parametrize('nombre', sorted(ONDAS))
def test_la_serie_reconstruye_la_onda(nombre):
    onda = ONDAS[nombre]
    # Puntos lejos de los quiebres, donde la suma truncada converge a la función.
    puntos = np.array(onda.puntos)
    t = puntos[:-1] + 0.37 * np.diff(puntos)
    escala = max(1.0, float(np.max(np.abs(onda.valor(t)))))
    assert onda.suma(t, 20000) == aprox(onda.valor(t), rel=0, abs=2e-3 * escala)


# --- 2. Simetrías y coeficientes nulos ---

SIMETRIAS = {
    'ONDA_17_9': {'par'},
    'ONDA_17_16': {'impar', 'media onda'},
    'ONDA_17_16_V1': {'par'},
    'ONDA_17_18_F1': {'impar', 'media onda'},
    'ONDA_17_18_F2': {'par'},
    'ONDA_17_18_F3': {'par', 'media onda'},
    'ONDA_17_2': {'par'},
    'ONDA_17_20': {'par'},
    'ONDA_17_21': {'par'},
    'ONDA_17_22': {'par'},
    'ONDA_17_23': {'impar'},
    'ONDA_17_24': {'impar', 'no media onda'},
    'ONDA_17_26': {'par'},
    'ONDA_17_27': {'impar', 'no media onda'},
    'ONDA_17_28': {'media onda'},
    'ONDA_17_29': {'media onda'},
    'ENTRADA_17_42': {'impar', 'media onda'},
    'ONDA_17_50': {'impar'},
    'ONDA_17_59': {'impar', 'media onda'},
    'ONDA_17_72': {'impar'},
    'ONDA_17_81': {'par'},
}


@pytest.mark.parametrize('nombre', sorted(k for k in SIMETRIAS if k in ONDAS))
def test_simetrias(nombre):
    onda = ONDAS[nombre]
    t = np.random.default_rng(17).uniform(-3 * onda.periodo, 3 * onda.periodo, 400)
    f, f_menos, f_medio = onda.valor(t), onda.valor(-t), onda.valor(t + onda.periodo / 2)
    tipos = SIMETRIAS[nombre]
    for n in range(1, 9):
        c = coef_quad(onda, n)
        if 'par' in tipos:
            assert abs(c.imag) < 1e-11  # bn = 0
        if 'impar' in tipos:
            assert abs(c.real) < 1e-11  # an = 0
        if 'media onda' in tipos and n % 2 == 0:
            assert abs(c) < 1e-11
    if 'par' in tipos:
        assert f_menos == aprox(f)
    if 'impar' in tipos:
        assert f_menos == aprox(-f)
        assert abs(coef_quad(onda, 0)) < 1e-12
    if 'media onda' in tipos:
        assert f_medio == aprox(-f)
        assert abs(coef_quad(onda, 0)) < 1e-12
    if 'no media onda' in tipos:
        assert np.max(np.abs(f_medio + f)) > 0.1


def test_17_5_es_cd_mas_una_cuadrada_impar_de_media_onda():
    onda = s.ONDA_17_5
    t = np.random.default_rng(5).uniform(-10, 10, 200)
    g = onda.valor(t) - onda.c0
    assert onda.valor(-t) - onda.c0 == aprox(-g)
    assert onda.valor(t + PI) - onda.c0 == aprox(-g)


def test_17_12_es_par_respecto_de_pi():
    t = np.linspace(0.1, 3, 30)
    assert s.ONDA_17_12.valor(PI + t) == aprox(s.ONDA_17_12.valor(PI - t))


ANULADAS = {
    'ONDA_17_7': [3, 6, 9],
    'ONDA_17_9': [3, 5, 7],
    'ONDA_17_18_F2': [3, 6],
    'ONDA_17_20': [2, 4, 6],
    'ONDA_17_25': [3, 6],
    'ONDA_17_26': [5, 10],
    'ONDA_17_54': [4, 8],
    'ONDA_17_55': [3, 5, 7],
    'ONDA_17_72': [5, 10],
    'ONDA_17_13': [3, 5],
}


@pytest.mark.parametrize('nombre', sorted(ANULADAS))
def test_coeficientes_nulos(nombre):
    onda = ONDAS[nombre]
    for n in ANULADAS[nombre]:
        assert abs(coef_quad(onda, n)) < 1e-11, (nombre, n)
        assert abs(onda.c(n)) < 1e-12, (nombre, n)


# --- Problemas de las secciones 17.2 y 17.3 ---


def test_17_1_periodos():
    t = np.linspace(-3.1, 7.3, 97)
    for letra, (f, periodo) in s.FUNCIONES_17_1.items():
        if periodo is not None:
            assert f(t + periodo) == aprox(f(t), abs=1e-6), letra
            for k in range(2, 7):  # es el período fundamental: ninguna fracción de T sirve
                assert np.max(np.abs(f(t + periodo / k) - f(t))) > 1e-3, (letra, k)
    f_b = s.FUNCIONES_17_1['b'][0]
    candidatos = np.arange(0.5, 30, 1e-3)
    tt = np.linspace(0, 7, 64)
    peor = min(np.max(np.abs(f_b(tt + c) - f_b(tt))) for c in candidatos)
    assert peor > 1e-3
    f_g = s.FUNCIONES_17_1['g'][0]
    assert np.all(f_g(tt + 0.5) < f_g(tt))
    f_f = s.FUNCIONES_17_1['f'][0]
    assert f_f(tt + 0.123) == aprox(f_f(tt))
    r = s.problema_17_1()
    assert r['a) T [s]'] == 2 and r['c) T [s]'] == aprox(2 * PI) and r['e) T [s]'] == 10


def test_17_2_sintetiza_la_triangular():
    t = np.linspace(-PI, PI, 801)
    assert s.ONDA_17_2.suma(t, 4001) == aprox(np.abs(t) / PI, abs=2e-4)
    errores = s.problema_17_2()['error máximo con n ≤ 1, 5, 25']
    assert errores[0] > errores[1] > errores[2]


def test_17_3_espectros():
    r = s.problema_17_3()
    a = np.array(r['a1…a4'])
    b = np.array(r['b1…b4'])
    c = np.array([coef_quad(s.ONDA_17_3, n) for n in range(1, 7)])
    assert a == aprox(2 * c.real[:4], abs=1e-10)
    assert b == aprox(-2 * c.imag[:4], abs=1e-10)
    assert r['An (n = 1…6)'] == aprox(list(2 * np.abs(c)), abs=1e-10)


def test_17_9_tres_primeros_terminos():
    a = s.problema_17_9()['a1…a4']
    assert a == aprox([2 * coef_quad(s.ONDA_17_9, n).real for n in range(1, 5)], abs=1e-10)
    assert a[0] == aprox(5) and a[2] == 0


def test_17_14_y_17_15_formas_equivalentes():
    t = np.linspace(0, 3, 50)
    n = np.arange(1, 40)
    original = 2 + np.sum(10 / (n**3 + 1) * np.cos(np.multiply.outer(t, 2 * n) + n * PI / 4), axis=1)
    assert s.SERIE_17_14.suma(t, 39) == aprox(original)
    a, b = 4 / (n**2 + 1), 1 / n**3
    original = 10 + np.sum(a * np.cos(np.multiply.outer(t, 10 * n)) + b * np.sin(np.multiply.outer(t, 10 * n)), axis=1)
    r = s.problema_17_15()
    amplitud = np.sqrt(a**2 + b**2)
    fase = -np.arctan((n**2 + 1) / (4 * n**3))
    coseno = 10 + np.sum(amplitud * np.cos(np.multiply.outer(t, 10 * n) + fase), axis=1)
    seno = 10 + np.sum(amplitud * np.sin(np.multiply.outer(t, 10 * n) + fase + PI / 2), axis=1)
    assert coseno == aprox(original) and seno == aprox(original)
    assert r['a) φ1…φ3 [°]'] == aprox(list(np.degrees(fase[:3])))
    assert r['b) θ1…θ3 [°]'] == aprox(list(np.degrees(np.arctan(4 * n[:3] ** 3 / (n[:3] ** 2 + 1)))))


def test_17_16_relacion_entre_v1_y_v2():
    t = np.linspace(-4, 4, 161) + 0.013
    assert s.ONDA_17_16.valor(t) == aprox(2 * s.ONDA_17_16_V1.valor((t + 1) / 2) - 1)


def test_17_17_paridad():
    t = np.linspace(0.1, 2.3, 23)
    for f, tipo in s.FUNCIONES_17_17.values():
        es_par = np.allclose(f(-t), f(t))
        es_impar = np.allclose(f(-t), -f(t))
        assert {'par': (True, False), 'impar': (False, True), 'ninguna': (False, False)}[tipo] == (es_par, es_impar)


def test_17_18_frecuencias():
    r = s.problema_17_18()
    assert r['f1: ω0 [rad/s]'] == aprox(s.ONDA_17_18_F1.w0)
    assert r['f2: ω0 [rad/s]'] == aprox(s.ONDA_17_18_F2.w0)
    assert r['f3: ω0 [rad/s]'] == aprox(s.ONDA_17_18_F3.w0)


def test_17_20_estimacion_en_t_2():
    r = s.problema_17_20()
    a = [2 * coef_quad(s.ONDA_17_20, n).real for n in (1, 3, 5)]
    estimado = 2 + sum(an * math.cos(n * PI / 3 * 2) for an, n in zip(a, (1, 3, 5), strict=True))
    assert r['f(2) con cd y n = 1, 3, 5'] == aprox(estimado)
    assert s.ONDA_17_20.valor(2.0) == 4.0


def test_17_24():
    r = s.problema_17_24()
    c10 = coef_quad(s.ONDA_17_24, 10)
    assert r['b) ω = 10 rad/s: An∠φn'] == aprox(2 * c10, abs=1e-12)
    assert math.degrees(cmath.phase(2 * c10)) == aprox(90)
    b = [-2 * coef_quad(s.ONDA_17_24, n).imag for n in range(1, 5)]
    assert r['c) f(π/2) con n = 1…4'] == aprox(sum(bn * math.sin(n * PI / 2) for n, bn in enumerate(b, 1)))
    assert s.ONDA_17_24.valor(PI / 2) == aprox(1.5)
    k = np.arange(0, 200000)
    assert float(np.sum((-1.0) ** k / (2 * k + 1))) == aprox(PI / 4, rel=1e-5)


def test_17_27_valor_eficaz():
    r = s.problema_17_27()
    assert r['c) Frms exacto'] == aprox(rms_quad(s.ONDA_17_27))
    b = [-2 * coef_quad(s.ONDA_17_27, n).imag for n in range(1, 6)]
    assert all(abs(x) > 1e-3 for x in b)
    assert r['c) Frms con n = 1…5'] == aprox(math.sqrt(sum(x**2 for x in b) / 2))


def test_17_30_medio_periodo():
    for onda, par in ((s.ONDA_17_21, True), (s.ONDA_17_23, False)):
        w = onda.w0
        for n in range(1, 6):
            mitad = onda.periodo / 2
            if par:
                integral = quad(lambda t, o=onda, k=n * w: o.valor(t) * math.cos(k * t), 0, mitad, points=[1.0])
                cn = 2 / onda.periodo * integral[0]
            else:
                integral = quad(lambda t, o=onda, k=n * w: o.valor(t) * math.sin(k * t), 0, mitad)
                cn = -2j / onda.periodo * integral[0]
            assert cn == aprox(onda.c(n), abs=1e-11)


def test_17_31_escalamiento():
    alfa = 2.5
    onda = s.ONDA_17_3
    periodo = onda.periodo / alfa
    w = 2 * PI / periodo
    for n in range(1, 5):
        a = (
            2
            / periodo
            * quad(
                lambda t, n=n: onda.valor(alfa * t) * math.cos(n * w * t),
                0,
                periodo,
                points=[1 / alfa, 2 / alfa],
                limit=200,
            )[0]
        )
        b = (
            2
            / periodo
            * quad(
                lambda t, n=n: onda.valor(alfa * t) * math.sin(n * w * t),
                0,
                periodo,
                points=[1 / alfa, 2 / alfa],
                limit=200,
            )[0]
        )
        assert a == aprox(onda.a(n), abs=1e-10) and b == aprox(onda.b(n), abs=1e-10)


# --- 3. Circuitos con ngspice ---


def correr(spice, tmp_path, nombre, lineas):
    """Escribe y corre una netlist."""
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, OPCIONES, *lineas, '.end', '']), encoding='utf-8')
    return spice(ruta)


def barrido_ac(spice, tmp_path, nombre, lineas, salida, f0, n_max):
    """H(jnω0), n = 1…n_max, con un .ac lineal que cae justo en las armónicas; la fuente de entrada es AC 1."""
    medidas = []
    for n in range(1, n_max + 1):
        medidas += [f'.meas ac r{n} find vr({salida}) at={n * f0!r}', f'.meas ac i{n} find vi({salida}) at={n * f0!r}']
    # un punto más que las armónicas, para que la última no quede en el borde del barrido
    barrido = f'.ac lin {n_max + 1} {f0!r} {(n_max + 1) * f0!r}'
    v = correr(spice, tmp_path, nombre, [*lineas, barrido, *medidas])
    return [complex(v[f'r{n}'], v[f'i{n}']) for n in range(1, n_max + 1)]


def fourier_tran(spice, tmp_path, nombre, lineas, salida, periodo, fin, n_max, paso, uic=False):
    """c0…c(n_max) de v(salida) en el último período de un .tran, con integrales .meas de v·cos y v·sen."""
    t0 = fin - periodo
    rango = f'from={t0!r} to={fin!r}'
    medidas = [f'.meas tran c0 avg v({salida}) {rango}']
    for n in range(1, n_max + 1):
        w = 2 * PI * n / periodo
        medidas += [
            f".meas tran re{n} integ par('v({salida})*cos({w!r}*time)') {rango}",
            f".meas tran im{n} integ par('v({salida})*sin({w!r}*time)') {rango}",
        ]
    tran = f'.tran {paso!r} {fin!r} 0 {paso!r}' + (' uic' if uic else '')
    v = correr(spice, tmp_path, nombre, [*lineas, *marcas(t0, fin), tran, *medidas])
    return [v['c0']] + [complex(v[f're{n}'], -v[f'im{n}']) / periodo for n in range(1, n_max + 1)]


def marcas(t0, fin):
    """Una fuente auxiliar con quiebres en t0 y fin: obliga a ngspice a calcular un punto justo en los bordes de
    la ventana de medición (sin ella, avg e integ arrastran un error del orden del paso)."""
    return [f'Vmarca marca 0 PWL(0 0 {t0!r} 0 {fin!r} 1)', 'Rmarca marca 0 1']


def pwl(onda, escala=1.0):
    """Fuente PWL periódica (r=0) de una onda de tramos rectos, de 0 a T, con saltos de T·1e-7."""
    periodo = onda.periodo
    eps = periodo * 1e-7
    quiebres = sorted({round(p % periodo, 12) for p in onda.puntos} | {0.0})
    quiebres = [p for p in quiebres if p < periodo] + [periodo]

    def antes(p):
        return float(onda.valor(p - 1e-12 * periodo))

    def despues(p):
        return float(onda.valor(p + 1e-12 * periodo))

    puntos = [(0.0, despues(0.0))]
    for p in quiebres[1:-1]:
        puntos.append((p, antes(p)))
        if abs(antes(p) - despues(p)) > 1e-9:
            puntos.append((p + eps, despues(p)))
    final = antes(periodo)
    if abs(final - despues(0.0)) > 1e-9:
        puntos.append((periodo - eps, final))
        puntos.append((periodo, despues(0.0)))
    else:
        puntos.append((periodo, final))
    return 'PWL(' + ' '.join(f'{t!r} {escala * v!r}' for t, v in puntos) + ') r=0'


def senoidales(nodo_a, nodo_b, terminos, corriente=False):
    """Fuentes en serie (tensión) o en paralelo (corriente) para Σ A cos(ωt + θ) (θ en grados); ω = 0 es cd."""
    lineas = []
    letra = 'I' if corriente else 'V'
    nodos = [nodo_a] + [f'{nodo_a}x{k}' for k in range(1, len(terminos))] + [nodo_b]
    for k, (a, w, th) in enumerate(terminos):
        mas, menos = (nodo_a, nodo_b) if corriente else (nodos[k], nodos[k + 1])
        if w == 0:
            lineas.append(f'{letra}s{k} {mas} {menos} DC {a!r}')
        else:
            lineas.append(f'{letra}s{k} {mas} {menos} SIN(0 {a!r} {w / (2 * PI)!r} 0 0 {th + 90!r})')
    return lineas


# Circuitos: (netlist con la fuente de entrada «IN» por reemplazar, nodo de salida)
CIRCUITOS = {
    32: (['IN 0 t', 'R1 t 0 1', 'R2 t b 2', 'L1 b c 2', 'Vm c 0 0', 'H1 x 0 Vm 1', 'Rx x 0 1'], 'x'),
    33: (['IN s 0', 'R1 s o 10', 'L1 o 0 2', 'C1 o 0 0.25'], 'o'),
    34: (['IN s 0', 'R1 s a 2', 'L1 a o 1', 'C1 o 0 0.5'], 'o'),
    35: (['IN s 0', 'R1 s a 1', 'L1 a o 1', 'C1 o 0 1', 'R2 o 0 1'], 'o'),
    36: (['IN s 0', 'R1 s a 5', 'L1 a b 1', 'C1 b c 0.1', 'Vm c 0 0', 'H1 x 0 Vm 1', 'Rx x 0 1'], 'x'),
    37: (['IN 0 t', 'R1 t 0 1', 'R2 t o 2', 'L1 o 0 3'], 'o'),
    38: (['IN s 0', 'R1 s o 1', 'L1 o 0 1'], 'o'),
    39: (
        ['IN s 0', 'R1 s a 20', 'C1 a 0 50m', 'R2 a b 40', 'L1 b c 100m', 'Vm c 0 0', 'H1 x 0 Vm 1', 'Rx x 0 1'],
        'x',
    ),
    40: (['IN s 0', 'R1 s x 1', 'C1 x 0 0.25', 'E1 o x x 0 2', 'R3 o 0 3'], 'o'),
    41: (['IN s 0', 'L1 s o 2', 'C1 o 0 0.1', 'R1 o 0 10'], 'o'),
    42: (['IN s 0', 'R1 s m 10k', 'C1 m o 40n', 'E1 o 0 0 m 1e7'], 'o'),
}
FUENTE_CORRIENTE = {32, 37}


@pytest.mark.parametrize('numero', sorted(CIRCUITOS))
def test_circuito_h_con_ac(spice, tmp_path, numero):
    lineas, salida = CIRCUITOS[numero]
    entrada = 'I1' if numero in FUENTE_CORRIENTE else 'V1'
    lineas = [x.replace('IN', entrada, 1) + (' AC 1' if x.startswith('IN') else '') for x in lineas]
    h = getattr(s, f'h_17_{numero}')
    entrada_serie = getattr(s, f'ENTRADA_17_{numero}', None) or s.ONDA_17_18_F2
    f0 = 1 / entrada_serie.periodo
    medido = barrido_ac(spice, tmp_path, f'p17_{numero}_ac', lineas, salida, f0, 5)
    for n, valor in enumerate(medido, 1):
        assert valor == aprox(h(2j * PI * n * f0), rel=1e-4, abs=1e-9), n


# Entradas en el tiempo: (fuente, período, fin, n_max, paso)
TRAN_CIRCUITOS = {
    32: ('senoides', 2 * PI / 3, 20 * PI, 4, 1e-3),
    33: ('senoides', 2.0, 120.0, 4, 1e-3),
    34: ('senoides', 2 * PI, 30 * PI, 4, 2e-3),
    35: ('pwl', 3.0, 48.0, 5, 1e-3),
    36: ('pwl', 1.0, 20.0, 4, 2e-4),
    37: ('pwl', 2.0, 40.0, 5, 5e-4),
    38: ('pwl', 2.0, 40.0, 5, 5e-4),
    39: ('pwl', 2.0, 40.0, 5, 5e-4),
    40: ('pwl', 2.0, 20.0, 5, 5e-4),
    41: ('abs', PI, 20 * PI, 4, 1e-3),
    42: ('pwl', 2.0, 10.0, 5, 5e-4),
}
SENOIDES = {
    32: [(1.0, 0, 0)] + [(1 / n**2, 3 * n, 0) for n in range(1, 5)],
    33: [(3.0, 0, 0)] + [(4 / (n * PI), n * PI, -90) for n in range(1, 5)],
    34: [(10 / n**2, n, 45 * n) for n in range(1, 5)],
}


def fuente_tran(numero):
    """Línea de la fuente de entrada del .tran."""
    tipo = TRAN_CIRCUITOS[numero][0]
    lineas, _ = CIRCUITOS[numero]
    nodos = lineas[0].split()[1:3]
    if tipo == 'senoides':
        return senoidales(*nodos, SENOIDES[numero], corriente=numero in FUENTE_CORRIENTE)
    if tipo == 'abs':
        return [f'B1 {nodos[0]} {nodos[1]} V=abs(sin(time))']
    entrada = getattr(s, f'ENTRADA_17_{numero}', None) or s.ONDA_17_18_F2
    if numero in FUENTE_CORRIENTE:  # esta versión de ngspice no acepta r= en una PWL de corriente: fuente G
        return [f'Vp vp 0 {pwl(entrada)}', 'Rp vp 0 1', f'G1 {nodos[0]} {nodos[1]} vp 0 1']
    return [f'V1 {nodos[0]} {nodos[1]} {pwl(entrada)}']


@pytest.mark.parametrize('numero', sorted(TRAN_CIRCUITOS))
def test_circuito_respuesta_con_tran(spice, tmp_path, numero):
    _, periodo, fin, n_max, paso = TRAN_CIRCUITOS[numero]
    lineas, salida = CIRCUITOS[numero]
    netlist = fuente_tran(numero) + lineas[1:]
    # el integrador ideal no tiene punto de operación de cd: arranca con el capacitor descargado
    medido = fourier_tran(
        spice, tmp_path, f'p17_{numero}_tran', netlist, salida, periodo, fin, n_max, paso, uic=numero == 42
    )
    esperado = getattr(s, f'SALIDA_17_{numero}')
    escala = max(abs(esperado.c(1)), abs(esperado.c0))
    for n in range(1, n_max + 1):
        assert medido[n] == aprox(esperado.c(n), rel=2e-3, abs=2e-4 * escala), n
    if numero != 42:  # la cd de un integrador ideal depende de la carga inicial del capacitor
        # El promedio (.meas avg) de ngspice 47 arrastra hasta 4·10⁻⁴ de la amplitud con este paso (17.34: −1.7 mV
        # sobre 4.4 V; la 44 da −0.29 mV); con un paso cuatro veces menor las dos versiones quedan en −0.7 mV.
        assert medido[0] == aprox(esperado.c0, rel=1e-3, abs=5e-4 * escala)
    # las respuestas publicadas son estos mismos coeficientes
    resultado = getattr(s, f'problema_17_{numero}')()
    clave = next(k for k in resultado if re.match(r'(V|I)o?\d|Vo|Io|I1', k))
    ordenes = [int(x) for x in re.findall(r'(\d+)', clave.split('[')[0])]
    assert resultado[clave] == aprox([2 * esperado.c(n) for n in ordenes], abs=1e-12)


def test_17_42_triangular():
    t = np.linspace(0, 2, 41)
    triangular = 12500 - 25000 * np.where(t <= 1, t, 2 - t)
    assert s.SALIDA_17_42.suma(t, 20001) == aprox(triangular, abs=0.5)


# --- 17.5 Potencia promedio y valores rms ---


def promedio(f, periodo, puntos=200000):
    """Valor medio de f en un período, por la regla del punto medio (exacta para sumas de senoides)."""
    t = (np.arange(puntos) + 0.5) * periodo / puntos
    return float(np.mean(f(t)))


def test_17_43():
    r = s.problema_17_43()

    def v(t):
        return s.senoides(t, s.V_17_43)

    def i(t):
        return s.senoides(t, s.I_17_43)

    periodo = 1 / 30
    assert r['a) Vrms [V]'] == aprox(math.sqrt(promedio(lambda t: v(t) ** 2, periodo)))
    assert r['b) Irms [A]'] == aprox(math.sqrt(promedio(lambda t: i(t) ** 2, periodo)))
    assert r['c) P [W]'] == aprox(promedio(lambda t: v(t) * i(t), periodo))


def test_17_44():
    r = s.problema_17_44()
    p = promedio(lambda t: s.senoides(t, s.V_17_44) * s.senoides(t, s.I_17_44), 2 * PI)
    assert r['a) P [W]'] == aprox(p)


def test_17_45_con_spice(spice, tmp_path):
    r = s.problema_17_45()
    periodo = 2 * PI / 1000
    lineas = [
        *senoidales('a', '0', [(100, 1000, 0), (50, 2000, 0), (25, 3000, 0)]),
        'R1 a b 10',
        'L1 b c 2m',
        'C1 c d 40u',
        'Vm d 0 0',
        'H1 x 0 Vm 1',
        'Rx x 0 1',
        *marcas(29 * periodo, 30 * periodo),
        f'.tran 1u {30 * periodo!r} 0 1u',
        f'.meas tran irms rms v(x) from={29 * periodo!r} to={30 * periodo!r}',
    ]
    v = correr(spice, tmp_path, 'p17_45', lineas)
    assert r['Ief [A]'] == aprox(v['irms'], rel=1e-4)
    assert r['P [W]'] == aprox(10 * v['irms'] ** 2, rel=2e-4)


def test_17_46_senoides_equivalentes():
    t = np.linspace(0, 5, 501)
    a = 5 * np.cos(3 * t) - 2 * np.cos(3 * t - PI / 3)
    b = 8 * np.sin(PI * t + PI / 4) + 10 * np.cos(PI * t - PI / 8)
    r = s.problema_17_46()
    numeros = [float(x) for x in re.findall(r'\d+\.\d+', r['a) 5 cos 3t − 2 cos(3t − π/3)'])]
    assert a == aprox(numeros[0] * np.cos(3 * t + math.radians(numeros[1])), abs=5e-3)
    numeros = [float(x) for x in re.findall(r'\d+\.\d+', r['b) 8 sen(πt + π/4) + 10 cos(πt − π/8)'])]
    assert b == aprox(numeros[0] * np.cos(PI * t - math.radians(numeros[1])), abs=5e-3)


def test_17_47():
    r = s.problema_17_47()
    onda = s.ONDA_17_47
    assert rms_quad(onda) ** 2 * 2e3 == aprox(r['P total [W]'])
    assert r['fracción de cd [%]'] == aprox(100 * coef_quad(onda, 0).real ** 2 / rms_quad(onda) ** 2)


def test_17_48_con_spice(spice, tmp_path):
    r = s.problema_17_48()
    periodo = 2 * PI / 10
    lineas = [
        *senoidales('0', 't', s.I_17_48, corriente=True),
        'C1 t 0 100u',
        'R1 t 0 2k',
        *marcas(29 * periodo, 30 * periodo),
        f'.tran 0.5m {30 * periodo!r} 0 0.5m',
        f'.meas tran vprom avg v(t) from={29 * periodo!r} to={30 * periodo!r}',
        f'.meas tran vrms rms v(t) from={29 * periodo!r} to={30 * periodo!r}',
        f'.meas tran v1 find v(t) at={29 * periodo + 0.1!r}',
    ]
    v = correr(spice, tmp_path, 'p17_48', lineas)
    assert r['V0, V1, V2 [V]'][0] == aprox(v['vprom'], rel=1e-4)
    assert r['b) P [W]'] == aprox(v['vrms'] ** 2 / 2e3, rel=2e-4)
    fasores = r['V0, V1, V2 [V]']
    t = 0.1
    valor = fasores[0] + sum((f * cmath.exp(1j * w * t)).real for f, w in zip(fasores[1:], (10, 20), strict=True))
    assert valor == aprox(v['v1'], rel=1e-4)


def test_17_49():
    r = s.problema_17_49()
    assert r['a) Zrms'] == aprox(rms_quad(s.ONDA_17_5))


# --- 17.6 Serie exponencial ---


def test_17_56_57_58_cn_desde_an_bn():
    n = np.arange(1, 8)
    assert s.SERIE_17_56.c(n) == aprox((1 / (n**2 + 1) - 1j * n / (n**2 + 1)) / 2)
    assert s.SERIE_17_57.c(n) == aprox(6 / (n**3 - 2) / 2)
    assert s.SERIE_17_57.c0 == 6 / (0 - 2)
    a = ((-1.0) ** n - 1) / (PI * n**2)
    b = (-1.0) ** n / n
    assert s.ONDA_17_58.c(n) == aprox((a - 1j * b) / 2)
    assert s.ONDA_17_58.c0 == aprox(PI / 4)


def test_17_59_signo_de_la_serie_impresa():
    t = np.linspace(0.05, 6, 40)
    n = np.arange(-3000, 3000)
    k = 2 * n + 1
    impresa = 0.5 - np.real(np.exp(-1j * np.multiply.outer(t, k)) @ (1j / (k * PI)))
    corregida = 0.5 + np.real(np.exp(-1j * np.multiply.outer(t, k)) @ (1j / (k * PI)))
    lejos = np.abs(np.sin(t)) > 0.05
    assert corregida[lejos] == aprox(s.ONDA_17_59_F.valor(t[lejos]), abs=2e-3)
    assert impresa[lejos] == aprox(1 - s.ONDA_17_59_F.valor(t[lejos]), abs=2e-3)
    # h(t) = 4 f(πt) − 2
    assert s.ONDA_17_59.valor(t) == aprox(4 * s.ONDA_17_59_F.valor(PI * t) - 2)


def test_17_61_valor_eficaz():
    r = s.problema_17_61()
    terminos = [(6, 0, 0), (4, 1, -50), (2, 2, -35), (1, 3, -25), (0.5, 4, -20)]
    assert r['b) Frms'] == aprox(math.sqrt(promedio(lambda t: s.senoides(t, terminos) ** 2, 2 * PI)))
    t = np.linspace(0, 6, 31)
    assert s.SERIE_17_61.suma(t, 6) == aprox(s.senoides(t, terminos))


def test_17_62_parte_alterna_impar():
    w0 = 1.3

    def v(t):
        return s.senoides(t, [(12, 0, 0), (10, 2 * w0, 90), (8, 4 * w0, -90), (5, 6 * w0, 90), (3, 8 * w0, -90)])

    t = np.linspace(0.1, 5, 50)
    assert v(-t) - 12 == aprox(-(v(t) - 12))
    assert not np.allclose(v(-t), -v(t)) and not np.allclose(v(-t), v(t))


def test_17_63_64_65_espectros():
    r = s.problema_17_63()
    a = [2 * coef_quad(s.ONDA_17_18_F2, n).real for n in range(1, 5)]
    assert r['A1…A4'] == aprox([abs(x) for x in a], abs=1e-10)
    assert r['φ1…φ4 [°]'] == [180.0 if x < -1e-9 else 0.0 for x in a]
    r = s.problema_17_64()
    t = np.linspace(0, 1, 21)
    impresa = 10 / PI * (1 + np.cos(2 * PI * t) / 2 + 2 / 3 * np.cos(4 * PI * t) - 2 / 15 * np.cos(6 * PI * t))
    reconstruida = sum(
        a * np.cos(w * t + math.radians(f)) for a, w, f in zip(r['An'], r['ω [rad/s]'], r['φn [°]'], strict=True)
    )
    assert reconstruida == aprox(impresa)
    r = s.problema_17_65()
    n = np.array([1, 3, 5, 7, 9])
    assert r['φn (n = 1, 3, 5, 7, 9) [°]'] == aprox(list(np.degrees(np.arctan(3 * n * PI / 20))))


# --- 17.7: los coeficientes «de PSpice», medidos con ngspice ---


def seno_angulo_medido(c, n_max):
    """Amplitudes y ángulos de seno a partir de los cn medidos."""
    amplitudes = [2 * abs(x) for x in c[1 : n_max + 1]]
    psi = [(math.degrees(cmath.phase(x)) + 90 + 180) % 360 - 180 for x in c[1 : n_max + 1]]
    return amplitudes, psi


SPICE_SENALES = {66: s.ONDA_17_4, 67: s.ONDA_17_20, 68: s.ONDA_17_7, 69: s.ONDA_17_16_V1}


@pytest.mark.parametrize('numero', sorted(SPICE_SENALES))
def test_coeficientes_de_senales_con_ngspice(spice, tmp_path, numero):
    onda = SPICE_SENALES[numero]
    r = getattr(s, f'problema_17_{numero}')()
    n_max = max(int(k[-1]) for k in r if k.startswith('A1…A'))
    lineas = [f'V1 a 0 {pwl(onda)}', 'R1 a 0 1']
    paso = onda.periodo / 4000
    c = fourier_tran(spice, tmp_path, f'p17_{numero}', lineas, 'a', onda.periodo, 3 * onda.periodo, n_max, paso)
    amplitudes, psi = seno_angulo_medido(c, n_max)
    assert c[0] == aprox(r['cd'], abs=1e-4)
    assert amplitudes == aprox(r[f'A1…A{n_max}'], abs=1e-4)
    for a, p, p_mod in zip(amplitudes, psi, r[f'ψ1…ψ{n_max} [°]'], strict=True):
        if a > 1e-3:
            assert p == aprox(p_mod, abs=0.05)


@pytest.mark.parametrize('numero', [70, 71])
def test_circuitos_de_la_seccion_17_7(spice, tmp_path, numero):
    base = {70: 40, 71: 39}[numero]
    lineas, salida = CIRCUITOS[base]
    pulso = 'V1 s 0 PULSE(2.5 7.5 0 1u 1u 0.999999 2)'
    fuente = [pulso] if numero == 71 else [f'V1 s 0 {pwl(s.ENTRADA_17_40)}']
    _, periodo, fin, _, paso = TRAN_CIRCUITOS[base]
    c = fourier_tran(spice, tmp_path, f'p17_{numero}', fuente + lineas[1:], salida, periodo, fin, 5, paso)
    r = getattr(s, f'problema_17_{numero}')()
    amplitudes, psi = seno_angulo_medido(c, 5)
    escala = r['A1…A5'][0]
    assert c[0] == aprox(r['cd'], rel=1e-3)
    assert amplitudes == aprox(r['A1…A5'], rel=2e-3, abs=2e-4 * escala)
    for a, p, p_mod in zip(amplitudes, psi, r['ψ1…ψ5 [°]'], strict=True):
        if a > 1e-2 * escala:
            assert p == aprox(p_mod, abs=0.2)


# --- 17.8 Aplicaciones y problemas de mayor extensión ---


def test_17_73():
    def v(t):
        return s.senoides(t, [(2, 2 * PI * 640e3, 0), (1, 2 * PI * 644e3, 0), (1, 2 * PI * 636e3, 0)])

    assert s.problema_17_73()['P [W]'] == aprox(promedio(lambda t: v(t) ** 2 / 10, 250e-6))


def test_17_74():
    def i(t):
        return (
            4
            + 6 * np.sin(100 * PI * t)
            + 8 * np.cos(100 * PI * t)
            - 3 * np.sin(200 * PI * t)
            - 4 * np.cos(200 * PI * t)
        )

    r = s.problema_17_74()
    assert r['b) P [W]'] == aprox(promedio(lambda t: 2 * i(t) ** 2, 0.02))
    numeros = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', r['a) i(t) [A]'])]
    t = np.linspace(0, 0.02, 41)
    reconstruida = (
        4
        + numeros[1] * np.cos(100 * PI * t - math.radians(numeros[3]))
        + numeros[4] * np.cos(200 * PI * t + math.radians(numeros[6]))
    )
    assert reconstruida == aprox(i(t), abs=1e-3)


def test_17_75_con_spice(spice, tmp_path):
    r = s.problema_17_75()
    c = r['C [µF]'] * 1e-6
    lineas = ['V1 s 0 PULSE(0 1 0 1n 1n 1m 10m)', 'R1 s o 2k', f'C1 o 0 {c!r}']
    coef = fourier_tran(spice, tmp_path, 'p17_75', lineas, 'o', 10e-3, 2.5, 1, 1e-5)
    assert coef[0] / (2 * abs(coef[1])) == aprox(50, rel=2e-3)
    # la entrada, con la fila 2 de la tabla 17.3 (2A/π, no 2A/T)
    entrada = s.trig(
        10e-3,
        [(-5e-3, -0.5e-3, s.cte(0)), (-0.5e-3, 0.5e-3, s.cte(1)), (0.5e-3, 5e-3, s.cte(0))],
        0.1,
        lambda n: 2 / (n * PI) * np.sin(n * PI / 10),
        lambda n: 0.0 * n,
    )
    assert coef_quad(entrada, 1) == aprox(entrada.c(1), abs=1e-12)
    assert r['A1 entrada [V]'] == aprox(2 * abs(coef_quad(entrada, 1)))


def test_17_76(spice, tmp_path):
    r = s.problema_17_76()
    rp = r['Rp = 10∥R [Ω]']
    salida = s.ONDA_17_76.filtrada(lambda x: rp / (rp + x))
    assert salida.rms() ** 2 == aprox(0.7 * rms_quad(s.ONDA_17_76) ** 2, rel=1e-5)
    assert s.potencia_17_76(rp) == aprox(salida.rms() ** 2, rel=1e-5)
    lineas = [
        f'V1 s 0 {pwl(s.ONDA_17_76)}',
        'L1 s o 1',
        'R1 o 0 10',
        f'R2 o 0 {r["R mínima [Ω]"]!r}',
        '.tran 1m 30 0 1m',
        '.meas tran vo rms v(o) from=28 to=30',
        '.meas tran vs rms v(s) from=28 to=30',
    ]
    v = correr(spice, tmp_path, 'p17_76', lineas)
    assert (v['vo'] / v['vs']) ** 2 == aprox(0.7, rel=1e-3)


def test_17_77():
    r = s.problema_17_77()

    def v(t):
        return s.senoides(t, s.V_17_77)

    t = np.linspace(0, 3, 31)
    original = (
        -2
        + 10 * np.cos(4 * t)
        + 8 * np.cos(6 * t)
        + 6 * np.cos(8 * t)
        - 5 * np.sin(4 * t)
        - 3 * np.sin(6 * t)
        - np.sin(8 * t)
    )
    assert v(t) == aprox(original)
    assert v(t + r['a) T [s]']) == aprox(v(t))
    assert r['b) Vprom [V]'] == aprox(promedio(v, PI), abs=1e-9)
    assert r['c) Vef [V]'] == aprox(math.sqrt(promedio(lambda t: v(t) ** 2, PI)))


def test_17_78():
    r = s.problema_17_78()
    assert (r['a) P [W]'] + r['b) Vcd [V]'] ** 2 / 5) == aprox(1.05 * r['a) P [W]'])


def test_17_79_y_17_80_programas():
    r = s.problema_17_79()
    n = np.arange(1, 11)
    assert r['b1…b10'] == aprox(list(40 / (n * PI) * (n % 2)), abs=1e-9)
    assert r['a1…a10'] == aprox([0.0] * 10, abs=1e-9)
    r = s.problema_17_80()
    assert r['c1…c10'] == aprox(list(s.ONDA_17_55.c(n)), abs=1e-12)
    assert r['c0'] == aprox(coef_quad(s.ONDA_17_55, 0).real)


def test_17_81():
    r = s.problema_17_81()
    onda = s.ONDA_17_81
    assert r['a) P [W]'] == aprox(rms_quad(onda) ** 2)
    assert r['b) c1…c4 [A]'] == aprox([coef_quad(onda, n).real for n in range(1, 5)], abs=1e-12)
    assert r['c) fracción de cd'] == aprox(8 / PI**2)
    assert r['d) fracción de n = 2'] == aprox(16 / (225 * PI**2))


def test_17_82():
    terminos = [(m * (1 if n == 0 else 2), n, th) for n, (m, th) in enumerate(s.C_17_82)]
    potencia = promedio(lambda t: s.senoides(t, terminos) ** 2 / 4, 2 * PI)
    assert s.problema_17_82()['P [W]'] == aprox(potencia)

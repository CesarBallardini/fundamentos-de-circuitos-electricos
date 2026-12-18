"""Pruebas de las soluciones del capítulo 18: completitud, forma y una comprobación independiente de cada problema.

1. Transformadas directas e inversas (18.1–18.35, 18.55): cada par del módulo se comprueba con la integral de la
   definición, ∫ f(t)e^(−jωt) dt, calculada aquí con Gauss-Legendre compuesto por tramos (cortados en los saltos de
   la señal) en tres frecuencias, más los impulsos de la señal. Las señales que no decaen (escalón, sgn, senoides,
   constantes) se integran con el factor e^(−ε|t|) en cuatro valores de ε y se extrapola a ε → 0 (Richardson): es
   la transformada como límite. El peso B de cada impulso B·δ(ω − ω0) se comprueba como lim πε·F_ε(ω0), y en
   ω = 0 se comprueba además que no falte ni sobre un impulso. Las señales que decaen como una potencia se integran
   con quad de peso coseno y seno (QAWF); las de transformada limitada en banda, con la integral inversa, que es
   finita. 4/t² (18.16a) se comprueba como la parte finita ∫ 4(cos ωt − 1)/t² dt.
2. Propiedades (18.18, 18.21, 18.22, 18.61): con señales de muestra gaussianas, integrando.
3. Convoluciones (18.30, 18.31, 18.35d): la integral ∫ x(λ)h(t − λ) dλ con quad, más los impulsos.
4. Circuitos (18.36–18.50, 18.59, 18.60): ngspice .tran con fuentes exponenciales, pulsos y rampas (.meas en
   varios instantes), ngspice .ac de un punto con las fuentes puestas en el valor de su transformada (para las
   respuestas dadas como transformada), y scipy.signal.lsim para los sistemas dados por H.
5. Parseval (18.51–18.57, 18.68, 18.69): la energía con quad en el tiempo y en la frecuencia.
6. Modulación y muestreo (18.58, 18.62–18.67): numpy.fft para las líneas de una señal de AM y para el aliasing,
   y la reconstrucción de senc(200πt) con sus muestras.
"""

import cmath
import functools
import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap18 as s
from scipy import signal
from scipy.integrate import quad

PI = math.pi
CANDIDATAS = (0.55, 1.45, 2.5, 3.3, 4.3, 5.6)  # frecuencias de prueba, en rad/s
EPSILONES = (0.08, 0.04, 0.02, 0.01, 0.005)
NODOS, PESOS = np.polynomial.legendre.leggauss(16)


def aprox(x, rel=1e-7, abs=1e-9):
    """Tolerancia de las comprobaciones numéricas."""
    return pytest.approx(x, rel=rel, abs=abs)


# --- Integración numérica de la transformada ---


def par_de(n, inciso):
    """El Par del inciso del problema n."""
    return getattr(s, f'pares_18_{n}')()[inciso]


def malla(a, b, cortes, paso=0.5, periodo=None):
    """Nodos y pesos de Gauss-Legendre compuesto en [a, b], con tramos que respetan los cortes (y sus repeticiones,
    si la señal es periódica).
    """
    finitos = [c for c in cortes if math.isfinite(c)]
    if periodo:
        finitos = [
            c + k * periodo for c in finitos for k in range(math.floor(a / periodo) - 1, math.ceil(b / periodo) + 2)
        ]
    bordes = {a, b, *np.arange(a, b, paso)} | {c for c in finitos if a < c < b}
    bordes = np.array(sorted(bordes))
    izquierda, derecha = bordes[:-1], bordes[1:]
    medio, mitad = (izquierda + derecha) / 2, (derecha - izquierda) / 2
    nodos = (medio[:, None] + mitad[:, None] * NODOS[None, :]).ravel()
    pesos = (mitad[:, None] * PESOS[None, :]).ravel()
    return nodos, pesos


def soporte(par, alcance):
    """Intervalo de integración: el soporte de la señal, con los extremos infinitos cortados en ±alcance."""
    finitos = [abs(c) for c in par.cortes if math.isfinite(c)]
    borde = max(finitos, default=0.0) + alcance
    a = par.cortes[0] if math.isfinite(par.cortes[0]) else -borde
    b = par.cortes[-1] if math.isfinite(par.cortes[-1]) else borde
    return a, b


def richardson(valores):
    """Extrapola a ε → 0 una sucesión calculada con ε, ε/2, ε/4, … (error en potencias enteras de ε)."""
    tabla = [np.asarray(v, dtype=complex) for v in valores]
    orden = 1
    while len(tabla) > 1:
        factor = 2**orden
        tabla = [(factor * fina - gruesa) / (factor - 1) for gruesa, fina in zip(tabla[:-1], tabla[1:], strict=True)]
        orden += 1
    return tabla[0]


@functools.cache
def muestras(n, inciso):
    """Nodos de integración y f(t)·peso de la parte regular del par (calculados una sola vez por par)."""
    par = par_de(n, inciso)
    alcance = 30 / min(EPSILONES) if par.limite else 40 / (par.decae or math.inf)
    a, b = soporte(par, alcance)
    t, peso = malla(a, b, par.cortes, periodo=par.periodo)
    return t, np.array([par.f(x) for x in t], dtype=complex) * peso


def regularizada(n, inciso, ws):
    """F_ε(ω) de la parte regular para cada ε de EPSILONES (filas), en las frecuencias ws (columnas)."""
    t, valores = muestras(n, inciso)
    nucleo = np.exp(-1j * np.multiply.outer(np.asarray(ws, dtype=float), t))
    return [nucleo @ (valores * np.exp(-eps * np.abs(t))) for eps in EPSILONES]


def regular_numerica(n, inciso, ws):
    """∫ f(t)e^(−jωt) dt de la parte regular, en las frecuencias ws (límite ε → 0 si la señal no decae)."""
    par = par_de(n, inciso)
    if not par.cortes:
        return np.zeros(len(ws), dtype=complex)
    if par.limite:
        return richardson(regularizada(n, inciso, ws))
    t, valores = muestras(n, inciso)
    return np.exp(-1j * np.multiply.outer(np.asarray(ws, dtype=float), t)) @ valores


def impulsos(par, w):
    """Transformada de los impulsos de la señal: Σ A(jω)ⁿe^(−jωt0)."""
    return sum(a * (1j * w) ** n * cmath.exp(-1j * w * t0) for a, t0, n in par.impulsos)


def lenta_numerica(par, w):
    """∫ f(t)e^(−jωt) dt de una señal real que decae como una potencia, con quad de peso coseno y seno."""
    par_ = lambda x: par.f(x) + par.f(-x)  # noqa: E731
    impar = lambda x: par.f(x) - par.f(-x)  # noqa: E731
    real = quad(par_, 0, np.inf, weight='cos', wvar=w)[0]
    imag = quad(impar, 0, np.inf, weight='sin', wvar=w)[0]
    return complex(real, -imag)


def inversa_en_banda(par, t):
    """(1/2π) ∫ F(ω)e^(jωt) dω sobre la banda de F, por tramos."""
    total = 0j
    for a, b in zip(par.banda[:-1], par.banda[1:], strict=True):
        real = quad(lambda w: (par.F(w) * cmath.exp(1j * w * t)).real, a, b, limit=200)[0]
        imag = quad(lambda w: (par.F(w) * cmath.exp(1j * w * t)).imag, a, b, limit=200)[0]
        total += complex(real, imag)
    return total / (2 * PI)


def frecuencias(par):
    """Tres frecuencias de prueba lejos (0.45 rad/s o más) de los impulsos de la transformada."""
    ws = [w for w in CANDIDATAS if all(abs(w - w0) >= 0.45 for _, w0 in par.lineas)]
    return ws[:3]


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_18_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 70))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_18_{n}')()
    assert resultado['metodo']
    assert [c for c in resultado if c not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '*' not in clave and '_' not in clave
        if clave not in ('metodo', 'nota'):
            assert '|' not in str(valor), (n, clave)  # dentro de una fórmula, la tabla lo volvería ‖
        valores = valor if isinstance(valor, list) else [valor]
        for x in valores:
            assert not isinstance(x, np.generic), (n, clave)
            if isinstance(x, (float, complex)):
                assert np.isfinite(x), (n, clave)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
            assert all(ord(c) >= 32 for c in valor), (n, clave)  # un «\f» mal escapado sería un salto de página
            assert '+ -' not in valor and '- -' not in valor, (n, clave, valor)
            assert not re.search(r'\[[^\]]*\]\(', valor), (n, clave)  # Markdown lo leería como enlace
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


# --- Secciones 18.2 y 18.3: pares directos e inversos ---

PARES = [
    (nombre.rsplit('_', 1)[1], inciso)
    for nombre, funcion in inspect.getmembers(s, inspect.isfunction)
    if re.fullmatch(r'pares_18_\d+', nombre)
    for inciso in funcion()
]


@pytest.mark.parametrize(('n', 'inciso'), [p for p in PARES if not par_de(*p).lenta])
def test_transformada_contra_la_integral_de_definicion(n, inciso):
    par = par_de(n, inciso)
    ws = frecuencias(par)
    numerica = regular_numerica(n, inciso, ws)
    tolerancia = 1e-6 if par.limite else 1e-9
    for w, valor in zip(ws, numerica, strict=True):
        esperado = complex(par.F(w))
        assert valor + impulsos(par, w) == pytest.approx(esperado, rel=tolerancia, abs=tolerancia), w


@pytest.mark.parametrize(('n', 'inciso'), [p for p in PARES if par_de(*p).limite])
def test_impulsos_en_frecuencia_como_limite(n, inciso):
    """B = lim πε·F_ε(ω0) en cada línea y en ω = 0 (que no falte ni sobre un impulso en el origen)."""
    par = par_de(n, inciso)
    lineas = {}
    for peso, w0 in par.lineas:
        lineas[w0] = lineas.get(w0, 0) + peso
    lineas.setdefault(0.0, 0.0)
    ws = sorted(lineas)
    filas = regularizada(n, inciso, ws)
    pesos = richardson([PI * eps * fila for eps, fila in zip(EPSILONES, filas, strict=True)])
    for w0, peso in zip(ws, pesos, strict=True):
        assert peso == pytest.approx(complex(lineas[w0]), abs=1e-5), w0


@pytest.mark.parametrize(('n', 'inciso'), [p for p in PARES if par_de(*p).lenta and not par_de(*p).banda])
def test_transformada_de_senales_de_decaimiento_lento(n, inciso):
    par = par_de(n, inciso)
    for w in (0.55, 1.45, 3.3):
        assert lenta_numerica(par, w) == aprox(complex(par.F(w)), rel=1e-7), w


@pytest.mark.parametrize(('n', 'inciso'), [p for p in PARES if par_de(*p).banda])
def test_inversa_de_transformadas_limitadas_en_banda(n, inciso):
    par = par_de(n, inciso)
    for t in (0.0, 0.37, -0.8, 1.3, 2.9, PI):
        assert inversa_en_banda(par, t) == aprox(complex(par.f(t)), rel=1e-8), t


def test_parte_finita_de_4_sobre_t_cuadrado_18_16a():
    """∫ 4(cos ωt − 1)/t² dt = −4π|ω|, la transformada generalizada de 4/t²."""
    corte = 50.0
    for w in (0.7, 1.9, 4.3):
        cerca = quad(lambda t, w=w: 4 * (math.cos(w * t) - 1) / t**2 if t else -2 * w**2, 0, corte, limit=500)[0]
        lejos = quad(lambda t: 4 / t**2, corte, np.inf, weight='cos', wvar=w)[0] - 4 / corte
        assert 2 * (cerca + lejos) == aprox(-4 * PI * abs(w), rel=1e-7)


def test_texto_de_18_16a():
    assert s.problema_18_16()['a) F(ω)'] == r'$-4\pi\lvert\omega\rvert$'


# --- Propiedades ---


def gaussiana(f, ws, a=-10.0, b=10.0):
    """∫ f(t)e^(−jωt) dt de una señal de soporte práctico [a, b]."""
    t, peso = malla(a, b, [])
    valores = np.array([f(x) for x in t], dtype=complex) * peso
    return np.exp(-1j * np.multiply.outer(np.asarray(ws, dtype=float), t)) @ valores


def test_propiedades_18_18():
    def f(t):
        return (1 + t) * math.exp(-(t**2))

    def derivada(t):
        return math.exp(-(t**2)) * (1 - 2 * t * (1 + t))

    ws = np.array([0.55, 1.45, 3.3])
    big = lambda w: gaussiana(f, w)  # noqa: E731
    t0, h = 0.8, 1e-4
    assert gaussiana(lambda t: f(t - t0), ws) == aprox(np.exp(-1j * ws * t0) * big(ws))
    assert gaussiana(derivada, ws) == aprox(1j * ws * big(ws))
    assert gaussiana(lambda t: f(-t), ws) == aprox(big(-ws))
    assert gaussiana(lambda t: t * f(t), ws) == aprox(1j * (big(ws + h) - big(ws - h)) / (2 * h), rel=1e-6)


def test_integral_de_senc_cuadrado_18_21():
    for a in (0.5, 1.0, 2.0):
        corte = 4000 / a
        bordes = np.linspace(0, corte, 4001)
        total = sum(
            quad(lambda w, a=a: (math.sin(a * w) / (a * w)) ** 2 if w else 1.0, x0, x1)[0]
            for x0, x1 in zip(bordes[:-1], bordes[1:], strict=True)
        )
        cola = 1 / (2 * a**2 * corte)  # ∫ sen²/(aω)² ≈ ½∫ 1/(aω)² más allá del corte
        assert 2 * (total + cola) == aprox(PI / a, rel=1e-6)


def test_modulacion_con_seno_18_22():
    w0 = 2.5
    ws = np.array([0.55, 1.45, 3.3])
    big = lambda w: math.sqrt(PI) * np.exp(-(np.asarray(w) ** 2) / 4)  # noqa: E731
    numerica = gaussiana(lambda t: math.exp(-(t**2)) * math.sin(w0 * t), ws)
    assert numerica == aprox(0.5j * (big(ws + w0) - big(ws - w0)))


def test_modulacion_18_61():
    w0 = 3.0
    ws = np.array([0.55, 1.45, 3.3])
    big = lambda w: math.sqrt(PI) * np.exp(-(np.asarray(w) ** 2) / 4)  # noqa: E731
    numerica = gaussiana(lambda t: (2 + math.cos(w0 * t)) * math.exp(-(t**2)), ws)
    assert numerica == aprox(2 * big(ws) + 0.5 * (big(ws - w0) + big(ws + w0)))


def test_periodica_18_20():
    """Los coeficientes cn de la onda cuadrada, contra la integral sobre un período."""
    for n in range(-5, 6):
        real = quad(lambda t, n=n: math.cos(n * t), 0, PI)[0]
        imag = quad(lambda t, n=n: -math.sin(n * t), 0, PI)[0]
        assert complex(real, imag) / (2 * PI) == aprox(complex(s.coeficiente_18_20(n)), abs=1e-12)


# --- Convoluciones ---


def convolucion(x, h, t, desde, hasta, impulsos_x=()):
    """∫ x(λ)h(t − λ) dλ entre desde y hasta (soporte práctico de x), más Σ A·h(t − t0) de los impulsos de x."""
    puntos = sorted({desde, hasta} | {p for p in (t, 0.0) if desde < p < hasta})
    total = sum(
        quad(lambda lam: x(lam) * h(t - lam), a, b, limit=200)[0]
        for a, b in zip(puntos[:-1], puntos[1:], strict=True)
        if b > a
    )
    return total + sum(a * h(t - t0) for a, t0 in impulsos_x)


def test_convoluciones_18_30_y_18_31():
    a, b = s.A_30, s.B_30
    pares30 = s.pares_18_30()
    pares31 = s.pares_18_31()
    for t in (-0.7, 0.4, 1.3, 2.6):
        # 18.30a: x = e^(−at)u(t) por h = 2δ + a sgn da y = sgn(t).
        x = lambda lam: math.exp(-a * lam) if lam >= 0 else 0.0  # noqa: E731
        y = convolucion(x, pares30['a'].f, t, 0.0, 40.0) + 2 * x(t)
        assert y == aprox(s.sgn(t), abs=1e-8)
        # 18.30b: x = e^(−t)u(t), h = δ − e^(−2t)u(t), y = e^(−2t)u(t).
        x = lambda lam: math.exp(-lam) if lam >= 0 else 0.0  # noqa: E731
        y = convolucion(x, pares30['b'].f, t, 0.0, 40.0) + x(t)
        assert y == aprox(math.exp(-2 * t) * s.u(t), abs=1e-8)
        # 18.30c: x = δ, y = h.
        assert pares30['c'].f(t) == aprox(math.exp(-a * t) * math.sin(b * t) * s.u(t))
        # 18.31a: x * e^(−at)u(t) = t e^(−at)u(t).
        h = lambda lam: math.exp(-a * lam) if lam >= 0 else 0.0  # noqa: E731
        assert convolucion(pares31['a'].f, h, t, 0.0, 40.0) == aprox(t * math.exp(-a * t) * s.u(t), abs=1e-8)
        # 18.31b: h = δ, x = y.
        assert pares31['b'].f(t) == (1.0 if -1 <= t < 1 else 0.0)
        # 18.31c: x * sgn = e^(−at)u(t).
        y = convolucion(pares31['c'].f, s.sgn, t, 0.0, 40.0, impulsos_x=[(0.5, 0.0)])
        assert y == aprox(math.exp(-a * t) * s.u(t), abs=1e-8)


def test_convolucion_18_35d():
    f = lambda lam: math.exp(-2 * lam) if lam >= 0 else 0.0  # noqa: E731
    for t in (0.3, 1.1, 2.7):
        assert convolucion(f, f, t, 0.0, 40.0) == aprox(t * math.exp(-2 * t))


# --- Sección 18.4: circuitos ---


def tran(spice, tmp_path, nombre, lineas, sondas, paso, fin, uic=True):
    """Corre un .tran y mide cada sonda (expresión de ngspice, instante) con .meas find … at=."""
    medidas = [f'.meas tran m{k} find {expresion} at={t}' for k, (expresion, t) in enumerate(sondas)]
    texto = '\n'.join([f'* {nombre}', *lineas, f'.tran {paso} {fin} 0 {paso}{" uic" if uic else ""}', *medidas])
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text(texto + '\n.end\n', encoding='utf-8')
    v = spice(ruta)
    return [v[f'm{k}'] for k in range(len(sondas))]


def ac(spice, tmp_path, nombre, lineas, w):
    """Corre un .ac de un punto en ω (rad/s) y devuelve todos los vectores complejos."""
    texto = '\n'.join([f'* {nombre}', *lineas, f'.ac lin 1 {w / (2 * PI)!r} {w / (2 * PI)!r}'])
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text(texto + '\n.end\n', encoding='utf-8')
    return spice(ruta)


def fuente_ac(valor):
    """Módulo y fase (grados) de un fasor, para AC de una fuente de ngspice."""
    return f'AC {abs(valor)!r} {math.degrees(cmath.phase(valor))!r}'


def comparar_tran(spice, tmp_path, nombre, lineas, sonda, funcion, instantes, paso=1e-3, fin=None, uic=True):
    """Compara la función del módulo con ngspice en los instantes dados."""
    fin = fin or max(instantes) + 0.1
    medidas = tran(spice, tmp_path, nombre, lineas, [(sonda, t) for t in instantes], paso, fin, uic)
    for t, medida in zip(instantes, medidas, strict=True):
        assert medida == pytest.approx(funcion(t), rel=1e-4, abs=1e-8), t


def test_18_36_contra_lsim():
    t = np.linspace(0, 6, 6001)
    _, salida, _ = signal.lsim(([2.0], [1.0, 2.0]), np.exp(-4 * t), t)
    vo = s.tiempo_18_36()['vo']
    for k in (500, 1500, 4000):
        assert salida[k] == pytest.approx(vo(t[k]), abs=1e-5)


def test_18_37_ac(spice, tmp_path):
    lineas = ['I1 0 1 AC 1', 'R1 1 0 2', 'L1 1 0 1', 'VM 1 2 0', 'R2 2 0 4']
    for w in (0.7, 3.1):
        v = ac(spice, tmp_path, 'p18_37', lineas, w)
        assert v['vm#branch'] == aprox(s.tiempo_18_37()['h'](1j * w), rel=1e-6, abs=1e-9)


def test_18_38_tran(spice, tmp_path):
    lineas = ['V1 s 0 PULSE(0 1 0 1n 1n 100 200)', 'R1 s a 1', 'VM a b 0', 'L1 b 0 1']
    comparar_tran(spice, tmp_path, 'p18_38', lineas, 'i(vm)', s.tiempo_18_38()['i'], (0.5, 1.0, 2.5))


def test_18_39_ac_y_entrada(spice, tmp_path):
    funciones = s.tiempo_18_39()
    lineas = ['V1 s 0 AC 1', 'R1 s a 1k', 'VM a b 0', 'L1 b 0 1m']
    for w in (0.7, 3.1):
        v = ac(spice, tmp_path, 'p18_39', lineas, w)
        real = quad(lambda t, w=w: (1 - t) * math.cos(w * t), 0, 1)[0]
        imag = quad(lambda t, w=w: -(1 - t) * math.sin(w * t), 0, 1)[0]
        entrada = complex(real, imag)
        assert funciones['Vs'](w) == aprox(entrada)
        assert funciones['I'](w) == aprox(v['vm#branch'] * entrada, rel=1e-6, abs=1e-12)


def test_18_40_tran(spice, tmp_path):
    lineas = ['V1 s 0 PWL(0 0 1 1 2 0)', 'R1 s a 2', 'C1 a b 1 ic=0', 'VM b 0 0']
    comparar_tran(spice, tmp_path, 'p18_40', lineas, 'i(vm)', s.tiempo_18_40()['i'], (0.5, 1.0, 1.5, 3.0))


def test_18_41_ac(spice, tmp_path):
    funciones = s.tiempo_18_41()
    for w in (0.7, 3.1):
        lineas = [
            f'V1 a 0 {fuente_ac(funciones["Vs"](w))}',
            'R1 a n 2',
            'C1 n 0 1',
            'L1 n 0 0.5',
            f'I1 0 n {fuente_ac(complex(funciones["Is"](w)))}',
        ]
        v = ac(spice, tmp_path, 'p18_41', lineas, w)
        assert v['n'] == aprox(funciones['V'](w), rel=1e-6)


def test_18_42_tran(spice, tmp_path):
    funciones = s.tiempo_18_42()
    base = ['R1 n 0 2', 'VM n k 0', 'L1 k 0 1']
    lineas = ['I1 0 n PWL(0 -1 1u 1 100 1)', *base]
    comparar_tran(spice, tmp_path, 'p18_42a', lineas, 'i(vm)', funciones['a'], (0.3, 1.0, 2.0), uic=False)
    lineas = ['I1 0 n PWL(0 0 1n 4 1 4 1.000000001 0)', *base]
    comparar_tran(spice, tmp_path, 'p18_42b', lineas, 'i(vm)', funciones['b'], (0.5, 1.5, 3.0), uic=False)


def test_18_43_tran(spice, tmp_path):
    lineas = ['I1 0 n EXP(5 0 1e-12 1 1000 1)', 'R1 n 0 40', 'C1 n 0 20m ic=0']
    comparar_tran(spice, tmp_path, 'p18_43', lineas, 'v(n)', s.tiempo_18_43()['vo'], (0.5, 2.0, 6.0))


def test_18_44_tran(spice, tmp_path):
    lineas = ['V1 s 0 PULSE(0 10 0 1n 1n 2 100)', 'R1 s a 2', 'R2 a 0 2', 'L1 a 0 1 ic=0']
    vo = s.tiempo_18_44()['vo']
    comparar_tran(spice, tmp_path, 'p18_44', lineas, 'v(a)', vo, (0.5, 1.0, 3.0))
    assert s.problema_18_44()['vo(1 s) [V]'] == aprox(5 / math.e)


def test_18_45_tran(spice, tmp_path):
    lineas = ['V1 s 0 EXP(10 0 1e-12 0.5 1000 1)', 'R1 s a 2', 'R2 a 0 2', 'VM a b 0', 'L1 b 0 1 ic=0']
    comparar_tran(spice, tmp_path, 'p18_45', lineas, 'i(vm)', s.tiempo_18_45()['i'], (0.5, 1.0, 3.0))


def test_18_46_ac(spice, tmp_path):
    funciones = s.tiempo_18_46()
    for w in (0.7, 3.1):
        lineas = [
            f'V1 a 0 {fuente_ac(funciones["V1"](w))}',
            'R1 a n 2',
            'C1 n m 0.25',
            f'V2 m 0 {fuente_ac(complex(funciones["V2"](w)))}',
            'VM n k 0',
            'L1 k 0 2',
        ]
        v = ac(spice, tmp_path, 'p18_46', lineas, w)
        assert v['vm#branch'] == aprox(funciones['Io'](w), rel=1e-6)


def test_18_47_tran(spice, tmp_path):
    lineas = ['I1 0 m EXP(8 0 1e-12 1 1000 1)', 'R1 m n 2', 'R2 n 0 1', 'C1 n 0 0.5 ic=0']
    comparar_tran(spice, tmp_path, 'p18_47', lineas, 'v(n)', s.tiempo_18_47()['vo'], (0.5, 1.0, 3.0))


def test_18_48_tran(spice, tmp_path):
    lineas = [
        'V1 s 0 EXP(2 0 1e-12 1 1000 1)',
        'R1 s m 20k',
        'C1 m o 20u ic=0',
        'E1 o 0 0 m 1e6',
        'VM o p 0',
        'RL p 0 20k',
    ]
    comparar_tran(spice, tmp_path, 'p18_48', lineas, 'i(vm)', s.tiempo_18_48()['io'], (0.5, 1.0, 4.0))


def test_18_49_ac(spice, tmp_path):
    lineas = ['V1 s 0 AC 1', 'L1 s a 2', 'R1 a 0 2', 'L2 b a 1', 'R2 b 0 1', f'K1 L1 L2 {1 / math.sqrt(2)!r}']
    v = ac(spice, tmp_path, 'p18_49', lineas, 1.0)
    assert v['b'] == aprox(s.fasor_18_49(), rel=1e-6)


def test_18_50_tran(spice, tmp_path):
    ancho = 1e-4
    lineas = [
        f'V1 s 0 PULSE(0 {2 / ancho!r} 0 1e-9 1e-9 {ancho - 1e-9!r} 100)',
        'R1 s p 1',
        'L1 p 0 1 ic=0',
        'L2 0 q 1 ic=0',
        'R2 q 0 1',
        'K1 L1 L2 0.5',
    ]
    vo = s.tiempo_18_50()['vo']
    sondas = [('v(q)', t) for t in (0.3, 1.0, 2.5)]
    medidas = tran(spice, tmp_path, 'p18_50', lineas, sondas, 1e-5, 2.6)
    for (_, t), medida in zip(sondas, medidas, strict=True):
        assert medida == pytest.approx(vo(t - ancho / 2), abs=1e-4), t


def test_18_59_contra_lsim():
    t = np.linspace(0, 8, 8001)
    sistema = ([2.0, 14.0], [1.0, 6.0, 8.0])  # 5/(s + 2) − 3/(s + 4) = (2s + 14)/(s² + 6s + 8)
    _, salida, _ = signal.lsim(sistema, 4 * np.exp(-t), t)
    funciones = s.tiempo_18_59()
    for k in (300, 1500, 5000):
        assert salida[k] == pytest.approx(funciones['vo'](t[k]), abs=1e-5)
    _, impulso = signal.impulse(sistema, T=t[:3001])
    assert 2 * impulso[1000] == pytest.approx(10 * math.exp(-2) - 6 * math.exp(-4), abs=1e-6)


def test_18_60_ac(spice, tmp_path):
    fasores = s.fasores_18_60()
    entradas = {2 * PI: 8 * cmath.exp(1j * math.radians(30)), 4 * PI: 5 * cmath.exp(-1j * math.radians(150))}
    for w, corriente in entradas.items():
        lineas = [f'I1 0 n {fuente_ac(corriente)}', 'C1 n 0 1', 'R1 n a 2', 'L1 a 0 1']
        v = ac(spice, tmp_path, 'p18_60', lineas, w)
        assert v['a'] == aprox(fasores[w], rel=1e-6)
    resultado = s.problema_18_60()
    assert resultado['V(2π) [mV]'] == aprox(fasores[2 * PI])


# --- Sección 18.5: Parseval ---


def energia_tiempo(f, desde, hasta, cortes=()):
    """∫ f² dt por tramos."""
    puntos = sorted({desde, hasta, *cortes})
    return sum(quad(lambda t: f(t) ** 2, a, b, limit=200)[0] for a, b in zip(puntos[:-1], puntos[1:], strict=True))


def energia_frecuencia(modulo2, desde=0.0, hasta=np.inf):
    """(1/π) ∫ |F|² dω entre desde y hasta (ω ≥ 0; la mitad negativa es simétrica)."""
    return quad(modulo2, desde, hasta, limit=200)[0] / PI


def test_parseval_18_51():
    funciones = s.tiempo_18_51()
    tiempo = 2 * energia_tiempo(funciones['i'], 0, 60)
    frecuencia = 2 * energia_frecuencia(lambda w: abs(funciones['I'](w)) ** 2)
    assert tiempo == aprox(s.problema_18_51()['W [J]'])
    assert frecuencia == aprox(s.problema_18_51()['W [J]'])


def test_parseval_18_52_a_18_55():
    assert energia_frecuencia(lambda w: 1 / (9 + w**2)) == aprox(s.problema_18_52()['J'])
    assert energia_tiempo(lambda t: math.exp(-3 * t), 0, 40) == aprox(s.problema_18_52()['J'])
    assert 2 * PI * energia_tiempo(lambda t: math.exp(-2 * abs(t)), -30, 30, [0]) == aprox(s.problema_18_53()['J'])
    assert PI * energia_frecuencia(lambda w: (4 / (4 + w**2)) ** 2) * 2 == aprox(s.problema_18_53()['J'])
    assert energia_tiempo(lambda t: 4 * math.exp(-t), 0, 60) == aprox(s.problema_18_54()['W [J]'])
    assert energia_frecuencia(lambda w: 16 / (1 + w**2)) == aprox(s.problema_18_54()['W [J]'])
    par = s.pares_18_55()['']
    assert energia_tiempo(par.f, 0, 70) == aprox(s.problema_18_55()['W [J]'])
    assert energia_frecuencia(lambda w: abs(par.F(w)) ** 2) == aprox(s.problema_18_55()['W [J]'])


def test_parseval_18_56_y_18_57():
    resultado = s.problema_18_56()
    total = energia_tiempo(lambda t: t * math.exp(-2 * t), 0, 40)
    banda = energia_frecuencia(lambda w: abs(1 / (2 + 1j * w) ** 2) ** 2, 0, 2)
    assert total == aprox(resultado['W [J]'])
    assert energia_frecuencia(lambda w: 1 / (4 + w**2) ** 2) == aprox(resultado['W [J]'])
    assert banda / total == aprox(resultado['fracción en |ω| ≤ 2'])
    resultado = s.problema_18_57()
    total = energia_tiempo(lambda t: 2 * math.exp(t), -60, 0)
    banda = energia_frecuencia(lambda w: abs(2 / (1 - 1j * w)) ** 2, 0, 5)
    assert total == aprox(resultado['W [J]'])
    assert 100 * banda / total == aprox(resultado['porcentaje en |ω| < 5 [%]'])


def test_parseval_18_68_y_18_69():
    resultado = s.problema_18_68()
    total = energia_tiempo(lambda t: 50 * math.exp(-2 * abs(t)), -30, 30, [0])
    banda = energia_frecuencia(lambda w: (200 / (4 + w**2)) ** 2, 1, 5)
    assert total == aprox(resultado['W [J]'])
    assert 100 * banda / total == aprox(resultado['porcentaje [%]'])
    total = energia_tiempo(lambda t: 20 * math.exp(-4 * t), 0, 30)
    banda = energia_frecuencia(lambda w: 400 / (16 + w**2), 0, 2)
    assert banda / total == aprox(s.problema_18_69()['fracción'])


# --- Sección 18.7: modulación y muestreo ---


def picos(x, fs, cuantos):
    """Las frecuencias (Hz) de los picos más altos del espectro de x muestreada a fs."""
    espectro = np.abs(np.fft.rfft(x))
    frecuencias = np.fft.rfftfreq(len(x), 1 / fs)
    return sorted(frecuencias[np.argsort(espectro)[-cuantos:]])


def test_am_18_58():
    fs, duracion = 40000.0, 1.0
    t = np.arange(int(fs * duracion)) / fs
    f = 10 * (1 + 4 * np.cos(200 * PI * t)) * np.cos(PI * 1e4 * t)
    resultado = s.problema_18_58()
    esperadas = [
        resultado[c] for c in ('banda lateral inferior [Hz]', 'portadora [Hz]', 'banda lateral superior [Hz]')
    ]
    assert picos(f, fs, 3) == aprox(esperadas)


def test_am_18_62_y_estaciones():
    resultado = s.problema_18_62()
    fc, voz = 10e6, (400.0, 3500.0)
    assert s.LATERALES_18_62['superior'] == aprox((fc + voz[0], fc + voz[1]))
    assert s.LATERALES_18_62['inferior'] == aprox((fc - voz[1], fc - voz[0]))
    for banda in ('superior', 'inferior'):
        extremos = [float(x.replace(' ', '')) * 1e3 for x in resultado[f'lateral {banda} [kHz]'].split(' a ')]
        assert extremos == aprox(list(s.LATERALES_18_62[banda]))
    assert s.problema_18_63()['estaciones'] == round((1600e3 - 540e3) / 10e3)
    assert s.problema_18_64()['estaciones'] == round((108e6 - 88e6) / 200e3)


def test_aliasing_18_65_y_18_66():
    """Un tono de 3.4 kHz se ve en 3.4 kHz muestreado por encima de la tasa de Nyquist y en otra parte por debajo."""
    nyquist = s.problema_18_65()['tasa de Nyquist [Hz]']
    assert nyquist == 2 * 3400.0
    for fs, aparente in ((1.25 * nyquist, 3400.0), (0.9 * nyquist, 0.9 * nyquist - 3400.0)):
        t = np.arange(int(fs)) / fs  # un segundo: resolución de 1 Hz
        assert picos(np.cos(2 * PI * 3400.0 * t), fs, 1)[0] == pytest.approx(aparente, abs=1.0)
    assert s.problema_18_66()['período máximo de muestreo [s]'] == aprox(1 / (2 * 4.5e6))


def test_senc_18_67():
    """Espectro limitado a 100 Hz (integral inversa) y reconstrucción con muestras a la tasa de Nyquist."""
    resultado = s.problema_18_67()
    w_max = 2 * PI * resultado['tasa de Nyquist [Hz]'] / 2
    g = lambda t: 1.0 if t == 0 else math.sin(200 * PI * t) / (200 * PI * t)  # noqa: E731
    for t in (0.0013, 0.0071, 0.021):
        inversa = quad(lambda w, t=t: (PI / (200 * PI)) * math.cos(w * t), -w_max, w_max)[0] / (2 * PI)
        assert inversa == aprox(g(t))
    ts = resultado['período de Nyquist [s]']
    n = np.arange(-2000, 2001)
    muestras = np.array([g(k * ts) for k in n])
    for t in (0.0013, 0.0071, 0.021):
        reconstruida = float(np.sum(muestras * np.sinc((t - n * ts) / ts)))
        assert reconstruida == pytest.approx(g(t), abs=1e-4)
    lento = 1.5 * ts  # por debajo de la tasa de Nyquist: la reconstrucción falla
    muestras = np.array([g(k * lento) for k in n])
    reconstruida = float(np.sum(muestras * np.sinc((0.0013 - n * lento) / lento)))
    assert abs(reconstruida - g(0.0013)) > 1e-2

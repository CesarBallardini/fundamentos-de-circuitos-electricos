"""Soluciones de los problemas de fin de capítulo del capítulo 17, «Las series de Fourier».

Cada función problema_17_N() resuelve un problema y devuelve un dict con las magnitudes pedidas, más 'metodo' y, si
corresponde, 'nota'. Los coeficientes se dan en forma cerrada (fórmulas en n, deducidas a mano) y con sus primeros
valores numéricos.

Convenciones, las del libro:

- f(t) = a0 + Σ (an cos nω0t + bn sen nω0t), con ω0 = 2π/T;
- forma de amplitud y fase: f(t) = a0 + Σ An cos(nω0t + φn), con An∠φn = an − j·bn (referencia coseno);
- forma exponencial: f(t) = Σ cn e^(jnω0t), con cn = (an − j·bn)/2 y c(−n) = conj(cn);
- forma de seno y ángulo (la de PSpice y de `.four` de ngspice): An sen(nω0t + ψn), con ψn = φn + 90°.

Herramientas propias, sólo con NumPy:

- Serie: una serie de Fourier dada por c0 y por una función vectorizada cn(n) para n ≥ 1; da an, bn, An, φn, la
  suma truncada en cualquier instante, el valor eficaz por Parseval y la respuesta de un circuito lineal,
  armónica por armónica: c_n(salida) = H(jnω0)·c_n(entrada).
- Onda: una Serie que además conoce la forma de onda exacta, por tramos sobre un período. Las pruebas integran
  esos tramos con quad y con la FFT para comprobar las fórmulas cerradas.

Los fasores de las respuestas de los circuitos son de pico, con referencia coseno: V∠θ significa V cos(nω0t + θ).
"""

import cmath
import math

import numpy as np

TITULO = 'Las series de Fourier'
ARCHIVO = 'cap17-las-series-de-fourier'
SECCIONES = {
    '17.2': range(1, 17),
    '17.3': range(17, 32),
    '17.4': range(32, 43),
    '17.5': range(43, 50),
    '17.6': range(50, 66),
    '17.7': range(66, 72),
    '17.8': range(72, 77),
    'Mayor extensión': range(77, 83),
}
PROBLEMAS = range(1, 83)

PI = math.pi
ARMONICAS = 4000  # armónicas de las sumas truncadas que reconstruyen una forma de onda


# --- Series y ondas ---


class Serie:
    """Serie de Fourier de período T: c0 y cn(n) para n ≥ 1 (vectorizada); c(−n) = conj(c(n))."""

    def __init__(self, periodo, c0, cn):
        """Guarda el período, la componente de cd y la función de los coeficientes complejos."""
        self.periodo = float(periodo)
        self.c0 = float(np.real(c0))
        self._cn = cn

    @property
    def w0(self):
        """Frecuencia fundamental, en rad/s."""
        return 2 * PI / self.periodo

    def c(self, n):
        """Coeficiente complejo cn para un entero o un arreglo de enteros (también negativos y cero)."""
        n = np.asarray(n)
        m = np.abs(n)
        valor = np.asarray(self._cn(np.maximum(m, 1)), dtype=complex) * np.ones(np.shape(n))
        valor = np.where(n < 0, np.conj(valor), valor)
        valor = np.where(n == 0, self.c0, valor)
        return complex(valor) if valor.ndim == 0 else valor

    def a(self, n):
        """Coeficiente an = 2 Re cn (n ≥ 1)."""
        return 2 * np.real(self.c(n))

    def b(self, n):
        """Coeficiente bn = −2 Im cn (n ≥ 1)."""
        return -2 * np.imag(self.c(n))

    def amplitud(self, n):
        """An = |an − j·bn| = 2|cn| (n ≥ 1)."""
        return 2 * np.abs(self.c(n))

    def fase(self, n):
        """φn en grados, el ángulo de an − j·bn (referencia coseno)."""
        return np.degrees(np.angle(self.c(n)))

    def suma(self, t, armonicas=ARMONICAS):
        """La suma truncada c0 + Σ_{n=1}^{N} 2 Re(cn e^(jnω0t))."""
        t = np.asarray(t, dtype=float)
        n = np.arange(1, armonicas + 1)
        c = self.c(n)
        fase = np.exp(1j * self.w0 * np.multiply.outer(t, n))
        valor = self.c0 + 2 * np.real(fase @ c)
        return float(valor) if valor.ndim == 0 else valor

    def rms(self, armonicas=200000):
        """Valor eficaz por Parseval: sqrt(c0² + 2 Σ |cn|²)."""
        n = np.arange(1, armonicas + 1)
        return math.sqrt(self.c0**2 + 2 * float(np.sum(np.abs(self.c(n)) ** 2)))

    def filtrada(self, h):
        """La respuesta de un circuito de función de transferencia h(s): cn → h(jnω0)·cn."""
        c0 = 0.0 if self.c0 == 0 else self.c0 * h(0j)
        w0 = self.w0
        return Serie(self.periodo, c0, lambda n: h(1j * n * w0) * self._cn(n))


class Onda(Serie):
    """Serie con su forma de onda exacta: tramos (t0, t1, f) que cubren un período, f vectorizada."""

    def __init__(self, periodo, tramos, c0, cn):
        """Guarda los tramos, además de la serie."""
        super().__init__(periodo, c0, cn)
        self.tramos = tramos
        if abs(tramos[-1][1] - tramos[0][0] - self.periodo) > 1e-12:
            raise ValueError('los tramos no cubren exactamente un período')

    @property
    def puntos(self):
        """Los quiebres de un período, del origen al origen + T."""
        return [t0 for t0, _, _ in self.tramos] + [self.tramos[-1][1]]

    def valor(self, t):
        """La forma de onda exacta en t (extendida periódicamente)."""
        t = np.asarray(t, dtype=float)
        origen = self.tramos[0][0]
        tau = origen + np.mod(t - origen, self.periodo)
        y = np.zeros_like(tau)
        for t0, t1, f in self.tramos:
            y = np.where((tau >= t0) & (tau < t1), f(tau), y)
        return float(y) if y.ndim == 0 else y


def trig(periodo, tramos, a0, an, bn):
    """Onda a partir de a0, an(n) y bn(n) (vectorizadas, n ≥ 1)."""
    return Onda(periodo, tramos, a0, lambda n: (an(n) - 1j * bn(n)) / 2)


def expo(periodo, tramos, c0, cn):
    """Onda a partir de c0 y cn(n) (vectorizada, n ≥ 1)."""
    return Onda(periodo, tramos, c0, cn)


def cte(k):
    """Tramo constante."""
    return lambda t: np.full(np.shape(t), float(k))


def recta(t0, v0, t1, v1):
    """Tramo recto que pasa por (t0, v0) y (t1, v1)."""
    m = (v1 - v0) / (t1 - t0)
    return lambda t: v0 + m * (np.asarray(t, dtype=float) - t0)


def impares(n):
    """1 para n impar, 0 para n par (vectorizada)."""
    return np.mod(n, 2).astype(float)


def signo(n):
    """(−1)^n (vectorizada)."""
    return 1.0 - 2.0 * np.mod(n, 2)


# --- Texto de las respuestas ---


def _limpio(x, escala=1.0):
    """Un número (real o complejo) con los restos de redondeo puestos a cero; tipos de Python."""
    if isinstance(x, (complex, np.complexfloating)):
        re = _limpio(float(np.real(x)), max(escala, abs(x)))
        im = _limpio(float(np.imag(x)), max(escala, abs(x)))
        return complex(re, im) if im != 0 else re
    x = float(x)
    return 0.0 if abs(x) < 1e-12 * max(1.0, escala) else x


def lista(valores):
    """Lista de números de Python, con los restos de redondeo puestos a cero."""
    valores = list(np.atleast_1d(valores))
    escala = max((abs(v) for v in valores), default=1.0)
    return [_limpio(v, escala) for v in valores]


def coeficientes(serie, n_max=4, desde=1):
    """Las claves 'a1…aN' y 'b1…bN' de una serie."""
    n = np.arange(desde, n_max + 1)
    return {
        f'a{desde}…a{n_max}': lista(serie.a(n)),
        f'b{desde}…b{n_max}': lista(serie.b(n)),
    }


def espectro(serie, ns):
    """Las claves de amplitud y fase de los órdenes ns (las fases de amplitudes nulas se ponen en 0)."""
    ns = list(ns)
    amplitudes = lista(serie.amplitud(np.array(ns)))
    fases = [_limpio(f) if a else 0.0 for a, f in zip(amplitudes, lista(serie.fase(np.array(ns))), strict=True)]
    rotulo = f'n = {ns[0]}…{ns[-1]}' if ns == list(range(ns[0], ns[-1] + 1)) else 'n = ' + ', '.join(map(str, ns))
    return {f'An ({rotulo})': amplitudes, f'φn ({rotulo}) [°]': fases}


def exponencial(serie, n_max=3):
    """Las claves c0 y cn (n = 1…n_max) como fasores."""
    return {'c0': _limpio(serie.c0), f'c1…c{n_max}': lista(serie.c(np.arange(1, n_max + 1)))}


def fasores(serie, ns):
    """Los fasores de pico an − j·bn de los órdenes ns, con referencia coseno."""
    return lista(2 * serie.c(np.array(list(ns))))


def seno_angulo(serie, n_max):
    """Amplitudes y ángulos de seno ψn = φn + 90° (la forma de `.four`), n = 1…n_max."""
    n = np.arange(1, n_max + 1)
    amplitudes = lista(serie.amplitud(n))
    psi = [_limpio((f + 90 + 180) % 360 - 180) if a else 0.0 for a, f in zip(amplitudes, serie.fase(n), strict=True)]
    return {'cd': _limpio(serie.c0), f'A1…A{n_max}': amplitudes, f'ψ1…ψ{n_max} [°]': psi}


# --- 17.2 Series trigonométricas de Fourier ---

FUNCIONES_17_1 = {
    'a': (lambda t: np.cos(PI * t) + 2 * np.cos(3 * PI * t) + 3 * np.cos(5 * PI * t), 2.0),
    'b': (lambda t: np.sin(t) + 4 * np.cos(2 * PI * t), None),
    'c': (lambda t: np.sin(3 * t) * np.cos(4 * t), 2 * PI),
    'd': (lambda t: np.cos(t) ** 2, PI),
    'e': (lambda t: 4.2 * np.sin(0.4 * PI * t + 0.1745329) + 0.8 * np.sin(0.6 * PI * t + 0.8726646), 10.0),
    'f': (lambda t: np.full(np.shape(t), 10.0), None),
    'g': (lambda t: np.exp(-PI * t), None),
}


def problema_17_1():
    """Periodicidad de siete funciones; el período es 2π dividido por el máximo común divisor de las ω."""
    return {
        'a) T [s]': 2.0,
        'b)': 'no es periódica',
        'c) T [s]': 2 * PI,
        'd) T [s]': PI,
        'e) T [s]': 10.0,
        'f)': 'periódica con cualquier T: una constante no tiene período fundamental',
        'g)': 'no es periódica',
        'si se exige un período fundamental: f)': 'no es periódica',
        'metodo': 'Una suma de senoides es periódica si sus frecuencias son múltiplos enteros de una ω0 (su máximo '
        'común divisor) y entonces T = 2π/ω0: a) ω0 = π; b) 1 y 2π no tienen razón racional; c) sen 3t cos 4t = '
        '(sen 7t − sen t)/2, ω0 = 1; d) cos² t = (1 + cos 2t)/2, ω0 = 2; e) 0.4π y 0.6π, ω0 = 0.2π; g) la '
        'exponencial decrece siempre.',
        'nota': 'El enunciado admite dos lecturas para f), la constante 10. Si ser periódica sólo exige f(t + T) = '
        'f(t) para algún T > 0, la constante lo cumple con cualquier T y es periódica. Si además se exige un período '
        'fundamental, el menor T > 0 que lo cumple, no es periódica, porque ningún T es el mínimo.',
    }


ONDA_17_2 = trig(
    2 * PI,
    [(-PI, 0.0, lambda t: -t / PI), (0.0, PI, lambda t: t / PI)],
    0.5,
    lambda n: -4 / (PI**2 * n**2) * impares(n),
    lambda n: 0.0 * n,
)


def problema_17_2():
    """Síntesis de 1/2 − (4/π²)Σ cos nt/n² (n impar): la onda triangular |t|/π de período 2π."""
    t = np.linspace(-PI, PI, 2001)
    errores = [float(np.max(np.abs(ONDA_17_2.suma(t, n) - np.abs(t) / PI))) for n in (1, 5, 25)]
    return {
        'f(t)': r'$\dfrac{\lvert t\rvert}{\pi}$ en $-\pi < t < \pi$, $T = 2\pi$ s',
        'error máximo con n ≤ 1, 5, 25': errores,
        'metodo': 'Es la onda triangular de la tabla 17.3 con A = 1 y T = 2π: vale 0 en t = 0 y 1 en t = ±π, con '
        'tramos rectos; se suman los términos con NumPy hasta el orden N y se compara con ∣t∣/π.',
        'nota': 'La gráfica pedida es la de la suma truncada; el error máximo, en los vértices, decae como 1/N.',
    }


ONDA_17_3 = trig(
    4.0,
    [(0.0, 1.0, cte(5)), (1.0, 2.0, cte(10)), (2.0, 4.0, cte(0))],
    3.75,
    lambda n: -5 * np.sin(n * PI / 2) / (n * PI),
    lambda n: (5 + 5 * np.cos(n * PI / 2) - 10 * np.cos(n * PI)) / (n * PI),
)


def problema_17_3():
    """Escalera de 5 y 10 de un segundo cada uno y dos segundos en cero; T = 4 s."""
    return {
        'a0': 3.75,
        'an': r'$-\dfrac{5}{n\pi}\,\text{sen}\dfrac{n\pi}{2}$',
        'bn': r'$\dfrac{5}{n\pi}\left(1 + \cos\dfrac{n\pi}{2} - 2\cos n\pi\right)$',
        **coeficientes(ONDA_17_3),
        **espectro(ONDA_17_3, range(1, 7)),
        'metodo': 'T = 4, ω0 = π/2; integrales de (17.8) y (17.9) por tramos constantes, ∫cos = sen/ω. Espectros: '
        'An∠φn = an − j·bn.',
    }


ONDA_17_4 = trig(2.0, [(0.0, 2.0, recta(0, 10, 2, 0))], 5.0, lambda n: 0.0 * n, lambda n: 10 / (n * PI))


def problema_17_4():
    """Diente de sierra que cae de 10 a 0 en 2 s y salta otra vez a 10."""
    return {
        'f(t)': r'$5 + \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{1}{n}\,\text{sen}\,n\pi t$',
        **espectro(ONDA_17_4, range(1, 5)),
        'metodo': 'f = 10 − 5t en 0 < t < 2 (ω0 = π): es 10 menos el diente de sierra de la tabla 17.3 con A = 10; '
        'a0 = 5, an = 0, bn = 10/(nπ). An = 10/(nπ) y φn = −90° (senos puros).',
    }


ONDA_17_5 = trig(
    2 * PI, [(0.0, PI, cte(1)), (PI, 2 * PI, cte(-2))], -0.5, lambda n: 0.0 * n, lambda n: 6 / (n * PI) * impares(n)
)


def problema_17_5():
    """Cuadrada asimétrica: 1 en el primer semiperíodo y −2 en el segundo, T = 2π."""
    return {
        'z(t)': r'$-\dfrac12 + \dfrac{6}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{1}{n}\,\text{sen}\,nt$',
        **coeficientes(ONDA_17_5, 5),
        'metodo': 'a0 = (1 − 2)/2; an = 0; bn = (1/π)[(1 − cos nπ)/n + 2(1 − cos nπ)/n] = 6/(nπ) para n impar. Es '
        '−1/2 más una cuadrada de ±1.5, impar y de media onda.',
    }


ONDA_17_6 = trig(
    2 * PI, [(0.0, PI, cte(5)), (PI, 2 * PI, cte(10))], 7.5, lambda n: 0.0 * n, lambda n: -10 / (n * PI) * impares(n)
)


def problema_17_6():
    """5 en el primer semiperíodo y 10 en el segundo, T = 2π."""
    return {
        'f(t)': r'$7.5 - \dfrac{10}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{1}{n}\,\text{sen}\,nt$',
        **coeficientes(ONDA_17_6, 5),
        'metodo': 'a0 = (5 + 10)/2; an = 0; bn = (1/π)[5(1 − cos nπ) − 10(1 − cos nπ)]/n = −10/(nπ) para n impar.',
    }


ONDA_17_7 = trig(
    3.0,
    [(0.0, 2.0, cte(2)), (2.0, 3.0, cte(-1))],
    1.0,
    lambda n: 3 / (n * PI) * np.sin(4 * n * PI / 3),
    lambda n: 3 / (n * PI) * (1 - np.cos(4 * n * PI / 3)),
)


def problema_17_7():
    """2 durante dos segundos y −1 durante uno; T = 3 s."""
    return {
        'a0': 1.0,
        'an': r'$\dfrac{3}{n\pi}\,\text{sen}\dfrac{4n\pi}{3}$',
        'bn': r'$\dfrac{3}{n\pi}\left(1 - \cos\dfrac{4n\pi}{3}\right)$',
        **coeficientes(ONDA_17_7, 4),
        **espectro(ONDA_17_7, range(1, 5)),
        'metodo': 'T = 3, ω0 = 2π/3; a0 = (2·2 − 1)/3; an y bn por tramos, con sen 2nω0 = sen(4nπ/3) y '
        'sen 3nω0 = 0. Las armónicas múltiplos de 3 se anulan.',
    }


ONDA_17_8 = expo(
    2.0,
    [(0.0, 1.0, recta(0, 5, 1, 0)), (1.0, 2.0, cte(0))],
    1.25,
    lambda n: 2.5 * ((1 - signo(n)) / (n * PI) ** 2 - 1j / (n * PI)),
)


def problema_17_8():
    """Rampa que cae de 5 a 0 en 1 s y queda en cero otro segundo; T = 2 s."""
    return {
        'cn': r'$\dfrac52\left[\dfrac{1 - (-1)^n}{n^2\pi^2} - \dfrac{j}{n\pi}\right]$, $n \neq 0$',
        **exponencial(ONDA_17_8),
        'f(t)': r'$\displaystyle\sum_{n=-\infty}^{\infty} c_n e^{jn\pi t}$',
        'metodo': 'cn = (1/2)∫ 5(1 − t)e^(−jnπt) dt de 0 a 1, por partes: ∫(1 − t)e^(−jat) = 1/(ja) + '
        '(1 − e^(−ja))/a², con a = nπ; c0 = área/T = 2.5/2.',
    }


ONDA_17_9 = trig(
    8.0,
    [(-4.0, -2.0, cte(0)), (-2.0, 2.0, lambda t: 10 * np.cos(PI * t / 4)), (2.0, 4.0, cte(0))],
    10 / PI,
    lambda n: np.where(n == 1, 5.0, 20 * np.cos(n * PI / 2) / (PI * (1 - n**2 + (n == 1)))),
    lambda n: 0.0 * n,
)


def problema_17_9():
    """Coseno de pico 10 rectificado en media onda, T = 8 s (pulsos de −2 a 2)."""
    return {
        'a0': 10 / PI,
        'an': r'$a_1 = 5$; $a_n = \dfrac{20\cos(n\pi/2)}{\pi(1 - n^2)}$, $n \geq 2$',
        'bn': 0.0,
        'a1…a4': lista(ONDA_17_9.a(np.arange(1, 5))),
        'metodo': 'Función par (bn = 0), ω0 = π/4; an = (4/T)∫ 10 cos(πt/4) cos(nπt/4) dt de 0 a 2, con el producto '
        'de cosenos como suma.',
        'nota': 'Los tres primeros términos armónicos son n = 1, 2, 3: a1 = 5, a2 = 2.122 y a3 = 0; si se cuentan '
        'sólo los no nulos, el tercero es a4 = −0.4244. Las armónicas impares mayores que 1 se anulan.',
    }


ONDA_17_10 = expo(2 * PI, [(0.0, PI, cte(1)), (PI, 2 * PI, cte(0))], 0.5, lambda n: -1j / (n * PI) * impares(n))


def problema_17_10():
    """Pulso de altura Vo durante medio período (T = 2π)."""
    return {
        'cn': r'$-\dfrac{jV_o}{n\pi}$ para $n$ impar; 0 para $n$ par $\neq 0$; $c_0 = \dfrac{V_o}{2}$',
        'v(t)': r'$\dfrac{V_o}{2} - \dfrac{jV_o}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{1}{n}e^{jnt}$',
        'c1, c3 con Vo = 1': lista(ONDA_17_10.c(np.array([1, 3]))),
        'metodo': 'cn = (1/2π)∫ Vo e^(−jnt) dt de 0 a π = Vo(1 − e^(−jnπ))/(j2πn); la suma va sobre los n impares '
        'positivos y negativos.',
    }


ONDA_17_11 = expo(
    4.0,
    [(-1.0, 0.0, recta(-1, 0, 0, 1)), (0.0, 1.0, cte(1)), (1.0, 3.0, cte(0))],
    3 / 8,
    lambda n: (1j * np.exp(-1j * n * PI / 2) / (n * PI / 2) + (1 - np.exp(1j * n * PI / 2)) / (n * PI / 2) ** 2) / 4,
)


def problema_17_11():
    """Rampa de 0 a 1 en −1 < t < 0, 1 en 0 < t < 1 y cero hasta t = 3; T = 4 s."""
    return {
        'cn': r'$\dfrac14\left[\dfrac{j e^{-jn\pi/2}}{n\pi/2} + \dfrac{1 - e^{jn\pi/2}}{(n\pi/2)^2}\right]$, '
        r'$n \neq 0$; $c_0 = \dfrac38$',
        **exponencial(ONDA_17_11),
        'y(t)': r'$\displaystyle\sum_{n=-\infty}^{\infty} c_n e^{jn\pi t/2}$',
        'metodo': 'ω0 = π/2; cn = (1/4)[∫(t + 1)e^(−jat) de −1 a 0 + ∫e^(−jat) de 0 a 1], con a = nπ/2 e '
        'integración por partes; c0 = área/T = 1.5/4.',
    }


ONDA_17_12 = trig(
    2 * PI, [(0.0, 2 * PI, lambda t: t * (2 * PI - t))], 2 * PI**2 / 3, lambda n: -4 / n**2, lambda n: 0.0 * n
)


def problema_17_12():
    """Arcos de parábola t(2π − t) en cada período de 2π."""
    return {
        'v(t) [V]': r'$\dfrac{2\pi^2}{3} - 4\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos nt}{n^2}$',
        'a0 [V]': 2 * PI**2 / 3,
        **coeficientes(ONDA_17_12, 3),
        'metodo': 'a0 = (1/2π)∫(2πt − t²)dt = 2π²/3; con ∫t cos nt = 0, ∫t² cos nt = 4π/n², ∫t sen nt = −2π/n y '
        '∫t² sen nt = −4π²/n (de 0 a 2π): an = −4/n² y bn = 0 (la onda es par respecto de t = π).',
    }


ONDA_17_13 = trig(
    2 * PI,
    [(0.0, PI, lambda t: 10 * np.sin(t)), (PI, 2 * PI, lambda t: 20 * np.sin(t - PI))],
    30 / PI,
    lambda n: 60 / (PI * (1 - n**2 + (n == 1))) * (1 - impares(n)),
    lambda n: np.where(n == 1, -5.0, 0.0),
)


def problema_17_13():
    """Semiondas senoidales positivas de 10 y 20 de pico, alternadas; T = 2π."""
    return {
        'h(t)': r'$\dfrac{30}{\pi} - 5\,\text{sen}\,t - \dfrac{60}{\pi}\displaystyle\sum_{n\ \text{par}}'
        r'\dfrac{\cos nt}{n^2 - 1}$',
        'a0': 30 / PI,
        **coeficientes(ONDA_17_13, 4),
        'metodo': 'h = 15∣sen t∣ − 5 sen t (en 0 < t < π da 10 sen t y en π < t < 2π, −20 sen t = 20 sen(t − π)); '
        '15∣sen t∣ es la rectificada de onda completa de la tabla 17.3 con A = 15.',
    }


SERIE_17_14 = Serie(PI, 2.0, lambda n: 10 / (n**3 + 1) * np.exp(1j * n * PI / 4) / 2)


def problema_17_14():
    """Serie 2 + Σ 10/(n³ + 1) cos(2nt + nπ/4) en forma de coseno y seno."""
    return {
        'f(t)': r'$2 + \displaystyle\sum_{n=1}^{\infty}\dfrac{10}{n^3 + 1}\left(\cos\dfrac{n\pi}{4}\cos 2nt - '
        r'\text{sen}\dfrac{n\pi}{4}\,\text{sen}\,2nt\right)$',
        'an': r'$\dfrac{10\cos(n\pi/4)}{n^3 + 1}$',
        'bn': r'$-\dfrac{10\,\text{sen}(n\pi/4)}{n^3 + 1}$',
        **coeficientes(SERIE_17_14, 3),
        'metodo': 'cos(x + θ) = cos θ cos x − sen θ sen x, con x = 2nt y θ = nπ/4.',
    }


SERIE_17_15 = Serie(PI / 5, 10.0, lambda n: (4 / (n**2 + 1) - 1j / n**3) / 2)


def problema_17_15():
    """Serie 10 + Σ [4/(n² + 1) cos 10nt + (1/n³) sen 10nt] en forma de amplitud y fase."""
    n = np.arange(1, 4)
    return {
        'An': r'$\sqrt{\dfrac{16}{(n^2 + 1)^2} + \dfrac{1}{n^6}}$',
        'a) φn': r'$-\tan^{-1}\dfrac{n^2 + 1}{4n^3}$, con $f = 10 + \sum A_n\cos(10nt + \phi_n)$',
        'b) θn': r'$\tan^{-1}\dfrac{4n^3}{n^2 + 1}$, con $f = 10 + \sum A_n\,\text{sen}(10nt + \theta_n)$',
        'A1…A3': lista(SERIE_17_15.amplitud(n)),
        'a) φ1…φ3 [°]': lista(SERIE_17_15.fase(n)),
        'b) θ1…θ3 [°]': lista(SERIE_17_15.fase(n) + 90),
        'metodo': 'an cos x + bn sen x = An cos(x + φn) con An∠φn = an − j·bn, y = An sen(x + θn) con θn = φn + 90°.',
    }


ONDA_17_16_V1 = trig(
    2.0,
    [(-1.0, 0.0, lambda t: -t), (0.0, 1.0, lambda t: t)],
    0.5,
    lambda n: -4 / (PI**2 * n**2) * impares(n),
    lambda n: 0.0 * n,
)
ONDA_17_16 = trig(
    4.0,
    [(-1.0, 1.0, lambda t: t), (1.0, 3.0, lambda t: 2 - t)],
    0.0,
    lambda n: 0.0 * n,
    lambda n: 8 / (PI**2 * n**2) * impares(n) * (1 - 2 * np.mod((n - 1) // 2, 2)),
)


def problema_17_16():
    """La triangular v2 (±1, T = 4) a partir de la serie de la triangular v1 (0 a 1, T = 2)."""
    return {
        'v2(t) [V]': r'$\dfrac{8}{\pi^2}\displaystyle\sum_{n\ \text{impar}}\dfrac{(-1)^{(n-1)/2}}{n^2}\,'
        r'\text{sen}\dfrac{n\pi t}{2}$',
        **coeficientes(ONDA_17_16, 5),
        'metodo': 'v2(t) = 2·v1((t + 1)/2) − 1 (doble amplitud, doble período, corrida un segundo y sin cd); en la '
        'serie de v1, cos(nπ(t + 1)/2) = −(−1)^((n−1)/2) sen(nπt/2) para n impar.',
    }


# --- 17.3 Consideraciones de simetría ---

FUNCIONES_17_17 = {
    'a': (lambda t: 1 + t, 'ninguna'),
    'b': (lambda t: t**2 - 1, 'par'),
    'c': (lambda t: np.cos(3 * PI * t) * np.sin(3 * PI * t), 'impar'),  # con n = 3 de muestra
    'd': (lambda t: np.sin(PI * t) ** 2, 'par'),
    'e': (lambda t: np.exp(-t), 'ninguna'),
}


def problema_17_17():
    """Paridad de cinco funciones."""
    return {
        'a) 1 + t': 'ninguna',
        'b) t² − 1': 'par',
        'c) cos nπt sen nπt': 'impar',
        'd) sen² πt': 'par',
        'e) e^(−t)': 'ninguna',
        'metodo': 'Se compara f(−t) con f(t) y con −f(t); c) es (1/2) sen 2nπt, impar; a) y e) suman una parte par y '
        'una impar no nulas (e^(−t) = cosh t − senh t).',
    }


ONDA_17_18_F1 = trig(
    2.0, [(0.0, 1.0, cte(2)), (1.0, 2.0, cte(-2))], 0.0, lambda n: 0.0 * n, lambda n: 8 / (n * PI) * impares(n)
)
ONDA_17_18_F2 = trig(
    3.0,
    [(0.0, 1.0, cte(1)), (1.0, 2.0, cte(2)), (2.0, 3.0, cte(1))],
    4 / 3,
    lambda n: 2 / (n * PI) * np.sin(n * PI / 3) * signo(n),
    lambda n: 0.0 * n,
)
ONDA_17_18_F3 = trig(
    4.0,
    [(-2.0, -1.0, lambda t: t), (-1.0, 0.0, lambda t: 2 + t), (0.0, 1.0, lambda t: 2 - t), (1.0, 2.0, lambda t: -t)],
    0.0,
    lambda n: (4 * np.sin(n * PI / 2) / (n * PI) + 8 / (n * PI) ** 2) * impares(n),
    lambda n: 0.0 * n,
)


def problema_17_18():
    """Tres ondas: cuadrada de ±2 (T = 2), pulsos de 2 sobre 1 (T = 3) y una par de tramos rectos (T = 4)."""
    return {
        'f1: ω0 [rad/s]': PI,
        'f1: simetría': 'impar y de media onda (cuarto de onda impar)',
        'f2: ω0 [rad/s]': 2 * PI / 3,
        'f2: simetría': 'par (el pulso de 1 < t < 2 se repite en −2 < t < −1)',
        'f3: ω0 [rad/s]': PI / 2,
        'f3: simetría': 'par y de media onda (cuarto de onda par)',
        'metodo': 'ω0 = 2π/T con T = 2, 3 y 4 s; se comparan f(−t) con ±f(t) y f(t + T/2) con −f(t).',
        'nota': 'f1: sólo bn de n impar, 8/(nπ); f2: sólo an (y cd 4/3); f3: sólo an de n impar, sin cd.',
    }


ONDA_17_19 = trig(
    4.0,
    [(0.0, 1.0, lambda t: t), (1.0, 2.0, lambda t: 2 - t), (2.0, 4.0, cte(0))],
    0.25,
    lambda n: 4 * (1 - np.cos(n * PI / 2)) * np.cos(n * PI / 2) / (n * PI) ** 2,
    lambda n: 4 * (1 - np.cos(n * PI / 2)) * np.sin(n * PI / 2) / (n * PI) ** 2,
)


def problema_17_19():
    """Triángulos de base 2 s y altura A, uno por período de 4 s, con vértice en t = 1."""
    return {
        'f(t)': r'$\dfrac{A}{4} + \displaystyle\sum_{n=1}^{\infty}\dfrac{4A}{n^2\pi^2}\left(1 - \cos\dfrac{n\pi}{2}'
        r'\right)\cos\dfrac{n\pi(t - 1)}{2}$',
        **coeficientes(ONDA_17_19, 4),
        'metodo': 'Se desplaza el origen al vértice: g(u) = A(1 − ∣u∣) es par y tiene an = 4A(1 − cos(nπ/2))/(n²π²); '
        'luego f(t) = g(t − 1), de modo que an = A·cos(nπ/2)·(…) y bn = A·sen(nπ/2)·(…). Valores con A = 1.',
        'nota': 'La figura no rotula la altura de los triángulos; se toma A = 1 y la serie escala con A.',
    }


ONDA_17_20 = trig(
    6.0,
    [(-1.0, 1.0, cte(0)), (1.0, 2.0, recta(1, 0, 2, 4)), (2.0, 4.0, cte(4)), (4.0, 5.0, recta(4, 4, 5, 0))],
    2.0,
    lambda n: 24 * (np.cos(2 * n * PI / 3) - np.cos(n * PI / 3)) / (n * PI) ** 2,
    lambda n: 0.0 * n,
)


def problema_17_20():
    """Trapecio de altura 4 (sube en 1 s, 2 s arriba, baja en 1 s) y 2 s en cero; T = 6 s, par."""
    n = np.array([1, 3, 5])
    estimado = 2.0 + float(np.sum(ONDA_17_20.a(n) * np.cos(n * PI / 3 * 2)))
    return {
        'f(t)': r'$2 + \dfrac{24}{\pi^2}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(2n\pi/3) - \cos(n\pi/3)}{n^2}'
        r'\cos\dfrac{n\pi t}{3}$',
        'a1, a3, a5': lista(ONDA_17_20.a(n)),
        'f(2) con cd y n = 1, 3, 5': estimado,
        'f(2) exacto': 4.0,
        'metodo': 'Par (bn = 0), ω0 = π/3; an = (4/T)[∫4(t − 1)cos ωt de 1 a 2 + ∫4 cos ωt de 2 a 3]; se anulan '
        'las armónicas pares (2, 4, 6…) además de bn.',
        'nota': 'Se toman como «tres primeras armónicas distintas de cero» las de n = 1, 3 y 5, más la cd.',
    }


ONDA_17_21 = trig(
    4.0,
    [(-2.0, -1.0, cte(0)), (-1.0, 0.0, recta(-1, 0, 0, 2)), (0.0, 1.0, recta(0, 2, 1, 0)), (1.0, 2.0, cte(0))],
    0.5,
    lambda n: 8 * (1 - np.cos(n * PI / 2)) / (n * PI) ** 2,
    lambda n: 0.0 * n,
)


def problema_17_21():
    """Triángulos de altura 2 y base 2 centrados en t = 0, uno cada 4 s."""
    return {
        'f(t)': r'$\dfrac12 + \dfrac{8}{\pi^2}\displaystyle\sum_{n=1}^{\infty}\dfrac{1 - \cos(n\pi/2)}{n^2}'
        r'\cos\dfrac{n\pi t}{2}$',
        **coeficientes(ONDA_17_21, 4),
        'metodo': 'Par, ω0 = π/2: a0 = área/T = 2/4; an = (4/T)∫2(1 − t)cos ωt dt de 0 a 1 = 2(1 − cos ω)/ω².',
    }


ONDA_17_22 = trig(
    4.0,
    [(-2.0, -1.0, cte(0)), (-1.0, 0.0, lambda t: -4 * t), (0.0, 1.0, lambda t: 4 * t), (1.0, 2.0, cte(0))],
    1.0,
    lambda n: 8 * np.sin(n * PI / 2) / (n * PI) + 16 * (np.cos(n * PI / 2) - 1) / (n * PI) ** 2,
    lambda n: 0.0 * n,
)


def problema_17_22():
    """Dos rampas en V: 4∣t∣ para ∣t∣ < 1 y cero hasta ∣t∣ = 2; T = 4 s."""
    return {
        'a0': 1.0,
        'an': r'$\dfrac{8}{n\pi}\,\text{sen}\dfrac{n\pi}{2} + \dfrac{16}{n^2\pi^2}\left(\cos\dfrac{n\pi}{2} - 1'
        r'\right)$',
        'bn': 0.0,
        'a1…a4': lista(ONDA_17_22.a(np.arange(1, 5))),
        'metodo': 'Par, ω0 = π/2; an = (4/T)∫4t cos ωt dt de 0 a 1 = 4[sen ω/ω + (cos ω − 1)/ω²].',
    }


ONDA_17_23 = trig(2.0, [(-1.0, 1.0, lambda t: t)], 0.0, lambda n: 0.0 * n, lambda n: -2 * signo(n) / (n * PI))


def problema_17_23():
    """Diente de sierra f = t en −1 < t < 1, T = 2."""
    return {
        'f(t)': r'$\dfrac{2}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{(-1)^{n+1}}{n}\,\text{sen}\,n\pi t$',
        **coeficientes(ONDA_17_23, 4),
        'metodo': 'Impar (a0 = an = 0), ω0 = π; bn = (4/T)∫t sen nπt dt de 0 a 1 = −2 cos nπ/(nπ).',
    }


ONDA_17_24 = trig(
    2 * PI,
    [(0.0, PI, lambda t: 1 + t / PI), (PI, 2 * PI, lambda t: t / PI - 3)],
    0.0,
    lambda n: 0.0 * n,
    lambda n: 2 / (n * PI) * (1 - 2 * signo(n)),
)


def problema_17_24():
    """Rampas de 1 a 2 en 0 < t < π y de −2 a −1 en π < t < 2π (impar, T = 2π)."""
    n = np.arange(1, 5)
    return {
        'bn': r'$\dfrac{2}{n\pi}\left[1 - 2(-1)^n\right]$ (an = 0, a0 = 0)',
        'a) a2': 0.0,
        'a) b2': float(ONDA_17_24.b(2)),
        'b) ω = 10 rad/s: An∠φn': _limpio(2 * ONDA_17_24.c(10)),
        'c) f(π/2) con n = 1…4': float(np.sum(ONDA_17_24.b(n) * np.sin(n * PI / 2))),
        'c) f(π/2) exacto': 1.5,
        'd)': r'en $t = \pi/2$: $\tfrac32 = \tfrac{6}{\pi}\left(1 - \tfrac13 + \tfrac15 - \cdots\right)$, de donde '
        r'$\tfrac{\pi}{4} = 1 - \tfrac13 + \tfrac15 - \cdots$',
        'metodo': 'Impar, ω0 = 1; bn = (2/π)∫(1 + t/π)sen nt dt de 0 a π. b) n = 10: b10 sen 10t = 0.06366 '
        'cos(10t + 90°). d) en t = π/2 sólo quedan los n impares, con sen(nπ/2) = (−1)^((n−1)/2).',
        'nota': 'No tiene simetría de media onda, por eso aparecen armónicas pares (bn = −2/(nπ)). En c) los cuatro '
        'primeros términos no nulos son n = 1…4, pero los pares valen 0 en t = π/2.',
    }


def _cn_17_25(n):
    """Coeficientes cn de la onda de 17.25 (n ≥ 1)."""
    th = 2 * n * PI / 3
    j = 1j * np.exp(-1j * th) / th - (1 - np.exp(-1j * th)) / th**2
    return (1 - np.exp(-2j * th)) * j / 3


ONDA_17_25 = expo(3.0, [(0.0, 1.0, lambda t: t), (1.0, 2.0, cte(0)), (2.0, 3.0, lambda t: 2 - t)], 0.0, _cn_17_25)


def problema_17_25():
    """Rampa de 0 a 1 en 0 < t < 1, cero en 1 < t < 2 y rampa de 0 a −1 en 2 < t < 3; T = 3 s."""
    return {
        'cn': r'$\dfrac{1 - e^{-j4n\pi/3}}{3}\left[\dfrac{je^{-j\theta}}{\theta} - \dfrac{1 - e^{-j\theta}}'
        r'{\theta^2}\right]$, $\theta = \dfrac{2n\pi}{3}$',
        'f(t)': r'$\displaystyle\sum_{n=1}^{\infty}\left(a_n\cos\dfrac{2n\pi t}{3} + b_n\,\text{sen}\dfrac{2n\pi t}{3}'
        r'\right)$, $a_n = 2\,\text{Re}\,c_n$, $b_n = -2\,\text{Im}\,c_n$',
        **coeficientes(ONDA_17_25, 4),
        'metodo': 'ω0 = 2π/3; el tramo de 2 < t < 3 es el primero negado y retardado 2 s, así que cn = (1/3)(1 − '
        'e^(−j2θ))·∫t e^(−jθt) dt de 0 a 1. a0 = 0 y las armónicas múltiplos de 3 se anulan.',
    }


ONDA_17_26 = trig(
    5.0,
    [(-1.0, 1.0, cte(0)), (1.0, 2.0, cte(5)), (2.0, 3.0, cte(10)), (3.0, 4.0, cte(5))],
    4.0,
    lambda n: -10 / (n * PI) * (np.sin(2 * n * PI / 5) + np.sin(4 * n * PI / 5)),
    lambda n: 0.0 * n,
)


def problema_17_26():
    """Escalones 5, 10, 5 de un segundo cada uno y dos segundos en cero; T = 5 s, par."""
    return {
        'f(t)': r'$4 - \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\text{sen}(2n\pi/5) + '
        r'\text{sen}(4n\pi/5)}{n}\cos\dfrac{2n\pi t}{5}$',
        'a1…a5': lista(ONDA_17_26.a(np.arange(1, 6))),
        'metodo': 'Par (bn = 0), ω0 = 2π/5; an = (2/T)Σ altura·(sen ω·t1 − sen ω·t0)/ω por tramos, y con '
        'sen(8nπ/5) = −sen(2nπ/5) y sen(6nπ/5) = −sen(4nπ/5).',
    }


ONDA_17_27 = trig(
    4.0,
    [(-1.0, 1.0, lambda t: t), (1.0, 3.0, cte(0))],
    0.0,
    lambda n: 0.0 * n,
    lambda n: -2 * np.cos(n * PI / 2) / (n * PI) + 4 * np.sin(n * PI / 2) / (n * PI) ** 2,
)


def problema_17_27():
    """Rampa f = t en −1 < t < 1 y cero en 1 < t < 3; T = 4 s."""
    n = np.arange(1, 6)
    return {
        'a) simetría': 'impar (sin media onda)',
        'b) a3': 0.0,
        'b) b3': float(ONDA_17_27.b(3)),
        'bn': r'$-\dfrac{2}{n\pi}\cos\dfrac{n\pi}{2} + \dfrac{4}{n^2\pi^2}\,\text{sen}\dfrac{n\pi}{2}$',
        'c) Frms con n = 1…5': math.sqrt(float(np.sum(ONDA_17_27.b(n) ** 2)) / 2),
        'c) Frms exacto': math.sqrt(1 / 6),
        'metodo': 'Impar, ω0 = π/2; bn = (4/T)∫t sen ωt dt de 0 a 1. c) Parseval con las cinco primeras armónicas, '
        'todas no nulas: Frms = sqrt(Σ bn²/2); el exacto es sqrt((1/4)∫t² dt de −1 a 1).',
    }


ONDA_17_28 = trig(
    2.0,
    [(0.0, 1.0, recta(0, 2, 1, 0)), (1.0, 2.0, recta(1, -2, 2, 0))],
    0.0,
    lambda n: 8 / (n * PI) ** 2 * impares(n),
    lambda n: 4 / (n * PI) * impares(n),
)


def problema_17_28():
    """Rampas de 2 a 0 en 0 < t < 1 y de −2 a 0 en 1 < t < 2 (T = 2, media onda)."""
    return {
        'v(t) [V]': r'$\displaystyle\sum_{n\ \text{impar}}\left(\dfrac{8}{n^2\pi^2}\cos n\pi t + \dfrac{4}{n\pi}\,'
        r'\text{sen}\,n\pi t\right)$',
        **coeficientes(ONDA_17_28, 5),
        'metodo': 'Media onda (a0 = 0, sólo n impar), ω0 = π; an = (4/T)∫2(1 − t)cos nπt dt de 0 a 1 = '
        '4(1 − cos nπ)/(nπ)², bn = (4/T)∫2(1 − t)sen nπt dt = 4/(nπ).',
    }


ONDA_17_29 = trig(
    2 * PI,
    [(0.0, PI, lambda t: -t), (PI, 2 * PI, lambda t: t - PI)],
    0.0,
    lambda n: 4 / (PI * n**2) * impares(n),
    lambda n: -2 / n * impares(n),
)


def problema_17_29():
    """Diente de sierra: −t en 0 < t < π y t − π en π < t < 2π (media onda)."""
    return {
        'f(t)': r'$\displaystyle\sum_{n\ \text{impar}}\left(\dfrac{4}{\pi n^2}\cos nt - \dfrac{2}{n}\,\text{sen}\,'
        r'nt\right)$',
        **coeficientes(ONDA_17_29, 5),
        'metodo': 'f(t + π) = −f(t): media onda, a0 = 0 y sólo n impar; an = (2/π)∫(−t)cos nt dt de 0 a π = '
        '2(1 − cos nπ)/(πn²), bn = (2/π)∫(−t)sen nt dt = 2 cos nπ/n.',
    }


def problema_17_30():
    """Los cn de las funciones pares e impares."""
    return {
        'a) f par': r'$c_n = \dfrac1T\displaystyle\int_{-T/2}^{T/2} f\cos n\omega_0t\,dt = \dfrac2T\int_0^{T/2}'
        r' f\cos n\omega_0t\,dt$',
        'b) f impar': r'$c_n = -\dfrac{j}{T}\displaystyle\int_{-T/2}^{T/2} f\,\text{sen}\,n\omega_0t\,dt = '
        r'-\dfrac{j2}{T}\int_0^{T/2} f\,\text{sen}\,n\omega_0t\,dt$',
        'metodo': 'cn = (1/T)∫f(cos nω0t − j sen nω0t)dt sobre un período centrado; si f es par, f·sen es impar y '
        'su integral se anula, y f·cos es par (el doble de la mitad); si f es impar, al revés.',
    }


def problema_17_31():
    """Escalamiento en el tiempo h(t) = f(αt)."""
    return {
        "a'n": 'an',
        "b'n": 'bn',
        "ω'0": 'α·ω0',
        'metodo': 'f(αt) = a0 + Σ[an cos(nω0αt) + bn sen(nω0αt)]: los coeficientes no cambian y la frecuencia '
        'fundamental se multiplica por α (el período se divide por α).',
        'nota': 'Vale para α > 0; con α < 0 la onda además se refleja y b′n = −bn.',
    }


# --- 17.4 Aplicaciones en circuitos ---
# Cada H_17_N(s) es la función de transferencia salida/entrada del circuito; vale para s complejo y para arreglos.


def h_17_32(s):
    """i/is: el divisor de corriente entre 1 Ω y la rama 2 Ω + 2 H."""
    return 1 / (3 + 2 * s)


ENTRADA_17_32 = Serie(2 * PI / 3, 1.0, lambda n: 1 / (2 * n**2))
SALIDA_17_32 = ENTRADA_17_32.filtrada(h_17_32)


def problema_17_32():
    """Fuente de corriente 1 + Σ cos(3nt)/n² A sobre 1 Ω en paralelo con 2 Ω + 2 H; i por la bobina."""
    return {
        'i(t) [A]': r'$\dfrac13 + \displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(3nt - \tan^{-1}2n)}'
        r'{3n^2\sqrt{1 + 4n^2}}$',
        'I1, I2, I3 [A]': fasores(SALIDA_17_32, range(1, 4)),
        'metodo': 'Divisor de corriente armónica por armónica: I = Is·1/(1 + 2 + j2ω) con ω = 3n; en cd la bobina '
        'es un corto e i = 1/3 A.',
    }


def h_17_33(s):
    """vo/vs: 10 Ω en serie con 2 H ∥ 1/4 F."""
    return 2 * s / (5 * s**2 + 2 * s + 10)


ENTRADA_17_33 = Serie(2.0, 3.0, lambda n: -2j / (n * PI))
SALIDA_17_33 = ENTRADA_17_33.filtrada(h_17_33)


def problema_17_33():
    """Tensión vs = 3 + (4/π)Σ sen(nπt)/n aplicada a 10 Ω en serie con 2 H ∥ 1/4 F; vo sobre el paralelo."""
    return {
        'vo(t) [V]': r'$\displaystyle\sum_{n=1}^{\infty}\dfrac{8\cos(n\pi t - \theta_n)}{\sqrt{(10 - 5n^2\pi^2)^2'
        r' + 4n^2\pi^2}}$, $\theta_n = 180^\circ - \tan^{-1}\dfrac{2n\pi}{5n^2\pi^2 - 10}$',
        'Vo1, Vo2, Vo3 [V]': fasores(SALIDA_17_33, range(1, 4)),
        'metodo': 'H = Zp/(10 + Zp) con Zp = j2ω/(1 − 0.5ω²): H(s) = 2s/(5s² + 2s + 10); en cd la bobina '
        'cortocircuita la salida y vo no tiene cd.',
        'nota': 'Se usa la serie tal como está impresa, con todos los n; la resonancia del paralelo (1.414 rad/s) '
        'queda por debajo de la fundamental (π rad/s).',
    }


def h_17_34(s):
    """vo/v: 2 Ω y 1 H en serie con 0.5 F; vo sobre el capacitor."""
    return 2 / (s**2 + 2 * s + 2)


ENTRADA_17_34 = Serie(2 * PI, 0.0, lambda n: 10 / n**2 * np.exp(1j * n * PI / 4) / 2)
SALIDA_17_34 = ENTRADA_17_34.filtrada(h_17_34)


def problema_17_34():
    """Tensión v = Σ 10/n² cos(nt + nπ/4) en un RLC serie (2 Ω, 1 H, 0.5 F); vo sobre el capacitor."""
    return {
        'vo(t) [V]': r'$\displaystyle\sum_{n=1}^{\infty}\dfrac{20}{n^2\sqrt{n^4 + 4}}\cos\left(nt + \dfrac{n\pi}{4}'
        r' - \theta_n\right)$, $\theta_n = \tan^{-1}\dfrac{2n}{2 - n^2}$ (en el cuadrante de $2 - n^2 + j2n$)',
        'Vo1, Vo2, Vo3 [V]': fasores(SALIDA_17_34, range(1, 4)),
        'metodo': 'Divisor de tensión: H = (1/(jωC))/(R + jωL + 1/(jωC)) = 2/(2 − ω² + j2ω), con '
        '∣2 − n² + j2n∣ = sqrt(n⁴ + 4).',
    }


def h_17_35(s):
    """vo/vs: 1 Ω + 1 H en serie con 1 F ∥ 1 Ω."""
    return 1 / (s**2 + 2 * s + 2)


SALIDA_17_35 = ONDA_17_18_F2.filtrada(h_17_35)


def problema_17_35():
    """La onda f2 (pulsos de 2 sobre 1, T = 3) aplicada a 1 Ω + 1 H y 1 F ∥ 1 Ω; vo sobre el paralelo."""
    return {
        'vs(t) [V]': r'$\dfrac43 + \displaystyle\sum_{n=1}^{\infty}\dfrac{2(-1)^n}{n\pi}\,\text{sen}\dfrac{n\pi}{3}'
        r'\cos\dfrac{2n\pi t}{3}$',
        'vo cd [V]': SALIDA_17_35.c0,
        'Vo1, Vo2, Vo4 [V]': fasores(SALIDA_17_35, [1, 2, 4]),
        'metodo': 'f2 es par: cd 4/3 más un pulso de ancho 1 centrado en t = 1.5 (fila 2 de la tabla 17.3 corrida '
        'medio período). H(s) = Zp/(1 + s + Zp) con Zp = 1/(1 + s): H = 1/(s² + 2s + 2), H(0) = 1/2.',
        'nota': 'Las tres primeras armónicas no nulas son n = 1, 2 y 4 (ω = 2.094, 4.189 y 8.378 rad/s); la de n = 3 '
        'se anula porque sen π = 0.',
    }


def h_17_36(s):
    """io/vs: admitancia del lazo serie 5 Ω, 1 H, 100 mF."""
    return s / (s**2 + 5 * s + 10)


ENTRADA_17_36 = trig(1.0, [(0.0, 1.0, recta(0, 10, 1, 0))], 5.0, lambda n: 0.0 * n, lambda n: 10 / (n * PI))
SALIDA_17_36 = ENTRADA_17_36.filtrada(h_17_36)


def problema_17_36():
    """Diente de sierra de 10 a 0 en 1 s aplicado a un lazo serie de 5 Ω, 1 H y 100 mF."""
    return {
        'vs(t) [V]': r'$5 + \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\text{sen}\,2n\pi t}{n}$',
        'io(t) [A]': r'$\displaystyle\sum_{n=1}^{\infty}\dfrac{20\cos(2n\pi t - \theta_n)}{\sqrt{(10 - 4n^2\pi^2)^2 + '
        r'100n^2\pi^2}}$, $\theta_n = \tan^{-1}\dfrac{10n\pi}{10 - 4n^2\pi^2}$ (segundo cuadrante)',
        'Io1, Io2, Io3 [A]': fasores(SALIDA_17_36, range(1, 4)),
        'metodo': 'Y = 1/(5 + jω + 10/(jω)) = jω/(10 − ω² + j5ω) con ω = 2nπ; el capacitor bloquea la cd.',
        'nota': 'El eje de la figura rotula 0, 1, 2 y «4» con marcas equidistantes: el «4» está donde va el 3, y se '
        'toma T = 1 s (cada diente dura 1 s).',
    }


def h_17_37(s):
    """vo/is: 1 Ω en paralelo con 2 Ω + 3 H; vo sobre la bobina."""
    return s / (1 + s)


ENTRADA_17_37 = trig(
    2.0, [(0.0, 1.0, cte(3)), (1.0, 2.0, cte(-1))], 1.0, lambda n: 0.0 * n, lambda n: 8 / (n * PI) * impares(n)
)
SALIDA_17_37 = ENTRADA_17_37.filtrada(h_17_37)


def problema_17_37():
    """Corriente de 3 y −1 A (1 s cada una) sobre 1 Ω ∥ (2 Ω + 3 H); vo sobre la bobina."""
    return {
        'is(t) [A]': r'$1 + \dfrac{8}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{\text{sen}\,n\pi t}{n}$',
        'vo(t) [V]': r'$\displaystyle\sum_{n\ \text{impar}}\dfrac{8}{\sqrt{1 + n^2\pi^2}}\cos(n\pi t - '
        r'\tan^{-1}n\pi)$',
        'Vo1, Vo3, Vo5 [V]': fasores(SALIDA_17_37, [1, 3, 5]),
        'metodo': 'IL = Is·1/(3 + j3ω) y vo = j3ω·IL = Is·jω/(1 + jω); en cd la bobina es un corto y vo no tiene cd.',
    }


def h_17_38(s):
    """vo/vs: 1 Ω en serie con 1 H; vo sobre la bobina."""
    return s / (1 + s)


ENTRADA_17_38 = trig(
    2.0, [(0.0, 1.0, cte(1)), (1.0, 2.0, cte(0))], 0.5, lambda n: 0.0 * n, lambda n: 2 / (n * PI) * impares(n)
)
SALIDA_17_38 = ENTRADA_17_38.filtrada(h_17_38)


def problema_17_38():
    """Cuadrada de 0 a 1 V (T = 2 s) sobre 1 Ω + 1 H; vo sobre la bobina."""
    return {
        'vo(t) [V]': r'$\displaystyle\sum_{n\ \text{impar}}\dfrac{2}{\sqrt{1 + n^2\pi^2}}\cos(n\pi t - '
        r'\tan^{-1}n\pi)$',
        'Vo1, Vo3, Vo5 [V]': fasores(SALIDA_17_38, [1, 3, 5]),
        'metodo': 'vs = 1/2 + Σ 2/(nπ) sen nπt (n impar); H = jω/(1 + jω), que anula la cd.',
    }


def h_17_39(s):
    """io/vs: 20 Ω, 50 mF a tierra, 40 Ω y 100 mH a tierra; io por la bobina."""
    return 1 / (0.1 * s**2 + 40.1 * s + 60)


ENTRADA_17_39 = trig(
    2.0, [(0.0, 1.0, cte(7.5)), (1.0, 2.0, cte(2.5))], 5.0, lambda n: 0.0 * n, lambda n: 10 / (n * PI) * impares(n)
)
SALIDA_17_39 = ENTRADA_17_39.filtrada(h_17_39)


def problema_17_39():
    """Cuadrada de 2.5 a 7.5 V (T = 2 s) en una escalera 20 Ω, 50 mF, 40 Ω, 100 mH; io por la bobina."""
    return {
        'vs(t) [V]': r'$5 + \dfrac{10}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{\text{sen}\,n\pi t}{n}$',
        'io(t) [A]': r'$\dfrac{1}{12} + \displaystyle\sum_{n\ \text{impar}}\dfrac{10\,\text{sen}(n\pi t - '
        r'\theta_n)}{n\pi\sqrt{(60 - 0.1n^2\pi^2)^2 + (40.1n\pi)^2}}$, $\theta_n = \tan^{-1}\dfrac{40.1n\pi}{60 - '
        r'0.1n^2\pi^2}$',
        'Io1, Io3, Io5 [A]': fasores(SALIDA_17_39, [1, 3, 5]),
        'metodo': 'Nodal en el nodo del capacitor: Io/Vs = 1/[(40 + jωL)(1 + 20jωC) + 20] = 1/(60 − 0.1ω² + '
        'j40.1ω); en cd, io = 5/(20 + 40).',
    }


def h_17_40(s):
    """vo/vs: vx = vs·4/(s + 8) y vo = 3vx (la fuente dependiente suma 2vx a vx)."""
    return 12 / (s + 8)


ENTRADA_17_40 = trig(
    2.0,
    [(0.0, 1.0, recta(0, 2, 1, 0)), (1.0, 2.0, cte(0))],
    0.5,
    lambda n: 2 * (1 - signo(n)) / (n * PI) ** 2,
    lambda n: 2 / (n * PI),
)
SALIDA_17_40 = ENTRADA_17_40.filtrada(h_17_40)


def problema_17_40():
    """Rampa de 2 a 0 en 1 s y 1 s en cero (T = 2 s), en un RC con una fuente de tensión controlada 2vx."""
    return {
        'vs(t) [V]': r'$\dfrac12 + \displaystyle\sum_{n=1}^{\infty}\left[\dfrac{2(1 - (-1)^n)}{n^2\pi^2}\cos n\pi t'
        r' + \dfrac{2}{n\pi}\,\text{sen}\,n\pi t\right]$',
        'vo(t) [V]': r'$0.75 + \displaystyle\sum_{n=1}^{\infty}\dfrac{12}{\sqrt{64 + n^2\pi^2}}\left[a_n\cos(n\pi t '
        r'- \theta_n) + b_n\,\text{sen}(n\pi t - \theta_n)\right]$, $\theta_n = \tan^{-1}\dfrac{n\pi}{8}$',
        'Vo1, Vo2, Vo3 [V]': fasores(SALIDA_17_40, range(1, 4)),
        'metodo': 'LCK en el nodo del capacitor: vs − vx = 0.25 s·vx + vo/3, con vo = vx + 2vx = 3vx; H(s) = '
        '12/(s + 8), H(0) = 1.5. an y bn son los de vs.',
    }


def h_17_41(s):
    """vo/vent: 2 H en serie con 0.1 F ∥ 10 Ω."""
    return 5 / (s**2 + s + 5)


ENTRADA_17_41 = trig(
    PI, [(0.0, PI, lambda t: np.abs(np.sin(t)))], 2 / PI, lambda n: -4 / (PI * (4 * n**2 - 1)), lambda n: 0.0 * n
)
SALIDA_17_41 = ENTRADA_17_41.filtrada(h_17_41)


def problema_17_41():
    """∣sen t∣ (pico 1 V) en un pasabajas de 2 H en serie con 0.1 F ∥ 10 Ω."""
    return {
        'vent(t) [V]': r'$\dfrac{2}{\pi} - \dfrac{4}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos 2nt}{4n^2 - 1}$',
        'vo(t) [V]': r'$\dfrac{2}{\pi} - \dfrac{40}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(2nt - '
        r'\theta_n)}{(4n^2 - 1)\sqrt{(10 - 8n^2)^2 + 16n^2}}$, $\theta_n = \tan^{-1}\dfrac{4n}{10 - 8n^2}$ (segundo '
        r'cuadrante si $n \geq 2$)',
        'vo cd [V]': SALIDA_17_41.c0,
        'Vo1, Vo2, Vo3 [V]': fasores(SALIDA_17_41, range(1, 4)),
        'metodo': 'Rectificada de onda completa de la tabla 17.3 (A = 1, T = π, ω0 = 2); H = Zp/(j2ω + Zp) con '
        'Zp = 10/(1 + jω): H(s) = 5/(s² + s + 5), que deja pasar la cd entera.',
    }


R_17_42, C_17_42 = 10e3, 40e-9


def h_17_42(s):
    """vo/vs del integrador: −1/(sRC)."""
    return -1 / (s * R_17_42 * C_17_42)


ENTRADA_17_42 = trig(
    2.0, [(0.0, 1.0, cte(10)), (1.0, 2.0, cte(-10))], 0.0, lambda n: 0.0 * n, lambda n: 40 / (n * PI) * impares(n)
)
SALIDA_17_42 = ENTRADA_17_42.filtrada(h_17_42)


def problema_17_42():
    """Cuadrada de ±10 V (T = 2 s) en un integrador de 10 kΩ y 40 nF."""
    return {
        'vo(t) [V]': r'$\dfrac{10^5}{\pi^2}\displaystyle\sum_{n\ \text{impar}}\dfrac{\cos n\pi t}{n^2}$',
        'Vo1, Vo3, Vo5 [V]': fasores(SALIDA_17_42, [1, 3, 5]),
        'vo pico [V]': 1e5 / 8,
        'metodo': 'Amplificador ideal: vo = −(1/RC)∫vs dt, H = −1/(jωRC) con RC = 0.4 ms; cada término (40/(nπ)) '
        'sen nπt da (40/(nπ))(2500/(nπ)) cos nπt. Es una triangular de ±12.5 kV.',
        'nota': 'La figura lleva la entrada y el capacitor al borne no inversor y el inversor a tierra; con las '
        'reglas del amplificador ideal (v+ = v−, sin corriente de entrada) el resultado es el mismo, pero así '
        'conectado el circuito sería inestable: se entiende que es el integrador inversor. La cd de vo queda '
        'indeterminada en un integrador ideal; se toma nula.',
    }


# --- 17.5 Potencia promedio y valores rms ---


def fasor(amplitud, grados):
    """Fasor de pico A∠θ (θ en grados)."""
    return cmath.rect(amplitud, math.radians(grados))


def senoides(t, terminos):
    """Σ A cos(ωt + θ) para términos (A, ω, θ en grados); la cd va con ω = 0."""
    t = np.asarray(t, dtype=float)
    return sum(a * np.cos(w * t + math.radians(th)) for a, w, th in terminos)


V_17_43 = [(30, 0, 0), (20, 60 * PI, 45), (10, 60 * PI, -45)]
I_17_43 = [(6, 0, 0), (4, 60 * PI, 10), (-2, 120 * PI, -60)]


def problema_17_43():
    """Tensión con dos cosenos de 60π rad/s y corriente con armónicas de 60π y 120π rad/s en un circuito."""
    v1 = fasor(20, 45) + fasor(10, -45)
    i1 = fasor(4, 10)
    return {
        'V1 (60π rad/s) [V]': v1,
        'a) Vrms [V]': math.sqrt(30**2 + abs(v1) ** 2 / 2),
        'b) Irms [A]': math.sqrt(6**2 + (4**2 + 2**2) / 2),
        'c) P [W]': 30 * 6 + 0.5 * (v1 * i1.conjugate()).real,
        'metodo': 'Los dos cosenos de v tienen la misma frecuencia y se suman como fasores: V1 = 20∠45° + 10∠−45°. '
        'Vrms² = V0² + ∣V1∣²/2; P = V0·I0 + (1/2)Re(V1·I1∗); la armónica de 120π rad/s de i no tiene tensión de '
        'su frecuencia y no aporta potencia.',
        'nota': 'Como 45° y −45° difieren en 90°, ∣V1∣² = 20² + 10² y Vrms resulta igual que si fueran armónicas '
        'distintas; la potencia, en cambio, necesita la suma fasorial.',
    }


V_17_44 = [(30, 1, 25), (10, 2, 35), (4, 3, -10)]
I_17_44 = [(2, 1, 0), (1, 2, -10)]


def problema_17_44():
    """Tensión y corriente de un elemento con armónicas 1, 2 y 3 (la corriente sólo con 1 y 2)."""
    p = [0.5 * 30 * 2 * math.cos(math.radians(25)), 0.5 * 10 * 1 * math.cos(math.radians(45)), 0.0]
    return {
        'a) P [W]': sum(p),
        'b) P1, P2, P3 [W]': p,
        'metodo': 'P = Σ (1/2)Vn·In·cos(θn − φn) por armónica: 25° − 0° en la fundamental y 35° − (−10°) en la '
        'segunda; la tercera no tiene corriente. El espectro de potencia es la lista de Pn en ω = 1, 2, 3 rad/s.',
    }


def problema_17_45():
    """RLC serie (10 Ω, 2 mH, 40 µF) con v = 100 cos 1000t + 50 cos 2000t + 25 cos 3000t V."""
    r, ind, c = 10.0, 2e-3, 40e-6
    corrientes = [v / (r + 1j * w * ind + 1 / (1j * w * c)) for v, w in ((100, 1000), (50, 2000), (25, 3000))]
    ief = math.sqrt(sum(abs(i) ** 2 for i in corrientes) / 2)
    return {
        'I1, I2, I3 [A]': corrientes,
        'Ief [A]': ief,
        'P [W]': r * ief**2,
        'metodo': 'Superposición de las tres armónicas: In = Vn/[R + j(nωL − 1/(nωC))]; Ief = sqrt(Σ ∣In∣²/2) y '
        'P = R·Ief² (sólo la resistencia absorbe potencia).',
    }


def problema_17_46():
    """Dos sumas de senoides de igual frecuencia, que se reducen a una sola senoide."""
    a = 5 - fasor(2, -60)
    b = fasor(8, 45 - 90) + fasor(10, -22.5)
    return {
        'a) 5 cos 3t − 2 cos(3t − π/3)': f'{abs(a):.4g} cos(3t + {math.degrees(cmath.phase(a)):.2f}°)',
        'b) 8 sen(πt + π/4) + 10 cos(πt − π/8)': f'{abs(b):.4g} cos(πt − {-math.degrees(cmath.phase(b)):.2f}°)',
        'metodo': 'Suma fasorial con referencia coseno: sen x = cos(x − 90°), así que 8 sen(πt + 45°) es '
        '8∠−45°. Las gráficas en 0 < t < 5 s son esas senoides (períodos 2π/3 y 2 s).',
        'nota': 'Las gráficas se generan con NumPy; la prueba compara la suma original con la senoide equivalente '
        'en todo el intervalo.',
    }


ONDA_17_47 = trig(
    2.0, [(0.0, 1.0, cte(4)), (1.0, 2.0, cte(-2))], 1.0, lambda n: 0.0 * n, lambda n: 12 / (n * PI) * impares(n)
)


def problema_17_47():
    """Corriente de 4 A durante 1 s y −2 A durante 1 s, sobre 2 kΩ."""
    r = 2e3
    p_total = r * (16 + 4) / 2
    p_cd = r * ONDA_17_47.c0**2
    return {
        'P total [W]': p_total,
        'P cd [W]': p_cd,
        'fracción de cd [%]': 100 * p_cd / p_total,
        'metodo': 'Irms² = (4² + 2²)/2 = 10 A² por integración directa; la cd es (4 − 2)/2 = 1 A. El porcentaje '
        'no depende de R.',
        'nota': 'La figura no da unidades; se toma i en amperes.',
    }


I_17_48 = [(20e-3, 0, 0), (16e-3, 10, 45), (12e-3, 20, -60)]


def problema_17_48():
    """Corriente i = 20 + 16 cos(10t + 45°) + 12 cos(20t − 60°) mA en 100 µF ∥ 2 kΩ."""
    r, c = 2e3, 100e-6
    v = [a * r / (1 + 1j * w * r * c) * cmath.exp(1j * math.radians(th)) for a, w, th in I_17_48]
    return {
        'a) v(t) [V]': f'{v[0].real:.4g} + {abs(v[1]):.4g} cos(10t − {-math.degrees(cmath.phase(v[1])):.2f}°) + '
        f'{abs(v[2]):.4g} cos(20t − {-math.degrees(cmath.phase(v[2])):.2f}°)',
        'V0, V1, V2 [V]': [v[0].real, v[1], v[2]],
        'b) P [W]': (v[0].real ** 2 + (abs(v[1]) ** 2 + abs(v[2]) ** 2) / 2) / r,
        'metodo': 'Z = R/(1 + jωRC) por armónica, con RC = 0.2 s: en cd sólo la resistencia; P = Vrms²/R con '
        'Vrms² = V0² + Σ ∣Vn∣²/2.',
    }


def problema_17_49():
    """Valor eficaz de la onda del problema 17.5 (1 y −2 por semiperíodo), exacto y con la serie truncada."""
    exacto = math.sqrt((1 + 4) / 2)
    n = np.arange(1, 10, 2)
    estimado = math.sqrt(ONDA_17_5.c0**2 + float(np.sum(ONDA_17_5.amplitud(n) ** 2)) / 2)
    n3 = np.arange(1, 6, 2)
    estimado_3 = math.sqrt(ONDA_17_5.c0**2 + float(np.sum(ONDA_17_5.amplitud(n3) ** 2)) / 2)
    return {
        'a) Zrms': exacto,
        'b) Zrms con cd y n = 1, 3, 5, 7, 9': estimado,
        'c) error [%]': 100 * (estimado / exacto - 1),
        'metodo': 'a) integración directa: z² vale 1 y 4 durante medio período cada uno. b) Parseval: Zrms² = a0² '
        '+ Σ bn²/2 con bn = 6/(nπ).',
        'nota': f'Se toman como «cinco términos armónicos» las cinco primeras armónicas no nulas; con los órdenes '
        f'1 a 5 (sólo 1, 3 y 5 son no nulos) resulta Zrms = {estimado_3:.4f} y un error de '
        f'{100 * (estimado_3 / exacto - 1):.2f} %.'.replace('-', '−'),
    }


# --- 17.6 Serie exponencial de Fourier ---

ONDA_17_50 = expo(2.0, [(-1.0, 1.0, lambda t: t)], 0.0, lambda n: 1j * signo(n) / (n * PI))


def problema_17_50():
    """Diente de sierra f = t en −1 < t < 1, T = 2."""
    return {
        'cn': r'$\dfrac{j(-1)^n}{n\pi}$, $n \neq 0$; $c_0 = 0$',
        'f(t)': r'$\displaystyle\sum_{n \neq 0}\dfrac{j(-1)^n}{n\pi}e^{jn\pi t}$',
        **exponencial(ONDA_17_50),
        'metodo': 'cn = (1/2)∫t e^(−jnπt) dt de −1 a 1, por partes; los términos con sen nπ se anulan. Es '
        '−j·bn/2 con los bn del problema 17.23 (función impar: cn imaginario puro).',
    }


ONDA_17_51 = expo(2.0, [(0.0, 2.0, lambda t: t**2)], 4 / 3, lambda n: 2 / (PI * n) ** 2 + 2j / (PI * n))


def problema_17_51():
    """Función f = t² en 0 < t < T, repetida; caso T = 2."""
    return {
        'cn (T general)': r'$T^2\left(\dfrac{1}{2\pi^2n^2} + \dfrac{j}{2\pi n}\right)$, $c_0 = \dfrac{T^2}{3}$',
        'cn (T = 2)': r'$\dfrac{2}{\pi^2n^2} + j\dfrac{2}{\pi n}$, $c_0 = \dfrac43$',
        **exponencial(ONDA_17_51),
        'f(t) (T = 2)': r'$\dfrac43 + \displaystyle\sum_{n \neq 0}\left(\dfrac{2}{\pi^2n^2} + j\dfrac{2}{\pi n}'
        r'\right)e^{jn\pi t}$',
        'metodo': '∫t²e^(−jωt)dt = e^(−jωt)(jt²/ω + 2t/ω² − 2j/ω³); entre 0 y T, con e^(−jωT) = 1 para ω = nω0, '
        'quedan jT²/ω + 2T/ω².',
    }


ONDA_17_52 = expo(
    2 * PI,
    [(-PI, PI, np.exp)],
    math.sinh(PI) / PI,
    lambda n: signo(n) * math.sinh(PI) * (1 + 1j * n) / (PI * (1 + n**2)),
)


def problema_17_52():
    """Función f = e^t en −π < t < π, repetida con período 2π."""
    return {
        'cn': r'$\dfrac{(-1)^n\,\text{senh}\,\pi}{\pi(1 - jn)} = \dfrac{(-1)^n(1 + jn)\,\text{senh}\,\pi}'
        r'{\pi(1 + n^2)}$',
        **exponencial(ONDA_17_52),
        'f(t)': r'$\dfrac{\text{senh}\,\pi}{\pi}\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{(-1)^n}{1 - jn}e^{jnt}$',
        'metodo': 'cn = (1/2π)∫e^((1 − jn)t)dt de −π a π = [e^((1−jn)π) − e^(−(1−jn)π)]/(2π(1 − jn)), con '
        'e^(∓jnπ) = (−1)^n.',
    }


ONDA_17_53 = expo(
    1.0, [(0.0, 1.0, lambda t: np.exp(-t))], 1 - math.exp(-1), lambda n: (1 - math.exp(-1)) / (1 + 2j * PI * n)
)


def problema_17_53():
    """Función f = e^(−t) en 0 < t < 1, repetida con período 1."""
    return {
        'cn': r'$\dfrac{1 - e^{-1}}{1 + j2n\pi}$',
        **exponencial(ONDA_17_53),
        'f(t)': r'$\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{0.6321}{1 + j2n\pi}e^{j2n\pi t}$',
        'metodo': 'cn = ∫e^(−(1 + j2nπ)t)dt de 0 a 1 = (1 − e^(−1)e^(−j2nπ))/(1 + j2nπ), con e^(−j2nπ) = 1.',
    }


ONDA_17_54 = expo(
    4.0,
    [(0.0, 1.0, cte(2)), (1.0, 2.0, cte(1)), (2.0, 4.0, cte(-1))],
    0.25,
    lambda n: (3 - np.exp(-1j * n * PI / 2) - 2 * signo(n)) / (2j * n * PI),
)


def problema_17_54():
    """Escalones 2 y 1 de un segundo y −1 durante dos segundos; T = 4 s."""
    return {
        'cn': r'$\dfrac{3 - e^{-jn\pi/2} - 2(-1)^n}{j2n\pi}$, $c_0 = \dfrac14$',
        **exponencial(ONDA_17_54, 4),
        'f(t)': r'$\displaystyle\sum_{n=-\infty}^{\infty} c_n e^{jn\pi t/2}$',
        'metodo': 'ω0 = π/2; cn = (1/4)Σ altura·(e^(−jω·t0) − e^(−jω·t1))/(jω) por tramos, con z = e^(−jnπ/2): '
        '2(1 − z) + (z − z²) − (z² − 1) = 3 − z − 2z². Las armónicas múltiplos de 4 se anulan.',
    }


ONDA_17_55 = expo(
    2 * PI,
    [(0.0, PI, np.sin), (PI, 2 * PI, cte(0))],
    1 / PI,
    lambda n: np.where(n == 1, -0.25j, (1 + signo(n)) / (2 * PI * (1 - n**2 + (n == 1)))),
)


def problema_17_55():
    """Seno rectificado en media onda, pico 1, T = 2π."""
    return {
        'cn': r'$\dfrac{1 + (-1)^n}{2\pi(1 - n^2)}$, $n \neq \pm 1$; $c_{\pm 1} = \mp\dfrac{j}{4}$',
        **exponencial(ONDA_17_55, 4),
        'i(t)': r'$\dfrac{1}{\pi} - \dfrac{j}{4}\left(e^{jt} - e^{-jt}\right) + \displaystyle\sum_{n\ \text{par}'
        r' \neq 0}\dfrac{e^{jnt}}{\pi(1 - n^2)}$',
        'metodo': 'cn = (1/2π)∫sen t·e^(−jnt)dt de 0 a π = (1 + e^(−jnπ))/(2π(1 − n²)) para n ≠ ±1; para n = 1, '
        '(1/2π)∫sen t(cos t − j sen t)dt = −j/4. Las impares mayores que 1 se anulan.',
    }


SERIE_17_56 = Serie(2.0, 10.0, lambda n: 1 / (2 * (1 + 1j * n)))


def problema_17_56():
    """Serie 10 + Σ [cos nπt/(n² + 1) + n sen nπt/(n² + 1)] en forma exponencial."""
    return {
        'cn': r'$\dfrac{1 - jn}{2(n^2 + 1)} = \dfrac{1}{2(1 + jn)}$, $c_0 = 10$',
        'f(t)': r'$10 + \displaystyle\sum_{n \neq 0}\dfrac{1}{2(1 + jn)}e^{jn\pi t}$',
        **exponencial(SERIE_17_56),
        'metodo': 'cn = (an − j·bn)/2 y c(−n) = conj(cn); la misma fórmula vale para n negativo.',
    }


SERIE_17_57 = Serie(2 * PI / 50, -3.0, lambda n: 3 / (n**3 - 2))


def problema_17_57():
    """Coeficientes an = 6/(n³ − 2) (n = 0, 1, 2…), bn = 0 y ωn = 50n."""
    return {
        'cn': r'$\dfrac{3}{\lvert n\rvert^3 - 2}$, $n \neq 0$; $c_0 = a_0 = -3$',
        'f(t)': r'$-3 + \displaystyle\sum_{n \neq 0}\dfrac{3}{\lvert n\rvert^3 - 2}e^{j50nt}$',
        **exponencial(SERIE_17_57),
        'metodo': 'Con bn = 0, cn = c(−n) = an/2; la cd es el término n = 0 de la fórmula, a0 = 6/(0 − 2).',
        'nota': 'Se toma a0 = −3 tal como resulta de la fórmula con n = 0 (el enunciado la extiende a n = 0).',
    }


ONDA_17_58 = expo(
    2 * PI,
    [(-PI, 0.0, lambda t: -t), (0.0, PI, cte(0))],
    PI / 4,
    lambda n: (signo(n) - 1) / (2 * PI * n**2) - 1j * signo(n) / (2 * n),
)


def problema_17_58():
    """a0 = π/4, an = ((−1)^n − 1)/(πn²), bn = (−1)^n/n, T = 2π, en forma exponencial."""
    return {
        'cn': r'$\dfrac{(-1)^n - 1}{2\pi n^2} - j\dfrac{(-1)^n}{2n}$, $n \neq 0$; $c_0 = \dfrac{\pi}{4}$',
        'f(t)': r'$\dfrac{\pi}{4} + \displaystyle\sum_{n \neq 0}\left[\dfrac{(-1)^n - 1}{2\pi n^2} - j\dfrac{(-1)^n}'
        r'{2n}\right]e^{jnt}$',
        **exponencial(ONDA_17_58),
        'metodo': 'cn = (an − j·bn)/2; al cambiar n por −n el término en j cambia de signo, como pide c(−n) = '
        'conj(cn), así que la fórmula vale para todo n ≠ 0.',
        'nota': 'Son los coeficientes de f = −t en −π < t < 0 y 0 en 0 < t < π, como comprueba la prueba.',
    }


ONDA_17_59 = expo(2.0, [(0.0, 1.0, cte(2)), (1.0, 2.0, cte(-2))], 0.0, lambda n: -4j / (n * PI) * impares(n))
ONDA_17_59_F = expo(2 * PI, [(0.0, PI, cte(1)), (PI, 2 * PI, cte(0))], 0.5, lambda n: -1j / (n * PI) * impares(n))


def problema_17_59():
    """La cuadrada h de ±2 (T = 2 s) a partir de la serie del tren de pulsos f de 0 a 1 (T = 2π)."""
    return {
        'h(t)': r'$\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{4j\,e^{-j(2n+1)\pi t}}{(2n+1)\pi}$',
        'ck (k impar)': r'$-\dfrac{4j}{k\pi}$',
        'c1, c3': lista(ONDA_17_59.c(np.array([1, 3]))),
        'metodo': 'h(t) = 4f(πt) − 2: el escalamiento cambia e^(−j(2n+1)t) por e^(−j(2n+1)πt), el factor 4 '
        'multiplica los coeficientes y el −2 anula la cd 4·(1/2).',
        'nota': 'La serie impresa de f, 1/2 − Σ j e^(−j(2n+1)t)/((2n+1)π), es la de f desplazada medio período (1 en '
        'π < t < 2π); la de la figura lleva +, porque c(−1) = (1/2π)∫e^(jt)dt de 0 a π = j/π. Con el signo impreso '
        'la serie de h resultaría con el signo cambiado.',
    }


def problema_17_60():
    """Coeficientes complejos de la onda del problema 17.24."""
    return {
        'cn': r'$-j\dfrac{1 - 2(-1)^n}{n\pi}$, $n \neq 0$; $c_0 = 0$',
        **exponencial(ONDA_17_24, 4),
        'metodo': 'Función impar: cn = −j·bn/2 con bn = 2(1 − 2(−1)^n)/(nπ) del problema 17.24; la fórmula vale '
        'también para n negativo.',
    }


SERIE_17_61 = Serie(
    2 * PI,
    6.0,
    lambda n: (
        np.array([0, 4, 2, 1, 0.5, 0])[np.minimum(n, 5)]
        * np.exp(1j * np.radians(np.array([0, -50, -35, -25, -20, 0])[np.minimum(n, 5)]))
        / 2
    ),
)


def problema_17_61():
    """Espectros dados: cd 6 y An∠φn = 4∠−50°, 2∠−35°, 1∠−25°, 0.5∠−20° en ω = 1…4 rad/s."""
    return {
        'a) f(t)': '6 + 4 cos(t − 50°) + 2 cos(2t − 35°) + cos(3t − 25°) + 0.5 cos(4t − 20°)',
        **coeficientes(SERIE_17_61, 4),
        'b) Frms': SERIE_17_61.rms(10),
        'metodo': 'Forma de amplitud y fase (17.10) leída de las gráficas; an = An cos φn y bn = −An sen φn. '
        'Frms = sqrt(A0² + Σ An²/2).',
    }


def problema_17_62():
    """Espectros dados: cd 12 y An = 10, 8, 5, 3 en 2ω0, 4ω0, 6ω0, 8ω0 con fases ±90° alternadas."""
    return {
        'a) v(t)': '12 + 10 cos(2ω0t + 90°) + 8 cos(4ω0t − 90°) + 5 cos(6ω0t + 90°) + 3 cos(8ω0t − 90°)',
        'a) en senos': '12 − 10 sen 2ω0t + 8 sen 4ω0t − 5 sen 6ω0t + 3 sen 8ω0t',
        'b)': 'ni par ni impar: la parte alterna es impar, pero la cd de 12 rompe la simetría',
        'metodo': 'v = A0 + Σ An cos(nω0t + φn) (17.10), con cos(x ± 90°) = ∓sen x.',
    }


def problema_17_63():
    """Espectro de amplitud de f2 (17.56b), cinco primeros términos."""
    n = np.arange(1, 5)
    return {
        'A0': ONDA_17_18_F2.c0,
        'A1…A4': lista(ONDA_17_18_F2.amplitud(n)),
        'φ1…φ4 [°]': [180.0, 0.0, 0.0, 180.0],
        'metodo': 'De la serie de 17.35: an = 2(−1)^n sen(nπ/3)/(nπ), bn = 0, ω0 = 2π/3; An = ∣an∣ y la fase es '
        '0° o 180° según el signo de an.',
        'nota': 'Los cinco primeros términos son n = 0…4 (en ω = 0, 2.094, 4.189, 6.283 y 8.378 rad/s); el de n = 3 '
        'es nulo y su fase no está definida (se pone 0°).',
    }


def problema_17_64():
    """Tensión v = (10/π)[1 + (1/2)cos 2πt + (2/3)cos 4πt − (2/15)cos 6πt + …], espectros."""
    return {
        'ω [rad/s]': [0.0, 2 * PI, 4 * PI, 6 * PI],
        'An': [10 / PI, 5 / PI, 20 / (3 * PI), 4 / (3 * PI)],
        'φn [°]': [0.0, 0.0, 0.0, 180.0],
        'metodo': 'Se distribuye 10/π en cada término; el signo menos del término en 6πt se traslada a la fase, 180°. '
        'ω0 = 2π rad/s.',
        'nota': 'Se usa la serie tal como está impresa; los puntos suspensivos no dan términos de orden mayor que 3.',
    }


SERIE_17_65 = Serie(PI, 0.0, lambda n: (20 / (n * PI) ** 2 + 3j / (n * PI)) / 2 * impares(n))


def problema_17_65():
    """Σ [20/(n²π²) cos 2nt − 3/(nπ) sen 2nt] con n impar: espectros."""
    return {
        **espectro(SERIE_17_65, [1, 3, 5, 7, 9]),
        'An': r'$\sqrt{\dfrac{400}{n^4\pi^4} + \dfrac{9}{n^2\pi^2}}$',
        'φn': r'$\tan^{-1}\dfrac{3n\pi}{20}$',
        'metodo': 'An∠φn = an − j·bn = 20/(n²π²) + j3/(nπ), en ω = 2n rad/s (n = 1, 3, 5, 7, 9; las pares no '
        'existen).',
    }


# --- 17.7 Análisis de Fourier con PSpice (aquí, ngspice) ---

NOTA_PSPICE = (
    'Resultados en la forma de .four: An sen(nω0t + ψn), con ψn = φn + 90°; la prueba los mide con ngspice en un '
    '.tran de varios períodos, integrando v·cos y v·sen en el último período con líneas .meas. Si se usa .four, '
    'conviene .options fourgridsize=20000: con la grilla de 200 puntos por omisión, las fases atrasan unos 0.9°·n.'
)


def problema_17_66():
    """Coeficientes de la onda de la figura 17.48 (diente de sierra de 10 a 0, T = 2 s)."""
    return {
        'f0 [Hz]': 0.5,
        **seno_angulo(ONDA_17_4, 5),
        'metodo': 'Fuente PWL periódica sobre 1 Ω; serie exacta 5 + Σ 10/(nπ) sen nπt (problema 17.4): An = '
        '10/(nπ), ψn = 0°.',
        'nota': NOTA_PSPICE,
    }


def problema_17_67():
    """Coeficientes de la onda de la figura 17.58 (trapecios de altura 4, T = 6 s)."""
    return {
        'f0 [Hz]': 1 / 6,
        **seno_angulo(ONDA_17_20, 6),
        'metodo': 'Fuente PWL periódica sobre 1 Ω; serie exacta del problema 17.20 (sólo cosenos, ψn = ±90°; las '
        'armónicas pares son nulas).',
        'nota': NOTA_PSPICE,
    }


def problema_17_68():
    """Componentes de Fourier de la onda del problema 17.7 (2 y −1, T = 3 s)."""
    return {
        'f0 [Hz]': 1 / 3,
        **seno_angulo(ONDA_17_7, 6),
        'metodo': 'Fuente PWL periódica sobre 1 Ω; serie exacta del problema 17.7 (las armónicas múltiplos de 3 son '
        'nulas).',
        'nota': NOTA_PSPICE,
    }


def problema_17_69():
    """Coeficientes de la triangular v1 de la figura 17.55a (0 a 1, T = 2 s)."""
    return {
        'f0 [Hz]': 0.5,
        **seno_angulo(ONDA_17_16_V1, 5),
        'metodo': 'Fuente PWL periódica sobre 1 Ω; serie exacta 1/2 − (4/π²)Σ cos nπt/n² (n impar): ψn = −90°.',
        'nota': NOTA_PSPICE,
    }


def problema_17_70():
    """El circuito del problema 17.40 (fuente controlada 2vx), resuelto como con PSpice."""
    return {
        **seno_angulo(SALIDA_17_40, 5),
        'metodo': 'Fuente PWL de la rampa y una fuente E para 2vx; .tran de 20 s (la constante de tiempo es 1/8 s) '
        'y Fourier del último período de vo. Coincide con 17.40.',
        'nota': NOTA_PSPICE,
    }


def problema_17_71():
    """El circuito del problema 17.39 (escalera RC-RL), resuelto como con PSpice."""
    return {
        **seno_angulo(SALIDA_17_39, 5),
        'metodo': 'Fuente PULSE de 2.5 a 7.5 V; .tran largo frente a la constante de tiempo más lenta (0.67 s) y '
        'Fourier del último período de io. Coincide con 17.39.',
        'nota': NOTA_PSPICE,
    }


# --- 17.8 Aplicaciones ---

ONDA_17_72 = trig(
    5.0,
    [(-1.0, 0.0, cte(-10)), (0.0, 1.0, cte(10)), (1.0, 4.0, cte(0))],
    0.0,
    lambda n: 0.0 * n,
    lambda n: 20 * (1 - np.cos(2 * n * PI / 5)) / (n * PI),
)


def problema_17_72():
    """Pulsos de −10 y 10 de un segundo cada uno y tres segundos en cero; T = 5 s (impar)."""
    return {
        'f(t)': r'$\dfrac{20}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{1 - \cos(2n\pi/5)}{n}\,\text{sen}'
        r'\dfrac{2n\pi t}{5}$',
        'b1…b5': lista(ONDA_17_72.b(np.arange(1, 6))),
        'metodo': 'Impar (a0 = an = 0), ω0 = 2π/5; bn = (4/T)∫10 sen nω0t dt de 0 a 1 = 8(1 − cos nω0)/(nω0).',
    }


def problema_17_73():
    """Tres componentes, 640 kHz de 2 V, 644 y 636 kHz de 1 V, sobre 10 Ω."""
    return {
        'P [W]': (2**2 + 1**2 + 1**2) / (2 * 10),
        'metodo': 'Las tres frecuencias son distintas (todas múltiplos de 4 kHz): P = Σ Vn²/(2R).',
        'nota': 'Se toman las lecturas como amplitudes de pico; si fueran valores eficaces, P = 0.6 W.',
    }


def problema_17_74():
    """Corriente i = 4 + 6 sen 100πt + 8 cos 100πt − 3 sen 200πt − 4 cos 200πt A."""
    i1 = 8 - 6j  # an − j·bn
    i2 = -4 + 3j
    return {
        'a) i(t) [A]': f'4 + {abs(i1):.4g} cos(100πt − {-math.degrees(cmath.phase(i1)):.2f}°) + {abs(i2):.4g} '
        f'cos(200πt + {math.degrees(cmath.phase(i2)):.2f}°)',
        'b) P [W]': 2 * (4**2 + (abs(i1) ** 2 + abs(i2) ** 2) / 2),
        'metodo': 'An∠φn = an − j·bn: 8 − j6 = 10∠−36.87° y −4 + j3 = 5∠143.13°; P = R·Irms² con Irms² = 16 + '
        '(100 + 25)/2.',
    }


def problema_17_75():
    """Pasabajas RC (R = 2 kΩ) para un tren de pulsos de 1 V, T = 10 ms y τ = 1 ms: cd = 50 veces la fundamental."""
    a, t, tau, r = 1.0, 10e-3, 1e-3, 2e3
    cd = a * tau / t
    a1 = 2 * a / PI * math.sin(PI * tau / t)
    x = math.sqrt((50 * a1 / cd) ** 2 - 1)  # ω0RC
    c = x / (2 * PI / t * r)
    return {
        'cd [V]': cd,
        'A1 entrada [V]': a1,
        'C [µF]': c * 1e6,
        'metodo': 'Tabla 17.3 (fila 2): cd = Aτ/T y A1 = (2A/π)sen(πτ/T); el RC no altera la cd y divide la '
        'fundamental por sqrt(1 + (ω0RC)²); se pide Aτ/T = 50·A1/sqrt(1 + (ω0RC)²), con ω0 = 2π/T.',
        'nota': 'Es el valor mínimo: cualquier C mayor da una relación mayor que 50. Hay otros diseños válidos (por '
        'ejemplo, el valor comercial de 82 µF).',
    }


ONDA_17_76 = trig(
    2.0, [(0.0, 1.0, cte(10)), (1.0, 2.0, cte(0))], 5.0, lambda n: 0.0 * n, lambda n: 20 / (n * PI) * impares(n)
)


def potencia_17_76(rp):
    """Potencia promedio normalizada (valor medio de vo²) con Rp = 10 ∥ R: 50 − 50 tanh(Rp/2)/Rp."""
    return 50 - 50 * math.tanh(rp / 2) / rp


def problema_17_76():
    """Pulsos de 10 V (1 s de 2) en 1 H en serie con 10 Ω ∥ R: R para que vo tenga el 70 % de la potencia."""
    from scipy.optimize import brentq

    rp = brentq(lambda x: potencia_17_76(x) - 0.7 * 50, 0.1, 9.99)
    return {
        'Rp = 10∥R [Ω]': rp,
        'R mínima [Ω]': 10 * rp / (10 - rp),
        'metodo': 'vs = 5 + Σ 20/(nπ) sen nπt (n impar), H = Rp/(Rp + jω). Potencia de la señal, ⟨v²⟩: la de vs es 50 '
        'V²; la de vo, 25 + Σ (200/(n²π²))·Rp²/(Rp² + n²π²) = 50 − 50 tanh(Rp/2)/Rp, con Σ 1/(n²π² + a²) = '
        'tanh(a/2)/(4a) para n impar. Se pide ≥ 35 V².',
        'nota': 'La potencia de la señal se toma como el valor medio de v² (sobre 1 Ω). El enunciado llama pasaaltas '
        'al filtro, pero una bobina en serie con resistencias en paralelo es un pasabajas: deja pasar la cd entera '
        '(la mitad de la potencia de vs). Cualquier R mayor que la mínima cumple.',
    }


# --- Problemas de mayor extensión ---

V_17_77 = [(-2, 0, 0), (10, 4, 0), (8, 6, 0), (6, 8, 0), (5, 4, 90), (3, 6, 90), (1, 8, 90)]


def problema_17_77():
    """Tensión v = −2 + 10 cos 4t + 8 cos 6t + 6 cos 8t − 5 sen 4t − 3 sen 6t − sen 8t V."""
    return {
        'a) T [s]': PI,
        'b) Vprom [V]': -2.0,
        'c) Vef [V]': math.sqrt(4 + (10**2 + 5**2 + 8**2 + 3**2 + 6**2 + 1**2) / 2),
        'metodo': 'ω0 = mcd(4, 6, 8) = 2 rad/s, T = 2π/ω0; el promedio es la cd; Vef² = a0² + Σ(an² + bn²)/2.',
    }


def problema_17_78():
    """Armónicas de 40, 20 y 10 V eficaces (1.ª, 3.ª y 5.ª) sobre 5 Ω; cd que aumenta la potencia 5 %."""
    p = (40**2 + 20**2 + 10**2) / 5
    return {
        'a) P [W]': p,
        'b) Vcd [V]': math.sqrt(0.05 * p * 5),
        'metodo': 'Con valores eficaces, P = Σ Vn²/R; la cd agrega Vcd²/R = 0.05·P.',
    }


def problema_17_79():
    """Programa: coeficientes hasta n = 10 de la cuadrada de ±10 de la tabla 17.3 con T = 2 s."""
    from scipy.integrate import quad

    a, t = 10.0, 2.0
    w0 = 2 * PI / t

    def f(x):
        return a if (x % t) < t / 2 else -a

    an = [
        2 / t * sum(quad(lambda x, n=n: f(x) * math.cos(n * w0 * x), p, q)[0] for p, q in ((0, 1), (1, 2)))
        for n in range(1, 11)
    ]
    bn = [
        2 / t * sum(quad(lambda x, n=n: f(x) * math.sin(n * w0 * x), p, q)[0] for p, q in ((0, 1), (1, 2)))
        for n in range(1, 11)
    ]
    return {
        'a0': 0.0,
        'a1…a10': lista(an),
        'b1…b10': lista(bn),
        'fórmula': r'$b_n = \dfrac{40}{n\pi}$ para $n$ impar; $a_n = 0$',
        'metodo': 'El programa integra (17.8) y (17.9) con scipy.integrate.quad, separando las integrales en el '
        'salto de t = 1; reproduce 4A/(nπ) para n impar y ceros para el resto.',
    }


def problema_17_80():
    """Programa: serie exponencial de la media onda senoidal de la figura 17.82 hasta n = 10."""
    from scipy.integrate import quad

    c = []
    for n in range(11):
        re = quad(lambda x, n=n: math.sin(x) * math.cos(n * x), 0, PI)[0] / (2 * PI)
        im = -quad(lambda x, n=n: math.sin(x) * math.sin(n * x), 0, PI)[0] / (2 * PI)
        c.append(complex(re, im))
    return {
        'c0': c[0].real,
        'c1…c10': lista(c[1:]),
        'fórmula': r'$c_n = \dfrac{1}{\pi(1 - n^2)}$ para $n$ par, $c_{\pm1} = \mp\dfrac{j}{4}$, 0 para los demás '
        r'impares',
        'metodo': 'El programa integra cn = (1/2π)∫sen t·e^(−jnt) dt de 0 a π con quad (parte real e imaginaria por '
        'separado); c(−n) = conj(cn).',
    }


ONDA_17_81 = trig(
    1.0,
    [(0.0, 1.0, lambda t: np.abs(np.sin(PI * t)))],
    2 / PI,
    lambda n: -4 / (PI * (4 * n**2 - 1)),
    lambda n: 0.0 * n,
)


def problema_17_81():
    """Corriente rectificada de onda completa A∣sen(πt/T)∣ (tabla 17.3) en 1 Ω."""
    p = 0.5  # A²/2 con A = 1 A
    return {
        'a) P [W]': p,
        'b) c1…c4 [A]': lista(ONDA_17_81.c(np.arange(1, 5))),
        'c) fracción de cd': ONDA_17_81.c0**2 / p,
        'd) fracción de n = 2': 2 * abs(ONDA_17_81.c(2)) ** 2 / p,
        'cn': r'$-\dfrac{2A}{\pi(4n^2 - 1)}$, $c_0 = \dfrac{2A}{\pi}$',
        'metodo': 'P = Irms²·R = (A²/2)(1 Ω); cn = an/2 con an = −4A/(π(4n² − 1)); la cd aporta c0² = 4A²/π² y la '
        'armónica n, 2∣cn∣².',
        'nota': 'La tabla no fija A: se toma A = 1 A (P y cn escalan con A² y A; las fracciones, 8/π² y 16/(225π²), '
        'no dependen de A). n = 2 es la segunda armónica de la onda rectificada, de período T.',
    }


C_17_82 = [(10.0, 0), (8.5, 15), (4.2, 30), (2.1, 45), (0.5, 60), (0.2, 75)]


def problema_17_82():
    """Coeficientes complejos dados (n = 0…5) de una tensión aplicada a 4 Ω."""
    potencia = (C_17_82[0][0] ** 2 + 2 * sum(m**2 for m, _ in C_17_82[1:])) / 4
    return {
        'P [W]': potencia,
        'metodo': 'Parseval: Vrms² = c0² + 2Σ∣cn∣² (cada armónica aparece en n y −n); P = Vrms²/R. Las fases no '
        'influyen.',
    }

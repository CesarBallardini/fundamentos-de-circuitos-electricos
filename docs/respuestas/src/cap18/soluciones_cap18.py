"""Soluciones de los problemas de fin de capítulo del capítulo 18, «Transformada de Fourier».

Cada función problema_18_N() resuelve un problema y devuelve un dict con las magnitudes pedidas, más 'metodo' y, si
corresponde, 'nota'. Las transformadas y las funciones del tiempo van como texto entre signos de dólar, deducidas a
mano (el entorno no tiene álgebra simbólica). Convenciones, las del libro:

- F(ω) = ∫ f(t)e^(−jωt) dt y f(t) = (1/2π) ∫ F(ω)e^(jωt) dω;
- u(t) es el escalón, sgn(t) el signo (−1 antes de 0, +1 después) y senc x = (sen x)/x;
- las transformadas de las señales que no son absolutamente integrables (escalones, sgn, senoides, constantes) son
  límites: la de f(t)e^(−ε|t|) cuando ε → 0, y las de energía infinita en una frecuencia llevan impulsos δ(ω − ω0).

Para que las pruebas comprueben cada respuesta sin reescribirla, el módulo expone:

- pares_18_N(): {inciso: Par}, la señal del tiempo (numérica, por tramos) junto con la transformada cerrada que dice
  la respuesta, los impulsos de cada dominio y cómo decae la señal;
- tiempo_18_N(): {nombre: función del tiempo} de las respuestas de los circuitos, y otras funciones auxiliares
  (funciones de transferencia, transformadas de las entradas) que las pruebas comparan con ngspice, con
  scipy.signal o con la integral de la definición.

Los fasores de 18.49 y 18.60 son de pico, con referencia coseno, como en el capítulo 17.
"""

import cmath
import math

import numpy as np

TITULO = 'Transformada de Fourier'
ARCHIVO = 'cap18-transformada-de-fourier'
SECCIONES = {
    '18.2 y 18.3': range(1, 36),
    '18.4': range(36, 52),
    '18.5': range(52, 58),
    '18.7': range(58, 68),
    'Mayor extensión': range(68, 70),
}
PROBLEMAS = range(1, 70)

PI = math.pi
INF = math.inf
E = math.e


# --- Señales y pares ---


def u(t):
    """Escalón unitario (vale 1 en el origen; el valor en un punto no cambia ninguna integral)."""
    return 1.0 if t >= 0 else 0.0


def causal(g):
    """La función g(t)·u(t), sin evaluar g antes del origen (donde una exponencial creciente desbordaría)."""
    return lambda t: g(t) if t >= 0 else 0.0


def sgn(t):
    """Función signo: −1 antes del origen, +1 después."""
    return 1.0 if t >= 0 else -1.0


def tramos(*piezas):
    """Función escalar definida por tramos [(desde, hasta, g)], cero fuera de ellos."""

    def f(t):
        for desde, hasta, g in piezas:
            if desde <= t < hasta:
                return g(t)
        return 0.0

    return f


class Par:
    """Una señal f(t) y la transformada F(ω) de la respuesta, con lo que las pruebas necesitan para integrarla.

    f: la parte regular de la señal (sin impulsos), función escalar de t, real o compleja.
    F: la parte regular de la transformada (sin impulsos en ω), función de ω.
    cortes: los instantes donde f salta o cambia de fórmula; el primero y el último limitan su soporte (±INF si no lo
        está); vacío si la señal es sólo de impulsos.
    decae: si el soporte es infinito, la tasa α con que |f| decae como e^(−α|t|).
    impulsos: [(A, t0, n)], los términos A·δ⁽ⁿ⁾(t − t0) de la señal.
    lineas: [(B, ω0)], los términos B·δ(ω − ω0) de la transformada.
    limite: la señal no decae (escalón, sgn, senoide, constante): la transformada es el límite de la de
        f(t)e^(−ε|t|) cuando ε → 0.
    lenta: la señal decae como una potencia de t, no como una exponencial.
    banda: si F se anula fuera de un intervalo de ω, sus bordes y sus saltos (la prueba usa entonces la integral
        inversa, que es finita).
    periodo: si f es periódica, su período; sus cortes finitos se repiten cada período.
    """

    def __init__(
        self,
        f,
        transformada,
        cortes,
        decae=None,
        impulsos=(),
        lineas=(),
        limite=False,
        lenta=False,
        banda=None,
        periodo=None,
    ):
        """Guarda la señal, la transformada y sus datos de integración."""
        self.f = f
        self.F = transformada
        self.cortes = sorted(cortes)
        self.decae = decae
        self.impulsos = list(impulsos)
        self.lineas = list(lineas)
        self.limite = limite
        self.lenta = lenta
        self.banda = sorted(banda) if banda else None
        self.periodo = periodo


def lineal(a, b, v0, v1):
    """Recta que vale v0 en t = a y v1 en t = b, como función de t."""
    return lambda t: v0 + (v1 - v0) * (t - a) / (b - a)


def constante(c):
    """Función constante c."""
    return lambda t: c


# --- Secciones 18.2 y 18.3: transformadas directas ---


def pares_18_1():
    """Pulso de +1 entre −2 y −1 y de −1 entre 1 y 2 (señal impar)."""
    f = tramos((-2, -1, constante(1.0)), (1, 2, constante(-1.0)))
    return {'': Par(f, lambda w: 2j * (np.cos(w) - np.cos(2 * w)) / w, [-2, -1, 1, 2])}


def problema_18_1():
    """Dos pulsos rectangulares de altura 1, uno positivo entre −2 y −1 y otro negativo entre 1 y 2."""
    return {
        'F(ω)': r'$\dfrac{2j(\cos\omega - \cos 2\omega)}{\omega}$',
        'metodo': 'La señal es impar: F = −2j ∫ f(t) sen ωt dt sobre t > 0, con f = −1 entre 1 y 2.',
    }


def pares_18_2():
    """Rampa f = t entre 0 y 1."""
    f = tramos((0, 1, lambda t: t))
    return {'': Par(f, lambda w: ((1 + 1j * w) * np.exp(-1j * w) - 1) / w**2, [0, 1])}


def problema_18_2():
    """Pulso triangular rectángulo: rampa de 0 a 1 entre t = 0 y t = 1, que cae a cero en t = 1."""
    return {
        'F(ω)': r'$\dfrac{(1 + j\omega)e^{-j\omega} - 1}{\omega^{2}}$',
        'metodo': 'Integración por partes de t·e^(−jωt) entre 0 y 1.',
    }


def pares_18_3():
    """Rampa f = t/2 entre −2 y 2 (impar)."""
    f = tramos((-2, 2, lambda t: t / 2))
    return {'': Par(f, lambda w: 1j * (2 * w * np.cos(2 * w) - np.sin(2 * w)) / w**2, [-2, 2])}


def problema_18_3():
    """Rampa f = t/2 entre −2 y 2 (de −1 a 1), nula fuera."""
    return {
        'F(ω)': r'$\dfrac{j(2\omega\cos 2\omega - \operatorname{sen} 2\omega)}{\omega^{2}}$',
        'metodo': 'Señal impar: F = −2j ∫ (t/2) sen ωt dt entre 0 y 2, por partes.',
    }


def pares_18_4():
    """V de altura 2: g = 2|t| entre −1 y 1."""
    f = tramos((-1, 1, lambda t: 2 * abs(t)))
    return {'': Par(f, lambda w: 4 * (np.cos(w) + w * np.sin(w) - 1) / w**2, [-1, 0, 1])}


def problema_18_4():
    """Onda en V: g = 2|t| para |t| < 1 (vale 2 en los extremos y 0 en el origen), nula fuera."""
    return {
        'G(ω)': r'$\dfrac{4(\cos\omega + \omega\operatorname{sen}\omega - 1)}{\omega^{2}}$',
        'metodo': 'Señal par: G = 2 ∫ 2t cos ωt dt entre 0 y 1, por partes.',
    }


def pares_18_5():
    """Diente de sierra impar: t + 1 entre −1 y 0, t − 1 entre 0 y 1."""
    f = tramos((-1, 0, lambda t: t + 1), (0, 1, lambda t: t - 1))
    return {'': Par(f, lambda w: 2j * (w - np.sin(w)) / w**2, [-1, 0, 1])}


def problema_18_5():
    """Rampa de 0 a 1 entre −1 y 0, salto a −1 en el origen y rampa de −1 a 0 entre 0 y 1."""
    return {
        'H(ω)': r'$\dfrac{2j(\omega - \operatorname{sen}\omega)}{\omega^{2}}$',
        'metodo': 'Señal impar: H = −2j ∫ (t − 1) sen ωt dt entre 0 y 1.',
    }


def pares_18_6():
    """a) escalones 5 y 10; b) 10 y luego rampa de 5 a 0."""
    fa = tramos((0, 1, constante(5.0)), (1, 2, constante(10.0)))
    fb = tramos((0, 1, constante(10.0)), (1, 2, lineal(1, 2, 5, 0)))
    return {
        'a': Par(fa, lambda w: (5 + 5 * np.exp(-1j * w) - 10 * np.exp(-2j * w)) / (1j * w), [0, 1, 2]),
        'b': Par(fb, lambda w: 5 * ((1 + 1j * w) * np.exp(-1j * w) - np.exp(-2j * w) - 2j * w) / w**2, [0, 1, 2]),
    }


def problema_18_6():
    """a) 5 entre 0 y 1 y 10 entre 1 y 2; b) 10 entre 0 y 1, salto a 5 y rampa hasta 0 en t = 2."""
    return {
        'a) F(ω)': r'$\dfrac{5 + 5e^{-j\omega} - 10e^{-j2\omega}}{j\omega}$',
        'b) G(ω)': r'$\dfrac{5\left[(1 + j\omega)e^{-j\omega} - e^{-j2\omega} - j2\omega\right]}{\omega^{2}}$',
        'metodo': 'Cada escalón de altura A entre a y b da A(e^(−jωa) − e^(−jωb))/jω; la rampa, por partes.',
    }


def pares_18_7():
    """a) 2 y luego 1; b) rampa 5t entre 0 y 2."""
    fa = tramos((0, 1, constante(2.0)), (1, 2, constante(1.0)))
    fb = tramos((0, 2, lambda t: 5 * t))
    return {
        'a': Par(fa, lambda w: (2 - np.exp(-1j * w) - np.exp(-2j * w)) / (1j * w), [0, 1, 2]),
        'b': Par(fb, lambda w: 5 * ((1 + 2j * w) * np.exp(-2j * w) - 1) / w**2, [0, 2]),
    }


def problema_18_7():
    """a) 2 entre 0 y 1 y 1 entre 1 y 2; b) rampa de 0 a 10 entre 0 y 2."""
    return {
        'a) F1(ω)': r'$\dfrac{2 - e^{-j\omega} - e^{-j2\omega}}{j\omega}$',
        'b) F2(ω)': r'$\dfrac{5\left[(1 + j2\omega)e^{-j2\omega} - 1\right]}{\omega^{2}}$',
        'metodo': 'Suma de pulsos rectangulares; la rampa 5t, por partes entre 0 y 2.',
    }


def pares_18_8():
    """a) 2 y luego rampa de 2 a 0; b) 2, 1, 2 (par)."""
    fa = tramos((0, 1, constante(2.0)), (1, 2, lineal(1, 2, 2, 0)))
    fb = tramos((-2, -1, constante(2.0)), (-1, 1, constante(1.0)), (1, 2, constante(2.0)))
    return {
        'a': Par(fa, lambda w: 2 * (np.exp(-1j * w) - np.exp(-2j * w) - 1j * w) / w**2, [0, 1, 2]),
        'b': Par(fb, lambda w: 2 * (2 * np.sin(2 * w) - np.sin(w)) / w, [-2, -1, 1, 2]),
    }


def problema_18_8():
    """a) 2 entre 0 y 1 y rampa de 2 a 0 entre 1 y 2; b) 2 para 1 < |t| < 2 y 1 para |t| < 1."""
    return {
        'a) F(ω)': r'$\dfrac{2(e^{-j\omega} - e^{-j2\omega} - j\omega)}{\omega^{2}}$',
        'b) G(ω)': r'$\dfrac{2(2\operatorname{sen} 2\omega - \operatorname{sen}\omega)}{\omega}$',
        'metodo': 'a) escalón más rampa, por partes; b) señal par: 2 ∫ g cos ωt dt entre 0 y 2.',
    }


def pares_18_9():
    """a) 1, 2, 1 (par); b) rampa −2t entre 0 y 1."""
    fa = tramos((-2, -1, constante(1.0)), (-1, 1, constante(2.0)), (1, 2, constante(1.0)))
    fb = tramos((0, 1, lambda t: -2 * t))
    return {
        'a': Par(fa, lambda w: 2 * (np.sin(w) + np.sin(2 * w)) / w, [-2, -1, 1, 2]),
        'b': Par(fb, lambda w: 2 * (1 - (1 + 1j * w) * np.exp(-1j * w)) / w**2, [0, 1]),
    }


def problema_18_9():
    """a) 1 para 1 < |t| < 2 y 2 para |t| < 1; b) rampa de 0 a −2 entre 0 y 1."""
    return {
        'a) Y(ω)': r'$\dfrac{2(\operatorname{sen}\omega + \operatorname{sen} 2\omega)}{\omega}$',
        'b) Z(ω)': r'$\dfrac{2\left[1 - (1 + j\omega)e^{-j\omega}\right]}{\omega^{2}}$',
        'metodo': 'a) suma de dos pulsos centrados, 2 sen(ωτ/2)/ω cada uno; b) la rampa del 18.2 por −2.',
    }


def pares_18_10():
    """a) e^(−t)u(t); b) e^(−|t|) recortada a |t| < 1."""
    fa = tramos((0, INF, lambda t: math.exp(-t)))
    fb = tramos((-1, 1, lambda t: math.exp(-abs(t))))
    return {
        'a': Par(fa, lambda w: 1 / (1 + 1j * w), [0, INF], decae=1.0),
        'b': Par(fb, lambda w: 2 * (1 - (np.cos(w) - w * np.sin(w)) / E) / (1 + w**2), [-1, 0, 1]),
    }


def problema_18_10():
    """a) Exponencial decreciente e^(−t) desde t = 0; b) e^(−|t|) sólo entre −1 y 1."""
    return {
        'a) X(ω)': r'$\dfrac{1}{1 + j\omega}$',
        'b) Y(ω)': r'$\dfrac{2\left[1 - e^{-1}(\cos\omega - \omega\operatorname{sen}\omega)\right]}{1 + \omega^{2}}$',
        'metodo': 'a) ∫ e^(−(1 + jω)t) dt de 0 a ∞; b) señal par: 2 Re ∫ e^(−(1 − jω)t) dt entre 0 y 1.',
    }


def pares_18_11():
    """Un ciclo completo de sen πt, entre 0 y 2."""
    f = tramos((0, 2, lambda t: math.sin(PI * t)))
    return {'': Par(f, lambda w: PI * (1 - np.exp(-2j * w)) / (PI**2 - w**2), [0, 2])}


def problema_18_11():
    """Pulso senoidal: un ciclo de sen πt entre t = 0 y t = 2, nulo fuera."""
    return {
        'F(ω)': r'$\dfrac{\pi(1 - e^{-j2\omega})}{\pi^{2} - \omega^{2}}$',
        'metodo': 'sen πt = (e^(jπt) − e^(−jπt))/2j; se integra cada exponencial entre 0 y 2.',
        'nota': 'En ω = ±π la singularidad es evitable: F(±π) = ∓j.',
    }


def pares_18_12():
    """Senoides amortiguadas desde t = 0."""
    fa = tramos((0, INF, lambda t: math.exp(-3 * t) * math.sin(10 * t)))
    fb = tramos((0, INF, lambda t: math.exp(-4 * t) * math.cos(10 * t)))
    return {
        'a': Par(fa, lambda w: 10 / ((3 + 1j * w) ** 2 + 100), [0, INF], decae=3.0),
        'b': Par(fb, lambda w: (4 + 1j * w) / ((4 + 1j * w) ** 2 + 100), [0, INF], decae=4.0),
    }


def problema_18_12():
    """a) e^(−3t) sen 10t u(t); b) e^(−4t) cos 10t u(t)."""
    return {
        'a) F1(ω)': r'$\dfrac{10}{(3 + j\omega)^{2} + 100}$',
        'b) F2(ω)': r'$\dfrac{4 + j\omega}{(4 + j\omega)^{2} + 100}$',
        'metodo': 'Corrimiento en frecuencia: sen ω0t u(t) y cos ω0t u(t) amortiguadas por e^(−at) se '
        'transforman en ω0/((a + jω)² + ω0²) y (a + jω)/((a + jω)² + ω0²).',
    }


A_13, B_13, AMP_13 = 1.3, 3.7, 0.6  # valores de a, b y A con que las pruebas comprueban 18.13c


def pares_18_13():
    """a) coseno con fase; b) seno desde t = −1; c) portadora modulada (a, b, A de muestra); d) rampa."""
    a, b, amp = A_13, B_13, AMP_13
    fc = lambda t: (1 + amp * math.sin(a * t)) * math.cos(b * t)  # noqa: E731
    k = amp * PI / 2j
    return {
        'a': Par(
            lambda t: math.cos(a * t - PI / 3),
            lambda w: 0 * w,
            [-INF, INF],
            lineas=[(PI * cmath.exp(-1j * PI / 3), a), (PI * cmath.exp(1j * PI / 3), -a)],
            limite=True,
        ),
        'b': Par(
            tramos((-1, INF, lambda t: math.sin(PI * t))),
            lambda w: -PI * np.exp(1j * w) / (PI**2 - w**2),
            [-1, INF],
            lineas=[(PI / 2j, PI), (-PI / 2j, -PI)],
            limite=True,
        ),
        'c': Par(
            fc,
            lambda w: 0 * w,
            [-INF, INF],
            lineas=[(PI, b), (PI, -b), (k, a + b), (-k, -a - b), (k, a - b), (-k, b - a)],
            limite=True,
        ),
        'd': Par(
            tramos((0, 4, lambda t: 1 - t)),
            lambda w: (1j * w - 1 + (1 + 3j * w) * np.exp(-4j * w)) / (1j * w) ** 2,
            [0, 4],
        ),
    }


def problema_18_13():
    """a) cos(at − π/3) para todo t; b) sen πt desde t = −1; c) (1 + A sen at) cos bt; d) 1 − t entre 0 y 4."""
    return {
        'a) F(ω)': r'$\pi\left[e^{-j\pi/3}\delta(\omega - a) + e^{j\pi/3}\delta(\omega + a)\right]$',
        'b) G(ω)': r'$\dfrac{\pi}{2j}\left[\delta(\omega - \pi) - \delta(\omega + \pi)\right]'
        r' - \dfrac{\pi e^{j\omega}}{\pi^{2} - \omega^{2}}$',
        'c) H(ω)': r'$\pi\left[\delta(\omega - b) + \delta(\omega + b)\right]'
        r' + \dfrac{A\pi}{2j}\left[\delta(\omega - a - b)'
        r' - \delta(\omega + a + b) + \delta(\omega - a + b) - \delta(\omega + a - b)\right]$',
        'd) I(ω)': r'$\dfrac{1 - j\omega - (1 + j3\omega)e^{-j4\omega}}{\omega^{2}}$',
        'metodo': 'a) y c) senoides eternas: cada e^(jω0t) da 2πδ(ω − ω0); b) sen πt u(t + 1) = −sen π(t + 1) '
        'u(t + 1), par de sen ω0t u(t) y corrimiento de −1 s; d) por partes entre 0 y 4.',
        'nota': 'a, b y c son transformadas en el sentido de límite (señales de energía infinita). En c, '
        'A sen at cos bt = (A/2)[sen(a + b)t + sen(a − b)t].',
    }


def pares_18_14():
    """a) e^(−t)cos(3t + π)u(t); b) sen πt en |t| < 1; c) e^(−2t)cos πt u(t − 1); d) corregida; e) con sgn."""
    return {
        'a': Par(
            tramos((0, INF, lambda t: -math.exp(-t) * math.cos(3 * t))),
            lambda w: -(1 + 1j * w) / ((1 + 1j * w) ** 2 + 9),
            [0, INF],
            decae=1.0,
        ),
        'b': Par(
            tramos((-1, 1, lambda t: math.sin(PI * t))),
            lambda w: 2j * PI * np.sin(w) / (w**2 - PI**2),
            [-1, 1],
        ),
        'c': Par(
            tramos((1, INF, lambda t: math.exp(-2 * t) * math.cos(PI * t))),
            lambda w: -np.exp(-2 - 1j * w) * (2 + 1j * w) / ((2 + 1j * w) ** 2 + PI**2),
            [1, INF],
            decae=2.0,
        ),
        'd': Par(
            tramos((-INF, 0, lambda t: math.exp(2 * t) * math.sin(4 * t))),
            lambda w: -4 / ((2 - 1j * w) ** 2 + 16),
            [-INF, 0],
            decae=2.0,
        ),
        'e': Par(
            lambda t: 4 * sgn(t - 2) - 2 * u(t - 2),
            lambda w: 3 + 6 * np.exp(-2j * w) / (1j * w),
            [-INF, 2, INF],
            impulsos=[(3.0, 0.0, 0)],
            lineas=[(-2 * PI, 0.0)],
            limite=True,
        ),
    }


def problema_18_14():
    """Cinco señales: exponenciales con senoides, un ciclo de seno, una corrida a t < 0 y una con sgn e impulso.

    a) e^(−t)cos(3t + π)u(t); b) sen πt entre −1 y 1; c) e^(−2t)cos πt u(t − 1); d) e^(−2t)sen 4t u(−t);
    e) 4 sgn(t − 2) + 3δ(t) − 2u(t − 2).
    """
    return {
        'a) F(ω)': r'$-\dfrac{1 + j\omega}{(1 + j\omega)^{2} + 9}$',
        'b) G(ω)': r'$\dfrac{2\pi j\operatorname{sen}\omega}{\omega^{2} - \pi^{2}}$',
        'c) H(ω)': r'$-\dfrac{e^{-2}e^{-j\omega}(2 + j\omega)}{(2 + j\omega)^{2} + \pi^{2}}$',
        'd) P(ω)': r'$-\dfrac{4}{(2 - j\omega)^{2} + 16}$ (con $e^{2t}$)',
        'e) Q(ω)': r'$3 + \dfrac{6e^{-j2\omega}}{j\omega} - 2\pi\delta(\omega)$',
        'metodo': 'a) cos(3t + π) = −cos 3t; b) señal impar, −2j ∫ sen πt sen ωt dt entre 0 y 1; c) '
        'e^(−2t)cos πt = −e^(−2)e^(−2(t − 1))cos π(t − 1) y corrimiento de 1 s; d) se cambia t por −t; e) '
        'sgn ⇔ 2/jω, u ⇔ πδ(ω) + 1/jω, δ ⇔ 1 y corrimiento de 2 s.',
        'nota': 'd) La señal impresa, e^(−2t) sen 4t u(−t), crece sin límite cuando t → −∞ y no tiene '
        'transformada de Fourier; se resolvió e^(2t) sen 4t u(−t), que decae. e) Transformada en el sentido '
        'de límite; e^(−j2ω)δ(ω) = δ(ω).',
    }


def pares_18_15():
    """Impulsos: a) en ±3; b) la constante 2; c) δ(3t) − δ′(2t)."""
    return {
        'a': Par(
            lambda t: 0.0,
            lambda w: 2j * np.sin(3 * w),
            [],
            impulsos=[(1.0, -3.0, 0), (-1.0, 3.0, 0)],
        ),
        'b': Par(lambda t: 2.0, lambda w: 0 * w, [-INF, INF], lineas=[(4 * PI, 0.0)], limite=True),
        'c': Par(
            lambda t: 0.0,
            lambda w: 1 / 3 - 1j * w / 4,
            [],
            impulsos=[(1 / 3, 0.0, 0), (-1 / 4, 0.0, 1)],
        ),
    }


def problema_18_15():
    """a) δ(t + 3) − δ(t − 3); b) la integral de 2δ(t − 1) en todo el eje; c) δ(3t) − δ′(2t)."""
    return {
        'a) F(ω)': r'$e^{j3\omega} - e^{-j3\omega} = 2j\operatorname{sen} 3\omega$',
        'b) F(ω)': r'$4\pi\delta(\omega)$',
        'c) F(ω)': r'$\dfrac{1}{3} - \dfrac{j\omega}{4}$',
        'metodo': 'δ(t − t0) ⇔ e^(−jωt0); b) la integral vale 2 para todo t y 1 ⇔ 2πδ(ω); c) δ(at) = δ(t)/|a| '
        'y, derivando, δ′(2t) = δ′(t)/4, con δ′ ⇔ jω.',
        'nota': 'b) Como está impresa, la integral es definida y da la constante 2. Si se quiso escribir el '
        'límite superior t, la señal sería 2u(t − 1), con transformada 2πδ(ω) + 2e^(−jω)/jω.',
    }


def pares_18_16():
    """b) 8/(4 + t²), que decae como 1/t² (la parte a se comprueba aparte, como parte finita)."""
    return {
        'b': Par(lambda t: 8 / (4 + t**2), lambda w: 4 * PI * np.exp(-2 * abs(w)), [-INF, INF], lenta=True),
    }


def problema_18_16():
    """a) f = 4/t²; b) g = 8/(4 + t²)."""
    return {
        'a) F(ω)': r'$-4\pi\lvert\omega\rvert$',
        'b) G(ω)': r'$4\pi e^{-2\lvert\omega\rvert}$',
        'metodo': 'Dualidad: e^(−a|t|) ⇔ 2a/(a² + ω²) da 2a/(a² + t²) ⇔ 2πe^(−a|ω|), con a = 2; y |t| ⇔ −2/ω² '
        'da 1/t² ⇔ −π|ω| (también: 1/t² = −d(1/t)/dt y 1/t ⇔ −jπ sgn ω).',
        'nota': 'a) 4/t² no es integrable en el origen: la transformada existe sólo como función generalizada (la '
        'parte finita de Hadamard de la integral, ∫ 4(cos ωt − 1)/t² dt).',
    }


def pares_18_17():
    """Senoides que empiezan en t = 0."""
    return {
        'a': Par(
            tramos((0, INF, lambda t: math.cos(2 * t))),
            lambda w: 1j * w / (4 - w**2),
            [0, INF],
            lineas=[(PI / 2, 2.0), (PI / 2, -2.0)],
            limite=True,
        ),
        'b': Par(
            tramos((0, INF, lambda t: math.sin(10 * t))),
            lambda w: 10 / (100 - w**2),
            [0, INF],
            lineas=[(PI / 2j, 10.0), (-PI / 2j, -10.0)],
            limite=True,
        ),
    }


def problema_18_17():
    """a) cos 2t u(t); b) sen 10t u(t)."""
    return {
        'a) F(ω)': r'$\dfrac{\pi}{2}\left[\delta(\omega - 2) + \delta(\omega + 2)\right]'
        r' + \dfrac{j\omega}{4 - \omega^{2}}$',
        'b) F(ω)': r'$\dfrac{\pi}{2j}\left[\delta(\omega - 10) - \delta(\omega + 10)\right]'
        r' + \dfrac{10}{100 - \omega^{2}}$',
        'metodo': 'Modulación del escalón: cos ω0t u(t) ⇔ ½[U(ω − ω0) + U(ω + ω0)] con U = πδ(ω) + 1/jω; igual '
        'para el seno con 1/2j.',
        'nota': 'Transformadas en el sentido de límite.',
    }


def problema_18_18():
    """Demostraciones de cuatro propiedades con la integral de definición."""
    return {
        'a) F[f(t − t0)]': r'$e^{-j\omega t_0}F(\omega)$, con el cambio $\tau = t - t_0$ en la integral',
        'b) F[df/dt]': r'$j\omega F(\omega)$, integrando por partes, con $f(\pm\infty) = 0$',
        'c) F[f(−t)]': r'$F(-\omega)$, con el cambio $\tau = -t$',
        'd) F[t f(t)]': r'$j\,dF/d\omega$, porque $dF/d\omega = \int(-jt)f(t)e^{-j\omega t}dt$',
        'metodo': 'Cambio de variable o derivación bajo el signo integral en F(ω) = ∫ f(t)e^(−jωt) dt.',
        'nota': 'Las pruebas comprueban las cuatro con una señal de muestra, (1 + t)e^(−t²), integrando.',
    }


def pares_18_19():
    """Un ciclo de cos 2πt entre 0 y 1."""
    f = tramos((0, 1, lambda t: math.cos(2 * PI * t)))
    return {'': Par(f, lambda w: 1j * w * (1 - np.exp(-1j * w)) / (4 * PI**2 - w**2), [0, 1])}


def problema_18_19():
    """Un ciclo de cos 2πt, entre t = 0 y t = 1."""
    return {
        'F(ω)': r'$\dfrac{j\omega(1 - e^{-j\omega})}{4\pi^{2} - \omega^{2}}$',
        'metodo': 'cos 2πt = (e^(j2πt) + e^(−j2πt))/2; cada exponencial se integra entre 0 y 1.',
    }


def coeficiente_18_20(n):
    """Coeficiente cn de la onda cuadrada de período 2π que vale 1 entre 0 y π: ½ para n = 0, 1/(jπn) para n impar."""
    if n == 0:
        return 0.5
    return 0.0 if n % 2 == 0 else 1 / (1j * PI * n)


def pares_18_20():
    """b) Onda cuadrada de período 2π (1 entre 0 y π): sólo impulsos en ω = n."""
    lineas = [(2 * PI * coeficiente_18_20(n), float(n)) for n in range(-7, 8) if coeficiente_18_20(n) != 0]
    f = lambda t: 1.0 if (t % (2 * PI)) < PI else 0.0  # noqa: E731
    return {'b': Par(f, lambda w: 0 * w, [-INF, 0, PI, INF], lineas=lineas, limite=True, periodo=2 * PI)}


def problema_18_20():
    """a) Transformada de una señal periódica dada por su serie exponencial; b) onda cuadrada de período 2π."""
    return {
        'a) F(ω)': r'$2\pi\sum_{n=-\infty}^{\infty} c_n\,\delta(\omega - n\omega_0)$',
        'b) F(ω)': r'$\pi\delta(\omega) - 2j\sum_{n\ \mathrm{impar}}\dfrac{\delta(\omega - n)}{n}$',
        'metodo': 'a) cada término cn e^(jnω0t) se transforma en 2πcn δ(ω − nω0), como 1 ⇔ 2πδ(ω); b) ω0 = 1 '
        'rad/s, c0 = ½ y cn = 1/(jπn) para n impar (0 para n par).',
        'nota': 'a) El enunciado omite el factor 2π, que es necesario (por ejemplo, para f = 1 da 2πδ(ω)).',
    }


def problema_18_21():
    """Integral de senc² con Parseval aplicado a un pulso rectangular de ancho 2a."""
    return {
        'resultado': r'$\int_{-\infty}^{\infty}\left(\dfrac{\operatorname{sen} a\omega}{a\omega}\right)^{2}d\omega'
        r' = \dfrac{\pi}{a}$',
        'metodo': 'Parseval con f = u(t + a) − u(t − a): ∫ f² dt = 2a y F = 2a senc(aω); 2a = (1/2π)·4a²·∫ '
        'senc²(aω) dω.',
    }


def problema_18_22():
    """Propiedad de modulación con seno."""
    return {
        'resultado': r'$\mathcal{F}[f(t)\operatorname{sen}\omega_0t] = \dfrac{j}{2}\left[F(\omega + \omega_0)'
        r' - F(\omega - \omega_0)\right]$',
        'metodo': 'sen ω0t = (e^(jω0t) − e^(−jω0t))/2j y corrimiento en frecuencia: (1/2j)[F(ω − ω0) − '
        'F(ω + ω0)], y 1/2j = −j/2.',
        'nota': 'Las pruebas la comprueban con e^(−t²) integrando.',
    }


def f_18_23(t):
    """La señal cuya transformada es 10/((2 + jω)(5 + jω)): (10/3)(e^(−2t) − e^(−5t))u(t)."""
    return 10 / 3 * (math.exp(-2 * t) - math.exp(-5 * t)) if t >= 0 else 0.0


def transformada_18_23(w):
    """F(ω) = 10/((2 + jω)(5 + jω))."""
    return 10 / ((2 + 1j * w) * (5 + 1j * w))


def pares_18_23():
    """Las cinco señales derivadas de f, escritas en el tiempo, con las transformadas de la respuesta."""
    f, big = f_18_23, transformada_18_23

    def integral(t):
        if t < 0:
            return 0.0
        return 10 / 3 * ((1 - math.exp(-2 * t)) / 2 - (1 - math.exp(-5 * t)) / 5)

    def derivada(t):
        return 10 / 3 * (-2 * math.exp(-2 * t) + 5 * math.exp(-5 * t)) if t >= 0 else 0.0

    return {
        'f': Par(f, big, [0, INF], decae=2.0),
        'a': Par(lambda t: f(-3 * t), lambda w: 30 / ((6 - 1j * w) * (15 - 1j * w)), [-INF, 0], decae=6.0),
        'b': Par(
            lambda t: f(2 * t - 1),
            lambda w: 20 * np.exp(-0.5j * w) / ((4 + 1j * w) * (10 + 1j * w)),
            [0.5, INF],
            decae=4.0,
        ),
        'c': Par(
            lambda t: f(t) * math.cos(2 * t),
            lambda w: 0.5 * (big(w - 2) + big(w + 2)),
            [0, INF],
            decae=2.0,
        ),
        'd': Par(derivada, lambda w: 10j * w / ((2 + 1j * w) * (5 + 1j * w)), [0, INF], decae=2.0),
        'e': Par(
            integral,
            lambda w: 10 / (1j * w * (2 + 1j * w) * (5 + 1j * w)),
            [0, INF],
            lineas=[(PI, 0.0)],
            limite=True,
        ),
    }


def problema_18_23():
    """Propiedades con F(ω) = 10/((2 + jω)(5 + jω))."""
    return {
        'a) f(−3t)': r'$\dfrac{30}{(6 - j\omega)(15 - j\omega)}$',
        'b) f(2t − 1)': r'$\dfrac{20e^{-j\omega/2}}{(4 + j\omega)(10 + j\omega)}$',
        'c) f(t) cos 2t': r'$\dfrac{5}{(2 + j(\omega - 2))(5 + j(\omega - 2))}'
        r' + \dfrac{5}{(2 + j(\omega + 2))(5 + j(\omega + 2))}$',
        'd) df/dt': r'$\dfrac{j10\omega}{(2 + j\omega)(5 + j\omega)}$',
        'e) integral de f': r'$\dfrac{10}{j\omega(2 + j\omega)(5 + j\omega)} + \pi\delta(\omega)$',
        'metodo': 'a) escalamiento con a = −3: (1/3)F(−ω/3); b) f(2(t − ½)): ½e^(−jω/2)F(ω/2); c) modulación; '
        'd) jωF; e) F/jω + πF(0)δ(ω), con F(0) = 1.',
    }


def pares_18_24():
    """Pulso f = u(t) − u(t − 1), cuya transformada es (j/ω)(e^(−jω) − 1)."""
    gate = tramos((0, 1, constante(1.0)))

    def big(w):
        return 1j / w * (np.exp(-1j * w) - 1)

    return {
        'f': Par(gate, big, [0, 1]),
        'a': Par(lambda t: gate(t) + 3, big, [-INF, 0, 1, INF], lineas=[(6 * PI, 0.0)], limite=True),
        'b': Par(lambda t: gate(t - 2), lambda w: np.exp(-2j * w) * big(w), [2, 3]),
        'c': Par(
            lambda t: 0.0,
            lambda w: 1 - np.exp(-1j * w),
            [],
            impulsos=[(1.0, 0.0, 0), (-1.0, 1.0, 0)],
        ),
        'd': Par(
            lambda t: 4 * gate(2 * t / 3) + 10 * gate(5 * t / 3),
            lambda w: 6 * big(1.5 * w) + 6 * big(0.6 * w),
            [0, 0.6, 1.5],
        ),
    }


def problema_18_24():
    """Propiedades con F(ω) = (j/ω)(e^(−jω) − 1), la transformada del pulso unitario entre 0 y 1."""
    return {
        'a) X(ω)': r'$\dfrac{j}{\omega}(e^{-j\omega} - 1) + 6\pi\delta(\omega)$',
        'b) Y(ω)': r'$\dfrac{j}{\omega}(e^{-j3\omega} - e^{-j2\omega})$',
        'c) H(ω)': r'$1 - e^{-j\omega}$',
        'd) G(ω)': r'$6F(1.5\omega) + 6F(0.6\omega) = \dfrac{4j}{\omega}(e^{-j1.5\omega} - 1)'
        r' + \dfrac{10j}{\omega}(e^{-j0.6\omega} - 1)$',
        'metodo': 'a) 3 ⇔ 6πδ(ω); b) corrimiento de 2 s; c) jωF; d) f(at) ⇔ F(ω/a)/|a| con a = 2/3 y 5/3.',
        'nota': 'F corresponde a f = u(t) − u(t − 1), así que c) es δ(t) − δ(t − 1).',
    }


def pares_18_25():
    """Inversas de polos en el semiplano derecho (señales anticausales) y de 12/(ω² + 4)."""
    return {
        'a': Par(tramos((-INF, 0, lambda t: -5 * math.exp(2 * t))), lambda w: 5 / (1j * w - 2), [-INF, 0], decae=2.0),
        'b': Par(lambda t: 3 * math.exp(-2 * abs(t)), lambda w: 12 / (w**2 + 4), [-INF, 0, INF], decae=2.0),
        'c': Par(
            tramos((-INF, 0, lambda t: 10 * (math.exp(t) - math.exp(2 * t)))),
            lambda w: 10 / ((1j * w - 1) * (1j * w - 2)),
            [-INF, 0],
            decae=1.0,
        ),
    }


def problema_18_25():
    """a) 5/(jω − 2); b) 12/(ω² + 4); c) 10/((jω − 1)(jω − 2))."""
    return {
        'a) g(t)': r'$-5e^{2t}u(-t)$',
        'b) h(t)': r'$3e^{-2\lvert t\rvert}$',
        'c) x(t)': r'$10(e^{t} - e^{2t})u(-t)$',
        'metodo': 'Pares e^(−a|t|) ⇔ 2a/(a² + ω²) y e^(at)u(−t) ⇔ 1/(a − jω) (a > 0); c) fracciones parciales '
        '10/(jω − 2) − 10/(jω − 1).',
        'nota': 'Un polo en el semiplano derecho, con jω en lugar de s, corresponde a una señal anticausal: la '
        'causal e^(2t)u(t) crece sin límite y no tiene transformada de Fourier.',
    }


def pares_18_26():
    """a) exponencial retardada; b) t e^(−4t); c) senc (inversa de un rectángulo en frecuencia)."""
    return {
        'a': Par(
            tramos((2, INF, lambda t: math.exp(-(t - 2)))),
            lambda w: np.exp(-2j * w) / (1 + 1j * w),
            [2, INF],
            decae=1.0,
        ),
        'b': Par(
            tramos((0, INF, lambda t: t * math.exp(-4 * t))), lambda w: 1 / (1j * w + 4) ** 2, [0, INF], decae=4.0
        ),
        'c': Par(
            lambda t: 2 / PI if t == 0 else 2 * math.sin(t) / (PI * t),
            lambda w: 2.0 if abs(w) < 1 else 0.0,
            [-INF, INF],
            lenta=True,
            banda=[-1, 1],
        ),
    }


def problema_18_26():
    """a) e^(−j2ω)/(1 + jω); b) 1/(jω + 4)²; c) 2u(ω + 1) − 2u(ω − 1), un rectángulo de altura 2 en |ω| < 1."""
    return {
        'a) f(t)': r'$e^{-(t - 2)}u(t - 2)$',
        'b) h(t)': r'$te^{-4t}u(t)$',
        'c) g(t)': r'$\dfrac{2\operatorname{sen} t}{\pi t}$',
        'metodo': 'a) corrimiento de 2 s de e^(−t)u(t); b) t e^(−at)u(t) ⇔ 1/(a + jω)²; c) integral inversa '
        '(1/2π) ∫ 2e^(jωt) dω entre −1 y 1.',
    }


A_30, B_30 = 1.5, 2.5  # valores de a y b con que las pruebas comprueban 18.30 y 18.31


def pares_18_27():
    """Inversas: a) con un polo en ω = 0; b) bilateral; c) senoide amortiguada; d) un impulso en ω = 0."""
    return {
        'a': Par(
            lambda t: 5 * sgn(t) - (10 * math.exp(-10 * t) if t >= 0 else 0.0),
            lambda w: 100 / (1j * w * (1j * w + 10)),
            [-INF, 0, INF],
            limite=True,
        ),
        'b': Par(
            lambda t: 4 * math.exp(2 * t) if t < 0 else -6 * math.exp(-3 * t),
            lambda w: 10j * w / ((2 - 1j * w) * (1j * w + 3)),
            [-INF, 0, INF],
            decae=2.0,
        ),
        'c': Par(
            tramos((0, INF, lambda t: 2 * math.exp(-20 * t) * math.sin(30 * t))),
            lambda w: 60 / (-(w**2) + 40j * w + 1300),
            [0, INF],
            decae=20.0,
        ),
        'd': Par(constante(1 / (4 * PI)), lambda w: 0 * w, [-INF, INF], lineas=[(0.5, 0.0)], limite=True),
    }


def problema_18_27():
    """a) 100/(jω(jω + 10)); b) 10jω/((−jω + 2)(jω + 3)); c) 60/(−ω² + j40ω + 1300); d) δ(ω)/((jω + 1)(jω + 2))."""
    return {
        'a) f(t)': r'$5\operatorname{sgn}(t) - 10e^{-10t}u(t)$',
        'b) g(t)': r'$4e^{2t}u(-t) - 6e^{-3t}u(t)$',
        'c) h(t)': r'$2e^{-20t}\operatorname{sen}(30t)\,u(t)$',
        'd) y(t)': r'$\dfrac{1}{4\pi}$',
        'metodo': 'Fracciones parciales en jω: a) 10/jω − 10/(jω + 10), con 1/jω ⇔ ½ sgn(t); b) 4/(2 − jω) − '
        '6/(jω + 3); c) polos −20 ± j30, 60/((jω + 20)² + 900); d) δ(ω)G(ω) = G(0)δ(ω) y δ(ω) ⇔ 1/2π.',
        'nota': 'a) Sin impulso en ω = 0, la señal tiene valor medio nulo: 5 sgn(t), no 10u(t). Si se quiere la '
        'respuesta causal de un sistema que parte del reposo, hay que sumar 10πδ(ω) y queda 10(1 − e^(−10t))u(t).',
    }


def pares_18_28():
    """Transformadas con un único impulso: la señal es una constante o una exponencial compleja."""
    k_b = 10 / (-4 - 2j)
    k_c = 20 / ((2 + 1j) * (3 + 1j))
    return {
        'a': Par(constante(1 / 20), lambda w: 0 * w, [-INF, INF], lineas=[(PI / 10, 0.0)], limite=True),
        'b': Par(
            lambda t: k_b * cmath.exp(-2j * t) / (2 * PI),
            lambda w: 0 * w,
            [-INF, INF],
            lineas=[(k_b, -2.0)],
            limite=True,
        ),
        'c': Par(
            lambda t: k_c * cmath.exp(1j * t) / (2 * PI),
            lambda w: 0 * w,
            [-INF, INF],
            lineas=[(k_c, 1.0)],
            limite=True,
        ),
        'd': Par(
            lambda t: (1 - math.exp(-5 * t)) if t >= 0 else 0.0,
            lambda w: 5 / (1j * w * (5 + 1j * w)),
            [-INF, 0, INF],
            lineas=[(PI, 0.0)],
            limite=True,
        ),
    }


def problema_18_28():
    """Inversas de transformadas con impulsos: πδ(ω), 10δ(ω + 2), 20δ(ω − 1) y 5πδ(ω), por factores racionales."""
    return {
        'a) f(t)': r'$\dfrac{1}{20}$',
        'b) f(t)': r'$\dfrac{(-2 + j)e^{-j2t}}{2\pi}$',
        'c) f(t)': r'$\dfrac{(1 - j)e^{jt}}{\pi}$',
        'd) f(t)': r'$(1 - e^{-5t})u(t)$',
        'metodo': 'G(ω)δ(ω − ω0) = G(ω0)δ(ω − ω0) y δ(ω − ω0) ⇔ e^(jω0t)/2π; d) 5πδ(ω)/(5 + jω) = πδ(ω) y '
        '5/(jω(5 + jω)) = 1/jω − 1/(5 + jω), así que suma U(ω) − 1/(5 + jω).',
        'nota': 'b) y c) son exponenciales complejas: la transformada no tiene la simetría de una señal real '
        '(F(−ω) igual al conjugado de F(ω)).',
    }


def pares_18_29():
    """a) tres impulsos; b) rectángulo de altura 4 en |ω| < 2; c) 6 cos 2ω."""
    return {
        'a': Par(
            lambda t: 1 / (2 * PI) + 4 / PI * math.cos(3 * t),
            lambda w: 0 * w,
            [-INF, INF],
            lineas=[(4.0, -3.0), (1.0, 0.0), (4.0, 3.0)],
            limite=True,
        ),
        'b': Par(
            lambda t: 8 / PI if t == 0 else 4 * math.sin(2 * t) / (PI * t),
            lambda w: 4.0 if abs(w) < 2 else 0.0,
            [-INF, INF],
            lenta=True,
            banda=[-2, 2],
        ),
        'c': Par(
            lambda t: 0.0,
            lambda w: 6 * np.cos(2 * w),
            [],
            impulsos=[(3.0, -2.0, 0), (3.0, 2.0, 0)],
        ),
    }


def problema_18_29():
    """a) 4δ(ω + 3) + δ(ω) + 4δ(ω − 3); b) 4u(ω + 2) − 4u(ω − 2); c) 6 cos 2ω."""
    return {
        'a) f(t)': r'$\dfrac{1}{2\pi} + \dfrac{4}{\pi}\cos 3t$',
        'b) g(t)': r'$\dfrac{4\operatorname{sen} 2t}{\pi t}$',
        'c) h(t)': r'$3\delta(t + 2) + 3\delta(t - 2)$',
        'metodo': 'a) δ(ω ∓ ω0) ⇔ e^(±jω0t)/2π; b) integral inversa entre −2 y 2; c) 6 cos 2ω = 3e^(j2ω) + '
        '3e^(−j2ω) y e^(−jωt0) ⇔ δ(t − t0).',
    }


def pares_18_30():
    """Respuestas al impulso, con a = A_30 y b = B_30."""
    a, b = A_30, B_30
    return {
        'a': Par(
            lambda t: a * sgn(t),
            lambda w: 2 + 2 * a / (1j * w),
            [-INF, 0, INF],
            impulsos=[(2.0, 0.0, 0)],
            limite=True,
        ),
        'b': Par(
            tramos((0, INF, lambda t: -math.exp(-2 * t))),
            lambda w: (1 + 1j * w) / (2 + 1j * w),
            [0, INF],
            decae=2.0,
            impulsos=[(1.0, 0.0, 0)],
        ),
        'c': Par(
            tramos((0, INF, lambda t: math.exp(-a * t) * math.sin(b * t))),
            lambda w: b / ((a + 1j * w) ** 2 + b**2),
            [0, INF],
            decae=a,
        ),
    }


def problema_18_30():
    """Respuesta al impulso h(t) a partir de un par entrada-salida, H = Y/X."""
    return {
        'a) h(t)': r'$2\delta(t) + a\operatorname{sgn}(t)$',
        'b) h(t)': r'$\delta(t) - e^{-2t}u(t)$',
        'c) h(t)': r'$e^{-at}\operatorname{sen}(bt)\,u(t)$',
        'metodo': 'H = Y/X: a) Y = 2/jω (sgn) y X = 1/(a + jω), H = 2 + 2a/jω; b) H = (1 + jω)/(2 + jω) = 1 − '
        '1/(2 + jω); c) X = 1, h = y.',
        'nota': 'a) y(t) = u(t) − u(−t) es sgn(t). h no es causal ni estable: el sistema existe sólo en el '
        'sentido de límite.',
    }


def pares_18_31():
    """Entradas x(t) = y * h⁻¹ (las pruebas convolucionan x con h en el tiempo)."""
    a = A_30
    return {
        'a': Par(tramos((0, INF, lambda t: math.exp(-a * t))), lambda w: 1 / (a + 1j * w), [0, INF], decae=a),
        'b': Par(tramos((-1, 1, constante(1.0))), lambda w: 2 * np.sin(w) / w, [-1, 1]),
        'c': Par(
            tramos((0, INF, lambda t: -a / 2 * math.exp(-a * t))),
            lambda w: 1j * w / (2 * (a + 1j * w)),
            [0, INF],
            decae=a,
            impulsos=[(0.5, 0.0, 0)],
        ),
    }


def problema_18_31():
    """Entrada x(t) a partir de la salida y de la respuesta al impulso, X = Y/H."""
    return {
        'a) x(t)': r'$e^{-at}u(t)$',
        'b) x(t)': r'$u(t + 1) - u(t - 1)$',
        'c) x(t)': r'$\tfrac{1}{2}\delta(t) - \tfrac{a}{2}e^{-at}u(t)$',
        'metodo': 'X = Y/H: a) (1/(a + jω)²)/(1/(a + jω)); b) H = 1; c) H = 2/jω (sgn), X = jω/(2(a + jω)) = ½ − '
        '(a/2)/(a + jω).',
    }


def pares_18_32():
    """a) exponencial anticausal adelantada; b) Cauchy (errata corregida); c) (1 + |t|)e^(−|t|)/4; d) constante."""
    return {
        'a': Par(
            tramos((-INF, -1, lambda t: math.exp(t + 1))),
            lambda w: np.exp(1j * w) / (1 - 1j * w),
            [-INF, -1],
            decae=1.0,
        ),
        'b': Par(lambda t: 2 / (PI * (1 + t**2)), lambda w: 2 * np.exp(-abs(w)), [-INF, INF], lenta=True),
        'c': Par(
            lambda t: (1 + abs(t)) * math.exp(-abs(t)) / 4,
            lambda w: 1 / (1 + w**2) ** 2,
            [-INF, 0, INF],
            decae=1.0,
        ),
        'd': Par(constante(1 / (2 * PI)), lambda w: 0 * w, [-INF, INF], lineas=[(1.0, 0.0)], limite=True),
    }


def problema_18_32():
    """a) e^(jω)/(1 − jω); b) 2e^(−|ω|); c) 1/(1 + ω²)²; d) δ(ω)/(1 + j2ω)."""
    return {
        'a) f1(t)': r'$e^{t + 1}u(-t - 1)$',
        'b) f2(t)': r'$\dfrac{2}{\pi(1 + t^{2})}$',
        'c) f3(t)': r'$\tfrac{1}{4}(1 + \lvert t\rvert)e^{-\lvert t\rvert}$',
        'd) f4(t)': r'$\dfrac{1}{2\pi}$',
        'metodo': 'a) e^(t)u(−t) ⇔ 1/(1 − jω) y adelanto de 1 s; b) dualidad con e^(−|t|) ⇔ 2/(1 + ω²); c) '
        'convolución de e^(−|t|)/2 consigo misma; d) δ(ω)G(ω) = G(0)δ(ω).',
        'nota': 'b) El enunciado imprime 2e^(|ω|), que crece sin límite y no tiene inversa; se resolvió el '
        '2e^(−|ω|), que decae y es lo que se quiso escribir.',
    }


def pares_18_33():
    """a) 2 sen πω en |ω| < 1 (inversa imaginaria impar); b) pulso unitario entre 1 y 2."""
    return {
        'a': Par(
            lambda t: 2j * math.sin(t) / (PI**2 - t**2) if abs(abs(t) - PI) > 1e-9 else 1j * sgn(t) / PI,
            lambda w: 2 * math.sin(PI * w) if abs(w) < 1 else 0.0,
            [-INF, INF],
            lenta=True,
            banda=[-1, 1],
        ),
        'b': Par(
            tramos((1, 2, constante(1.0))),
            lambda w: (np.sin(2 * w) - np.sin(w)) / w + 1j / w * (np.cos(2 * w) - np.cos(w)),
            [1, 2],
        ),
    }


def problema_18_33():
    """a) 2 sen πω para |ω| < 1, cero fuera; b) (sen 2ω − sen ω)/ω + j(cos 2ω − cos ω)/ω."""
    return {
        'a) f(t)': r'$\dfrac{2j\operatorname{sen} t}{\pi^{2} - t^{2}}$',
        'b) f(t)': r'$u(t - 1) - u(t - 2)$',
        'metodo': 'a) F es impar: f = (j/π) ∫ sen πω sen ωt dω entre −1 y 1, con producto a suma de cosenos; b) se '
        'agrupa F = (j/ω)(e^(−j2ω) − e^(−jω)) = (e^(−jω) − e^(−j2ω))/jω, la de un pulso entre 1 y 2.',
        'nota': 'a) f es imaginaria pura porque F es real e impar; en t = ±π la singularidad es evitable, '
        'f(±π) = ±j/π.',
    }


def pares_18_34():
    """Escalera en frecuencia: 20 en |ω| < 1 y 10 en 1 < |ω| < 2."""
    return {
        '': Par(
            lambda t: 30 / PI if t == 0 else 10 * (math.sin(2 * t) + math.sin(t)) / (PI * t),
            lambda w: 20.0 if abs(w) < 1 else (10.0 if abs(w) < 2 else 0.0),
            [-INF, INF],
            lenta=True,
            banda=[-2, -1, 1, 2],
        ),
    }


def problema_18_34():
    """F(ω) en escalera: 20 para |ω| < 1, 10 para 1 < |ω| < 2 y cero fuera."""
    return {
        'f(t)': r'$\dfrac{10(\operatorname{sen} 2t + \operatorname{sen} t)}{\pi t}$',
        'metodo': 'F = 10·[rectángulo |ω| < 2] + 10·[rectángulo |ω| < 1]; por dualidad con el pulso, un rectángulo '
        'de altura A en |ω| < W tiene inversa A sen(Wt)/(πt).',
        'nota': 'La figura rotula t el eje horizontal; por ser F(ω), es ω.',
    }


def pares_18_35():
    """Señales derivadas de f = e^(−2t)u(t)."""

    def f(t):
        return math.exp(-2 * t) if t >= 0 else 0.0

    def big(w):
        return 1 / (2 + 1j * w)

    return {
        'f': Par(f, big, [0, INF], decae=2.0),
        'a': Par(lambda t: f(3 * t - 1), lambda w: np.exp(-1j * w / 3) / (6 + 1j * w), [1 / 3, INF], decae=6.0),
        'b': Par(
            lambda t: f(t) * math.cos(5 * t),
            lambda w: 0.5 * (big(w - 5) + big(w + 5)),
            [0, INF],
            decae=2.0,
        ),
        'c': Par(
            lambda t: -2 * f(t),
            lambda w: 1j * w / (2 + 1j * w),
            [0, INF],
            decae=2.0,
            impulsos=[(1.0, 0.0, 0)],
        ),
        'd': Par(lambda t: t * f(t), lambda w: big(w) ** 2, [0, INF], decae=2.0),
        'e': Par(lambda t: t * f(t), lambda w: big(w) ** 2, [0, INF], decae=2.0),
    }


def problema_18_35():
    """Propiedades con F(ω) = 1/(2 + jω), es decir f = e^(−2t)u(t)."""
    return {
        'a) X(ω)': r'$\dfrac{e^{-j\omega/3}}{6 + j\omega}$',
        'b) Y(ω)': r'$\dfrac{1}{2}\left[\dfrac{1}{2 + j(\omega - 5)} + \dfrac{1}{2 + j(\omega + 5)}\right]$',
        'c) Z(ω)': r'$\dfrac{j\omega}{2 + j\omega}$',
        'd) H(ω)': r'$\dfrac{1}{(2 + j\omega)^{2}}$',
        'e) I(ω)': r'$\dfrac{1}{(2 + j\omega)^{2}}$',
        'metodo': 'a) f(3(t − 1/3)): (1/3)e^(−jω/3)F(ω/3); b) modulación; c) jωF; d) convolución: F²; e) j dF/dω.',
        'nota': 'd) y e) coinciden: e^(−2t)u(t) convolucionada consigo misma es t e^(−2t)u(t).',
    }


# --- Sección 18.4: aplicaciones en circuitos ---


def tiempo_18_36():
    """Salida del circuito H = 2/(jω + 2) con entrada e^(−4t)u(t)."""
    return {'vo': causal(lambda t: math.exp(-2 * t) - math.exp(-4 * t)), 'h': lambda s: 2 / (s + 2)}


def problema_18_36():
    """Circuito con H(ω) = 2/(jω + 2) y entrada e^(−4t)u(t) V, en reposo."""
    return {
        'vo(t) [V]': r'$(e^{-2t} - e^{-4t})u(t)$',
        'metodo': 'Vo = H·Vs = 2/((jω + 2)(jω + 4)) = 1/(jω + 2) − 1/(jω + 4).',
    }


def tiempo_18_37():
    """Función de transferencia Io/Is como función de s = jω."""
    return {'h': lambda s: s / (3 * s + 4)}


def problema_18_37():
    """Fuente de corriente sobre 2 Ω, 1 H y 4 Ω en paralelo; io es la corriente del resistor de 4 Ω."""
    return {
        'Io/Is': r'$\dfrac{j\omega}{4 + j3\omega}$',
        'metodo': 'Divisor de corriente: Io = Is·(1/4)/(1/2 + 1/jω + 1/4).',
    }


def tiempo_18_38():
    """Corriente del RL serie (1 Ω, 1 H) con vs = u(t)."""
    return {'i': causal(lambda t: 1 - math.exp(-t))}


def problema_18_38():
    """RL serie de 1 Ω y 1 H alimentado por un escalón unitario de tensión; i es la corriente de la malla."""
    return {
        'i(t) [A]': r'$(1 - e^{-t})u(t)$',
        'metodo': 'Vs = πδ(ω) + 1/jω; I = Vs/(1 + jω) = πδ(ω) + 1/jω − 1/(1 + jω).',
        'nota': 'Se tomó vs = u(t), nula antes de t = 0, que es lo que dice el enunciado al darla para t > 0.',
    }


def tiempo_18_39():
    """Transformada de la entrada triangular y de la corriente del RL (1 kΩ, 1 mH)."""

    def vs(w):
        s = 1j * w
        return (s - 1 + np.exp(-s)) / s**2

    def corriente(w):
        s = 1j * w
        return 1000 * (s - 1 + np.exp(-s)) / (s**2 * (1e6 + s))

    return {'Vs': vs, 'I': corriente, 'vs': tramos((0, 1, lambda t: 1 - t))}


def problema_18_39():
    """Rampa descendente de 1 V a 0 entre t = 0 y 1 s, aplicada a un RL serie de 1 kΩ y 1 mH; i es la de la malla."""
    return {
        'Vs(ω)': r'$\dfrac{j\omega - 1 + e^{-j\omega}}{(j\omega)^{2}}$',
        'I(ω)': r'$\dfrac{10^{3}(j\omega - 1 + e^{-j\omega})}{(j\omega)^{2}(10^{6} + j\omega)}$',
        'metodo': 'Vs = ∫ (1 − t)e^(−jωt) dt entre 0 y 1; I = Vs/(1000 + j0.001ω).',
    }


def tiempo_18_40():
    """Corriente del RC serie (2 Ω, 1 F) con la entrada triangular de 2 s."""

    def g(t):
        return (1 - math.exp(-t / 2)) if t > 0 else 0.0

    return {'i': lambda t: g(t) - 2 * g(t - 1) + g(t - 2)}


def problema_18_40():
    """Triángulo de 1 V de pico en t = 1 s y 2 s de base, aplicado a un RC serie de 2 Ω y 1 F; i es la de la malla."""
    return {
        'i(t) [A]': r'$g(t) - 2g(t - 1) + g(t - 2)$, con $g(t) = (1 - e^{-t/2})u(t)$',
        'i(1 s) [A]': tiempo_18_40()['i'](1.0),
        'metodo': 'V = (1 − e^(−jω))²/(jω)²; I = jωV/(1 + j2ω) = (1 − e^(−jω))²[1/jω − 1/(jω + ½)], y '
        '1/jω − 1/(jω + ½) ⇔ g(t); cada e^(−jωk) retarda k segundos.',
        'nota': 'Por tramos: 1 − e^(−t/2) entre 0 y 1; −1 − e^(−t/2) + 2e^(−(t − 1)/2) entre 1 y 2; '
        '−(√e − 1)² e^(−t/2) después. El enunciado dice «atención» por tensión de la fuente.',
    }


def tiempo_18_41():
    """V(ω) del nodo superior y las transformadas de las fuentes."""

    def tension(w):
        s = 1j * w
        return s * (4 * s + 9) / ((s + 2) * (2 * s**2 + s + 4))

    return {'V': tension, 'Vs': lambda w: 1 / (2 + 1j * w), 'Is': lambda w: 2.0}


def problema_18_41():
    """Fuente e^(−2t)u(t) V con 2 Ω en serie hacia un nodo con 1 F, 0.5 H y una fuente 2δ(t) A a tierra."""
    return {
        'V(ω)': r'$\dfrac{j\omega(9 + j4\omega)}{(2 + j\omega)(4 - 2\omega^{2} + j\omega)}$',
        'metodo': 'Nodo: (V − Vs)/2 + jωV + V/(j0.5ω) = 2, con Vs = 1/(2 + jω) y la fuente de impulso, 2.',
    }


def tiempo_18_42():
    """Corriente del inductor de 1 H en paralelo con 2 Ω: a) i = sgn(t); b) pulso de 4 A durante 1 s."""

    def escalon(t):
        return 4 * (1 - math.exp(-2 * t)) if t > 0 else 0.0

    return {
        'a': lambda t: sgn(t) - (2 * math.exp(-2 * t) if t >= 0 else 0.0),
        'b': lambda t: escalon(t) - escalon(t - 1),
    }


def problema_18_42():
    """Fuente de corriente i(t) sobre 2 Ω en paralelo con 1 H; io es la corriente del inductor."""
    return {
        'a) io(t) [A]': r'$\operatorname{sgn}(t) - 2e^{-2t}u(t)$',
        'b) io(t) [A]': r'$4(1 - e^{-2t})u(t) - 4(1 - e^{-2(t - 1)})u(t - 1)$',
        'metodo': 'Divisor de corriente Io = 2I/(2 + jω). a) I = 2/jω: Io = 2/jω − 2/(2 + jω); b) I = '
        '4(1 − e^(−jω))U(ω), y 2U/(2 + jω) ⇔ (1 − e^(−2t))u(t).',
        'nota': 'a) Como sgn(t) existe desde t = −∞, el inductor ya conduce −1 A en t = 0.',
    }


def tiempo_18_43():
    """Tensión del paralelo 40 Ω ∥ 20 mF con is = 5e^(−t)u(t)."""
    return {'vo': causal(lambda t: 1000 * (math.exp(-t) - math.exp(-1.25 * t)))}


def problema_18_43():
    """Fuente de corriente 5e^(−t)u(t) A sobre 40 Ω en paralelo con 20 mF; vo es la tensión del paralelo."""
    return {
        'vo(t) [V]': r'$1000(e^{-t} - e^{-1.25t})u(t)$',
        'metodo': 'Vo = Is/(1/40 + j0.02ω) = 250/((1 + jω)(1.25 + jω)), fracciones parciales.',
    }


def tiempo_18_44():
    """Tensión del inductor con el pulso de 10 V y 2 s."""
    return {'vo': lambda t: causal(lambda x: 5 * math.exp(-x))(t) - causal(lambda x: 5 * math.exp(-x))(t - 2)}


def problema_18_44():
    """Pulso de 10 V entre 0 y 2 s; 2 Ω en serie hacia 2 Ω en paralelo con 1 H; vo es la del inductor."""
    return {
        'vo(1 s) [V]': tiempo_18_44()['vo'](1.0),
        'vo(t) [V]': r'$5e^{-t}u(t) - 5e^{-(t - 2)}u(t - 2)$',
        'metodo': 'Thévenin: Vth = Vs/2, Rth = 1 Ω; Vo = Vth·jω/(1 + jω) con Vs = 10(1 − e^(−j2ω))/jω, así que '
        'Vo = 5(1 − e^(−j2ω))/(1 + jω).',
    }


def tiempo_18_45():
    """Corriente del inductor con vs = 10e^(−2t)u(t)."""
    return {'i': causal(lambda t: 5 * (math.exp(-t) - math.exp(-2 * t)))}


def problema_18_45():
    """Fuente vs = 10e^(−2t)u(t) V; 2 Ω en serie hacia 2 Ω en paralelo con 1 H; i es la corriente del inductor."""
    return {
        'i(t) [A]': r'$5(e^{-t} - e^{-2t})u(t)$',
        'metodo': 'Thévenin de la fuente con los dos resistores: Vth = Vs/2, Rth = 1 Ω; I = 5/((2 + jω)(1 + jω)).',
    }


def tiempo_18_46():
    """Io(ω) y las transformadas de las fuentes."""

    def corriente(w):
        s = 1j * w
        return (1 + 1.5 * s * (1 + s)) / ((1 + s) * (s**2 + 2 * s + 2))

    return {'Io': corriente, 'V1': lambda w: 1 / (1 + 1j * w), 'V2': lambda w: 3.0}


def problema_18_46():
    """e^(−t)u(t) V con 2 Ω en serie hacia un nodo; de él a tierra, 1/4 F en serie con una fuente 3δ(t) V, y 2 H."""
    return {
        'Io(ω)': r'$\dfrac{1 - 1.5\omega^{2} + j1.5\omega}{(1 + j\omega)(2 - \omega^{2} + j2\omega)}$',
        'metodo': 'Nodo: (V − 1/(1 + jω))/2 + (jω/4)(V − 3) + V/(j2ω) = 0; Io = V/(j2ω).',
    }


def tiempo_18_47():
    """Tensión del paralelo 1 Ω ∥ ½ F con is = 8e^(−t)u(t)."""
    return {'vo': causal(lambda t: 16 * (math.exp(-t) - math.exp(-2 * t)))}


def problema_18_47():
    """Fuente is = 8e^(−t)u(t) A en serie con 2 Ω sobre 1 Ω en paralelo con ½ F; vo es la del paralelo."""
    return {
        'vo(t) [V]': r'$16(e^{-t} - e^{-2t})u(t)$',
        'metodo': 'El resistor en serie con la fuente de corriente no cambia la corriente; Vo = Is/(1 + jω/2) = '
        '16/((1 + jω)(2 + jω)).',
    }


def tiempo_18_48():
    """Corriente de la carga del integrador (20 kΩ, 20 µF) con 2e^(−t)u(t) V."""
    return {'io': causal(lambda t: -2.5e-4 * (1 - math.exp(-t)))}


def problema_18_48():
    """Integrador inversor de 20 kΩ y 20 µF, entrada 2e^(−t)u(t) V; io es la corriente de la carga de 20 kΩ."""
    return {
        'io(t) [mA]': r'$-0.25(1 - e^{-t})u(t)$',
        'metodo': 'Vo = −Vs/(jωRC) + πδ(ω)·(−Vs(0)/RC) (integración), con RC = 0.4 s: vo = −5(1 − e^(−t))u(t) '
        'V; io = vo/20 kΩ.',
        'nota': 'Se supone el capacitor descargado en t = 0. Sin el término de πδ(ω), 1/jω daría ½ sgn(t) y una '
        'salida desplazada 2.5 V, que no corresponde a un integrador que parte del reposo.',
    }


def fasor_18_49():
    """Corriente de malla del resistor de 1 Ω (igual a Vo) con ω = 1 rad/s, por mallas con el acoplamiento."""
    w = 1.0
    z = np.array([[2 + 2j * w, -(2 + 1j * w)], [-(2 + 1j * w), 3 + 1j * w]])
    corrientes = np.linalg.solve(z, np.array([1.0, 0.0]))
    return complex(corrientes[1])


def problema_18_49():
    """Fuente cos t V; 2 H y 1 H acoplados (M = 1 H) en serie; 2 Ω a tierra entre ellos y 1 Ω (vo) al final.

    El punto del inductor de 2 H está del lado de la fuente y el del de 1 H, del lado de la carga.
    """
    vo = fasor_18_49()
    return {
        'Vo [V]': vo,
        'vo(t) [V]': rf'${abs(vo):.4g}\cos(t - {-math.degrees(cmath.phase(vo)):.2f}^\circ)$',
        'metodo': 'Mallas a ω = 1: (2 + j2)I1 − (2 + j)I2 = 1 y −(2 + j)I1 + (3 + j)I2 = 0 (la corriente de '
        'malla 2 sale por el punto del segundo inductor, así que el término mutuo resta); vo = I2·1 Ω.',
        'nota': 'Régimen permanente senoidal: con una entrada cos t para todo t, la transformada de Fourier da '
        'el mismo resultado que el fasor.',
    }


def tiempo_18_50():
    """Tensión de la carga del transformador con 2δ(t) en el primario."""
    return {'vo': causal(lambda t: 2 / 3 * math.exp(-2 * t / 3) - 2 * math.exp(-2 * t))}


def problema_18_50():
    """Fuente 2δ(t) V, 1 Ω y primario de 1 H; secundario de 1 H sobre 1 Ω (vo); M = 0.5 H, puntos opuestos."""
    return {
        'vo(t) [V]': r'$\left(\tfrac{2}{3}e^{-2t/3} - 2e^{-2t}\right)u(t)$',
        'metodo': 'Mallas: 2 = (1 + jω)I1 + j0.5ωI2 y 0 = (1 + jω)I2 + j0.5ωI1 (ambas corrientes entran por el '
        'punto); Vo = I2 = −jω/(0.75(jω)² + 2jω + 1), polos −2/3 y −2.',
        'nota': 'vo salta a −4/3 V en t = 0+ por el impulso de la fuente.',
    }


def tiempo_18_51():
    """Corriente del RL serie (2 Ω, 1 H) con 10e^(−t)u(t) V y su transformada."""
    return {
        'i': causal(lambda t: 10 * (math.exp(-t) - math.exp(-2 * t))),
        'I': lambda w: 10 / ((1 + 1j * w) * (2 + 1j * w)),
    }


def problema_18_51():
    """10e^(−t)u(t) V sobre 2 Ω en serie con 1 H; energía disipada en el resistor."""
    return {
        'W [J]': 50 / 3,
        'metodo': 'I = 10/((1 + jω)(2 + jω)), i = 10(e^(−t) − e^(−2t))u(t); W = 2 ∫ i² dt = 200(½ − ⅔ + ¼) = 50/3.',
    }


# --- Sección 18.5: teorema de Parseval ---


def problema_18_52():
    """F(ω) = 1/(3 + jω); J = ∫ f² dt."""
    return {
        'J': 1 / 6,
        'metodo': 'Parseval: J = (1/2π) ∫ dω/(9 + ω²) = (1/2π)(π/3) = 1/6 (o f = e^(−3t)u(t), ∫ e^(−6t) dt).',
    }


def problema_18_53():
    """Señal f = e^(−2|t|); J = ∫ |F(ω)|² dω."""
    return {
        'J': PI,
        'metodo': 'Parseval: J = 2π ∫ f² dt = 2π·2 ∫ e^(−4t) dt de 0 a ∞ = π (F = 4/(4 + ω²)).',
    }


def problema_18_54():
    """Señal f = 4e^(−t)u(t); energía total (en 1 Ω)."""
    return {
        'W [J]': 8.0,
        'metodo': 'W = ∫ 16e^(−2t) dt = 8 = (1/π) ∫ 16/(1 + ω²) dω de 0 a ∞.',
    }


def pares_18_55():
    """Exponencial de amplitud 5e² que empieza en el origen."""
    f = tramos((0, INF, lambda t: 5 * math.exp(-(t - 2))))
    return {'': Par(f, lambda w: 5 * E**2 / (1 + 1j * w), [0, INF], decae=1.0)}


def problema_18_55():
    """Señal f = 5e^(−(t − 2))u(t) = 5e²·e^(−t)u(t); F(ω) y energía total (en 1 Ω)."""
    return {
        'F(ω)': r'$\dfrac{5e^{2}}{1 + j\omega}$',
        'W [J]': 25 * E**4 / 2,
        'metodo': 'La señal es 5e² e^(−t)u(t), una exponencial que empieza en t = 0 (el escalón no está corrido); '
        '|F|² = 25e⁴/(1 + ω²) y W = (1/π) ∫ 25e⁴/(1 + ω²) dω de 0 a ∞ = 25e⁴/2.',
        'nota': 'El escalón es u(t): la exponencial ya vale 5e² en el origen. Con u(t − 2) la energía sería 12.5 J.',
    }


def problema_18_56():
    """Tensión v = t e^(−2t)u(t) V sobre 1 Ω; energía total y fracción en |ω| ≤ 2 rad/s."""
    return {
        'W [J]': 1 / 32,
        'fracción en |ω| ≤ 2': 0.5 + 1 / PI,
        'metodo': 'W = ∫ t²e^(−4t) dt = 2/4³; |V|² = 1/(4 + ω²)², y (1/π) ∫ dω/(4 + ω²)² de 0 a 2 = '
        '(1/16π)(π/4 + ½), así que la fracción es ½ + 1/π.',
    }


def problema_18_57():
    """Corriente i = 2e^(t)u(−t) A; energía en 1 Ω y porcentaje en |ω| < 5 rad/s."""
    return {
        'W [J]': 2.0,
        'porcentaje en |ω| < 5 [%]': 200 / PI * math.atan(5),
        'metodo': 'W = ∫ 4e^(2t) dt de −∞ a 0 = 2; |I|² = 4/(1 + ω²), (1/π) ∫ 4/(1 + ω²) dω de 0 a 5 = (4/π) '
        'arctan 5, que es el (2/π) arctan 5 de W.',
    }


# --- Sección 18.7: aplicaciones (modulación y muestreo) ---


def problema_18_58():
    """Señal de AM 10(1 + 4 cos 200πt) cos(π×10⁴ t)."""
    return {
        'portadora [Hz]': 5000.0,
        'banda lateral inferior [Hz]': 4900.0,
        'banda lateral superior [Hz]': 5100.0,
        'metodo': 'ωc = π×10⁴ rad/s (fc = 5 kHz) y ωm = 200π rad/s (fm = 100 Hz); las laterales están en fc ∓ fm.',
        'nota': 'En rad/s: 31 416, 30 788 y 32 044. El índice de modulación es 4 (sobremodulación), pero eso no '
        'cambia las frecuencias.',
    }


def tiempo_18_59():
    """Respuesta al impulso y salida del sistema de 18.59."""
    return {
        'h': causal(lambda t: 5 * math.exp(-2 * t) - 3 * math.exp(-4 * t)),
        'vo': causal(lambda t: 16 * math.exp(-t) - 20 * math.exp(-2 * t) + 4 * math.exp(-4 * t)),
    }


def problema_18_59():
    """Sistema lineal cuya respuesta a 2δ(t) es 10e^(−2t) − 6e^(−4t); salida con entrada 4e^(−t)u(t)."""
    return {
        'vo(t) [V]': r'$(16e^{-t} - 20e^{-2t} + 4e^{-4t})u(t)$',
        'metodo': 'H = Vo/Vi = 5/(2 + jω) − 3/(4 + jω); con Vi = 4/(1 + jω), fracciones parciales de H·Vi.',
        'nota': 'Se supone que la respuesta dada es causal, es decir, multiplicada por u(t).',
    }


def fasores_18_60():
    """Fasores de v (mV) en 2π y 4π rad/s: V = jω·Is/(1 + jω)²; la componente de cd no pasa (V = 0)."""
    entradas = {2 * PI: 8 * cmath.exp(1j * math.radians(30)), 4 * PI: 5 * cmath.exp(-1j * math.radians(150))}
    return {w: 1j * w * corriente / (1 + 1j * w) ** 2 for w, corriente in entradas.items()}


def problema_18_60():
    """Fuente is = 10 + 8 cos(2πt + 30°) + 5 cos(4πt − 150°) mA sobre 1 F ∥ (2 Ω en serie con 1 H); v del inductor."""
    fasores = fasores_18_60()
    v1, v2 = fasores[2 * PI], fasores[4 * PI]
    texto = (
        rf'${abs(v1):.4g}\cos(2\pi t - {-math.degrees(cmath.phase(v1)):.2f}^\circ)'
        rf' + {abs(v2):.4g}\cos(4\pi t + {math.degrees(cmath.phase(v2)):.2f}^\circ)$'
    )
    return {
        'V(2π) [mV]': v1,
        'V(4π) [mV]': v2,
        'v(t) [mV]': texto,
        'metodo': 'Divisor de corriente: IL = Is/(1 + jω)² y V = jωIL; cada armónica con su ω (fasores de pico); la '
        'cd da V = 0 porque el inductor es un cortocircuito.',
    }


def problema_18_61():
    """y(t) = (2 + cos ω0t)·x(t)."""
    return {
        'Y(ω)': r'$2X(\omega) + \tfrac{1}{2}\left[X(\omega - \omega_0) + X(\omega + \omega_0)\right]$',
        'metodo': 'Linealidad y propiedad de modulación: cos ω0t·x(t) ⇔ ½[X(ω − ω0) + X(ω + ω0)].',
    }


LATERALES_18_62 = {'superior': (10_000.4e3, 10_003.5e3), 'inferior': (9996.5e3, 9999.6e3)}  # en Hz


def problema_18_62():
    """Voz de 0.4 a 3.5 kHz modulando en AM una portadora de 10 MHz (las bandas, en LATERALES_18_62)."""
    return {
        'lateral superior [kHz]': '10 000.4 a 10 003.5',
        'lateral inferior [kHz]': '9996.5 a 9999.6',
        'metodo': 'Cada componente f de la voz aparece en fc ± f: superior de fc + 0.4 kHz a fc + 3.5 kHz e '
        'inferior de fc − 3.5 kHz a fc − 0.4 kHz.',
    }


def problema_18_63():
    """Estaciones de AM entre 540 y 1600 kHz."""
    return {
        'estaciones': 106,
        'metodo': 'Cada estación ocupa 10 kHz (dos laterales de 5 kHz, la separación de portadoras de la sección '
        '18.7.1): (1600 − 540)/10 = 106.',
        'nota': 'Se supone un ancho de 10 kHz por estación, el del texto del capítulo.',
    }


def problema_18_64():
    """Estaciones de FM entre 88 y 108 MHz, separadas 200 kHz."""
    return {
        'estaciones': 100,
        'metodo': '(108 − 88) MHz / 200 kHz = 100.',
    }


def problema_18_65():
    """Voz con componente máxima de 3.4 kHz."""
    return {
        'tasa de Nyquist [Hz]': 6800.0,
        'metodo': 'fs mínima = 2W = 2·3.4 kHz.',
    }


def problema_18_66():
    """Señal de TV limitada a 4.5 MHz."""
    return {
        'período máximo de muestreo [s]': 1 / 9e6,
        'metodo': 'fs ≥ 2W = 9 MHz, así que Ts ≤ 1/(9 MHz) = 111.1 ns.',
    }


def problema_18_67():
    """g(t) = senc(200πt) = sen(200πt)/(200πt)."""
    return {
        'tasa de Nyquist [Hz]': 200.0,
        'período de Nyquist [s]': 5e-3,
        'metodo': 'senc(Wt) ⇔ (π/W)·[rectángulo |ω| < W]: con W = 200π rad/s la señal llega hasta 100 Hz; fs = 2·100 '
        'Hz y Ts = 1/fs.',
        'nota': 'Con la convención del libro, senc x = (sen x)/x.',
    }


# --- Problemas de mayor extensión ---


def problema_18_68():
    """Tensión v = 50e^(−2|t|) V; porcentaje de la energía en 1 Ω entre 1 y 5 rad/s."""
    fraccion = 2 / PI * (math.atan(2.5) - math.atan(0.5) + 10 / 29 - 2 / 5)
    return {
        'W [J]': 1250.0,
        'porcentaje [%]': 100 * fraccion,
        'metodo': 'V = 200/(4 + ω²); W = 2500 ∫ e^(−4|t|) dt = 1250 J; la banda, (1/π) ∫ 40 000/(4 + ω²)² dω '
        'entre 1 y 5, da la fracción (2/π)[arctan 2.5 − arctan 0.5 + 10/29 − 2/5].',
        'nota': 'La banda incluye las frecuencias negativas simétricas (1 < |ω| < 5), como es habitual con la '
        'energía de una señal real.',
    }


def problema_18_69():
    """F = 20/(4 + jω) a través de un pasabajas ideal de 2 rad/s."""
    return {
        'fracción': 2 / PI * math.atan(0.5),
        'metodo': '|F|² = 400/(16 + ω²); la fracción es ∫ de 0 a 2 sobre ∫ de 0 a ∞ = (¼ arctan ½)/(π/8).',
        'nota': 'El filtro ideal deja pasar 0 < |ω| < 2 rad/s.',
    }

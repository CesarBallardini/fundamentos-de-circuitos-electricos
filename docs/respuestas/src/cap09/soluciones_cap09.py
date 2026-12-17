"""Soluciones de los problemas de fin de capítulo del capítulo 9, «Senoides y fasores».

Cada función problema_9_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, «a–b» un elemento entre los nodos a y b, y una fuente de corriente «0→a» inyecta su corriente en a.

Convención de fasores: valor pico y referencia coseno, x(t) = Re{X·e^(jωt)} = |X| cos(ωt + ∠X). Los fasores son
números complejos de Python; la página de respuestas los imprime en forma polar. Las funciones del tiempo van además
como texto KaTeX entre signos de dólar, generado por la clase Senoide, cuyo valor numérico usan las pruebas.
"""

import cmath
import math

import numpy as np

TITULO = 'Senoides y fasores'
ARCHIVO = 'cap09-senoides-y-fasores'
SECCIONES = {
    '9.2': range(1, 7),
    '9.3': range(7, 28),
    '9.4': range(28, 35),
    '9.5': range(35, 56),
    '9.7': range(56, 74),
    '9.8': range(74, 86),
    'Mayor extensión': range(86, 94),
}
PROBLEMAS = range(1, 94)


# --- Herramientas ---


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def grados(z):
    """Ángulo de un complejo, en grados, en (−180°, 180°]."""
    angulo = math.degrees(cmath.phase(complex(z)))
    return 180.0 if angulo <= -180.0 + 1e-9 else angulo


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1.0 / sum(1.0 / z for z in impedancias)


def zl(inductancia, omega):
    """Impedancia de un inductor: jωL."""
    return 1j * omega * inductancia


def zc(capacitancia, omega):
    """Impedancia de un capacitor: 1/(jωC)."""
    return 1.0 / (1j * omega * capacitancia)


def _numero(x):
    """Número con 4 cifras significativas, apto para KaTeX (potencias de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def _rectangular(z):
    """Texto de un complejo en forma rectangular, con 4 cifras: «−0.2 + j4.6»."""
    z = complex(z)
    real = _numero(z.real)
    signo = '-' if z.imag < 0 else '+'
    return f'{real} {signo} j{_numero(abs(z.imag))}'.replace('-', '−')


class Senoide:
    """Señal senoidal x(t) = constante + Re{fasor·e^(jωt)}; omega=None deja la pulsación como ω genérica."""

    def __init__(self, fasor, omega=None, constante=0.0):
        """Fasor (complejo, valor pico, referencia coseno), pulsación [rad/s] y término constante opcional."""
        self.fasor = complex(fasor)
        self.omega = omega
        self.constante = float(constante)

    @property
    def amplitud(self):
        """Valor pico."""
        return abs(self.fasor)

    @property
    def fase(self):
        """Ángulo de fase en grados, en (−180°, 180°], respecto del coseno."""
        return grados(self.fasor)

    def __call__(self, t, omega=1.0):
        """Valor en t; si la pulsación es genérica se usa la omega dada."""
        w = self.omega if self.omega is not None else omega
        return self.constante + np.real(self.fasor * np.exp(1j * w * np.asarray(t, dtype=float)))

    def _argumento(self, fase):
        """El argumento «30t + 10°» en KaTeX."""
        if self.omega is None:
            variable = r'\omega t'
        elif self.omega == 1:
            variable = 't'
        elif self.omega >= 1e4 and math.log10(self.omega).is_integer():
            variable = f'10^{{{int(math.log10(self.omega))}}}t'
        else:
            variable = f'{_numero(self.omega)}t'
        fase = round(fase, 10)
        if abs(fase) < 1e-9:
            return variable
        return f'{variable} {"-" if fase < 0 else "+"} {_numero(abs(fase))}^\\circ'

    def latex(self, seno=False):
        r"""La expresión en KaTeX, sin los signos de dólar: «50\cos(30t + 10^\circ)»; seno=True la da en seno."""
        if seno:
            fase = (self.fase + 90.0 + 180.0) % 360.0 - 180.0
            funcion = r'\sin'
        else:
            fase = self.fase
            funcion = r'\cos'
        amplitud = '' if _numero(self.amplitud) == '1' else _numero(self.amplitud)
        termino = f'{amplitud}{funcion}({self._argumento(fase)})'
        if self.constante:
            return f'{_numero(self.constante)} + {termino}'
        return termino

    def texto(self, seno=False):
        """La expresión entre signos de dólar, para la página."""
        return f'${self.latex(seno)}$'


def _desfase(x1, x2):
    """Ángulo en grados, en (−180°, 180°], en que la senoide de fasor x1 adelanta a la de fasor x2."""
    return grados(x1 / x2)


def _adelanto(nombre1, x1, nombre2, x2):
    """Claves estándar de un adelanto o atraso: quién se adelanta y en cuántos grados."""
    angulo = _desfase(x1, x2)
    if abs(angulo) < 1e-9:
        return {'relación': f'{nombre1} y {nombre2} en fase', 'desfase [°]': 0.0}
    if abs(abs(angulo) - 180.0) < 1e-9:
        return {'relación': f'{nombre1} y {nombre2} en oposición', 'desfase [°]': 180.0}
    if angulo > 0:
        return {'relación': f'{nombre1} se adelanta a {nombre2}', 'desfase [°]': angulo}
    return {'relación': f'{nombre1} se atrasa de {nombre2}', 'desfase [°]': -angulo}


def senoides(n):
    """Las senoides calculadas en el problema 9.n, {clave: Senoide}, para las pruebas."""
    return globals().get(f'_senoides_9_{n}', dict)()


def _nodal(ramas, inyecciones, referencia='0'):
    """Tensiones de nodo (dict) de una red de impedancias con fuentes de corriente.

    ramas: [(nodo1, nodo2, Z)]; inyecciones: {nodo: corriente que entra al nodo}.
    """
    nodos = sorted({n for a, b, _ in ramas for n in (a, b)} - {referencia})
    indice = {n: k for k, n in enumerate(nodos)}
    y = np.zeros((len(nodos), len(nodos)), dtype=complex)
    for a, b, z in ramas:
        for n in (a, b):
            if n != referencia:
                y[indice[n], indice[n]] += 1.0 / z
        if referencia not in (a, b):
            y[indice[a], indice[b]] -= 1.0 / z
            y[indice[b], indice[a]] -= 1.0 / z
    i = np.zeros(len(nodos), dtype=complex)
    for n, valor in inyecciones.items():
        i[indice[n]] += valor
    v = np.linalg.solve(y, i)
    return {n: complex(v[indice[n]]) for n in nodos} | {referencia: 0j}


def _entrada(ramas, a, b):
    """Impedancia vista entre los nodos a y b de una red de impedancias (inyecta 1 A en a, b de referencia)."""
    return _nodal(ramas, {a: 1.0}, referencia=b)[a]


# --- Sección 9.2: senoides ---


def problema_9_1():
    """Tensión v(t) = 50 cos(30t + 10°) V: amplitud, período, frecuencia y valor en t = 10 ms."""
    omega = 30.0
    v = Senoide(fasor(50, 10), omega)
    return {
        'a) Vm [V]': v.amplitud,
        'b) T [s]': 2 * math.pi / omega,
        'c) f [Hz]': omega / (2 * math.pi),
        'd) v(10 ms) [V]': float(v(10e-3)),
        'metodo': 'T = 2π/ω, f = 1/T; en t = 10 ms el argumento es 0.3 rad + 10° = 27.19°.',
    }


def problema_9_2():
    """Corriente is = 8 cos(500πt − 25°) A: amplitud, pulsación, frecuencia y valor en t = 2 ms."""
    omega = 500 * math.pi
    i = Senoide(fasor(8, -25), omega)
    return {
        'a) Im [A]': i.amplitud,
        'b) ω [rad/s]': omega,
        'c) f [Hz]': omega / (2 * math.pi),
        'd) is(2 ms) [A]': float(i(2e-3)),
        'metodo': 'f = ω/2π; en t = 2 ms el argumento es π rad − 25° = 155°.',
    }


def _senoides_9_3():
    return {
        'a': Senoide(fasor(4, -30 - 90)),
        'b': Senoide(fasor(-2, -90), 6),
        'c': Senoide(fasor(-10, 20 - 90)),
    }


def problema_9_3():
    """Pasar a coseno: 4 sen(ωt − 30°), −2 sen 6t y −10 sen(ωt + 20°).

    Planteo: sen x = cos(x − 90°) y −cos x = cos(x ± 180°).
    """
    s = _senoides_9_3()
    return {
        'a) f(t)': s['a'].texto(),
        'b) f(t)': s['b'].texto(),
        'c) f(t)': s['c'].texto(),
        'metodo': 'sen x = cos(x − 90°); un signo menos suma o resta 180° a la fase.',
    }


def _senoides_9_4():
    return {'a': Senoide(fasor(8, 15), 7), 'b': Senoide(fasor(-10, -85 - 90), 3)}


def problema_9_4():
    """a) 8 cos(7t + 15°) en forma de seno; b) −10 sen(3t − 85°) en forma de coseno."""
    s = _senoides_9_4()
    return {
        'a) v [V]': s['a'].texto(seno=True),
        'b) i [A]': s['b'].texto(),
        'metodo': 'cos x = sen(x + 90°); −sen x = cos(x + 90°).',
    }


def _senoides_9_5():
    return {'v1': Senoide(fasor(20, 60 - 90)), 'v2': Senoide(fasor(60, -10))}


def problema_9_5():
    """v1 = 20 sen(ωt + 60°) y v2 = 60 cos(ωt − 10°): desfase y cuál se atrasa."""
    s = _senoides_9_5()
    return {
        'v1 [V]': s['v1'].texto(),
        **_adelanto('v1', s['v1'].fasor, 'v2', s['v2'].fasor),
        'metodo': 'Se expresa v1 en coseno (60° − 90° = −30°) y se restan las fases.',
    }


def _senoides_9_6():
    x = 13 - 5j  # 13 cos 2t + 5 sen 2t
    return {
        'a v': Senoide(fasor(10, -60), 4),
        'a i': Senoide(fasor(4, 50 - 90), 4),
        'b v1': Senoide(fasor(4, 10), 377),
        'b v2': Senoide(-20, 377),
        'c x': Senoide(x, 2),
        'c y': Senoide(fasor(15, -11.8), 2),
    }


def problema_9_6():
    """Pares de senoides: cuál se adelanta y en cuánto.

    a) v = 10 cos(4t − 60°), i = 4 sen(4t + 50°); b) v1 = 4 cos(377t + 10°), v2 = −20 cos 377t;
    c) x = 13 cos 2t + 5 sen 2t, y = 15 cos(2t − 11.8°).
    """
    s = _senoides_9_6()
    a = _adelanto('i', s['a i'].fasor, 'v', s['a v'].fasor)
    b = _adelanto('v2', s['b v2'].fasor, 'v1', s['b v1'].fasor)
    c = _adelanto('y', s['c y'].fasor, 'x', s['c x'].fasor)
    return {
        'a) relación': a['relación'],
        'a) desfase [°]': a['desfase [°]'],
        'b) relación': b['relación'],
        'b) desfase [°]': b['desfase [°]'],
        'c) x(t)': s['c x'].texto(),
        'c) relación': c['relación'],
        'c) desfase [°]': c['desfase [°]'],
        'metodo': 'Todas en coseno con amplitud positiva; el desfase es la diferencia de fases en (−180°, 180°].',
        'nota': 'En b) −20 cos 377t = 20 cos(377t + 180°); se informa el desfase menor que 180°, '
        'así que v2 adelanta 170° (lo mismo que atrasarse 190°).',
    }


# --- Sección 9.3: fasores ---


def problema_9_7():
    """Demostrar que f(φ) = cos φ + j sen φ es igual a e^(jφ).

    Planteo: f(0) = 1 y f'(φ) = −sen φ + j cos φ = j f(φ); la única solución de f' = jf con f(0) = 1 es e^(jφ).
    También se puede ver con las series de Taylor de cos, sen y exp.
    """
    return {
        'f(φ)': r'$e^{j\phi}$',
        'metodo': 'f(0) = 1 y df/dφ = j·f, la ecuación de e^(jφ); se confirma numéricamente con la serie de Taylor.',
    }


def problema_9_8():
    """Complejos en forma rectangular.

    a) 15∠45°/(3 − j4) + j2; b) 8∠−20°/[(2 + j)(3 − j4)] + 10/(−5 + j12); c) 10 + (8∠50°)(5 − j12).
    """
    a = fasor(15, 45) / (3 - 4j) + 2j
    b = fasor(8, -20) / ((2 + 1j) * (3 - 4j)) + 10 / (-5 + 12j)
    c = 10 + fasor(8, 50) * (5 - 12j)
    return {
        'a) z': _rectangular(a),
        'b) z': _rectangular(b),
        'c) z': _rectangular(c),
        'metodo': 'Polar a rectangular con cos y sen; producto y cociente en polar, suma en rectangular.',
    }


def problema_9_9():
    """Complejos en forma polar: a) 5∠30°·(6 − j8 + 3∠60°/(2 + j)); b) (10∠60°)(35∠−50°)/[(2 + j6) − (5 + j)]."""
    return {
        'a) z': fasor(5, 30) * (6 - 8j + fasor(3, 60) / (2 + 1j)),
        'b) z': fasor(10, 60) * fasor(35, -50) / ((2 + 6j) - (5 + 1j)),
        'metodo': 'Sumas en rectangular; productos y cocientes multiplicando módulos y sumando ángulos.',
    }


def problema_9_10():
    """z1 = 6 − j8, z2 = 10∠−30°, z3 = 8e^(−j120°): a) z1 + z2 + z3; b) z1·z2/z3."""
    z1, z2, z3 = 6 - 8j, fasor(10, -30), fasor(8, -120)
    return {
        'a) z': z1 + z2 + z3,
        'b) z': z1 * z2 / z3,
        'metodo': 'Suma en forma rectangular; producto y cociente en forma polar.',
    }


def _senoides_9_11():
    return {
        'a': Senoide(fasor(21, -15), 4),
        'b': Senoide(fasor(-8, 70 - 90), 10),
        'c': Senoide(fasor(120, -50 - 90), 10),
        'd': Senoide(fasor(-60, 10), 30),
    }


def problema_9_11():
    """Fasores de 21 cos(4t − 15°) V, −8 sen(10t + 70°) mA, 120 sen(10t − 50°) V y −60 cos(30t + 10°) mA."""
    s = _senoides_9_11()
    return {
        'a) V [V]': s['a'].fasor,
        'b) I [mA]': s['b'].fasor,
        'c) V [V]': s['c'].fasor,
        'd) I [mA]': s['d'].fasor,
        'metodo': 'Cada señal en la forma Am cos(ωt + φ) con Am > 0; el fasor es Am∠φ.',
    }


def problema_9_12():
    """X = 8∠40°, Y = 10∠−30°: a) (X + Y)X*; b) (X − Y)*; c) (X + Y)/X, en forma polar."""
    x, y = fasor(8, 40), fasor(10, -30)
    return {
        'a) z': (x + y) * x.conjugate(),
        'b) z': (x - y).conjugate(),
        'c) z': (x + y) / x,
        'metodo': 'Suma y resta en rectangular; el conjugado cambia el signo del ángulo.',
    }


def problema_9_13():
    """Tres evaluaciones con complejos.

    a) (2 + j3)/(1 − j6) + (7 − j8)/(−5 + j11); b) (5∠10°)(10∠−40°)/[(4∠−80°)(−6∠50°)];
    c) determinante 2×2 de [[2 + j3, −j2], [−j2, 8 − j5]].
    """
    return {
        'a) z': (2 + 3j) / (1 - 6j) + (7 - 8j) / (-5 + 11j),
        'b) z': fasor(5, 10) * fasor(10, -40) / (fasor(4, -80) * fasor(-6, 50)),
        'c) z': (2 + 3j) * (8 - 5j) - (-2j) * (-2j),
        'metodo': 'Álgebra de complejos; el determinante 2×2 es ad − bc.',
        'nota': 'En b) −6∠50° es 6∠−130°: el signo menos suma 180° al ángulo.',
    }


def problema_9_14():
    """Tres expresiones con complejos para simplificar.

    a) [(5 − j6) − (2 + j8)]/[(−3 + j4)(5 − j) + (4 − j6)];
    b) (240∠75° + 160∠−30°)(60 − j80)/[(67 + j84)(20∠32°)]; c) [(10 + j20)/(3 + j4)]²·√[(10 + j5)(16 − j20)].
    """
    return {
        'a) z': ((5 - 6j) - (2 + 8j)) / ((-3 + 4j) * (5 - 1j) + (4 - 6j)),
        'b) z': (fasor(240, 75) + fasor(160, -30)) * (60 - 80j) / ((67 + 84j) * fasor(20, 32)),
        'c) z': ((10 + 20j) / (3 + 4j)) ** 2 * cmath.sqrt((10 + 5j) * (16 - 20j)),
        'metodo': 'Álgebra de complejos en rectangular y polar.',
        'nota': 'En c) se toma la raíz principal (la de ángulo en (−90°, 90°]); la otra raíz cambia el signo.',
    }


def problema_9_15():
    """Determinantes de matrices complejas.

    a) [[10 + j6, 2 − j3], [−5, −1 + j]]; b) [[20∠−30°, −4∠−10°], [16∠0°, 3∠45°]];
    c) [[1 − j, −j, 0], [j, 1, −j], [1, j, 1 + j]].
    """
    a = (10 + 6j) * (-1 + 1j) - (2 - 3j) * (-5)
    b = fasor(20, -30) * fasor(3, 45) - (-fasor(4, -10)) * fasor(16, 0)
    c = (1 - 1j) * (1 * (1 + 1j) - (-1j) * 1j) - (-1j) * (1j * (1 + 1j) - (-1j) * 1) + 0
    return {
        'a) z': a,
        'b) z': b,
        'c) z': c,
        'metodo': 'Determinante 2×2 como ad − bc; el 3×3 por cofactores de la primera fila.',
    }


def _senoides_9_16():
    return {
        'a': Senoide(fasor(-10, 75), 4),
        'b': Senoide(fasor(5, -10 - 90), 20),
        'c': Senoide(4 - 3j, 2),
    }


def problema_9_16():
    """Fasores de −10 cos(4t + 75°), 5 sen(20t − 10°) y 4 cos 2t + 3 sen 2t."""
    s = _senoides_9_16()
    return {
        'a) fasor': s['a'].fasor,
        'b) fasor': s['b'].fasor,
        'c) fasor': s['c'].fasor,
        'metodo': 'Coseno con amplitud positiva; en c) 4 cos 2t ↔ 4 y 3 sen 2t ↔ −j3, y se suman.',
    }


def _senoides_9_17():
    return {'v': Senoide(fasor(10, -60) + fasor(12, 30), 50)}


def problema_9_17():
    """v1 = 10 cos(50t − π/3) V y v2 = 12 cos(50t + 30°) V en serie: v = v1 + v2."""
    v = _senoides_9_17()['v']
    return {
        'V [V]': v.fasor,
        'v(t) [V]': v.texto(),
        'metodo': 'Suma de fasores 10∠−60° + 12∠30° (están en cuadratura).',
    }


def _senoides_9_18():
    return {
        'a': Senoide(fasor(60, 15), 1),
        'b': Senoide(6 + 8j, 40),
        'c': Senoide(fasor(2.8, -60), 377),
        'd': Senoide(-0.5 - 1.2j, 1e3),
    }


def problema_9_18():
    """Senoides de cuatro fasores dados con su pulsación.

    V1 = 60∠15° V (ω = 1), V2 = 6 + j8 V (ω = 40), I1 = 2.8e^(−jπ/3) A (ω = 377), I2 = −0.5 − j1.2 A (ω = 1000).
    """
    s = _senoides_9_18()
    return {
        'a) v1(t) [V]': s['a'].texto(),
        'b) v2(t) [V]': s['b'].texto(),
        'c) i1(t) [A]': s['c'].texto(),
        'd) i2(t) [A]': s['d'].texto(),
        'metodo': 'Cada fasor en forma polar Am∠φ da Am cos(ωt + φ).',
    }


def _senoides_9_19():
    return {
        'a': Senoide(fasor(3, 10) - fasor(5, -30), 20),
        'b': Senoide(fasor(40, -90) + fasor(30, -45), 50),
        'c': Senoide(fasor(20, -90) + fasor(10, 60) - fasor(5, -20 - 90), 400),
    }


def problema_9_19():
    """Sumas de senoides de igual frecuencia por fasores.

    a) 3 cos(20t + 10°) − 5 cos(20t − 30°); b) 40 sen 50t + 30 cos(50t − 45°);
    c) 20 sen 400t + 10 cos(400t + 60°) − 5 sen(400t − 20°).
    """
    s = _senoides_9_19()
    return {
        'a) f(t)': s['a'].texto(),
        'b) f(t)': s['b'].texto(),
        'c) f(t)': s['c'].texto(),
        'metodo': 'Cada término a fasor (sen x = cos(x − 90°)), suma de complejos y vuelta al tiempo.',
    }


def problema_9_20():
    """Red lineal con corriente de entrada 4 cos(ωt + 20°) A y tensión de salida 10 cos(ωt + 110°) V."""
    return {
        'Z [Ω]': fasor(10, 110) / fasor(4, 20),
        'metodo': 'Z = V/I = 10∠110°/4∠20°: una reactancia inductiva pura, j2.5 Ω.',
    }


def _senoides_9_21():
    fasor_c = (10 - 50j) / (1j * 40)  # la integral de 10 cos 40t + 50 sen 40t, sin la constante
    return {
        'a': Senoide(fasor(5, 15) - fasor(4, -30 - 90), 2),
        'b': Senoide(fasor(8, -90) + fasor(4, 50), 1),
        'c': Senoide(fasor_c, 40, constante=-fasor_c.real),
    }


def problema_9_21():
    """Dos sumas de senoides y una integral definida.

    a) 5 cos(2t + 15°) − 4 sen(2t − 30°); b) 8 sen t + 4 cos(t + 50°); c) la integral de 0 a t de
    10 cos 40t + 50 sen 40t.
    """
    s = _senoides_9_21()
    return {
        'a) f(t)': s['a'].texto(),
        'b) g(t)': s['b'].texto(),
        'c) h(t)': s['c'].texto(),
        'metodo': 'Suma de fasores; integrar es dividir el fasor por jω.',
        'nota': 'En c) la integral parte de 0, así que se suma la constante que anula h(0): '
        'h(t) = 1.25 − 1.25 cos 40t + 0.25 sen 40t.',
    }


def _senoides_9_22():
    omega = 5.0
    v = fasor(20, -30)
    return {'y': Senoide(v * (10 + 4j * omega - 2 / (1j * omega)), omega)}


def problema_9_22():
    """v(t) = 20 cos(5t − 30°) V; hallar 10v + 4 dv/dt − 2∫v dt (integral nula en −∞)."""
    y = _senoides_9_22()['y']
    return {
        'fasor [V]': y.fasor,
        'resultado [V]': y.texto(),
        'metodo': 'Derivar es multiplicar por jω y la integral es dividir por jω: V(10 + j20 + j0.4).',
    }


def _senoides_9_23():
    return {
        'a': Senoide(fasor(50, 30) + fasor(30, -90)),
        'b': Senoide(fasor(15, 45) - fasor(10, 45 - 90)),
    }


def problema_9_23():
    """a) 50 cos(ωt + 30°) + 30 cos(ωt − 90°) V; b) 15 cos(ωt + 45°) − 10 sen(ωt + 45°) A."""
    s = _senoides_9_23()
    return {
        'a) v [V]': s['a'].texto(),
        'b) i [A]': s['b'].texto(),
        'metodo': 'Suma de fasores; sen(ωt + 45°) tiene fasor 1∠−45°.',
    }


def _senoides_9_24():
    return {
        'a': Senoide(10 / (1 + 1 / 1j), 1),
        'b': Senoide(fasor(20, 10 - 90) / (1j * 4 + 5 + 4 / (1j * 4)), 4),
    }


def problema_9_24():
    """a) v + ∫v dt = 10 cos t; b) dv/dt + 5v + 4∫v dt = 20 sen(4t + 10°)."""
    s = _senoides_9_24()
    return {
        'a) v(t) [V]': s['a'].texto(),
        'b) v(t) [V]': s['b'].texto(),
        'metodo': 'Con fasores la ecuación queda V(jω + 5 + 4/jω) = fuente; se despeja V.',
        'nota': 'Se busca la respuesta de estado estable (sin la parte transitoria ni constantes de integración).',
    }


def _senoides_9_25():
    return {
        'a': Senoide(fasor(4, -45) / (2 * 2j + 3), 2),
        'b': Senoide(fasor(5, 22) / (10 / 5j + 5j + 6), 5),
    }


def problema_9_25():
    """a) 2 di/dt + 3i = 4 cos(2t − 45°); b) 10∫i dt + di/dt + 6i = 5 cos(5t + 22°)."""
    s = _senoides_9_25()
    return {
        'a) i(t) [A]': s['a'].texto(),
        'b) i(t) [A]': s['b'].texto(),
        'metodo': 'I = fuente/(coeficientes con d/dt → jω y ∫ → 1/jω).',
        'nota': 'Respuesta de estado estable.',
    }


def _senoides_9_26():
    return {'i': Senoide(1 / (2j + 2 + 1 / 2j), 2)}


def problema_9_26():
    """Ecuación de lazo RLC: di/dt + 2i + ∫i dt = cos 2t (integral nula en −∞)."""
    i = _senoides_9_26()['i']
    return {
        'I [A]': i.fasor,
        'i(t) [A]': i.texto(),
        'metodo': 'I(j2 + 2 + 1/j2) = 1, es decir I = 1/(2 + j1.5).',
    }


def _senoides_9_27():
    omega = 377.0
    return {'v': Senoide(fasor(110, -10) / (1j * omega + 50 + 100 / (1j * omega)), omega)}


def problema_9_27():
    """Ecuación de nodo RLC en paralelo: dv/dt + 50v + 100∫v dt = 110 cos(377t − 10°)."""
    v = _senoides_9_27()['v']
    return {
        'V [V]': v.fasor,
        'v(t) [V]': v.texto(),
        'metodo': 'V(j377 + 50 + 100/j377) = 110∠−10°.',
    }


# --- Sección 9.4: relaciones fasoriales de elementos de circuitos ---


def _senoides_9_28():
    return {'i': Senoide(110 / 8, 377)}


def problema_9_28():
    """Resistor de 8 Ω conectado a vs = 110 cos 377t V."""
    i = _senoides_9_28()['i']
    return {'i(t) [A]': i.texto(), 'metodo': 'Ley de Ohm: en un resistor la corriente está en fase con la tensión.'}


def _senoides_9_29():
    omega, capacitancia = 1e6, 2e-6
    corriente = fasor(4, 25 - 90)
    return {'v': Senoide(corriente * zc(capacitancia, omega), omega)}


def problema_9_29():
    """Capacitor de 2 µF recorrido por i = 4 sen(10⁶t + 25°) A."""
    v = _senoides_9_29()['v']
    return {
        'V [V]': v.fasor,
        'v(t) [V]': v.texto(),
        'metodo': 'V = I/(jωC) con I = 4∠−65° A y ωC = 2 S: la tensión se atrasa 90° de la corriente.',
    }


def _senoides_9_30():
    omega = 60.0
    v = fasor(100, 20)
    return {'iR': Senoide(v / 40e3, omega), 'iC': Senoide(v / zc(50e-6, omega), omega)}


def problema_9_30():
    """v(t) = 100 cos(60t + 20°) V aplicada a 40 kΩ en paralelo con 50 µF."""
    s = _senoides_9_30()
    return {
        'IR [mA]': s['iR'].fasor * 1e3,
        'iR(t) [mA]': Senoide(s['iR'].fasor * 1e3, s['iR'].omega).texto(),
        'IC [A]': s['iC'].fasor,
        'iC(t) [A]': s['iC'].texto(),
        'metodo': 'Cada rama ve toda la tensión: IR = V/R e IC = jωC·V.',
    }


def _senoides_9_31():
    omega = 2.0
    z = 80 + zl(240e-3, omega) + zc(5e-3, omega)
    return {'i': Senoide(10 / z, omega)}


def problema_9_31():
    """RLC serie con R = 80 Ω, L = 240 mH y C = 5 mF, alimentado con v = 10 cos 2t V."""
    i = _senoides_9_31()['i']
    return {
        'Z [Ω]': 80 + zl(240e-3, 2) + zc(5e-3, 2),
        'I [A]': i.fasor,
        'i(t) [A]': i.texto(),
        'metodo': 'Z = R + jωL + 1/(jωC) = 80 + j0.48 − j100 Ω; I = V/Z.',
    }


def problema_9_32():
    """Fuente de 100∠0° V conectada a una carga de 5 + j4 Ω."""
    return {'IL [A]': 100 / (5 + 4j), 'metodo': 'Ley de Ohm fasorial: IL = V/Z.'}


def problema_9_33():
    """RL serie con una fuente de 110 V; el resistor tiene 85 V. Se pide la tensión del inductor."""
    return {
        'VL [V]': math.sqrt(110**2 - 85**2),
        'metodo': 'VR y VL están en cuadratura, así que sus módulos cumplen V² = VR² + VL².',
        'nota': 'Los 110 V y 85 V son módulos (lecturas de voltímetro), así que no se restan: 110 − 85 = 25 V '
        'sería un error.',
    }


def problema_9_34():
    """Fuente 50 cos ωt V, resistor de 2 Ω y la salida vo sobre 5 mF en serie con 20 mH."""
    return {
        'ω [rad/s]': 1 / math.sqrt(20e-3 * 5e-3),
        'metodo': 'vo es la tensión de la rama LC serie: es nula cuando jωL + 1/(jωC) = 0, ω = 1/√(LC).',
    }


# --- Sección 9.5: impedancia y admitancia ---


def _senoides_9_35():
    omega = 200.0
    z = 10 + zc(5e-3, omega) + zl(20e-3, omega)
    return {'i': Senoide(50 / z, omega)}


def problema_9_35():
    """Fuente vs = 50 cos 200t V en serie con 10 Ω, 5 mF y 20 mH."""
    i = _senoides_9_35()['i']
    return {'I [A]': i.fasor, 'i(t) [A]': i.texto(), 'metodo': 'Z = 10 − j1 + j4 Ω; I = Vs/Z.'}


def _senoides_9_36():
    omega = 200.0
    z = 2e3 + par(1e3, zl(0.1, omega) + par(zc(10e-6, omega), 1e3))
    return {'i': Senoide(fasor(60, -10) / z, omega)}


def problema_9_36():
    """Fuente vs = 60 cos(200t − 10°) V; nodos a(+), b, c: a–b 2 kΩ; b–0 1 kΩ; b–c 100 mH; c–0 10 µF y 1 kΩ."""
    i = _senoides_9_36()['i']
    return {
        'I [mA]': i.fasor * 1e3,
        'i(t) [mA]': Senoide(i.fasor * 1e3, i.omega).texto(),
        'metodo': 'Reducción serie-paralelo: Z = 2k + 1k ∥ (j20 + (−j500 ∥ 1k)) Ω; I = Vs/Z.',
    }


def problema_9_37():
    """Admitancia de 4 Ω, j8 Ω y −j10 Ω en paralelo."""
    return {
        'Y [S]': 1 / 4 + 1 / 8j + 1 / -10j,
        'metodo': 'Las admitancias en paralelo se suman: 0.25 − j0.125 + j0.1 S.',
    }


def _senoides_9_38():
    w_a, w_b = 3.0, 4.0
    v_a = fasor(10, 45) * par(4, zc(1 / 6, w_a))
    i_b = 50 / (4 + zc(1 / 12, w_b))
    v_b = 50 * zl(3, w_b) / (8 + zl(3, w_b))
    return {
        'a i': Senoide(v_a / 4, w_a),
        'a v': Senoide(v_a, w_a),
        'b i': Senoide(i_b, w_b),
        'b v': Senoide(v_b, w_b),
    }


def problema_9_38():
    """Dos circuitos con una sola fuente cada uno.

    a) Fuente 10 cos(3t + 45°) A sobre 4 Ω ∥ 1/6 F (i por el resistor, v común);
    b) fuente 50 cos 4t V con dos ramas: 4 Ω + 1/12 F (i) y 8 Ω + 3 H (v en el inductor).
    """
    s = _senoides_9_38()
    return {
        'a) i(t) [A]': s['a i'].texto(),
        'a) v(t) [V]': s['a v'].texto(),
        'b) i(t) [A]': s['b i'].texto(),
        'b) v(t) [V]': s['b v'].texto(),
        'metodo': 'a) V = Is·(4 ∥ −j2) e i = V/4; b) cada rama ve toda la fuente: i = 50/(4 − j3), v por divisor.',
    }


def problema_9_39():
    """12∠0° V; a–b 4 Ω; b–c j20 Ω; c–0 16 Ω; c–0 −j14 + j25 Ω en serie; ω = 10 rad/s."""
    z = 4 + 20j + par(16, -14j + 25j)
    return {'Zeq [Ω]': z, 'I [A]': 12 / z, 'metodo': 'Zeq = 4 + j20 + 16 ∥ j11 Ω; I = V/Zeq.'}


def _senoides_9_40():
    return {w: Senoide(4 / (zl(1, w) + par(2, zc(0.05, w))), w) for w in (1.0, 5.0, 10.0)}


def problema_9_40():
    """Fuente 4 cos ωt V, inductor de 1 H en serie y luego 2 Ω ∥ 0.05 F; io es la corriente de la fuente."""
    s = _senoides_9_40()
    return {
        'a) io(t) [A]': s[1.0].texto(),
        'b) io(t) [A]': s[5.0].texto(),
        'c) io(t) [A]': s[10.0].texto(),
        'metodo': 'Z(ω) = jω + 2 ∥ 1/(j0.05ω) para cada ω; io = 4/Z.',
    }


def _senoides_9_41():
    zb = par(1 + 1j, -1j)
    return {'v': Senoide(10 * zb / (1 + zb), 1.0)}


def problema_9_41():
    """10 cos t V; a–b 1 Ω; b–0 la rama 1 Ω + 1 H; b–0 1 F, cuya tensión es v."""
    v = _senoides_9_41()['v']
    return {'V [V]': v.fasor, 'v(t) [V]': v.texto(), 'metodo': 'Divisor de tensión entre 1 Ω y (1 + j) ∥ (−j) Ω.'}


def _senoides_9_42():
    omega = 200.0
    z_l = zl(0.1, omega)
    return {'vo': Senoide(fasor(60, -90) * z_l / (30 + par(50, zc(50e-6, omega)) + z_l), omega)}


def problema_9_42():
    """60 sen 200t V en serie con 30 Ω, (50 Ω ∥ 50 µF) y 0.1 H; vo en el inductor."""
    vo = _senoides_9_42()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Divisor de tensión con 50 ∥ −j100 Ω y j20 Ω; la fuente es 60∠−90° V.',
    }


def problema_9_43():
    """60∠0° V; a–b 50 Ω (Io); b–0 j80 Ω; b–c 100 Ω; c–0 −j40 Ω."""
    return {'Io [A]': 60 / (50 + par(80j, 100 - 40j)), 'metodo': 'Io = V/[50 + j80 ∥ (100 − j40)].'}


def _senoides_9_44():
    omega = 200.0
    z = 5 + par(4, zl(10e-3, omega), zc(5e-3, omega) + 3)
    return {'i': Senoide(6 / z, omega)}


def problema_9_44():
    """6 cos 200t V; a–b 5 Ω (i); b–0 4 Ω; b–0 10 mH; b–c 5 mF; c–0 3 Ω."""
    i = _senoides_9_44()['i']
    return {'I [A]': i.fasor, 'i(t) [A]': i.texto(), 'metodo': 'Z = 5 + 4 ∥ j2 ∥ (3 − j1) Ω; i = Vs/Z.'}


def problema_9_45():
    """Fuente 5∠0° A (0→a); a–b 2 Ω; b–0 −j2 Ω; b–c j4 Ω; c–0 −j2 Ω y 2 Ω (Io por el de 2 Ω)."""
    z_c = par(-2j, 2)
    i_rama = 5 * -2j / (-2j + 4j + z_c)
    return {
        'Io [A]': i_rama * -2j / (-2j + 2),
        'metodo': 'Dos divisores de corriente; el 2 Ω en serie con la fuente de corriente no influye.',
    }


def _senoides_9_46():
    omega = 10.0
    z_a = par(4, zl(0.2, omega))
    z_b = 3 + zc(0.1, omega)
    return {'io': Senoide(fasor(5, 40) * z_a / (z_a + z_b), omega)}


def problema_9_46():
    """Fuente is = 5 cos(10t + 40°) A (0→a); a–0 4 Ω y 0.2 H; a–b 3 Ω; b–0 0.1 F, con io."""
    io = _senoides_9_46()['io']
    return {
        'Io [A]': io.fasor,
        'io(t) [A]': io.texto(),
        'metodo': 'Divisor de corriente entre 4 ∥ j2 Ω y 3 − j1 Ω.',
    }


def _senoides_9_47():
    omega = 2000.0
    z = 2 + par(zc(50e-6, omega), zl(2e-3, omega) + 20)
    return {'is': Senoide(5 / z, omega)}


def problema_9_47():
    """5 cos 2000t V; a–b 2 Ω (is); b–0 50 µF; b–c 2 mH; c–0 20 Ω."""
    i = _senoides_9_47()['is']
    return {'Is [A]': i.fasor, 'is(t) [A]': i.texto(), 'metodo': 'Z = 2 + (−j10) ∥ (20 + j4) Ω; Is = V/Z.'}


def _senoides_9_48():
    omega = 100.0
    z_rama = 30 + zc(0.5e-3, omega)
    z_p = par(zl(0.2, omega), z_rama)
    v_b = fasor(20, -40 - 90) * z_p / (10 + z_p)
    return {'ix': Senoide(v_b / z_rama, omega)}


def problema_9_48():
    """Fuente vs = 20 sen(100t − 40°) V; a–b 10 Ω; b–0 0.2 H; b–c 30 Ω; c–0 0.5 mF (ix)."""
    ix = _senoides_9_48()['ix']
    return {
        'Ix [A]': ix.fasor,
        'ix(t) [A]': ix.texto(),
        'metodo': 'Divisor de tensión hasta b (j20 ∥ (30 − j20) Ω) y luego Ix = Vb/(30 − j20).',
    }


def _senoides_9_49():
    omega = 200.0
    ix = fasor(0.5, -90)
    v_b = ix * (1 - 1j)
    return {'vs': Senoide(v_b + 2 * (ix + v_b / 2j), omega)}


def problema_9_49():
    """Fuente vs desconocida; a–b 2 Ω; b–0 j2 Ω; b–c 1 Ω (ix = 0.5 sen 200t A); c–0 −j1 Ω."""
    vs = _senoides_9_49()['vs']
    return {
        'Vs [V]': vs.fasor,
        'vs(t) [V]': vs.texto(),
        'metodo': 'Se recorre hacia atrás: Vb = Ix(1 − j), I = Ix + Vb/j2, Vs = Vb + 2I.',
    }


def _senoides_9_50():
    omega = 100.0
    z_c = zc(1e-3, omega)
    return {'vx': Senoide(fasor(5, 40) * z_c / (z_c + zl(0.1, omega) + 20) * 20, omega)}


def problema_9_50():
    """Fuente is = 5 cos(100t + 40°) A (0→a); a–0 1 mF; a–b 0.1 H; b–0 20 Ω, con vx (+ arriba)."""
    vx = _senoides_9_50()['vx']
    return {
        'Vx [V]': vx.fasor,
        'vx(t) [V]': vx.texto(),
        'metodo': 'Divisor de corriente entre −j10 Ω y j10 + 20 Ω; vx = 20·I.',
        'nota': 'La «ñ» impresa debajo de vx en la figura es el signo menos de su polaridad (+ arriba).',
    }


def _senoides_9_51():
    omega = 2.0
    i_rama = 10 / 2
    v_a = i_rama * (2 + zl(0.5, omega) + zc(0.1, omega))
    return {'is': Senoide(v_a / 1 + i_rama, omega)}


def problema_9_51():
    """Fuente is (0→a) desconocida; a–0 1 Ω; a–b 0.1 F; b–c 0.5 H; c–0 2 Ω con vo = 10 cos 2t V."""
    i = _senoides_9_51()['is']
    return {
        'Is [A]': i.fasor,
        'is(t) [A]': i.texto(),
        'metodo': 'La rama de salida lleva 5 A; Va = 5(2 + j1 − j5) V; Is = Va/1 + 5.',
    }


def problema_9_52():
    """Is (0→a); a–0 10 Ω; a–b −j5 Ω; b–0 5 Ω y j5 Ω, con Vo = 8∠30° V en b."""
    vo = fasor(8, 30)
    i_b = vo * (1 / 5 + 1 / 5j)
    v_a = vo + i_b * -5j
    return {'Is [A]': v_a / 10 + i_b, 'metodo': 'Corriente de la rama b desde Vo, Va = Vo − j5·Ib y LCK en a.'}


def problema_9_53():
    """60∠−30° V; a–b 2 Ω (Io); b–c −j2 Ω; c–d j6 Ω; b–d 4 Ω; c–0 8 Ω; d–0 10 Ω."""
    vs = fasor(60, -30)
    ramas = [('b', '0', 2), ('b', 'c', -2j), ('c', 'd', 6j), ('b', 'd', 4), ('c', '0', 8), ('d', '0', 10)]
    v = _nodal(ramas, {'b': vs / 2})
    return {
        'Io [A]': (vs - v['b']) / 2,
        'metodo': 'Análisis nodal con la fuente y su 2 Ω pasados a equivalente de Norton.',
    }


def problema_9_54():
    """a–0 2 Ω; a–b −j2 Ω; b–0 j4 Ω; Vs entre b(+) y c; c–0 j2 Ω; c–d −j1 Ω; d–0 1 Ω con Io = 2∠0° A."""
    io = 2.0
    v_c = io * (1 - 1j)
    i_fuente = v_c / 2j + io  # la que sale de b, atraviesa la fuente y llega a c
    v_b = -i_fuente / (1 / (2 - 2j) + 1 / 4j)
    return {
        'Vs [V]': v_b - v_c,
        'metodo': 'Desde la carga hacia la fuente: Vc = Io(1 − j1), LCK en c, y en b la corriente de la fuente '
        'vuelve por (2 − j2) ∥ j4.',
    }


def problema_9_55():
    """20∠−90° V; a–b 12 Ω; b–0 −j4 Ω; b–c Z desconocida; c–0 j8 Ω con Vo = 4∠0° V. Hallar Z."""
    vo = 4.0
    i_z = vo / 8j
    v_b = (fasor(20, -90) / 12 - i_z) / (1 / 12 + 1 / -4j)
    return {'Z [Ω]': (v_b - vo) / i_z, 'metodo': 'IZ = Vo/j8; LCK en b da Vb; Z = (Vb − Vo)/IZ.'}


# --- Sección 9.7: combinaciones de impedancias ---

RAMAS_9_63 = [
    ('t', 'a', 8 - 12j),
    ('a', 'b', -16j),
    ('a', 'm', 20),
    ('b', 'n', 10),
    ('m', 'n', 10),
    ('m', 'g', 15j),
    ('n', 'p', 10),
    ('g', 'p', -16j),
]
RAMAS_9_70 = [('x', 'm', 10 + 15j), ('m', 'g', 2), ('x', 'n', -10j), ('m', 'n', 5), ('n', 'g', 8 - 5j)]
RAMAS_9_71 = [('r', 'l', 4j), ('l', '0', 1), ('l', 'm', -1j), ('m', '0', 2j), ('m', 'r', 2), ('r', '0', -2j)]
RAMAS_9_72 = [
    ('a', 't', 6j),
    ('t', 'u', -9j),
    ('a', 'p', 6j),
    ('t', 'p', 6j),
    ('t', 'q', -9j),
    ('u', 'q', -9j),
    ('p', 'q', 20),
    ('p', 'b', 20),
    ('q', 'b', 10),
]
RAMAS_9_73 = [
    ('a', 'd', -4j),
    ('a', 'b', 6j),
    ('a', 'x', 2),
    ('x', 'b', 8j),
    ('x', 'y', -6j),
    ('y', 'b', 8j),
    ('y', 'd', 4),
    ('d', 'b', 12j),
]


def problema_9_56():
    """A 377 rad/s: 12 Ω y 50 µF en serie con el paralelo de 60 mH y 40 Ω."""
    omega = 377.0
    return {
        'Zen [Ω]': 12 + zc(50e-6, omega) + par(zl(60e-3, omega), 40),
        'metodo': 'Z = 12 − j53.05 + (j22.62 ∥ 40) Ω.',
    }


def problema_9_57():
    """A 1 rad/s: 1 Ω en serie con el paralelo de 2 H y la rama 2 Ω + 1 F."""
    return {'Yen [S]': 1 / (1 + par(2j, 2 - 1j)), 'metodo': 'Zen = 1 + j2 ∥ (2 − j1) Ω; Yen = 1/Zen.'}


def problema_9_58():
    """A 10 krad/s: rama 400 Ω + 2 µF en paralelo con la rama 100 mH + 1 kΩ."""
    omega = 1e4
    return {
        'Zeq [Ω]': par(400 + zc(2e-6, omega), zl(0.1, omega) + 1e3),
        'metodo': 'Paralelo de 400 − j50 Ω y 1000 + j1000 Ω.',
    }


def problema_9_59():
    """A 10 rad/s: 0.5 H en paralelo con la rama 1/4 F + 5 Ω."""
    omega = 10.0
    return {'Zen [Ω]': par(zl(0.5, omega), zc(0.25, omega) + 5), 'metodo': 'Paralelo de j5 Ω y 5 − j0.4 Ω.'}


def problema_9_60():
    """25 Ω y j15 Ω en serie con el paralelo de (−j50 Ω + 20 Ω) y (30 Ω + j10 Ω)."""
    return {
        'Zen [Ω]': 25 + 15j + par(20 - 50j, 30 + 10j),
        'metodo': 'Reducción serie-paralelo.',
        'nota': 'La impedancia del capacitor aparece impresa como «ñj50 Ω»; la «ñ» es un signo menos mal '
        'convertido, así que vale −j50 Ω.',
    }


def problema_9_61():
    """Cuatro impedancias, 1 − j, 1 + j3, 1 + j2 y j5 Ω, que van del nodo central al marco exterior."""
    return {
        'Zeq [Ω]': par(1 - 1j, 1 + 3j, 1 + 2j, 5j),
        'metodo': 'Suma de las cuatro admitancias.',
        'nota': 'El terminal superior llega al marco exterior, que es un solo nodo: rodea la figura y toca el '
        'extremo externo de cada impedancia; el terminal inferior llega, por la diagonal, al nodo central. '
        'Las cuatro impedancias quedan en paralelo entre los terminales.',
    }


def problema_9_62():
    """A 10 krad/s, serie: 50 Ω (tensión v), 2 mH, fuente dependiente 2v (la corriente entra por su +) y 1 µF."""
    omega = 1e4
    return {
        'Zen [Ω]': 50 + zl(2e-3, omega) + 2 * 50 + zc(1e-6, omega),
        'metodo': 'Con una corriente de prueba I: v = 50I y V = I(50 + j20 − j100) + 2v, así que Zen = 150 − j80 Ω.',
    }


def problema_9_63():
    """8 Ω y −j12 Ω hasta el nodo a de un puente: a–b −j16; a–m 20; b–n 10; m–n 10; m–g j15; n–p 10; g–p −j16."""
    return {
        'ZT [Ω]': _entrada(RAMAS_9_63, 't', 'g'),
        'metodo': 'Análisis nodal con 1 A inyectado en el terminal: ZT es la tensión resultante.',
        'nota': 'El 10 Ω inferior y el −j16 Ω inferior forman una rama serie de n a g.',
    }


def problema_9_64():
    """30∠90° V; a–b 4 Ω (I); b–0 −j10 Ω; b–c 6 Ω; c–0 j8 Ω."""
    zt = 4 + par(-10j, 6 + 8j)
    return {'ZT [Ω]': zt, 'I [A]': fasor(30, 90) / zt, 'metodo': 'ZT = 4 + (−j10) ∥ (6 + j8) Ω; I = V/ZT.'}


def problema_9_65():
    """120∠10° V; 2 Ω en serie con el paralelo de (4 − j6) Ω y (3 + j4) Ω."""
    zt = 2 + par(4 - 6j, 3 + 4j)
    return {'ZT [Ω]': zt, 'I [A]': fasor(120, 10) / zt, 'metodo': 'ZT = 2 + (4 − j6) ∥ (3 + j4) Ω; I = V/ZT.'}


def problema_9_66():
    """60∠90° V alimenta dos ramas: 20 Ω arriba y −j5 Ω abajo (nodo a); j10 Ω arriba y 40 Ω abajo (nodo b)."""
    vs = fasor(60, 90)
    v_a = vs * -5j / (20 - 5j)
    v_b = vs * 40 / (40 + 10j)
    return {
        'ZT [Ω]': par(20 - 5j, 40 + 10j),
        'Vab [V]': v_a - v_b,
        'metodo': 'Dos divisores de tensión; Vab = Va − Vb.',
    }


def problema_9_67():
    """Admitancias de entrada de dos redes a 1 krad/s.

    a) 60 Ω en serie con 20 mH ∥ (60 Ω + 12.5 µF); b) 20 µF en serie con 30 Ω ∥ 60 Ω ∥ (40 Ω + 10 mH).
    """
    omega = 1e3
    za = 60 + par(zl(20e-3, omega), 60 + zc(12.5e-6, omega))
    zb = zc(20e-6, omega) + par(30, 60, 40 + zl(10e-3, omega))
    return {
        'a) Yen [S]': 1 / za,
        'b) Yen [S]': 1 / zb,
        'metodo': 'a) 60 + j20 ∥ (60 − j80) Ω; b) −j50 + 30 ∥ 60 ∥ (40 + j10) Ω; Y = 1/Z.',
        'nota': 'En b) el 60 Ω diagonal va del nodo del 30 Ω a la esquina inferior derecha, que es el nodo de '
        'referencia: queda en paralelo con el 30 Ω.',
    }


def problema_9_68():
    """Tres ramas en paralelo: 5 Ω − j2 Ω, 3 Ω + j1 Ω y −j4 Ω."""
    return {'Yeq [S]': 1 / (5 - 2j) + 1 / (3 + 1j) + 1 / -4j, 'metodo': 'Suma de las admitancias de las ramas.'}


def problema_9_69():
    """Red dada con admitancias, en escalera.

    2 S en serie hasta a; a–0 j5 S; a–b 1 S y −j3 S en serie; b–0 j1 S; b–c −j2 S; c–0 4 S.
    """

    def serie(*admitancias):
        return 1 / sum(1 / y for y in admitancias)

    y_b = 1j + serie(-2j, 4)
    y_a = 5j + serie(1, -3j, y_b)
    return {
        'Yeq [S]': serie(2, y_a),
        'metodo': 'Con admitancias, en paralelo se suman y en serie se combinan como resistencias en paralelo.',
    }


def problema_9_70():
    """Puente entre los terminales x y g: x–m 10 + j15; m–g 2; x–n −j10; m–n 5; n–g 8 − j5 Ω."""
    return {'Zeq [Ω]': _entrada(RAMAS_9_70, 'x', 'g'), 'metodo': 'Análisis nodal con 1 A inyectado entre terminales.'}


def problema_9_71():
    """Terminales r y 0: r–l j4; l–0 1; l–m −j1; m–0 j2; m–r 2; r–0 −j2 Ω."""
    return {
        'Zeq [Ω]': _entrada(RAMAS_9_71, 'r', '0'),
        'metodo': 'Análisis nodal con 1 A inyectado entre terminales.',
        'nota': 'En el cruce del lado derecho (el cable del 2 Ω con la vertical que une j4 y −j2) se lee una '
        'unión: es el nodo del terminal superior.',
    }


def problema_9_72():
    """Terminales a y b: a–t j6; t–u −j9; a–p j6; t–p j6; t–q −j9; u–q −j9; p–q 20; p–b 20; q–b 10 Ω."""
    return {
        'Zab [Ω]': _entrada(RAMAS_9_72, 'a', 'b'),
        'metodo': 'Análisis nodal con 1 A inyectado entre a y b.',
        'nota': 'Los −j9 Ω de t–u y u–q están en serie (u no toca nada más); los tres j6 Ω forman un triángulo '
        'a–t–p que también se resuelve con estrella-delta.',
    }


def problema_9_73():
    """Terminales a y b: a–d −j4; a–b j6; a–x 2; x–b j8; x–y −j6; y–b j8; y–d 4; d–b j12 Ω."""
    return {'Zeq [Ω]': _entrada(RAMAS_9_73, 'a', 'b'), 'metodo': 'Análisis nodal con 1 A inyectado entre a y b.'}


# --- Sección 9.8: aplicaciones ---


def transferencia_escalera(series, derivaciones):
    """Vo/Vi de una escalera: series[k] seguida de derivaciones[k] a tierra; la salida es la última derivación."""
    v, i = 1.0 + 0j, 0j  # tensión e corriente en el extremo de salida, sin carga
    for z_serie, z_derivacion in zip(reversed(series), reversed(derivaciones), strict=True):
        i = i + v / z_derivacion
        v = v + i * z_serie
    return 1.0 / v


# Diseños de los problemas 9.74 y 9.75: dos etapas iguales, a ω = 1000 rad/s.
DISENO_9_74 = {'omega': 1e3, 'R': 10.0, 'L': 10e-3}
DISENO_9_75 = {'omega': 1e3, 'R': 1e3, 'C': 1e-6}


def problema_9_74():
    """Diseñar un circuito RL cuya salida adelante 90° a la entrada."""
    d = DISENO_9_74
    z_l = zl(d['L'], d['omega'])
    h = transferencia_escalera([d['R'], d['R']], [z_l, z_l])
    return {
        'ω [rad/s]': d['omega'],
        'R [Ω]': d['R'],
        'L [mH]': d['L'] * 1e3,
        'Vo/Vi': h,
        'metodo': 'Dos etapas R serie y L en derivación (salida en la segunda L) con R = ωL: '
        'Vo/Vi = −X²/(R² − X² + j3RX) = j/3.',
        'nota': 'Hay otras respuestas válidas: una sola etapa RL sólo se acerca a 90° cuando ωL es mucho menor '
        'que R, y cualquier par R = ωL sirve a la frecuencia elegida.',
    }


def problema_9_75():
    """Diseñar un circuito que convierta una entrada senoidal en una salida cosenoidal."""
    d = DISENO_9_75
    z_c = zc(d['C'], d['omega'])
    h = transferencia_escalera([z_c, z_c], [d['R'], d['R']])
    return {
        'ω [rad/s]': d['omega'],
        'R [kΩ]': d['R'] / 1e3,
        'C [µF]': d['C'] * 1e6,
        'Vo/Vi': h,
        'vo(t) con vi = sen ωt': r'$\tfrac{1}{3}\cos(1000t)$',
        'metodo': 'cos ωt = sen(ωt + 90°): hace falta adelantar 90°. Dos etapas C serie y R en derivación con '
        '1/(ωC) = R dan Vo/Vi = j/3.',
        'nota': 'Hay otras respuestas válidas (por ejemplo, el desfasador RL del 9.74); la salida es un tercio '
        'de la entrada, así que se puede agregar un amplificador de ganancia 3.',
    }


def problema_9_76():
    """Pares: a) 10 cos(5t − 20°) y 8 sen 5t; b) 19 cos(2t + 90°) y 6 sen 2t; c) −4 cos 10t y 15 sen 10t."""
    a = _adelanto('v1', fasor(10, -20), 'v2', fasor(8, -90))
    b = _adelanto('v1', fasor(19, 90), 'v2', fasor(6, -90))
    c = _adelanto('v1', fasor(-4, 0), 'v2', fasor(15, -90))
    return {
        'a) relación': a['relación'],
        'a) desfase [°]': a['desfase [°]'],
        'b) relación': b['relación'],
        'b) desfase [°]': b['desfase [°]'],
        'c) relación': c['relación'],
        'c) desfase [°]': c['desfase [°]'],
        'metodo': 'Todo en coseno con amplitud positiva y se restan las fases.',
        'nota': 'En b) la diferencia es exactamente 180°: las dos están en oposición y es equivalente decir que '
        'v1 adelanta o atrasa 180°.',
    }


def problema_9_77():
    """RC: 5 Ω en serie y 20 nF de salida. a) Desfase a 2 MHz; b) frecuencia de desfase de 45°."""
    r, c = 5.0, 20e-9
    omega = 2 * math.pi * 2e6
    return {
        'a) desfase [°]': grados(transferencia_escalera([r], [zc(c, omega)])),
        'b) f [MHz]': 1 / (2 * math.pi * r * c) / 1e6,
        'metodo': 'Vo/Vi = 1/(1 + jωRC): la salida se atrasa arctan(ωRC); 45° cuando ωRC = 1.',
    }


def problema_9_78():
    """Bobina de 8 + j6 Ω en serie con −jX, todo en paralelo con R; la equivalente es 5∠0° Ω."""
    x = 6.0  # la parte imaginaria de la rama serie debe anularse para que Zeq sea real
    r = 1 / (1 / 5 - 1 / 8)
    return {
        'R [Ω]': r,
        'X [Ω]': x,
        'metodo': 'Yeq = 1/R + 1/(8 + j(6 − X)) = 0.2 S, real: X = 6 Ω y 1/R = 0.2 − 0.125 S.',
    }


def problema_9_79():
    """Escalera: 20 Ω, j10 Ω a tierra, 40 Ω, j30 Ω a tierra, 30 Ω, j60 Ω a tierra (salida)."""
    h = transferencia_escalera([20, 40, 30], [10j, 30j, 60j])
    return {
        'Vo/Vi': h,
        'a) desfase [°]': grados(h),
        'b) tipo': 'adelanto' if grados(h) > 0 else 'atraso',
        'c) |Vo| [V]': 120 * abs(h),
        'metodo': 'Se recorre la escalera desde la salida (Vo = 1) hacia la entrada.',
    }


def problema_9_80():
    """R variable (0 a 100 Ω) y 50 Ω en serie; salida en 200 mH; 120 V a 60 Hz."""
    omega = 2 * math.pi * 60
    x = omega * 0.2
    return {
        'a) Vo [V]': 120 * 1j * x / (150 + 1j * x),
        'b) Vo [V]': 120 * 1j * x / (50 + 1j * x),
        'c) R [Ω]': x - 50,
        'metodo': 'Divisor de tensión Vo = Vi·jωL/(R + 50 + jωL); el adelanto es 90° − arctan(ωL/(R + 50)), '
        '45° cuando R + 50 = ωL.',
    }


def problema_9_81():
    """Puente general: Z1 = R1 = 400 Ω, Z2 = R2 + C2 en serie (600 Ω, 0.3 µF), Z3 = R3 = 1.2 kΩ; Zx desconocida."""
    r1, r2, r3, c2 = 400.0, 600.0, 1.2e3, 0.3e-6
    return {
        'Rx [kΩ]': r3 / r1 * r2 / 1e3,
        'Cx [µF]': c2 * r1 / r3 * 1e6,
        'metodo': 'Equilibrio Zx = Z3·Z2/Z1 = 3(600 + 1/jωC2): una resistencia de 1.8 kΩ en serie con C2/3.',
        'nota': 'El resultado no depende de la frecuencia.',
    }


def problema_9_82():
    """Puente de capacitancia: R1 = 100 Ω, R2 = 2 kΩ, Cs = 40 µF; hallar Cx."""
    return {'Cx [µF]': 100 / 2e3 * 40, 'metodo': 'Equilibrio R1/(jωCx) = R2/(jωCs): Cx = (R1/R2)·Cs.'}


def problema_9_83():
    """Puente de inductancia: R1 = 1.2 kΩ, R2 = 500 Ω, Ls = 250 mH; hallar Lx."""
    return {'Lx [mH]': 500 / 1.2e3 * 250, 'metodo': 'Equilibrio R1·jωLx = R2·jωLs: Lx = (R2/R1)·Ls.'}


def problema_9_84():
    """Puente de Maxwell: R1 ∥ Cs y R3 arriba, R2 y Rx + Lx abajo (R1 frente a Rx + Lx).

    Valores: R1 = 40 kΩ, R2 = 1.6 kΩ, R3 = 4 kΩ, Cs = 0.45 µF.
    """
    r1, r2, r3, cs = 40e3, 1.6e3, 4e3, 0.45e-6
    return {
        'Lx [H]': r2 * r3 * cs,
        'Rx [Ω]': r2 * r3 / r1,
        'metodo': 'Equilibrio Rx + jωLx = R2·R3·(1/R1 + jωCs): se igualan partes real e imaginaria, '
        'Rx = R2R3/R1 y Lx = R2R3Cs.',
    }


# Ejemplo numérico del puente de Wien del problema 9.85.
WIEN_9_85 = {'R1': 2e3, 'R2': 1e3, 'R3': 1e3, 'R4': 1e3, 'C2': 1e-6, 'C4': 1e-6}


def problema_9_85():
    """Puente de Wien: R1 y R3 arriba; abajo, R2 + C2 en serie (frente a R3) y R4 ∥ C4 (frente a R1)."""
    w = WIEN_9_85
    return {
        'f': r'$\dfrac{1}{2\pi\sqrt{R_2R_4C_2C_4}}$',
        'condición de partes reales': r'$\dfrac{R_1}{R_3} = \dfrac{R_2}{R_4} + \dfrac{C_4}{C_2}$',
        'ejemplo f [Hz]': 1 / (2 * math.pi * math.sqrt(w['R2'] * w['R4'] * w['C2'] * w['C4'])),
        'metodo': 'Equilibrio (R2 + 1/jωC2)(1/R4 + jωC4) = R1/R3; la parte imaginaria se anula con ω²R2R4C2C4 = 1.',
        'nota': 'El ejemplo usa R1 = 2 kΩ y R2 = R3 = R4 = 1 kΩ, C2 = C4 = 1 µF, que cumplen la condición de las '
        'partes reales.',
    }


# --- Problemas de mayor extensión ---


def problema_9_86():
    """240 Ω, j95 Ω y −j84 Ω en paralelo."""
    return {'Z [Ω]': par(240, 95j, -84j), 'metodo': 'Suma de admitancias e inversa.'}


def problema_9_87():
    """A 2 kHz: (50 Ω + 2 µF) ∥ (10 mH + 80 Ω) ∥ 100 Ω."""
    omega = 2 * math.pi * 2e3
    return {
        'Z [Ω]': par(50 + zc(2e-6, omega), zl(10e-3, omega) + 80, 100),
        'metodo': 'Paralelo de 50 − j39.79 Ω, 80 + j125.7 Ω y 100 Ω.',
    }


def problema_9_88():
    """Serie a 250 Hz: −j20 Ω, j30 Ω, 120 Ω y −j20 Ω; luego a la mitad de la frecuencia."""
    return {
        'a) Z [Ω]': 120 - 20j + 30j - 20j,
        'b) Z [Ω]': 120 + (-20j - 20j) * 2 + 30j / 2,
        'metodo': 'A mitad de frecuencia las reactancias inductivas se reducen a la mitad y las capacitivas se '
        'duplican.',
    }


def problema_9_89():
    """A 50 kHz, L en paralelo con la carga 200 Ω + 50 nF; Z neta resistiva."""
    omega = 2 * math.pi * 50e3
    b_carga = (1 / (200 + zc(50e-9, omega))).imag
    return {
        'L [mH]': 1 / (omega * b_carga) * 1e3,
        'metodo': 'La susceptancia −1/(ωL) del inductor debe cancelar la de la carga: ωL = 1/B.',
    }


def problema_9_90():
    """80 Ω en serie con una bobina (R + L); a 60 Hz, |Vs| = 145 V, |V1| = 50 V en 80 Ω y |Vo| = 110 V."""
    i = 50 / 80
    z_total, z_bobina = 145 / i, 110 / i
    r = (z_total**2 - z_bobina**2 - 80**2) / (2 * 80)
    x = math.sqrt(z_bobina**2 - r**2)
    return {
        'R [Ω]': r,
        'L [mH]': x / (2 * math.pi * 60) * 1e3,
        'metodo': 'I = 50/80 A; el módulo de 80 + R + jX es 145/I y el de R + jX es 110/I; restando los cuadrados '
        'resulta R.',
    }


def problema_9_91():
    """C en serie con 300 Ω ∥ 20 µH; a 10 MHz la impedancia neta debe ser resistiva."""
    omega = 2 * math.pi * 10e6
    x = par(300, zl(20e-6, omega)).imag
    return {
        'C [pF]': 1 / (omega * x) * 1e12,
        'metodo': 'La reactancia del capacitor, −1/(ωC), cancela la parte imaginaria del paralelo.',
    }


def problema_9_92():
    """Línea: Z = 100∠75° Ω en serie, Y = 450∠48° µS en paralelo."""
    z, y = fasor(100, 75), fasor(450e-6, 48)
    return {
        'a) Zo [Ω]': cmath.sqrt(z / y),
        'b) γ': cmath.sqrt(z * y),
        'metodo': 'Raíz de un complejo: raíz del módulo y mitad del ángulo.',
        'nota': 'Se toma la raíz principal; la otra difiere en 180° (signo opuesto).',
    }


def problema_9_93():
    """Fuente 115∠0° V con Zs = 1 + j0.5 Ω, dos conductores de 0.4 + j0.3 Ω y carga 23.2 + j18.9 Ω."""
    return {
        'IL [A]': 115 / ((1 + 0.5j) + 2 * (0.4 + 0.3j) + (23.2 + 18.9j)),
        'metodo': 'Todo en serie: IL = Vs/(Zs + 2Zl + ZL).',
    }

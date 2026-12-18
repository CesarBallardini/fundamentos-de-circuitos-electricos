"""Soluciones de los problemas de fin de capítulo del capítulo 11, «Análisis de potencia de ca».

Cada función problema_11_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, «a–b» un elemento entre los nodos a y b, y una fuente de corriente «0→a» inyecta su corriente en a.

Convención de fasores: referencia coseno, x(t) = Re{X·e^(jωt)}. Como en el libro, en las secciones 11.2 y 11.3 los
fasores son de pico y la potencia compleja es S = ½·V·I∗; desde la sección 11.4 los fasores son eficaces (rms) y
S = V·I∗. Cada respuesta que es una tensión o una corriente indica en la clave o en la nota si es de pico o eficaz.
Los fasores son números complejos de Python; la página de respuestas los imprime en forma polar.

Las redes se resuelven con resolver(), un análisis nodal modificado cuyos elementos se escriben como en SPICE (el tipo
es la primera letra del nombre): Z (impedancia), I y V (fuentes independientes), E, G, F, H (fuentes controladas) y
O (amplificador operacional ideal). Las potencias de cada elemento resultan de potencias(), con la convención pasiva.
"""

import cmath
import math

import numpy as np

TITULO = 'Análisis de potencia de ca'
ARCHIVO = 'cap11-analisis-de-potencia-de-ca'
SECCIONES = {
    '11.2': range(1, 12),
    '11.3': range(12, 22),
    '11.4': range(22, 38),
    '11.5': range(38, 42),
    '11.6': range(42, 54),
    '11.7': range(54, 69),
    '11.8': range(69, 76),
    '11.9': range(76, 86),
    'Mayor extensión': range(86, 98),
}
PROBLEMAS = range(1, 98)

PICO = 0.5  # S = ½·V·I∗ con fasores de pico
RMS = 1.0  # S = V·I∗ con fasores eficaces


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
    """Número con 4 cifras significativas, apto para KaTeX."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def coseno(constante, amplitud, omega, fase_grados):
    """Texto KaTeX de «C + A cos(ωt + φ)», entre signos de dólar."""
    fase = round(fase_grados, 10)
    argumento = f'{_numero(omega)}t'
    if abs(fase) > 1e-9:
        argumento += f' {"-" if fase < 0 else "+"} {_numero(abs(fase))}^\\circ'
    termino = f'{_numero(amplitud)}\\cos({argumento})'
    if constante:
        return f'${_numero(constante)} + {termino}$'
    return f'${termino}$'


class Solucion:
    """Resultado de resolver(): tensiones de nodo y corrientes de cada elemento."""

    def __init__(self, elementos, tensiones, corrientes):
        """Guarda los elementos, {nodo: V} y {elemento: I} (la corriente entra al elemento por su primer nodo)."""
        self.elementos = {e[0]: e for e in elementos}
        self.v = tensiones
        self.i = corrientes

    def tension(self, nombre):
        """Tensión del elemento: la de su primer nodo menos la del segundo."""
        e = self.elementos[nombre]
        return self.v[e[1]] - self.v[e[2]]

    def potencia(self, nombre, factor):
        """Potencia compleja absorbida por el elemento (convención pasiva); factor = PICO o RMS."""
        return complex(factor * self.tension(nombre) * self.i[nombre].conjugate())


def resolver(elementos, referencia='0'):
    """Análisis nodal modificado de una red de fasores; devuelve una Solucion.

    Elementos (el tipo es la primera letra del nombre, como en SPICE):
    ('Zx', a, b, z): impedancia; ('Ix', a, b, valor): fuente de corriente que lleva su corriente de a hacia b por
    dentro (inyecta en b); ('Vx', p, n, valor): V(p) − V(n) = valor; ('Ex', p, n, cp, cn, g): V(p) − V(n) =
    g·(V(cp) − V(cn)); ('Gx', p, n, cp, cn, g): corriente g·(V(cp) − V(cn)) de p hacia n por dentro; ('Fx', p, n, Vy,
    g): corriente g·I(Vy) de p hacia n por dentro; ('Hx', p, n, Vy, g): V(p) − V(n) = g·I(Vy); ('Ox', mas, menos,
    salida): amplificador operacional ideal, salida respecto de la referencia. La corriente de una fuente de tensión
    (V, E, H) va de p hacia n por dentro de ella, como en SPICE.
    """
    sistema = _Sistema(elementos, referencia)
    for e in elementos:
        getattr(sistema, f'estampar_{e[0][0].lower()}')(e)
    return sistema.solucion()


class _Sistema:
    """Matriz y vector del análisis nodal modificado; un método estampar_X por cada tipo de elemento."""

    EXTREMOS = {'E': 4, 'G': 4, 'O': 3}  # cuántos nodos tiene el elemento; los demás, 2

    def __init__(self, elementos, referencia):
        """Numera los nodos (sin la referencia) y las corrientes de rama de V, E, H y O."""
        self.elementos, self.referencia = elementos, referencia
        self.nodos = []
        for e in elementos:
            for n in e[1 : 1 + self.EXTREMOS.get(e[0][0], 2)]:
                if n != referencia and n not in self.nodos:
                    self.nodos.append(n)
        self.ramas = [e[0] for e in elementos if e[0][0] in 'VEHO']
        self.indice = {n: k for k, n in enumerate(self.nodos)}
        self.indice |= {r: len(self.nodos) + k for k, r in enumerate(self.ramas)}
        tam = len(self.nodos) + len(self.ramas)
        self.a = np.zeros((tam, tam), dtype=complex)
        self.b = np.zeros(tam, dtype=complex)

    def _suma(self, fila, columna, valor):
        if fila != self.referencia and columna != self.referencia:
            self.a[self.indice[fila], self.indice[columna]] += valor

    def _corriente(self, n1, n2, columna, valor):
        """Una incógnita (columna) que es una corriente que sale de n1 y entra en n2 por la red externa."""
        self._suma(n1, columna, valor)
        self._suma(n2, columna, -valor)

    def _tension(self, fila, n1, n2, ganancia=1.0):
        """Suma ganancia·(V(n1) − V(n2)) a la ecuación de rama de la fila."""
        for nodo, signo in ((n1, 1), (n2, -1)):
            self._suma(fila, nodo, signo * ganancia)

    def estampar_z(self, e):
        _, n1, n2, z = e
        for p, q, signo in ((n1, n1, 1), (n2, n2, 1), (n1, n2, -1), (n2, n1, -1)):
            self._suma(p, q, signo / z)

    def estampar_i(self, e):
        _, n1, n2, valor = e
        for nodo, signo in ((n1, -1), (n2, 1)):
            if nodo != self.referencia:
                self.b[self.indice[nodo]] += signo * valor

    def estampar_g(self, e):
        _, n1, n2, c1, c2, g = e
        for nodo, signo in ((n1, 1), (n2, -1)):
            self._suma(nodo, c1, signo * g)
            self._suma(nodo, c2, -signo * g)

    def estampar_f(self, e):
        _, n1, n2, control, g = e
        self._corriente(n1, n2, control, g)

    def estampar_v(self, e):
        nombre, n1, n2, valor = e
        self._corriente(n1, n2, nombre, 1.0)
        self._tension(nombre, n1, n2)
        self.b[self.indice[nombre]] = valor

    def estampar_e(self, e):
        nombre, n1, n2, c1, c2, g = e
        self._corriente(n1, n2, nombre, 1.0)
        self._tension(nombre, n1, n2)
        self._tension(nombre, c1, c2, -g)

    def estampar_h(self, e):
        nombre, n1, n2, control, g = e
        self._corriente(n1, n2, nombre, 1.0)
        self._tension(nombre, n1, n2)
        self._suma(nombre, control, -g)

    def estampar_o(self, e):
        nombre, mas, menos, salida = e
        self._corriente(salida, self.referencia, nombre, 1.0)
        self._tension(nombre, mas, menos)

    def solucion(self):
        """Resuelve el sistema y agrega las corrientes de Z, I, G y F."""
        x = np.linalg.solve(self.a, self.b)
        v = {n: complex(x[self.indice[n]]) for n in self.nodos} | {self.referencia: 0j}
        corrientes = {r: complex(x[self.indice[r]]) for r in self.ramas}
        calculo = {
            'Z': lambda e: (v[e[1]] - v[e[2]]) / e[3],
            'I': lambda e: complex(e[3]),
            'G': lambda e: e[5] * (v[e[3]] - v[e[4]]),
            'F': lambda e: e[4] * corrientes[e[3]],
        }
        for e in self.elementos:
            if e[0][0] in calculo:
                corrientes[e[0]] = calculo[e[0][0]](e)
        return Solucion(self.elementos, v, corrientes)


def thevenin(elementos, a, b='0'):
    """(VTh, ZTh) vistos desde los nodos a y b: tensión a circuito abierto y corriente de cortocircuito."""
    abierto = resolver(elementos).v
    vth = abierto[a] - abierto[b]
    icc = resolver([*elementos, ('Vcorto', a, b, 0.0)]).i['Vcorto']
    return vth, vth / icc


def maxima_potencia(elementos, a, b='0', factor=PICO):
    """Carga conjugada de ZTh y la potencia que recibe: |VTh|²/(8·RTh) con pico, |VTh|²/(4·RTh) con rms."""
    vth, zth = thevenin(elementos, a, b)
    return zth.conjugate(), factor * abs(vth) ** 2 / (4 * zth.real), vth, zth


def maxima_resistiva(elementos, a, b='0', factor=PICO):
    """Resistencia de carga |ZTh| (carga sólo resistiva) y la potencia que recibe."""
    vth, zth = thevenin(elementos, a, b)
    r = abs(zth)
    return r, factor * abs(vth / (zth + r)) ** 2 * r, vth, zth


# --- Sección 11.2: potencia instantánea y promedio ---


def problema_11_1():
    """Tensión v = 160 cos 50t V y corriente i = −20 sen(50t − 30°) A = 20 cos(50t + 60°) A: p(t) y P."""
    vm, im, fase_v, fase_i = 160.0, 20.0, 0.0, 60.0
    promedio = 0.5 * vm * im * math.cos(math.radians(fase_v - fase_i))
    return {
        'p(t) [W]': coseno(promedio, 0.5 * vm * im, 100, fase_v + fase_i),
        'P [W]': promedio,
        'metodo': 'i = 20 cos(50t + 60°); p = vi = ½VmIm[cos(θv − θi) + cos(2ωt + θv + θi)].',
    }


def _red_11_2():
    return [
        ('Zc', 'a', '0', -4j),
        ('Zl', 'a', 'b', 1j),
        ('Is', '0', 'b', 2.0),
        ('Zr', 'b', '0', 5.0),
    ]


def problema_11_2():
    """Capacitor −j4 Ω a–0, inductor j1 Ω a–b, fuente 2∠0° A 0→b, 5 Ω b–0 (fasores de pico)."""
    s = resolver(_red_11_2())
    return {
        'P fuente, entregada [W]': -s.potencia('Is', PICO).real,
        'P 5 Ω [W]': s.potencia('Zr', PICO).real,
        'P inductor [W]': s.potencia('Zl', PICO).real,
        'P capacitor [W]': s.potencia('Zc', PICO).real,
        'metodo': 'Nodal con fasores de pico; P = ½Re(VI∗) en cada elemento; L y C no absorben potencia promedio.',
    }


def problema_11_3():
    """60 Ω en paralelo con 90 µF, alimentados por 40 cos 2000t V."""
    vm, r = 40.0, 60.0
    z = par(r, zc(90e-6, 2000))
    i = vm / z
    return {
        'P [W]': 0.5 * (vm * i.conjugate()).real,
        'metodo': 'P = ½Re(V I∗) con I = V/Z; sólo el resistor consume: ½·40²/60.',
    }


def _red_11_4():
    return [
        ('Vs', 'a', '0', fasor(20, 30)),
        ('Z5', 'a', 'b', 5.0),
        ('Zl', 'b', '0', 4j),
        ('Z8', 'b', '0', 8 - 6j),
    ]


def problema_11_4():
    """Fuente 20∠30° V (pico) a–0, 5 Ω a–b, j4 Ω b–0 y la rama 8 − j6 Ω b–0."""
    s = resolver(_red_11_4())
    p5 = s.potencia('Z5', PICO).real
    p8 = s.potencia('Z8', PICO).real
    return {
        'P 5 Ω [W]': p5,
        'P 8 Ω [W]': p8,
        'P fuente, entregada [W]': -s.potencia('Vs', PICO).real,
        'metodo': 'Nodal en b con fasores de pico; P = ½|I|²R; la fuente entrega la suma (conservación).',
    }


def _red_11_5():
    omega = 2.0
    return [
        ('Vs', 'a', '0', fasor(8, -40)),
        ('Z1', 'a', 'b', 1.0),
        ('Zl', 'b', '0', zl(3, omega)),
        ('Z2', 'b', 'c', 2.0),
        ('Zc', 'c', '0', zc(0.25, omega)),
    ]


def problema_11_5():
    """Fuente vs = 8 cos(2t − 40°) a–0, 1 Ω a–b, 3 H b–0, 2 Ω b–c, 0.25 F c–0."""
    s = resolver(_red_11_5())
    return {
        'P 1 Ω [W]': s.potencia('Z1', PICO).real,
        'P 3 H [W]': s.potencia('Zl', PICO).real,
        'P 2 Ω [W]': s.potencia('Z2', PICO).real,
        'P 0.25 F [W]': s.potencia('Zc', PICO).real,
        'metodo': 'A ω = 2: j6 Ω y −j2 Ω; nodal con fasores de pico, P = ½|I|²R.',
    }


def _red_11_6():
    omega = 1e3
    return [
        ('Is', '0', 'a', 6.0),
        ('Vx', 'a', 'm', 0.0),
        ('Z50', 'm', 'n', 50.0),
        ('Zc', 'n', '0', zc(40e-6, omega)),
        ('Hd', 'a', 'b', 'Vx', 20.0),
        ('Zl', 'b', 'p', zl(20e-3, omega)),
        ('Z10', 'p', '0', 10.0),
    ]


def problema_11_6():
    """Fuente is = 6 cos 1000t 0→a; 50 Ω + 40 µF a–0 (ix por el 50 Ω); 20ix (+ en a) a–b; 20 mH + 10 Ω b–0."""
    s = resolver(_red_11_6())
    return {
        'P 50 Ω [W]': s.potencia('Z50', PICO).real,
        'metodo': 'MNA con fasores de pico (−j25 Ω, j20 Ω); P = ½|Ix|²·50.',
    }


def _red_11_7():
    return [
        ('Vs', 'a', '0', fasor(8, 20)),
        ('Z4', 'a', 'b', 4.0),
        ('Ed', 'b', '0', 'd', '0', 0.1),
        ('Gd', 'c', '0', 'a', 'b', 8 / 4),
        ('Zl', 'c', '0', 5j),
        ('Zc', 'c', 'd', -5j),
        ('Z10', 'd', '0', 10.0),
    ]


def problema_11_7():
    """8∠20° V a–0, 4 Ω a–b (Io), 0.1Vo b–0; 8Io c→0, j5 Ω c–0, −j5 Ω c–d, 10 Ω d–0 (Vo); pico."""
    s = resolver(_red_11_7())
    return {
        'P 10 Ω [W]': s.potencia('Z10', PICO).real,
        'metodo': 'Io = (8∠20° − 0.1Vo)/4; nodal en c y d con fasores de pico; P = ½|Vo|²/10.',
        'nota': 'La fuente 8Io se escribe como 8·(Va − Vb)/4, la corriente del 4 Ω.',
    }


def _red_11_8():
    return [
        ('Is', '0', 'a', 6.0),
        ('Zl', 'a', '0', 10j),
        ('Vo', 'a', 'm', 0.0),
        ('Zc', 'm', 'b', -20j),
        ('Fd', '0', 'b', 'Vo', 0.5),
        ('Z40', 'b', '0', 40.0),
    ]


def problema_11_8():
    """6∠0° A 0→a, j10 Ω a–0, −j20 Ω a–b (Io), 0.5Io 0→b, 40 Ω b–0; pico."""
    s = resolver(_red_11_8())
    return {
        'P 40 Ω [W]': s.potencia('Z40', PICO).real,
        'metodo': 'Nodal en a y b con Io = (Va − Vb)/(−j20); P = ½|Vb|²/40.',
    }


def _red_11_9():
    return [
        ('Vs', 'p', '0', fasor(10, 30)),
        ('Oa', 'p', 'n', 'o'),
        ('Zf', 'o', 'n', (10 + 6j) * 1e3),
        ('Zg', 'n', '0', (2 + 4j) * 1e3),
        ('Zr', 'o', 'q', 20e3),
        ('Zc', 'q', '0', -12e3j),
    ]


def problema_11_9():
    """No inversor: Vs = 10∠30° V rms en +, 10 + j6 kΩ de la salida a −, 2 + j4 kΩ de − a 0; carga 20 − j12 kΩ."""
    s = resolver(_red_11_9())
    return {
        'Vo rms [V]': s.v['o'],
        'P 20 kΩ [W]': s.potencia('Zr', RMS).real,
        'metodo': 'Vo = Vs[1 + (10 + j6)/(2 + j4)]; I = Vo/(20 − j12) kΩ; P = |Irms|²·20 kΩ.',
        'nota': 'Vs es eficaz, así que P = Re(Vrms Irms∗), sin el ½.',
    }


def _red_11_10(r=1e3, vo=1.0):
    return [
        ('Vs', 's', '0', vo),
        ('O1', 's', 'o1', 'o1'),
        ('Zr1', 'o1', 'n', r),
        ('O2', 's', 'n', 'o2'),
        ('Zr2', 'n', 'o2', r),
        ('Zr3', 's', 'o2', r),
    ]


def problema_11_10():
    """Seguidor de la fuente seguido de un segundo amplificador con tres resistores R.

    El segundo tiene + en la fuente, R de la fuente a su salida, R de la salida del seguidor a su − y R de
    realimentación de su salida a su −.
    """
    s = resolver(_red_11_10())
    total = sum(s.potencia(n, PICO).real for n in ('Zr1', 'Zr2', 'Zr3'))
    return {
        'P total resistores [W]': abs(total),
        'metodo': 'Con amplificadores ideales la salida del seguidor, la entrada − y la salida del segundo valen '
        'Vo cos ωt: ninguna R tiene tensión, P = 0 para todo R, Vo y ω.',
        'nota': 'Lectura de la figura: la R de arriba une la entrada + del segundo amplificador (que es la fuente) '
        'con su salida; la R del medio va de la salida del seguidor a la entrada −, y la de abajo de la entrada − '
        'a la salida.',
    }


def problema_11_11():
    """Red de puerto Zab = R∥C (R = 10 kΩ, C = 200 nF) recorrida por i = 2 sen(377t + 22°) mA."""
    r, c, omega, im = 1e4, 200e-9, 377.0, 2e-3
    zab = r / math.sqrt(1 + (omega * r * c) ** 2) * cmath.exp(-1j * math.atan(omega * r * c))
    return {
        'P [W]': 0.5 * im**2 * zab.real,
        'metodo': 'P = ½Im²Re(Zab), con Re(Zab) = R/(1 + ω²R²C²).',
        'nota': 'La fase de la corriente no influye; Im = 2 mA es de pico.',
    }


# --- Sección 11.3: máxima transferencia de potencia promedio ---


def _red_11_12():
    return [
        ('Vs', 'a', '0', 40.0),
        ('Zl', 'a', 'c', 2j),
        ('Z4', 'a', 'b', 4.0),
        ('Zc', 'b', 'c', -3j),
        ('Z5', 'c', '0', 5.0),
    ]


def _carga_maxima(elementos, a, b='0', factor=PICO, metodo='', nota=None):
    """Respuesta estándar de máxima transferencia con carga libre."""
    carga, potencia, vth, zth = maxima_potencia(elementos, a, b, factor)
    resultado = {
        'ZTh [Ω]': zth,
        'ZL [Ω]': carga,
        'Pmáx [W]': potencia,
        'metodo': metodo or 'Thévenin en los bornes de la carga (fasores de pico); ZL = ZTh∗, Pmáx = |VTh|²/(8RTh).',
    }
    if nota:
        resultado['nota'] = nota
    return resultado


def problema_11_12():
    """40∠0° V a–0, j2 Ω a–c, 4 Ω a–b, −j3 Ω b–c, 5 Ω c–0; carga entre b y 0."""
    return _carga_maxima(_red_11_12(), 'b')


def problema_11_13():
    """ZTh = 120 + j60 Ω y VTh = 110 V de pico."""
    zth, vth = 120 + 60j, 110.0
    return {
        'ZL [Ω]': zth.conjugate(),
        'Pmáx [W]': vth**2 / (8 * zth.real),
        'metodo': 'ZL = ZTh∗; Pmáx = |VTh|²/(8RTh) con VTh de pico.',
    }


def _red_11_14():
    omega = 40.0
    return [
        ('Is', '0', 'a', 5.0),
        ('Zl', 'a', '0', zl(7.5e-3, omega)),
        ('Z12', 'a', '0', 12.0),
        ('Zc', 'a', 'b', zc(40e-3, omega)),
        ('Z8', 'b', 'c', 8.0),
    ]


def problema_11_14():
    """Fuente is = 5 cos 40t 0→a, 7.5 mH y 12 Ω a–0, 40 mF a–b, 8 Ω b–c; carga Z entre c y 0."""
    return _carga_maxima(_red_11_14(), 'c')


def _red_11_15():
    return [
        ('Vs', 'a', '0', 12.0),
        ('Z1', 'a', 'b', 1.0),
        ('Zl', 'b', '0', 1j),
        ('Zc', 'b', 'c', -1j),
        ('Gd', '0', 'c', 'b', '0', 2.0),
    ]


def problema_11_15():
    """12∠0° V a–0, 1 Ω a–b, j1 Ω b–0 (Vo), −j1 Ω b–c, fuente 2Vo 0→c; carga entre c y 0."""
    return _carga_maxima(_red_11_15(), 'c')


def _red_11_16():
    omega = 4.0
    return [
        ('Vs', 'a', '0', 10.0),
        ('Z2', 'a', 'b', 2.0),
        ('Zc', 'b', '0', zc(1 / 20, omega)),
        ('Z4', 'b', 'c', 4.0),
        ('Zl', 'c', '0', zl(1, omega)),
        ('Gd', 'b', 'c', 'b', '0', 0.5),
    ]


def problema_11_16():
    """10 cos 4t a–0, 2 Ω a–b, 1/20 F b–0 (vo), 4 Ω b–c, 1 H c–0, fuente 0.5vo de b a c; carga c–0."""
    return _carga_maxima(_red_11_16(), 'c')


def _red_11_17():
    return [
        ('Zc', 'l', 't', -10j),
        ('Z30', 't', 'r', 30.0),
        ('Z40', 'l', '0', 40.0),
        ('Zl', 'r', '0', 20j),
        ('Is', '0', 't', 5j),
    ]


def problema_11_17():
    """Puente alimentado por una fuente de 5∠90° A, con la carga en la diagonal horizontal.

    −j10 Ω izquierda–arriba, 30 Ω arriba–derecha, 40 Ω izquierda–abajo, j20 Ω derecha–abajo; la fuente se orienta de
    abajo hacia arriba.
    """
    return _carga_maxima(_red_11_17(), 'l', 'r')


def _red_11_18():
    return [
        ('Vs', 'c', 't', 60.0),
        ('Za', 't', 'm', 40.0),
        ('Zb', 'm', 'c', 40.0),
        ('Zd', 'c', 'r', 80.0),
        ('Zc', 't', 'r', -10j),
        ('Zl', 'm', '0', 20j),
        ('Is', '0', 'c', 5.0),
    ]


def problema_11_18():
    """Red de dos fuentes con la carga entre r y 0.

    Fuente 60∠0° V con + en el nodo central c y − en el nodo superior t; 40 Ω t–m, 40 Ω m–c, 80 Ω c–r, −j10 Ω t–r,
    j20 Ω m–0, 5∠0° A 0→c.
    """
    return _carga_maxima(
        _red_11_18(),
        'r',
        nota='En el centro de la figura la rama vertical de las fuentes y la horizontal de 40 Ω y 80 Ω se cruzan '
        'en línea recta: es un nodo.',
    )


def _red_11_19():
    return [
        ('Zl', 'a', '0', 1j),
        ('Z3', 'a', 'b', 3.0),
        ('Is', '0', 'b', 4.0),
        ('Z6', 'b', '0', 6.0),
        ('Zc', 'b', 'c', -2j),
    ]


def _resistiva_maxima(elementos, a, b='0', factor=PICO, nombre='R', nota=None):
    """Respuesta estándar de máxima transferencia con carga resistiva."""
    r, potencia, vth, zth = maxima_resistiva(elementos, a, b, factor)
    resultado = {
        'ZTh [Ω]': zth,
        f'{nombre} [Ω]': r,
        'Pmáx [W]': potencia,
        'metodo': f'Carga sólo resistiva: {nombre} = |ZTh|; P = ½|VTh/(ZTh + {nombre})|²·{nombre} con VTh de pico.',
    }
    if nota:
        resultado['nota'] = nota
    return resultado


def problema_11_19():
    """j1 Ω a–0, 3 Ω a–b, 4∠0° A 0→b, 6 Ω b–0, −j2 Ω b–c; resistencia variable R entre c y 0."""
    return _resistiva_maxima(_red_11_19(), 'c')


def _red_11_20():
    return [
        ('Vs', 'a', '0', 120.0),
        ('Vo', 'a', 'm', 0.0),
        ('Z40', 'm', 'b', 40.0),
        ('Zl', 'b', '0', 20j),
        ('Zc1', 'b', '0', -10j),
        ('Hd', 'b', 'c', 'Vo', 4.0),
        ('Zc2', 'c', '0', -10j),
    ]


def problema_11_20():
    """120∠0° V a–0, 40 Ω a–b (Io), j20 Ω y −j10 Ω b–0, fuente 4Io (+ en b) b–c, −j10 Ω c–0; RL entre c y 0."""
    return _resistiva_maxima(_red_11_20(), 'c', nombre='RL')


def _red_11_21():
    return [
        ('Vs', 'n', '0', fasor(120, 60)),
        ('Z100', 'n', 'm', 100.0),
        ('Zrl', 'm', '0', 40 + 30j),
        ('Zc', 'm', 'a', -10j),
        ('Z50', 'a', '0', 50.0),
        ('Is', '0', 'a', 2j),
    ]


def problema_11_21():
    """120∠60° V n–0, 100 Ω n–m, 40 + j30 Ω m–0, −j10 Ω m–a, 50 Ω a–0, 2∠90° A 0→a; carga resistiva a–b (b = 0)."""
    return _resistiva_maxima(_red_11_21(), 'a')


# --- Sección 11.4: valor eficaz o rms ---


def rms_tramos(tramos, periodo):
    """Valor eficaz exacto de una onda polinómica por tramos.

    tramos: [(t0, t1, coeficientes)], con x(t) = c0 + c1·t + c2·t² + … en t0 < t < t1; los tramos cubren un período.
    La integral de x² se hace con la primitiva exacta del polinomio.
    """
    total = 0.0
    for t0, t1, coeficientes in tramos:
        primitiva = (np.polynomial.Polynomial(coeficientes) ** 2).integ()
        total += primitiva(t1) - primitiva(t0)
    return math.sqrt(total / periodo)


def problema_11_22():
    """Senoide de 4 A de pico rectificada en onda completa: i = |4 sen t|, período π."""
    return {
        'Irms [A]': 4 / math.sqrt(2),
        'metodo': 'i² = 16 sen²t tiene el mismo promedio que la senoide completa: Irms = 4/√2.',
        'nota': 'Se lee la figura como |4 sen t| (arcos de 0 a 4 A cada π s); la rectificación no cambia el rms.',
    }


def problema_11_23():
    """Pulso de 10 V durante 1 s y 0 V durante 2 s; período 3 s."""
    return {
        'Vrms [V]': rms_tramos([(0, 1, [10]), (1, 3, [0])], 3),
        'metodo': 'Vrms² = (1/3)·10²·1.',
    }


def problema_11_24():
    """Onda cuadrada de ±5 V, 1 s en cada valor; período 2 s."""
    return {
        'Vrms [V]': rms_tramos([(0, 1, [5]), (1, 2, [-5])], 2),
        'metodo': 'x² = 25 en todo instante: Vrms = 5.',
    }


def problema_11_25():
    """Tramos de 1 s con 4, −4 y 0; período 3 s."""
    return {
        'Frms': rms_tramos([(-1, 0, [4]), (0, 1, [-4]), (1, 2, [0])], 3),
        'metodo': 'Frms² = (16 + 16 + 0)/3.',
    }


def problema_11_26():
    """5 V durante 2 s y 10 V durante 2 s; período 4 s."""
    return {
        'Vrms [V]': rms_tramos([(0, 2, [5]), (2, 4, [10])], 4),
        'metodo': 'Vrms² = (25·2 + 100·2)/4.',
    }


def problema_11_27():
    """Diente de sierra que sube de 0 a 5 A en 5 s; período 5 s."""
    return {
        'Irms [A]': rms_tramos([(0, 5, [0, 1])], 5),
        'metodo': 'i = t en 0 < t < 5: Irms² = (1/5)∫t²dt = 25/3; Irms = 5/√3.',
    }


def problema_11_28():
    """Rampa de 0 a 8 V en 2 s y 0 V hasta los 5 s; período 5 s; se aplica a 2 Ω."""
    vrms = rms_tramos([(0, 2, [0, 4]), (2, 5, [0])], 5)
    return {
        'Vrms [V]': vrms,
        'P 2 Ω [W]': vrms**2 / 2,
        'metodo': 'v = 4t en 0 < t < 2: Vrms² = (1/5)∫16t²dt = 128/15; P = Vrms²/R.',
    }


def problema_11_29():
    """Triangular de ±10 A y período 20 s (de 0 a 10 A en 5 s); circula por 12 Ω."""
    irms = rms_tramos([(0, 5, [0, 2]), (5, 15, [20, -2]), (15, 20, [-40, 2])], 20)
    return {
        'Irms [A]': irms,
        'P 12 Ω [W]': irms**2 * 12,
        'metodo': 'Cada tramo es una recta de pendiente ±2 A/s: Irms = 10/√3; P = Irms²R.',
    }


def problema_11_30():
    """Rampa de 0 a 2 V en 2 s y −1 V durante 2 s; período 4 s."""
    return {
        'Vrms [V]': rms_tramos([(0, 2, [0, 1]), (2, 4, [-1])], 4),
        'metodo': 'Vrms² = (1/4)[∫t²dt (0 a 2) + 1·2] = (8/3 + 2)/4.',
    }


def problema_11_31():
    """Rampa de 0 a 2 V en 1 s y −4 V durante 1 s; período 2 s."""
    return {
        'Vrms [V]': rms_tramos([(0, 1, [0, 2]), (1, 2, [-4])], 2),
        'metodo': 'Vrms² = (1/2)[∫4t²dt (0 a 1) + 16] = (4/3 + 16)/2.',
    }


def problema_11_32():
    """10t² A durante 1 s y 0 durante 1 s; período 2 s."""
    return {
        'Irms [A]': rms_tramos([(0, 1, [0, 0, 10]), (1, 2, [0])], 2),
        'metodo': 'Irms² = (1/2)∫100t⁴dt (0 a 1) = 10; Irms = √10.',
    }


def problema_11_33():
    """Trapecio: sube de 0 a 5 A en 1 s, queda en 5 A 2 s, baja a 0 en 1 s y queda en 0 2 s; período 6 s."""
    return {
        'Irms [A]': rms_tramos([(0, 1, [0, 5]), (1, 3, [5]), (3, 4, [20, -5]), (4, 6, [0])], 6),
        'metodo': 'Irms² = (1/6)[2·∫25t²dt (0 a 1) + 25·2] = (50/3 + 50)/6.',
    }


def problema_11_34():
    """Rampa de 0 a 6 en 2 s y 6 durante 1 s; período 3 s."""
    return {
        'Frms': rms_tramos([(0, 2, [0, 3]), (2, 3, [6])], 3),
        'metodo': 'Frms² = (1/3)[∫9t²dt (0 a 2) + 36] = (24 + 36)/3 = 20.',
    }


def problema_11_35():
    """Escalones de 1 s: 10, 20, 30, 30, 20 y 10 V; período 6 s."""
    niveles = [10, 20, 30, 30, 20, 10]
    return {
        'Vrms [V]': rms_tramos([(k, k + 1, [x]) for k, x in enumerate(niveles)], 6),
        'metodo': 'Vrms² = (100 + 400 + 900 + 900 + 400 + 100)/6.',
    }


def problema_11_36():
    """a) 10 A; b) 4 + 3 cos 5t V; c) 8 − 6 sen 2t A; d) 5 sen t + 4 cos t V."""
    return {
        'a) Irms [A]': 10.0,
        'b) Vrms [V]': math.sqrt(4**2 + 3**2 / 2),
        'c) Irms [A]': math.sqrt(8**2 + 6**2 / 2),
        'd) Vrms [V]': math.hypot(5, 4) / math.sqrt(2),
        'metodo': 'Constante y senoide de otra frecuencia (cero es otra frecuencia) se suman en cuadratura: '
        'Xrms² = X0² + Xm²/2; en d) las dos son de la misma frecuencia y forman una senoide de √41 de pico.',
    }


def problema_11_37():
    """Suma de 8 A, 4 sen(t + 10°) A y 6 cos(2t + 30°) A."""
    return {
        'Irms [A]': math.sqrt(8**2 + 4**2 / 2 + 6**2 / 2),
        'metodo': 'Tres frecuencias distintas (0, 1 y 2 rad/s): Irms² = 64 + 16/2 + 36/2 = 90.',
    }


# --- Sección 11.5: potencia aparente y factor de potencia ---


def fp(s):
    """Factor de potencia de una potencia compleja y si está atrasado (Q > 0) o adelantado (Q < 0)."""
    s = complex(s)
    if abs(s.imag) < 1e-9 * abs(s):
        return s.real / abs(s), 'unitario'
    return s.real / abs(s), 'atrasado' if s.imag > 0 else 'adelantado'


def capacitor_correccion(p, fp1, fp2, vrms, omega):
    """Capacitor en paralelo que lleva una carga de potencia p de fp1 a fp2 (ambos atrasados): C = Qc/(ωV²)."""
    qc = p * (math.tan(math.acos(fp1)) - math.tan(math.acos(fp2)))
    return qc, qc / (omega * vrms**2)


def problema_11_38():
    """220 V rms sobre tres cargas en paralelo: 124 Ω, 20 − j25 Ω y 90 + j80 Ω."""
    vrms = 220.0
    s = sum(vrms**2 / z.conjugate() for z in (124 + 0j, 20 - 25j, 90 + 80j))
    factor, tipo = fp(s)
    return {
        'a) P [W]': s.real,
        'b) Q [VAR]': s.imag,
        'c) fp': factor,
        'fp es': tipo,
        'metodo': 'S = Σ Vrms²/Z∗ de cada rama; fp = P/|S|.',
    }


def problema_11_39():
    """Motor de 4.2 + j3.6 Ω a 220 V rms y 60 Hz; capacitor en paralelo para fp unitario."""
    vrms, z, omega = 220.0, 4.2 + 3.6j, 2 * math.pi * 60
    s = vrms**2 / z.conjugate()
    factor, tipo = fp(s)
    return {
        'a) fp': factor,
        'fp es': tipo,
        'P [W]': s.real,
        'Q [VAR]': s.imag,
        'b) C [F]': s.imag / (omega * vrms**2),
        'metodo': 'S = Vrms²/Z∗; el capacitor debe aportar Qc = Q: C = Q/(ωVrms²).',
    }


def problema_11_40():
    """80 kW con fp 0.72 atrasado a 220 V rms y 60 Hz; capacitor para llevar el fp a 0.92."""
    qc, c = capacitor_correccion(80e3, 0.72, 0.92, 220.0, 2 * math.pi * 60)
    return {
        'Qc [VAR]': qc,
        'C [F]': c,
        'metodo': 'Qc = P(tan θ1 − tan θ2); C = Qc/(ωVrms²).',
        'nota': 'Se supone que el fp final sigue atrasado (el capacitor mínimo).',
    }


def _z_11_41():
    return (4 + par(-2j, 5j - 2j), par(1, -1j + par(2j, 4 + 1j)))


def problema_11_41():
    """a) 4 Ω en serie con −j2 Ω en paralelo con (j5 − j2) Ω; b) 1 Ω en paralelo con −j1 Ω + (j2 ∥ (4 + j1)) Ω."""
    za, zb = _z_11_41()
    fa, ta = fp(za)  # S = |I|²·Z tiene el ángulo de Z
    fb, tb = fp(zb)
    return {
        'a) Z [Ω]': za,
        'a) fp': fa,
        'a) fp es': ta,
        'b) Z [Ω]': zb,
        'b) fp': fb,
        'b) fp es': tb,
        'metodo': 'fp = cos(∠Z): adelantado si la reactancia es capacitiva (∠Z < 0), atrasado si es inductiva.',
    }


# --- Sección 11.6: potencia compleja ---

NOTA_EFICAZ = 'El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4; si fuera de pico, '
NOTA_EFICAZ += 'las potencias serían la mitad.'

_DOS_LECTURAS = (
    'El enunciado no indica si el fasor de la fuente es de pico o eficaz, y admite las dos lecturas. La respuesta '
    'principal lo toma eficaz, como hace el libro desde la sección 11.4 (S = VI∗); los valores marcados «con fasor de '
    'pico» lo toman de pico (S = ½VI∗), '
)
NOTA_PICO_POTENCIAS = _DOS_LECTURAS + 'y entonces las potencias son la mitad.'
NOTA_PICO_CORRIENTE = (
    _DOS_LECTURAS + 'y como las cargas fijan las mismas potencias, la corriente es el doble: I = (2S/V)∗.'
)
PICO_ = 'con fasor de pico: '


def carga(p=None, q=None, s=None, factor=None, tipo='atrasado'):
    """Potencia compleja de una carga dada por dos de P, |Q|, |S| y fp (Q > 0 si es atrasada o inductiva)."""
    signo = 1 if tipo in ('atrasado', 'inductiva') else -1
    if factor is not None:
        seno = math.sqrt(1 - factor**2)
        if p is None and s is None:
            s = abs(q) / seno
        if p is None:
            p = s * factor
        return complex(p, signo * p * seno / factor)
    if p is None:
        p = math.sqrt(s**2 - q**2)
    if q is None:
        q = math.sqrt(s**2 - p**2)
    return complex(p, signo * abs(q))


def _fp_texto(s):
    """«0.8660, adelantado»."""
    factor, tipo = fp(s)
    return f'{factor:.4f}, {tipo}'


def problema_11_42():
    """Carga de 120 VA con fp 0.707 atrasado a 110 V rms y 60 Hz; Z = R + jωL."""
    vrms, omega = 110.0, 2 * math.pi * 60
    s = carga(s=120.0, factor=0.707)
    z = vrms**2 / s.conjugate()
    return {
        'a) S [VA]': s,
        'b) Irms [A]': abs(s) / vrms,
        'c) Z [Ω]': z,
        'd) R [Ω]': z.real,
        'd) L [H]': z.imag / omega,
        'metodo': 'S = |S|∠cos⁻¹0.707; Irms = |S|/Vrms; Z = Vrms²/S∗; L = X/ω.',
    }


def problema_11_43():
    """Tensión v = 5 + 3 cos(t + 10°) + cos(2t + 30°) V sobre 10 Ω."""
    vrms = math.sqrt(5**2 + 3**2 / 2 + 1**2 / 2)
    return {
        'a) Vrms [V]': vrms,
        'b) P [W]': vrms**2 / 10,
        'metodo': 'Componentes de distinta frecuencia: Vrms² = 25 + 9/2 + 1/2 = 30; P = Vrms²/R.',
    }


def _red_11_44():
    omega = 2000.0
    return [
        ('Vs', 'a', '0', 100 / math.sqrt(2)),
        ('Z30', 'a', 'b', 30.0),
        ('Zc', 'b', 'c', zc(40e-6, omega)),
        ('Vx', 'c', 'm', 0.0),
        ('Zl', 'm', '0', zl(60e-3, omega)),
        ('Z20', 'c', 'd', 20.0),
        ('Hd', 'd', '0', 'Vx', 4.0),
    ]


def problema_11_44():
    """Fuente vs = 100 cos 2000t a–0, 30 Ω a–b, 40 µF b–c, 60 mH c–0 (ix hacia abajo), 20 Ω c–d, 4ix d–0."""
    s = resolver(_red_11_44())
    return {
        'S entregada [VA]': -s.potencia('Vs', RMS),
        'metodo': 'MNA con fasores eficaces (Vs = 100/√2, −j12.5 Ω, j120 Ω); S = Vs Is∗.',
    }


def problema_11_45():
    """Tensión v = 20 + 60 cos 100t V y corriente i = 1 − 0.5 sen 100t A en la misma carga."""
    vrms = math.sqrt(20**2 + 60**2 / 2)
    irms = math.sqrt(1**2 + 0.5**2 / 2)
    p = 20 * 1 + 0.5 * 60 * 0.5 * math.cos(math.radians(0 - 90))
    return {
        'a) Vrms [V]': vrms,
        'a) Irms [A]': irms,
        'b) P [W]': p,
        'metodo': 'Rms en cuadratura; P = V0·I0 + ½VmIm cos(θv − θi), con −0.5 sen 100t = 0.5 cos(100t + 90°): '
        'la parte alterna no aporta.',
    }


def _potencias(prefijo, s):
    """Claves S, |S|, P, Q y fp de una potencia compleja."""
    return {
        f'{prefijo}S [VA]': s,
        f'{prefijo}|S| [VA]': abs(s),
        f'{prefijo}P [W]': s.real,
        f'{prefijo}Q [VAR]': s.imag,
        f'{prefijo}fp': _fp_texto(s),
    }


def problema_11_46():
    """Cuatro pares de fasores eficaces V, I.

    a) 220∠30°, 0.5∠60°; b) 250∠−10°, 6.2∠−25°; c) 120∠0°, 2.4∠−15°; d) 160∠45°, 8.5∠90°.
    """
    pares = {
        'a': (fasor(220, 30), fasor(0.5, 60)),
        'b': (fasor(250, -10), fasor(6.2, -25)),
        'c': (fasor(120, 0), fasor(2.4, -15)),
        'd': (fasor(160, 45), fasor(8.5, 90)),
    }
    resultado = {}
    for parte, (v, i) in pares.items():
        resultado |= _potencias(f'{parte}) ', v * i.conjugate())
    resultado['metodo'] = 'S = Vrms Irms∗; fp = cos(θv − θi), atrasado si la corriente atrasa (Q > 0).'
    return resultado


def problema_11_47():
    """Cuatro cargas dadas por tensión y corriente o por una de ellas y la impedancia.

    a) v = 112 cos(ωt + 10°), i = 4 cos(ωt − 50°); b) v = 160 cos 377t, i = 4 cos(377t + 45°);
    c) V = 80∠60° V rms con Z = 50∠30° Ω; d) I = 10∠60° A rms con Z = 100∠45° Ω.
    """
    casos = {
        'a': 0.5 * fasor(112, 10) * fasor(4, -50).conjugate(),
        'b': 0.5 * 160 * fasor(4, 45).conjugate(),
        'c': 80**2 / fasor(50, 30).conjugate(),
        'd': 10**2 * fasor(100, 45),
    }
    resultado = {}
    for parte, s in casos.items():
        resultado |= {f'{parte}) S [VA]': s, f'{parte}) P [W]': s.real, f'{parte}) Q [VAR]': s.imag}
    resultado['metodo'] = 'a) y b): amplitudes de pico, S = ½VI∗; c) S = Vrms²/Z∗; d) S = Irms²Z.'
    return resultado


def problema_11_48():
    """Cuatro cargas dadas por dos datos de potencia cada una.

    a) P = 269 W, Q = 150 VAR capacitiva; b) |Q| = 2000 VAR, fp 0.9 adelantado; c) |S| = 600 VA, Q = 450 VAR
    inductiva; d) 220 V rms, P = 1 kW, |Z| = 40 Ω inductiva.
    """
    return {
        'a) S [VA]': carga(p=269, q=150, tipo='capacitiva'),
        'b) S [VA]': carga(q=2000, factor=0.9, tipo='adelantado'),
        'c) S [VA]': carga(s=600, q=450, tipo='inductiva'),
        'd) S [VA]': carga(p=1000, s=220**2 / 40, tipo='inductiva'),
        'metodo': 'S = P + jQ, con Q < 0 si es capacitiva o adelantada; b) P = |Q|/tan θ; c) P = √(S² − Q²); '
        'd) |S| = Vrms²/|Z|.',
    }


def problema_11_49():
    """Cuatro cargas más, dadas por potencias, fasores o impedancia.

    a) P = 4 kW, fp 0.86 atrasado; b) |S| = 2 kVA, P = 1.6 kW capacitiva; c) 208∠20° V rms y 6.5∠−50° A rms;
    d) 120∠30° V rms sobre 40 + j60 Ω.
    """
    return {
        'a) S [VA]': carga(p=4000, factor=0.86),
        'b) S [VA]': carga(s=2000, p=1600, tipo='capacitiva'),
        'c) S [VA]': fasor(208, 20) * fasor(6.5, -50).conjugate(),
        'd) S [VA]': 120**2 / (40 + 60j).conjugate(),
        'metodo': 'a) Q = P tan θ; b) Q = −√(S² − P²); c) S = Vrms Irms∗; d) S = Vrms²/Z∗.',
    }


def problema_11_50():
    """Impedancia de tres cargas a partir de sus potencias.

    a) P = 1 kW, fp 0.8 adelantado, 220 V rms; b) P = 1.5 kW, Q = 2 kVAR inductiva, 12 A rms;
    c) S = 4500∠60° VA con V = 120∠45° V.
    """
    sa = carga(p=1000, factor=0.8, tipo='adelantado')
    sb = complex(1500, 2000)
    return {
        'a) Z [Ω]': 220**2 / sa.conjugate(),
        'b) Z [Ω]': sb / 12**2,
        'c) Z [Ω]': 120**2 / fasor(4500, 60).conjugate(),
        'metodo': 'Z = Vrms²/S∗ cuando se conoce la tensión; Z = S/Irms² cuando se conoce la corriente.',
        'nota': 'En c) la tensión se toma eficaz, como en toda la sección.',
    }


def _red_11_51():
    return [
        ('Vs', 'a', '0', fasor(16, 45)),
        ('Z2', 'a', 'b', 2.0),
        ('Zc', 'b', '0', 10 - 5j),
        ('Zl', 'b', '0', 8 + 6j),
    ]


def problema_11_51():
    """16∠45° V a–0, 2 Ω a–b, rama −j5 + 10 Ω b–0 y rama j6 + 8 Ω b–0."""
    sol = resolver(_red_11_51())
    s = -sol.potencia('Vs', RMS)
    pico = -sol.potencia('Vs', PICO)
    factor, tipo = fp(s)
    return {
        'a) fp': factor,
        'fp es': tipo,
        'b) P [W]': s.real,
        'c) Q [VAR]': s.imag,
        'd) |S| [VA]': abs(s),
        'e) S [VA]': s,
        PICO_ + 'b) P [W]': pico.real,
        PICO_ + 'c) Q [VAR]': pico.imag,
        PICO_ + 'd) |S| [VA]': abs(pico),
        PICO_ + 'e) S [VA]': pico,
        'metodo': 'Z = 2 + (10 − j5) ∥ (8 + j6); S = Vrms²/Z∗ = Vs Is∗.',
        'nota': NOTA_PICO_POTENCIAS,
    }


def _cargas_11_52():
    return [carga(p=2000, factor=0.8), carga(s=3000, factor=0.4, tipo='adelantado'), complex(1000, 500)]


def problema_11_52():
    """Tres cargas A, B y C alimentadas con 120∠45° V rms.

    A: 2 kW con fp 0.8 atrasado; B: 3 kVA con fp 0.4 adelantado; C: 1 kW y 500 VAR inductivos.
    """
    s = sum(_cargas_11_52())
    factor, tipo = fp(s)
    return {
        'S total [VA]': s,
        'a) fp': factor,
        'fp es': tipo,
        'b) I rms [A]': (s / fasor(120, 45)).conjugate(),
        'metodo': 'S = SA + SB + SC (conservación, sea cual sea la conexión); I = (S/V)∗.',
    }


def _cargas_11_53():
    return [carga(s=4000, factor=0.8, tipo='adelantado'), carga(s=2400, factor=0.6), complex(1000, 500)]


def problema_11_53():
    """Tres cargas A, B y C alimentadas con 120∠30° V.

    A: 4 kVA con fp 0.8 adelantado; B: 2.4 kVA con fp 0.6 atrasado; C: 1 kW y 500 VAR inductivos.
    """
    s = sum(_cargas_11_53())
    factor, tipo = fp(s)
    return {
        'S total [VA]': s,
        'a) I rms [A]': (s / fasor(120, 30)).conjugate(),
        PICO_ + 'a) I [A]': (2 * s / fasor(120, 30)).conjugate(),
        'b) fp': factor,
        'fp es': tipo,
        'metodo': 'S = SA + SB + SC; I = (S/V)∗.',
        'nota': NOTA_PICO_CORRIENTE,
    }


# --- Sección 11.7: conservación de la potencia de ca ---


def _red_11_54():
    return [
        ('Vs', 'a', '0', fasor(8, -20)),
        ('Zc', 'a', 'm', -3j),
        ('Z4', 'm', '0', 4.0),
        ('Zl', 'a', '0', 5j),
    ]


def problema_11_54():
    """8∠−20° V a–0; rama −j3 Ω + 4 Ω a–0; j5 Ω a–0."""
    s = resolver(_red_11_54())
    return {
        'S fuente [VA]': s.potencia('Vs', RMS),
        'S −j3 Ω [VA]': s.potencia('Zc', RMS),
        'S 4 Ω [VA]': s.potencia('Z4', RMS),
        'S j5 Ω [VA]': s.potencia('Zl', RMS),
        'metodo': 'S = V I∗ de cada elemento (absorbida, convención pasiva); la suma es cero.',
        'nota': NOTA_EFICAZ,
    }


def _red_11_55():
    return [
        ('Va', 'a', '0', 40.0),
        ('Zc', 'a', 'b', -20j),
        ('Z20', 'b', '0', 20.0),
        ('Zl', 'b', 'c', 10j),
        ('Vb', 'c', '0', 50j),
    ]


def problema_11_55():
    """40∠0° V rms a–0, −j20 Ω a–b, 20 Ω b–0, j10 Ω b–c, 50∠90° V rms c–0."""
    s = resolver(_red_11_55())
    return {
        'S 40 V [VA]': s.potencia('Va', RMS),
        'S −j20 Ω [VA]': s.potencia('Zc', RMS),
        'S 20 Ω [VA]': s.potencia('Z20', RMS),
        'S j10 Ω [VA]': s.potencia('Zl', RMS),
        'S 50 V [VA]': s.potencia('Vb', RMS),
        'metodo': 'Nodal en b con fasores eficaces; S absorbida = V I∗ (las fuentes, negativas si entregan).',
    }


def _red_11_56():
    return [
        ('Is', '0', 'a', fasor(2, 30)),
        ('Z5', 'a', '0', 5.0),
        ('Z34', 'a', 'b', 3 + 4j),
        ('Zc', 'b', '0', -2j),
        ('Z6', 'b', '0', 6.0),
    ]


def problema_11_56():
    """2∠30° A 0→a, 5 Ω a–0, 3 + j4 Ω a–b, −j2 Ω y 6 Ω b–0."""
    s = resolver(_red_11_56())
    return {
        'S entregada [VA]': -s.potencia('Is', RMS),
        'metodo': 'Z vista = 5 ∥ [3 + j4 + (−j2 ∥ 6)]; S = Irms²·Z = Va Is∗.',
        'nota': NOTA_EFICAZ,
    }


def _red_11_57():
    return [
        ('Vs', 'a', '0', 24.0),
        ('Z4', 'a', 'b', 4.0),
        ('Z1', 'b', '0', 1.0),
        ('Zc', 'b', 'c', -1j),
        ('Zl', 'c', '0', 2j),
        ('Z2', 'c', 'd', 2.0),
        ('Gd', '0', 'd', 'b', '0', 2.0),
    ]


def problema_11_57():
    """24∠0° V a–0, 4 Ω a–b, 1 Ω b–0 (Vo), −j1 Ω b–c, j2 Ω c–0, 2 Ω c–d, fuente 2Vo 0→d."""
    s = resolver(_red_11_57())
    entregada = -s.potencia('Gd', RMS)
    pico = -s.potencia('Gd', PICO)
    return {
        'P entregada [W]': entregada.real,
        'Q entregada [VAR]': entregada.imag,
        'S entregada [VA]': entregada,
        PICO_ + 'P entregada [W]': pico.real,
        PICO_ + 'Q entregada [VAR]': pico.imag,
        PICO_ + 'S entregada [VA]': pico,
        'metodo': 'Nodal en b, c y d; S entregada por la fuente controlada = Vd·(2Vo)∗.',
        'nota': NOTA_PICO_POTENCIAS,
    }


def _red_11_58():
    return [
        ('Vs', 'a', '0', 0.2),
        ('Vio', 'a', 'm', 0.0),
        ('Z500', 'm', '0', 500.0),
        ('Fd', 'c', '0', 'Vio', 20.0),
        ('Z4k', 'c', '0', 4e3),
        ('Zc', 'c', 'd', -3e3j),
        ('Zl', 'd', 'e', 1e3j),
        ('Z10k', 'e', '0', 10e3),
    ]


def problema_11_58():
    """Fuente controlada 20Io que alimenta una red con 10 kΩ.

    0.2∠0° V rms con 500 Ω cuyo otro extremo va a tierra (Io); fuente 20Io de c a 0, 4 kΩ c–0, −j3 kΩ c–d,
    j1 kΩ d–e, 10 kΩ e–0.
    """
    s = resolver(_red_11_58())
    return {
        'S 10 kΩ [VA]': s.potencia('Z10k', RMS),
        'metodo': 'Io = 0.2/500; la fuente 20Io alimenta 4 kΩ ∥ (10 − j2) kΩ; S = Irms²·10 kΩ.',
        'nota': 'En la figura el extremo derecho del 500 Ω baja directamente a la línea inferior: Io es la corriente '
        'de cortocircuito de la fuente de 0.2 V a través del 500 Ω.',
    }


def _red_11_59():
    return [
        ('Vs', 'a', '0', 240.0),
        ('Z50', 'a', 'b', 50.0),
        ('Zc', 'b', '0', -20j),
        ('Is', '0', 'b', 4.0),
        ('Zl', 'b', 'c', 30j),
        ('Z40', 'c', '0', 40.0),
    ]


def problema_11_59():
    """240∠0° V a–0, 50 Ω a–b, −j20 Ω b–0, 4∠0° A 0→b, j30 Ω b–c, 40 Ω c–0."""
    s = resolver(_red_11_59())
    return {
        'Q inductor [VAR]': s.potencia('Zl', RMS).imag,
        'Q capacitor [VAR]': s.potencia('Zc', RMS).imag,
        PICO_ + 'Q inductor [VAR]': s.potencia('Zl', PICO).imag,
        PICO_ + 'Q capacitor [VAR]': s.potencia('Zc', PICO).imag,
        'metodo': 'Nodal en b con fasores eficaces; Q = Irms²X del inductor, −Vrms²/|X| del capacitor.',
        'nota': NOTA_PICO_POTENCIAS,
    }


def problema_11_60():
    """Fuente de 6∠0° A rms sobre dos cargas en paralelo: 20 kW con fp 0.8 y 16 kW con fp 0.9, atrasados."""
    s = carga(p=20e3, factor=0.8) + carga(p=16e3, factor=0.9)
    factor, tipo = fp(s)
    return {
        'Vo rms [V]': s / 6.0,
        'fp': factor,
        'fp es': tipo,
        'metodo': 'S = S1 + S2 = Vo I∗, con I = 6∠0°: Vo = S/6.',
    }


def _cargas_11_61():
    return [complex(1200, -800), carga(s=2000, factor=0.707, tipo='adelantado'), carga(p=4000, factor=0.9)]


def problema_11_61():
    """Fuente de 100∠90° V con tres cargas dadas por sus potencias.

    2 kVA con fp 0.707 adelantado, en paralelo con la serie de (1.2 kW, 0.8 kVAR capacitivos) y (4 kW, fp 0.9
    atrasado).
    """
    s = sum(_cargas_11_61())
    return {
        'Io rms [A]': (s / 100j).conjugate(),
        PICO_ + 'Io [A]': (2 * s / 100j).conjugate(),
        'S total [VA]': s,
        'metodo': 'La potencia compleja se conserva sea cual sea la conexión: S = Σ Sk; Io = (S/V)∗.',
        'nota': NOTA_PICO_CORRIENTE,
    }


def problema_11_62():
    """Dos tramos de línea y dos cargas, con 120 V rms en la del extremo.

    Línea 0.2 + j0.04 Ω, carga de 10 W con fp 0.9 atrasado, línea 0.3 + j0.15 Ω y carga de 15 W con fp 0.8
    adelantado.
    """
    v2 = 120.0
    i2 = (carga(p=15, factor=0.8, tipo='adelantado') / v2).conjugate()
    v1 = v2 + i2 * (0.3 + 0.15j)
    i1 = (carga(p=10, factor=0.9) / v1).conjugate()
    vs = v1 + (i1 + i2) * (0.2 + 0.04j)
    return {
        'Vs rms [V]': vs,
        'metodo': 'De la carga hacia la fuente: I2 = (S2/V2)∗, V1 = V2 + I2(0.3 + j0.15), I1 = (S1/V1)∗, '
        'Vs = V1 + (I1 + I2)(0.2 + j0.04).',
        'nota': 'Ángulo referido a la tensión de la carga, 120∠0° V.',
    }


def _cargas_11_63():
    return [
        carga(p=12e3, factor=0.866, tipo='adelantado'),
        carga(p=16e3, factor=0.85),
        carga(q=20e3, factor=0.6),
    ]


def problema_11_63():
    """220∠0° V sobre 12 kW con fp 0.866 adelantado, 16 kW con fp 0.85 atrasado y 20 kVAR con fp 0.6 atrasado."""
    s = sum(_cargas_11_63())
    return {
        'Io rms [A]': (s / 220).conjugate(),
        PICO_ + 'Io [A]': (2 * s / 220).conjugate(),
        'metodo': 'S = Σ Sk (la tercera: P = Q/tan θ = 15 kW); Io = (S/V)∗.',
        'nota': NOTA_PICO_CORRIENTE,
    }


def problema_11_64():
    """Fuente de corriente Is, carga 8 + j12 Ω y fuente de 120∠0° V, los tres en paralelo.

    La fuente de tensión entrega 2.5 kW y 0.4 kVAR adelantados.
    """
    v = 120.0
    carga_z = v**2 / (8 - 12j)
    fuente_v = complex(2500, -400)
    return {
        'Is rms [A]': ((carga_z - fuente_v) / v).conjugate(),
        'metodo': 'Conservación: S(Is) + S(Vs) = S(carga) = Vrms²/Z∗; Is = [(Scarga − SVs)/V]∗.',
        'nota': 'Adelantada se lee como Q entregada negativa: SVs = 2500 − j400 VA. ' + NOTA_EFICAZ,
    }


def _red_11_65():
    omega = 1e4
    return [
        ('Vs', 'a', '0', 4 / math.sqrt(2)),
        ('Z100k', 'a', 'b', 100e3),
        ('Zc', 'b', '0', zc(1e-9, omega)),
        ('O1', 'b', 'o', 'o'),
        ('Z50k', 'o', '0', 50e3),
    ]


def problema_11_65():
    """Fuente vs = 4 cos 10⁴t; pasabajos de 100 kΩ y 1 nF cuya salida toma un seguidor que alimenta 50 kΩ."""
    s = resolver(_red_11_65())
    return {
        'P 50 kΩ [W]': s.potencia('Z50k', RMS).real,
        'metodo': 'ωRC = 1: Vb = Vs/(1 + j), el seguidor la copia; P = Vrms²/50 kΩ con Vs rms = 4/√2.',
    }


def _red_11_66():
    return [
        ('Vs', 'a', '0', fasor(4, 45)),
        ('Zi', 'a', 'n', (4 + 3j) * 1e3),
        ('O1', '0', 'n', 'o'),
        ('Zf', 'n', 'o', (2 + 4j) * 1e3),
        ('Z6k', 'o', 'm', 6e3),
        ('Zc', 'm', '0', -2e3j),
    ]


def problema_11_66():
    """Inversor: 4∠45° V, 4 + j3 kΩ a la entrada −, 2 + j4 kΩ de realimentación; carga 6 − j2 kΩ."""
    s = resolver(_red_11_66())
    return {
        'P 6 kΩ [W]': s.potencia('Z6k', RMS).real,
        'metodo': 'Vo = −Vs(2 + j4)/(4 + j3); I = Vo/(6 − j2) kΩ; P = Irms²·6 kΩ.',
        'nota': NOTA_EFICAZ,
    }


def _red_11_67():
    omega = 2.0
    return [
        ('Vs', 'a', '0', fasor(0.6, 20 - 90) / math.sqrt(2)),
        ('Z8', 'a', 'm', 8.0),
        ('Zl', 'm', 'n', zl(3, omega)),
        ('O1', '0', 'n', 'o'),
        ('Z10', 'n', 'o', 10.0),
        ('Zc', 'n', 'o', zc(0.1, omega)),
        ('Z12', 'o', '0', 12.0),
    ]


def problema_11_67():
    """Inversor: 0.6 sen(2t + 20°) V, 8 Ω + 3 H a la entrada −, 10 Ω ∥ 0.1 F de realimentación; 12 Ω a la salida."""
    s = resolver(_red_11_67())
    return {
        'a) S fuente [VA]': -s.potencia('Vs', RMS),
        'b) P 12 Ω [W]': s.potencia('Z12', RMS).real,
        'metodo': 'Vs = (0.6/√2)∠−70° V rms; la entrada − es tierra virtual: I = Vs/(8 + j6), '
        'Vo = −I·(10 ∥ −j5); S = Vs I∗, P = Vo²/12.',
    }


def s_11_68(io, r, inductancia, capacitancia, omega):
    """Potencia compleja que entrega Io cos ωt a la serie R, L, C."""
    return 0.5 * io**2 * (r + 1j * (omega * inductancia - 1 / (omega * capacitancia)))


def problema_11_68():
    """Fuente de corriente Io cos ωt sobre R, L y C en serie."""
    return {
        'S [VA]': r'$\tfrac{1}{2}I_o^2\,[R + j(\omega L - 1/\omega C)]$',
        'metodo': 'S = ½Io²·Z con Z = R + jωL + 1/(jωC) (Io de pico).',
    }


# --- Sección 11.8: corrección del factor de potencia ---

OMEGA_60 = 2 * math.pi * 60
OMEGA_50 = 2 * math.pi * 50


def problema_11_69():
    """Carga 10 + j12 Ω a 120 V rms y 60 Hz; capacitor en paralelo para fp unitario."""
    vrms, z = 120.0, 10 + 12j
    s = vrms**2 / z.conjugate()
    factor, tipo = fp(s)
    return {
        'a) fp': factor,
        'fp es': tipo,
        'b) P [W]': s.real,
        'c) C [F]': s.imag / (OMEGA_60 * vrms**2),
        'metodo': 'S = Vrms²/Z∗; el capacitor aporta Qc = Q: C = Q/(ωVrms²).',
    }


def problema_11_70():
    """880 VA con fp 0.8 atrasado a 220 V rms y 50 Hz; capacitor en paralelo para fp unitario."""
    s = carga(s=880, factor=0.8)
    return {
        'Qc [VAR]': s.imag,
        'C [F]': s.imag / (OMEGA_50 * 220**2),
        'metodo': 'Q = |S| sen θ = 528 VAR; C = Q/(ωVrms²).',
    }


def _cargas_11_71():
    return [carga(q=60e3, factor=0.85), complex(90e3, -50e3), complex(100e3, 0)]


def problema_11_71():
    """120∠0° V rms sobre tres cargas: 60 kVAR con fp 0.85 atrasado, 90 kW y 50 kVAR adelantados, 100 kW con fp 1."""
    v = 120.0
    s = sum(_cargas_11_71())
    factor, tipo = fp(s)
    return {
        'S total [VA]': s,
        'a) Zeq [Ω]': v**2 / s.conjugate(),
        'b) fp': factor,
        'fp es': tipo,
        'c) I rms [A]': (s / v).conjugate(),
        'metodo': 'S = Σ Sk (la primera: P = Q/tan θ); Zeq = Vrms²/S∗; I = (S/V)∗.',
    }


def problema_11_72():
    """Dos cargas en paralelo a 120 V rms y 60 Hz.

    Juntas toman 2.4 kW con fp 0.8 atrasado; una de ellas, 1.5 kW con fp 0.707 atrasado.
    """
    total = carga(p=2400, factor=0.8)
    segunda = total - carga(p=1500, factor=0.707)
    factor, tipo = fp(segunda)
    qc, c = capacitor_correccion(2400, 0.8, 0.9, 120.0, OMEGA_60)
    return {
        'a) S2 [VA]': segunda,
        'a) fp2': factor,
        'fp2 es': tipo,
        'b) Qc [VAR]': qc,
        'b) C [F]': c,
        'metodo': 'S2 = S − S1; para fp 0.9 atrasado el elemento en paralelo es un capacitor con '
        'Qc = P(tan θ1 − tan θ2), C = Qc/(ωVrms²).',
    }


def problema_11_73():
    """240 V rms, 60 Hz: 10 kW resistivos, 15 kVAR capacitivos y 22 kVAR inductivos; fp final 0.96 atrasado."""
    vrms = 240.0
    s = complex(10e3, 22e3 - 15e3)
    qc, c = capacitor_correccion(s.real, s.real / abs(s), 0.96, vrms, OMEGA_60)
    return {
        'a) |S| [VA]': abs(s),
        'b) I rms [A]': abs(s) / vrms,
        'c) Qc [VAR]': qc,
        'c) C [F]': c,
        'd) I rms [A]': s.real / 0.96 / vrms,
        'metodo': 'S = 10 + j7 kVA; Qc = 7 kVAR − P tan(cos⁻¹0.96); C = Qc/(ωVrms²); I = |S|/Vrms.',
    }


def problema_11_74():
    """120 V rms, 60 Hz sobre 24 kW con fp 0.8 y 40 kW con fp 0.95, ambos atrasados; capacitor para fp unitario."""
    s = carga(p=24e3, factor=0.8) + carga(p=40e3, factor=0.95)
    factor, tipo = fp(s)
    return {
        'a) fp': factor,
        'fp es': tipo,
        'b) C [F]': s.imag / (OMEGA_60 * 120**2),
        'metodo': 'S = S1 + S2; fp = P/|S|; C = Q/(ωVrms²).',
    }


def problema_11_75():
    """240 V rms, 50 Hz sobre 80 − j50 Ω, 120 + j70 Ω y 60 Ω en paralelo."""
    s = sum(240**2 / z.conjugate() for z in (80 - 50j, 120 + 70j, 60 + 0j))
    factor, tipo = fp(s)
    return {
        'a) S [VA]': s,
        'b) fp': factor,
        'fp es': tipo,
        'metodo': 'S = Σ Vrms²/Z∗; fp = P/|S|.',
    }


# --- Sección 11.9: aplicaciones ---

NOTA_WATTIMETRO = 'El wattímetro lee Re(V I∗) con la tensión de su bobina de tensión y la corriente que entra por '
NOTA_WATTIMETRO += 'la marca ± de la bobina de corriente.'


def _red_11_76():
    return [
        ('Vs', 'a', '0', 12.0),
        ('Z4', 'a', 'm', 4.0),
        ('Zc', 'm', 'b', -3j),
        ('Zl', 'b', '0', 2j),
        ('Z8', 'b', '0', 8.0),
        ('Vw', 'b', 'c', 0.0),
        ('Is', '0', 'c', fasor(3, 30)),
    ]


def problema_11_76():
    """Wattímetro entre una red con fuente de tensión y una fuente de corriente.

    12∠0° V a–0, 4 Ω a–m, −j3 Ω m–b, j2 Ω y 8 Ω b–0; la bobina de corriente va de b a c, la de tensión mide b
    respecto de 0; fuente 3∠30° A 0→c.
    """
    s = resolver(_red_11_76())
    return {
        'P wattímetro [W]': (s.v['b'] * s.i['Vw'].conjugate()).real,
        'metodo': 'Ibc = −3∠30° (la única salida de c es la fuente); nodal en b; P = Re(Vb Ibc∗).',
        'nota': NOTA_WATTIMETRO
        + ' La lectura es negativa porque la fuente de corriente entrega potencia hacia b. '
        + NOTA_EFICAZ,
    }


def _red_11_77():
    omega = 2.0
    return [
        ('Vs', 'a', '0', 120 / math.sqrt(2)),
        ('Z6', 'a', 'm', 6.0),
        ('Zl', 'm', 'b', zl(4, omega)),
        ('Vw', 'b', 'c', 0.0),
        ('Zc', 'c', '0', zc(0.1, omega)),
        ('Z15', 'c', '0', 15.0),
    ]


def problema_11_77():
    """120 cos 2t a–0, 6 Ω y 4 H en serie hasta b; bobina de corriente b→c; tensión de c; 0.1 F y 15 Ω c–0."""
    s = resolver(_red_11_77())
    return {
        'P wattímetro [W]': (s.v['c'] * s.i['Vw'].conjugate()).real,
        'metodo': 'Fasores eficaces (120/√2 V, j8 Ω, −j5 Ω): mide la potencia de 15 Ω ∥ −j5 Ω.',
        'nota': NOTA_WATTIMETRO,
    }


def _red_11_78():
    omega = 4.0
    return [
        ('Vs', 'a', '0', 20 / math.sqrt(2)),
        ('Z10', 'a', 'b', 10.0),
        ('Vw', 'b', 'c', 0.0),
        ('Z5', 'c', 'd', 5.0),
        ('Zl', 'd', 'e', zl(1, omega)),
        ('Z4', 'e', '0', 4.0),
        ('Zc', 'e', '0', zc(1 / 12, omega)),
    ]


def problema_11_78():
    """20 cos 4t a–0, 10 Ω a–b, bobina de corriente b→c, tensión de c; 5 Ω + 1 H hasta e, 4 Ω y 1/12 F e–0."""
    s = resolver(_red_11_78())
    return {
        'P wattímetro [W]': (s.v['c'] * s.i['Vw'].conjugate()).real,
        'metodo': 'Fasores eficaces (j4 Ω, −j3 Ω): mide la potencia de 5 + j4 + (4 ∥ −j3) Ω.',
        'nota': NOTA_WATTIMETRO,
    }


def _red_11_79():
    omega = 100.0
    return [
        ('Vs', 'a', '0', 10 / math.sqrt(2)),
        ('Z40', 'a', 'b', 40.0),
        ('Vw', 'b', 'c', 0.0),
        ('Vio', 'c', 'p', 0.0),
        ('Z20', 'p', 'd', 20.0),
        ('Zl', 'c', 'd', zl(10e-3, omega)),
        ('Fd', 'c', '0', 'Vio', 2.0),
        ('Zc', 'd', '0', zc(500e-6, omega)),
    ]


def problema_11_79():
    """Wattímetro a la entrada de una red con una fuente controlada 2io.

    10 cos 100t a–0, 40 Ω a–b, bobina de corriente b→c, tensión de c; 20 Ω (io) y 10 mH entre c y d, fuente 2io
    de c a 0, 500 µF d–0.
    """
    s = resolver(_red_11_79())
    return {
        'P wattímetro [W]': (s.v['c'] * s.i['Vw'].conjugate()).real,
        'metodo': 'MNA con fasores eficaces (j1 Ω, −j20 Ω); P = Re(Vc Ibc∗).',
        'nota': NOTA_WATTIMETRO + ' La línea vertical de la fuente 2io cruza en recto la del 10 mH: es un nodo.',
    }


def problema_11_80():
    """110 V rms sobre una carga de |Z| = 6.4 Ω con fp 0.825."""
    irms = 110 / 6.4
    return {
        'a) I rms [A]': irms,
        'b) P wattímetro [W]': 110 * irms * 0.825,
        'metodo': 'Irms = Vrms/|Z|; P = Vrms Irms fp.',
        'nota': '6.4 Ω se lee como el módulo de ZL; el ángulo es ±cos⁻¹0.825 = ±34.41° y no cambia la lectura.',
    }


def problema_11_81():
    """Secador de 600 W con fp 0.92 atrasado a 120 V rms."""
    return {'I rms [A]': 600 / (120 * 0.92), 'metodo': 'Irms = P/(Vrms fp).'}


def problema_11_82():
    """240 V rms, 60 Hz: calefactor de 5 kW en paralelo con motor de 30 kVA y fp 0.82; fp final 0.9 atrasado."""
    s = complex(5e3, 0) + carga(s=30e3, factor=0.82)
    qc, c = capacitor_correccion(s.real, s.real / abs(s), 0.9, 240.0, OMEGA_60)
    return {
        'a) |S| [VA]': abs(s),
        'b) Q [VAR]': s.imag,
        'c) Qc [VAR]': qc,
        'd) C [F]': c,
        'metodo': 'S = 5 kW + 30 kVA∠cos⁻¹0.82; Qc = Q − P tan(cos⁻¹0.9); C = Qc/(ωVrms²).',
        'nota': 'El fp del motor se toma atrasado (motor de inducción).',
    }


def problema_11_83():
    """Fasores medidos en una carga: 210∠60° V y 8∠25° A."""
    s = 0.5 * fasor(210, 60) * fasor(8, 25).conjugate()
    factor, tipo = fp(s)
    return {
        'a) P [W]': s.real,
        'b) |S| [VA]': abs(s),
        'c) Q [VAR]': s.imag,
        'd) fp': factor,
        'fp es': tipo,
        'metodo': 'S = ½V I∗ con amplitudes de pico.',
        'nota': 'Un osciloscopio muestra amplitudes: se toman de pico. Si fueran eficaces, P, S y Q se duplican.',
    }


def problema_11_84():
    """1200 MWh por año, demanda máxima 2.4 MVA; 30 USD por kVA de demanda al año y 4 centavos por kWh."""
    energia_kwh, demanda_kva = 1200e3, 2400.0
    costo = 30 * demanda_kva + 0.04 * energia_kwh
    return {
        'a) costo anual [USD]': costo,
        'b) tarifa única [USD/kWh]': costo / energia_kwh,
        'metodo': 'Costo = 30·2400 + 0.04·1.2×10⁶; la tarifa única que recauda el mismo importe es costo/energía.',
    }


def _red_11_85():
    return [
        ('V1', 'A', '0', 120.0),
        ('V2', '0', 'B', 120.0),
        ('Zlampara', 'A', '0', 10.0),
        ('Zheladera', '0', 'B', 10 + zl(15e-3, OMEGA_60)),
        ('Zestufa', 'A', 'B', 30.0),
    ]


def problema_11_85():
    """Sistema monofásico de tres hilos a 60 Hz: dos fuentes de 120∠0° V rms apiladas, neutro en el medio.

    Lámpara de 10 Ω arriba, heladera de 10 Ω + 15 mH abajo y estufa de 30 Ω entre los extremos.
    """
    sol = resolver(_red_11_85())
    s = -sol.potencia('V1', RMS) - sol.potencia('V2', RMS)
    factor, tipo = fp(s)
    return {
        'a) I1 rms [A]': -sol.i['V1'],
        'a) I2 rms [A]': sol.i['V2'],
        'a) In rms [A]': sol.i['V1'] - sol.i['V2'],
        'b) S [VA]': s,
        'c) fp': factor,
        'fp es': tipo,
        'metodo': 'Nodal con fasores eficaces (j5.655 Ω); S = suma de lo que entregan las dos fuentes.',
        'nota': 'Las tres corrientes se toman con el sentido de las flechas (hacia las cargas en los tres hilos), '
        'así que I1 + In + I2 = 0.',
    }


# --- Problemas de mayor extensión ---


def problema_11_86():
    """Antena de 75 Ω en serie con 4 µH a 4.12 MHz, ajustada para recibir la potencia máxima."""
    omega = 2 * math.pi * 4.12e6
    carga_z = 75 + zl(4e-6, omega)
    interna = carga_z.conjugate()
    return {
        'Zint [Ω]': interna,
        'C equivalente [F]': -1 / (omega * interna.imag),
        'metodo': 'Máxima transferencia: Zint = ZL∗ = 75 − jωL; la reactancia −j103.5 Ω equivale a un capacitor '
        'C = 1/(ωX) a esa frecuencia.',
    }


def problema_11_87():
    """Circuito serie de |Z| = 3 kΩ con 50 mA y 80 V en su resistencia."""
    r = 80 / 50e-3
    return {
        'R [Ω]': r,
        'fp': r / 3e3,
        'metodo': 'R = VR/I = 1.6 kΩ; fp = R/|Z|.',
    }


def problema_11_88():
    """110 V rms y 2 A rms desfasados 55°."""
    return {
        'a) P [W]': 110 * 2 * math.cos(math.radians(55)),
        'b) |S| [VA]': 110 * 2.0,
        'metodo': 'P = Vrms Irms cos θ; |S| = Vrms Irms.',
        'nota': 'Los 110 V de la línea se toman eficaces, como la corriente.',
    }


def problema_11_89():
    """Placa de un calefactor: 210 V, 60 Hz, 12 kVA, fp 0.78 atrasado."""
    s = carga(s=12e3, factor=0.78)
    return {
        'a) |S| [VA]': abs(s),
        'a) S [VA]': s,
        'b) Z [Ω]': 210**2 / s.conjugate(),
        'metodo': 'S = 12 kVA∠cos⁻¹0.78; Z = Vrms²/S∗.',
    }


def problema_11_90():
    """Turbogenerador de 2000 kW con fp 0.85 a plena carga; se agregan 300 kW con fp 0.8 (atrasados)."""
    nominal = 2000e3 / 0.85
    s = carga(p=2000e3, factor=0.85) + carga(p=300e3, factor=0.8)
    q_maxima = math.sqrt(nominal**2 - s.real**2)
    return {
        'S nominal [VA]': nominal,
        'Q sin capacitores [VAR]': s.imag,
        'Qc [VAR]': s.imag - q_maxima,
        'metodo': 'Capacidad = 2000/0.85 kVA; con P = 2300 kW la Q admisible es √(S² − P²) = 496.3 kVAR; '
        'los capacitores compensan el resto.',
        'nota': 'Se toma como límite de sobrecarga los kVA nominales (2353 kVA); la carga agregada se supone '
        'atrasada.',
    }


def problema_11_91():
    """Placa de un motor: 220 V rms, 15 A rms, 60 Hz, 2700 W."""
    s_ap = 220 * 15.0
    q = math.sqrt(s_ap**2 - 2700**2)
    return {
        'fp': 2700 / s_ap,
        'C [F]': q / (OMEGA_60 * 220**2),
        'metodo': 'fp = P/(Vrms Irms); Q = √(S² − P²); C = Q/(ωVrms²).',
    }


def problema_11_92():
    """550 V: motor de 60 kW con fp 0.75 inductivo, capacitor de 20 kVAR y alumbrado de 20 kW."""
    s = carga(p=60e3, factor=0.75) + complex(0, -20e3) + complex(20e3, 0)
    factor, tipo = fp(s)
    return {
        'a) Q [VAR]': s.imag,
        'a) |S| [VA]': abs(s),
        'b) fp': factor,
        'fp es': tipo,
        'c) I [A]': abs(s) / 550,
        'metodo': 'S = Σ Sk; I = |S|/V.',
        'nota': 'Alimentación monofásica y 550 V eficaces.',
    }


def problema_11_93():
    """Cuatro cargas de una fábrica.

    Motor de 5 hp con fp 0.8 atrasado, calefactor de 1.2 kW, diez lámparas de 120 W y motor síncrono de 1.6 kVAR
    con fp 0.6 adelantado.
    """
    s = (
        carga(p=5 * 745.7, factor=0.8)
        + complex(1200, 0)
        + complex(10 * 120, 0)
        + carga(q=1600, factor=0.6, tipo='adelantado')
    )
    factor, tipo = fp(s)
    return {
        'a) P [W]': s.real,
        'a) Q [VAR]': s.imag,
        'b) fp': factor,
        'fp es': tipo,
        'metodo': 'S = Σ Sk; motor síncrono: P = |Q|/tan θ = 1.2 kW.',
        'nota': 'Los 5 hp se toman como potencia eléctrica absorbida (rendimiento 1).',
    }


def problema_11_94():
    """Subestación de 1 MVA a plena carga con fp 0.7, llevada a 0.95.

    Instalar subestación cuesta 120 USD/kVA; los capacitores, 30 USD/kVA.
    """
    p = 1e3 * 0.7  # kW
    qc = p * (math.tan(math.acos(0.7)) - math.tan(math.acos(0.95)))
    liberada = 1e3 - p / 0.95
    return {
        'a) capacitores [kVAR]': qc,
        'a) costo capacitores [USD]': 30 * qc,
        'b) capacidad liberada [kVA]': liberada,
        'b) ahorro [USD]': 120 * liberada,
        'c) conviene': 'sí: el ahorro supera al costo',
        'metodo': 'P = 700 kW fija; Qc = P(tan θ1 − tan θ2); la carga pasa a P/0.95 kVA y libera el resto.',
    }


def problema_11_95():
    """Fuente con 10 Ω y capacitor de acople de 40 nF; altavoz de 4 Ω + 80 mH; Vs = 4.6 V rms."""
    inductancia, capacitancia = 80e-3, 40e-9
    omega = 1 / math.sqrt(inductancia * capacitancia)
    return {
        'a) f [Hz]': omega / (2 * math.pi),
        'b) P [W]': 4.6**2 * 4 / (10 + 4) ** 2,
        'metodo': 'Las resistencias son fijas: P = Vs²·4/|14 + j(ωL − 1/ωC)|² es máxima cuando la reactancia '
        'se anula, ω = 1/√(LC); entonces P = Vs²·4/14².',
        'nota': 'No se puede elegir la carga conjugada; la máxima potencia posible es la de resonancia.',
    }


def problema_11_96():
    """Amplificador de impedancia de salida 40 + j8 Ω y 146 V en vacío a 300 Hz."""
    zth, vth = 40 + 8j, 146.0
    return {
        'a) ZL [Ω]': zth.conjugate(),
        'a) C [F]': 1 / (2 * math.pi * 300 * 8),
        'b) P [W]': vth**2 / (4 * zth.real),
        'metodo': 'ZL = ZTh∗ = 40 − j8 Ω (un capacitor de 1/(ωX) en serie con 40 Ω); Pmáx = VTh,rms²/(4RTh).',
        'nota': '146 V se toma eficaz; si fuera de pico, P sería la mitad.',
    }


def _red_11_97():
    return [
        ('Vs', 'a', '0', 240.0),
        ('Zl1', 'a', 'b', 0.1 + 1j),
        ('Zc', 'b', 'c', 100 + 20j),
        ('Zl2', 'c', '0', 0.1 + 1j),
    ]


def problema_11_97():
    """240∠0° V rms; dos conductores de 0.1 + j1 Ω cada uno; carga 100 + j20 Ω."""
    s = resolver(_red_11_97())
    return {
        'P carga [W]': s.potencia('Zc', RMS).real,
        'metodo': 'I = 240/(100.2 + j22); P = Irms²·100.',
    }

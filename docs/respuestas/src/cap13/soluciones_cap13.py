"""Soluciones de los problemas de fin de capítulo del capítulo 13, «Circuitos magnéticamente acoplados».

Cada función problema_13_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, «a–b» un elemento entre los nodos a y b, y una fuente de corriente «0→a» inyecta su corriente en a.

Convención de fasores: referencia coseno, x(t) = Re{X·e^(jωt)}. Una función del tiempo como A cos ωt da el pico; como
en el libro desde la sección 11.4, un fasor sin rótulo es eficaz (rms) y S = V·I∗. Cuando la elección cambia la
respuesta (potencias y energías), la clave o la nota dicen cuál se usó.

Las redes se resuelven con resolver(), un análisis nodal modificado cuyos elementos se escriben como en SPICE (el tipo
es la primera letra del nombre): Z (impedancia), I y V (fuentes independientes), E, G, F, H (fuentes controladas),
L (bobina acoplada), K (inductancia mutua entre dos bobinas L) y T (transformador ideal).

Puntos: en una bobina ('Lx', punto, otro, jωL) el primer nodo es el terminal con punto, como en una netlist de SPICE;
su corriente es la que entra por el punto, y su tensión, V(punto) − V(otro) = jωL·I + Σ jωM·I(otra). Así el signo de
cada término mutuo se obtiene de la lectura de los puntos: la nota de cada problema dice dónde está el punto de cada
bobina. En un transformador ideal ('Tx', d1, u1, d2, u2, n), d1 y d2 son los terminales con punto, n = N2/N1,
V(d2) − V(u2) = n·(V(d1) − V(u1)) y N1·I1 + N2·I2 = 0 con las dos corrientes entrando por los puntos.
"""

import cmath
import math

import numpy as np

TITULO = 'Circuitos magnéticamente acoplados'
ARCHIVO = 'cap13-circuitos-magneticamente-acoplados'
SECCIONES = {
    '13.2': range(1, 20),
    '13.3': range(20, 29),
    '13.4': range(29, 36),
    '13.5': range(36, 66),
    '13.6': range(66, 72),
    '13.7': range(72, 78),
    '13.8': range(78, 85),
    '13.9': range(85, 93),
    'Mayor extensión': range(93, 96),
}
PROBLEMAS = range(1, 96)

PICO = 0.5  # S = ½·V·I∗ con fasores de pico
RMS = 1.0  # S = V·I∗ con fasores eficaces
RAIZ3 = math.sqrt(3)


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


def coseno(amplitud, omega, fase_grados, constante=0.0):
    """Texto KaTeX de «C + A cos(ωt + φ)», entre signos de dólar."""
    fase = round(fase_grados, 10)
    argumento = f'{_numero(omega)}t'
    if abs(fase) > 1e-9:
        argumento += f' {"-" if fase < 0 else "+"} {_numero(abs(fase))}^\\circ'
    termino = f'{_numero(amplitud)}\\cos({argumento})'
    if constante:
        return f'${_numero(constante)} + {termino}$'
    return f'${termino}$'


def senoide(x, omega, escala=1.0):
    """Texto de la función del tiempo del fasor x (escala = √2 si x es eficaz)."""
    return coseno(escala * abs(x), omega, grados(x))


def instante(x, omega, t, escala=1.0):
    """Valor en t de la función del tiempo del fasor x: escala·Re{x·e^(jωt)}."""
    return escala * (complex(x) * cmath.exp(1j * omega * t)).real


def energia(inductancias, corrientes):
    """Energía ½·iᵀ·L·i de bobinas acopladas; L lleva +M y las corrientes entran por los puntos."""
    i = np.asarray(corrientes, dtype=float)
    return float(0.5 * i @ np.asarray(inductancias, dtype=float) @ i)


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

    def vab(self, a, b='0'):
        """Tensión entre dos nodos."""
        return self.v[a] - self.v[b]

    def primaria(self, nombre):
        """Corriente que entra por el punto del primario de un transformador ideal: −n·I2."""
        return -self.elementos[nombre][5] * self.i[nombre]

    def potencia(self, nombre, factor):
        """Potencia compleja absorbida por el elemento (convención pasiva); factor = PICO o RMS."""
        return complex(factor * self.tension(nombre) * self.i[nombre].conjugate())


def resolver(elementos, referencia='0'):
    """Análisis nodal modificado de una red de fasores; devuelve una Solucion.

    Elementos (el tipo es la primera letra del nombre, como en SPICE):
    ('Zx', a, b, z): impedancia; ('Ix', a, b, valor): fuente de corriente que lleva su corriente de a hacia b por
    dentro (inyecta en b); ('Vx', p, n, valor): V(p) − V(n) = valor; ('Ex', p, n, cp, cn, g): V(p) − V(n) =
    g·(V(cp) − V(cn)); ('Gx', p, n, cp, cn, g): corriente g·(V(cp) − V(cn)) de p hacia n por dentro; ('Fx', p, n, Vy,
    g): corriente g·I(Vy) de p hacia n por dentro; ('Hx', p, n, Vy, g): V(p) − V(n) = g·I(Vy); ('Lx', punto, otro,
    z): bobina de impedancia propia z = jωL, cuya corriente entra por el punto; ('Kx', 'La', 'Lb', zm): mutua
    zm = jωM entre dos bobinas; ('Tx', d1, u1, d2, u2, n): transformador ideal 1:n con los puntos en d1 y d2, cuya
    corriente es la que entra por d2. La corriente de una fuente de tensión (V, E, H) va de p hacia n por dentro de
    ella, como en SPICE.
    """
    sistema = _Sistema(elementos, referencia)
    for e in elementos:
        getattr(sistema, f'estampar_{e[0][0].lower()}')(e)
    return sistema.solucion()


class _Sistema:
    """Matriz y vector del análisis nodal modificado; un método estampar_X por cada tipo de elemento."""

    EXTREMOS = {'E': 4, 'G': 4, 'T': 4, 'K': 0}  # cuántos nodos tiene el elemento; los demás, 2

    def __init__(self, elementos, referencia):
        """Numera los nodos (sin la referencia) y las corrientes de rama de V, E, H, L y T."""
        self.elementos, self.referencia = elementos, referencia
        self.nodos = []
        for e in elementos:
            for n in e[1 : 1 + self.EXTREMOS.get(e[0][0], 2)]:
                if n != referencia and n not in self.nodos:
                    self.nodos.append(n)
        self.ramas = [e[0] for e in elementos if e[0][0] in 'VEHLT']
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

    def estampar_l(self, e):
        nombre, punto, otro, z = e
        self._corriente(punto, otro, nombre, 1.0)
        self._tension(nombre, punto, otro)
        self._suma(nombre, nombre, -z)

    def estampar_k(self, e):
        _, la, lb, zm = e
        self._suma(la, lb, -zm)
        self._suma(lb, la, -zm)

    def estampar_t(self, e):
        nombre, d1, u1, d2, u2, n = e
        self._corriente(d2, u2, nombre, 1.0)
        self._corriente(d1, u1, nombre, -n)
        self._tension(nombre, d2, u2)
        self._tension(nombre, d1, u1, -n)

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


def entrada(elementos, a, b='0'):
    """Impedancia vista entre a y b: se aplica 1 V y se mide la corriente que entra por a."""
    s = resolver([*elementos, ('Vprueba', a, b, 1.0)])
    return -1.0 / s.i['Vprueba']


def serie(inductancias, mutuas, signos):
    """Inductancia de bobinas en serie: Σ L + 2Σ s_i·s_j·M_ij (s = +1 si la corriente entra por el punto)."""
    total = sum(inductancias)
    for (i, j), m in mutuas.items():
        total += 2 * signos[i] * signos[j] * m
    return total


# --- Sección 13.2: inductancia mutua ---


def problema_13_1():
    """Bobinas de 6, 8 y 10 H en serie; mutuas 4 H (6–8), 5 H (8–10) y 2 H (6–10)."""
    signos = (1, -1, 1)
    return {
        'L [H]': serie((6, 8, 10), {(0, 1): 4, (1, 2): 5, (0, 2): 2}, signos),
        'metodo': 'L = ΣL + 2Σ(±M): la corriente entra por el punto en la de 6 H y en la de 10 H y sale por él en la '
        'de 8 H; 24 + 2(−4 − 5 + 2).',
        'nota': 'Puntos: 6 H a la izquierda, 8 H a la derecha, 10 H a la izquierda. Con la corriente de izquierda a '
        'derecha, el par 6–8 y el par 8–10 se oponen (−M) y el par 6–10 se suma (+M).',
    }


def problema_13_2():
    """Bobinas de 10, 12 y 8 H en serie; mutuas 6 H (10–12), 6 H (12–8) y 4 H (10–8)."""
    signos = (1, 1, -1)
    return {
        'L [H]': serie((10, 12, 8), {(0, 1): 6, (1, 2): 6, (0, 2): 4}, signos),
        'metodo': 'L = ΣL + 2Σ(±M) = 30 + 2(6 − 6 − 4).',
        'nota': 'Puntos: 10 H y 12 H a la izquierda, 8 H a la derecha. La corriente entra por el punto en las dos '
        'primeras (+M entre ellas) y sale por el de la de 8 H (−M con cada una de las otras).',
    }


def problema_13_3():
    """Serie aditiva 250 mH, serie opuesta 150 mH, L1 = 3L2."""
    aditiva, opuesta = 0.25, 0.15
    m = (aditiva - opuesta) / 4
    l2 = (aditiva + opuesta) / 2 / 4
    l1 = 3 * l2
    return {
        'L1 [H]': l1,
        'L2 [H]': l2,
        'M [H]': m,
        'k': m / math.sqrt(l1 * l2),
        'metodo': 'L1 + L2 ± 2M = 250 y 150 mH: 4M = 100 mH y L1 + L2 = 200 mH; con L1 = 3L2; k = M/√(L1L2).',
    }


def problema_13_4():
    """a) L1 y L2 en serie, la corriente entra por los dos puntos; b) en paralelo, con los dos puntos arriba."""
    return {
        'Leq a) [H]': '$L_1 + L_2 + 2M$',
        'Leq b) [H]': '$(L_1L_2 - M^2)/(L_1 + L_2 - 2M)$',
        'metodo': 'a) LTK: v = (L1 + M)di/dt + (L2 + M)di/dt. b) v = L1 di1/dt + M di2/dt = M di1/dt + L2 di2/dt; '
        'se despejan di1/dt y di2/dt y Leq = v/(di1/dt + di2/dt).',
        'nota': 'En a) la corriente entra por el punto de L1 y, después de recorrerla, por el de L2: las dos mutuas '
        'suman. En b) los dos puntos están en el borne superior, y las dos corrientes entran por ellos. Las pruebas '
        'comparan las dos fórmulas con el análisis nodal y con ngspice para valores de ejemplo.',
    }


def problema_13_5():
    """L1 = 25 mH, L2 = 60 mH, k = 0.5: máxima inductancia en serie y en paralelo."""
    l1, l2 = 25e-3, 60e-3
    m = 0.5 * math.sqrt(l1 * l2)
    return {
        'M [H]': m,
        'Leq serie [H]': l1 + l2 + 2 * m,
        'Leq paralelo [H]': (l1 * l2 - m**2) / (l1 + l2 - 2 * m),
        'metodo': 'M = k√(L1L2); la máxima es la conexión aditiva: serie L1 + L2 + 2M, paralelo '
        '(L1L2 − M²)/(L1 + L2 − 2M).',
    }


def _red_13_6(omega=2000.0):
    l1, l2 = 40e-3, 5e-3
    m = 0.6 * math.sqrt(l1 * l2)
    return omega, l1, l2, m


def problema_13_6():
    """L1 = 40 mH (punto arriba), L2 = 5 mH (punto abajo), k = 0.6; v1 = 10 cos 2000t, i2 = 2 sen 2000t."""
    omega, l1, l2, m = _red_13_6()
    v1, i2 = 10.0, fasor(2, -90)
    i1 = (v1 + 1j * omega * m * i2) / (1j * omega * l1)
    v2 = 1j * omega * l2 * i2 - 1j * omega * m * i1
    return {
        'I1 [A]': i1,
        'i1(t) [A]': senoide(i1, omega),
        'V2 [V]': v2,
        'v2(t) [V]': senoide(v2, omega),
        'metodo': 'V1 = jωL1I1 − jωMI2 y V2 = jωL2I2 − jωMI1 (fasores de pico, ωL1 = 80 Ω, ωL2 = 10 Ω, ωM = 16.97 Ω).',
        'nota': 'i1 entra por el punto de L1 (arriba); i2 entra por el borne de arriba de L2, que no tiene punto '
        '(está abajo): las corrientes entran por terminales opuestos y las mutuas llevan signo menos.',
    }


def _red_13_7():
    return [
        ('Vs', 'a', '0', 12.0),
        ('Z2', 'a', 'b', 2.0),
        ('L1', 'b', '0', 6j),
        ('L2', '0', 'c', 4j),
        ('K12', 'L1', 'L2', 1j),
        ('Z1', 'c', 'd', 1.0),
        ('Zc', 'd', 'e', -1j),
        ('Zo', 'e', '0', 1.0),
    ]


def problema_13_7():
    """12∠0° V, 2 Ω, j6 Ω (punto arriba) acoplada (j1 Ω) con j4 Ω (punto abajo) que alimenta 1 Ω, −j1 Ω y 1 Ω (Vo)."""
    s = resolver(_red_13_7())
    return {
        'Vo [V]': s.v['e'],
        'metodo': 'Lazos (o nodal con las bobinas como ramas): Z1 = 2 + j6, Z2 = 2 − j1 + j4, ±jM = j1.',
        'nota': 'Punto del primario arriba y del secundario abajo. Con las corrientes de malla en sentido horario, '
        'las dos entran por los puntos (la del secundario sube por la bobina), y la mutua lleva +j1 en las dos '
        'ecuaciones.',
    }


def _red_13_8():
    omega = 4.0
    return omega, [
        ('Vs', 'a', '0', 2.0),
        ('Z4', 'a', 'b', 4.0),
        ('L1', 'b', '0', zl(2, omega)),
        ('L2', 'c', '0', zl(1, omega)),
        ('K12', 'L1', 'L2', zl(1, omega)),
        ('Z2', 'c', '0', 2.0),
    ]


def problema_13_8():
    """2 cos 4t, 4 Ω, 2 H a tierra acoplada (1 H) con 1 H a tierra en paralelo con 2 Ω (v); puntos arriba."""
    omega, red = _red_13_8()
    s = resolver(red)
    return {
        'V [V]': s.v['c'],
        'v(t) [V]': senoide(s.v['c'], omega),
        'metodo': 'A ω = 4: j8, j4 y jωM = j4 Ω; dos lazos acoplados sólo por la mutua; fasores de pico.',
        'nota': 'Los dos puntos están arriba; las corrientes de malla horarias bajan por la de 2 H (entra por el '
        'punto) y suben por la de 1 H (sale por el punto): la mutua lleva −j4 en las ecuaciones de lazo.',
    }


def _red_13_9():
    return [
        ('Vs', 'a', '0', fasor(8, 30)),
        ('Z1', 'a', 'b', 2.0),
        ('L1', '0', 'b', 4j),
        ('L2', '0', 'c', 4j),
        ('K12', 'L1', 'L2', 1j),
        ('Z2', 'c', 'd', 2.0),
        ('Zc', 'd', '0', -1j),
        ('Is', '0', 'd', 2.0),
    ]


def problema_13_9():
    """8∠30° V, 2 Ω, j4 Ω (punto abajo) acoplada (j1) con j4 Ω (punto abajo); 2 Ω (Vx), −j1 Ω y 2∠0° A."""
    s = resolver(_red_13_9())
    return {
        'Vx [V]': s.vab('c', 'd'),
        'metodo': 'Nodal con las bobinas como ramas (o lazos): la fuente de corriente fija la malla de la derecha.',
        'nota': 'Los dos puntos están abajo. Las mallas de la izquierda y del medio, horarias, bajan por la bobina '
        'de la izquierda (sale por el punto) y suben por la del medio (entra por el punto): la mutua lleva −j1. '
        'Primario y secundario no están unidos; Vx no depende de unir sus referencias.',
    }


def _red_13_10():
    omega = 2.0
    return omega, [
        ('Vs', 'a', '0', 24.0),
        ('L1', 'a', '0', zl(2, omega)),
        ('L2', 'b', '0', zl(2, omega)),
        ('K12', 'L1', 'L2', zl(0.5, omega)),
        ('Zc', 'b', '0', zc(0.5, omega)),
    ]


def problema_13_10():
    """24 cos 2t sobre 2 H (punto arriba), acoplada (0.5 H) con 2 H (punto arriba) cargada con 0.5 F (vo)."""
    omega, red = _red_13_10()
    s = resolver(red)
    return {
        'Vo [V]': s.v['b'],
        'vo(t) [V]': senoide(s.v['b'], omega),
        'metodo': 'A ω = 2: j4, j4, jωM = j1 y −j1 Ω; el secundario es j4 en serie con −j1 y la tensión mutua j1·I1.',
        'nota': 'Los dos puntos están arriba: la corriente del primario entra por el punto y la del secundario '
        '(horaria) sale por el suyo, de modo que la mutua lleva −j1 en las ecuaciones de lazo.',
    }


def _red_13_11():
    omega = 600.0
    return omega, [
        ('Is', '0', 'a', 4.0),
        ('Z200', 'a', '0', 200.0),
        ('L1', 'a', 'b', zl(0.8, omega)),
        ('L2', '0', 'b', zl(1.2, omega)),
        ('K12', 'L1', 'L2', zl(0.6, omega)),
        ('Zc', 'b', 'c', zc(12e-6, omega)),
        ('Z150', 'c', 'd', 150.0),
        ('Vs', 'd', '0', fasor(110, 30)),
    ]


def problema_13_11():
    """Fuente is = 4 cos 600t, 200 Ω, 800 mH (punto a la izquierda), 1200 mH a tierra (punto abajo), 12 µF, 150 Ω."""
    omega, red = _red_13_11()
    s = resolver(red)
    ix = -s.i['L2']
    return {
        'Ix [A]': ix,
        'ix(t) [A]': senoide(ix, omega),
        'metodo': 'Mallas a ω = 600: j480, j720, jωM = j360 y −j138.9 Ω; la fuente de corriente fija la malla de la '
        'izquierda; fasores de pico.',
        'nota': 'El enunciado da «ix = 4 cos 600t A y vx = 110 cos(600t + 30°)»: se leen como is y vs, las fuentes de '
        'la figura (ix es la incógnita). La corriente de la bobina de 800 mH entra por su punto; ix baja por la de '
        '1200 mH hacia su punto, que está abajo: entra por él también, y la mutua suma (+j360·I).',
    }


def _red_13_12(omega=1.0):
    return [
        ('L0', 'p', 'a', zl(2, omega)),
        ('L1', 'a', '0', zl(6, omega)),
        ('L2', 'g', 'c', zl(8, omega)),
        ('K12', 'L1', 'L2', zl(4, omega)),
        ('L3', 'c', 'g', zl(10, omega)),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_12():
    """2 H en serie con 6 H, acoplada (4 H) con 8 H cerrada sobre 10 H."""
    leq = (entrada(_red_13_12(), 'p') / 1j).real
    return {
        'Leq [H]': leq,
        'metodo': 'Impedancia reflejada: Leq = 2 + 6 − M²/(8 + 10) = 8 − 16/18.',
        'nota': 'El resultado no depende de los puntos (M aparece al cuadrado); el secundario está aislado del '
        'primario.',
    }


def _red_13_13():
    return [
        ('Vs', 'a', '0', 16.0),
        ('Z4', 'a', 'b', 4.0),
        ('L1', '0', 'b', 5j),
        ('L2', 'c', '0', 5j),
        ('K12', 'L1', 'L2', 2j),
        ('Z4b', 'c', 'd', 4.0),
        ('Zc', 'd', 'e', -1j),
        ('Zl', 'e', '0', 2j),
    ]


def problema_13_13():
    """16∠0° V, 4 Ω, j5 Ω (punto abajo) acoplada (j2) con j5 Ω (punto arriba), 4 Ω, −j1 Ω y j2 Ω."""
    z = entrada(_red_13_13()[1:], 'a')
    return {
        'Z [Ω]': z,
        'metodo': 'Z = 4 + j5 + ω²M²/(4 + j5 − j1 + j2) = 4 + j5 + 4/(4 + j6).',
        'nota': 'La impedancia reflejada no depende de los puntos (M al cuadrado).',
    }


def _red_13_14():
    return [
        ('Vs', 's', '0', 10j),
        ('Z5', 's', 'p', 5.0),
        ('L1', 'p', 'a', 6j),
        ('L2', 'q', 'a', 8j),
        ('K12', 'L1', 'L2', 2j),
        ('Zc', 'q', 'r', -3j),
        ('Z2', 'r', '0', 2.0),
        ('Is', '0', 'r', 4.0),
    ]


def problema_13_14():
    """10∠90° V, 5 Ω, j6 Ω (punto a la izquierda) hasta a, j8 Ω (punto a la derecha), −j3 Ω, 2 Ω ∥ 4∠0° A."""
    vth, zth = thevenin(_red_13_14(), 'a')
    return {
        'VTh [V]': vth,
        'ZTh [Ω]': zth,
        'metodo': 'VTh: lazo único (a abierto) con L1 + L2 − 2M en serie; ZTh: corriente de cortocircuito de a a b.',
        'nota': 'Puntos en los extremos exteriores (izquierda de j6, derecha de j8): una corriente que recorre las '
        'dos bobinas entra por un punto y sale por el otro, y la mutua resta (j6 + j8 − 2·j2).',
    }


def _red_13_15():
    return [
        ('Vs', 's', '0', fasor(60, 30)),
        ('Z20', 's', 'm', 20.0),
        ('L1', '0', 'm', 10j),
        ('L2', 'a', 'm', 20j),
        ('K12', 'L1', 'L2', 5j),
    ]


def problema_13_15():
    """60∠30° V, 20 Ω, j10 Ω a tierra (punto abajo), j20 Ω hasta a (punto en a), mutua j5 Ω."""
    vth, zth = thevenin(_red_13_15(), 'a')
    return {
        'IN [A]': vth / zth,
        'ZN [Ω]': zth,
        'metodo': 'IN: corriente de cortocircuito de a a b; ZN = VTh/IN; nodal con las bobinas como ramas.',
        'nota': 'La corriente que baja por j10 sale por su punto (abajo); la que va hacia a por j20 entra por su '
        'punto (en a): la mutua cambia de signo según el sentido de cada corriente de malla.',
    }


def _red_13_16():
    return [
        ('Vs', 's', '0', 80.0),
        ('Z8', 's', 'p', 8.0),
        ('Zc', 'p', 'q', -2j),
        ('L1', 'q', '0', 4j),
        ('L2', 'a', 'b', 6j),
        ('K12', 'L1', 'L2', 1j),
        ('Z2', 'a', 'b', 2.0),
        ('Vb', 'b', '0', 0.0),
    ]


def problema_13_16():
    """80∠0° V, 8 Ω, −j2 Ω, j4 Ω (punto arriba) acoplada (j1) con j6 Ω (punto arriba) ∥ 2 Ω entre a y b."""
    vth, zth = thevenin(_red_13_16(), 'a', 'b')
    return {
        'IN [A]': vth / zth,
        'ZN [Ω]': zth,
        'metodo': 'Cortocircuito en a-b: el secundario queda j6 en corto; IN = jωM·I1/(j6) con I1 de la malla '
        'primaria con la reflejada; ZN = VTh/IN.',
        'nota': 'Los dos puntos están arriba: IN, de a hacia b por fuera, es la corriente que sale por el punto del '
        'secundario. El secundario no tiene conexión con el primario; su borne b se une a la referencia con una '
        'fuente de 0 V, por la que no circula corriente.',
    }


def _red_13_17():
    omega = 40 / 15e-3
    m = 0.6 * math.sqrt(12e-3 * 30e-3)
    return omega, [
        ('Z10', 'p', 'm', 10.0),
        ('L1', 'm', '0', zl(12e-3, omega)),
        ('L2', '0', 'n', zl(30e-3, omega)),
        ('K12', 'L1', 'L2', zl(m, omega)),
        ('Z60', 'n', 'o', 60.0),
        ('Zl', 'o', '0', 40j),
    ]


def problema_13_17():
    """10 Ω, 12 mH (punto arriba), k = 0.6 con 30 mH (punto abajo), 60 Ω y ZL = j40 Ω (15 mH)."""
    omega, red = _red_13_17()
    return {
        'ω [rad/s]': omega,
        'Zent [Ω]': entrada(red, 'p'),
        'metodo': 'ω = 40/0.015 = 2667 rad/s; M = 0.6√(12·30) mH; Zent = 10 + jωL1 + ω²M²/(60 + jωL2 + j40).',
        'nota': 'La impedancia reflejada no depende de los puntos.',
    }


def _red_13_18():
    return [
        ('Vs', 's', '0', 120.0),
        ('Zc', 's', 'p', -4j),
        ('L1', 'p', 'm', 5j),
        ('L2', 'q', 'm', 20j),
        ('K12', 'L1', 'L2', 0.5 * math.sqrt(5 * 20) * 1j),
        ('Zm', 'm', '0', 4 + 6j),
        ('Zl', 'q', 'a', 2j),
    ]


def problema_13_18():
    """120∠0° V, −j4 Ω, j5 y j20 Ω (puntos arriba, k = 0.5) unidas abajo y a tierra por 4 + j6 Ω; j2 Ω hasta Z."""
    vth, zth = thevenin(_red_13_18(), 'a')
    return {
        'VTh [V]': vth,
        'ZTh [Ω]': zth,
        'metodo': 'jωM = 0.5√(5·20) j = j5 Ω; VTh con a abierto (sólo circula la malla de la fuente); ZTh con la '
        'corriente de cortocircuito.',
        'nota': 'Los dos puntos están arriba. Con a abierto la corriente baja por j5 (entra por su punto) y en j20 '
        'induce j5·I con el + en su punto: VTh = Vm + j5·I. Con carga, la corriente que sube por j20 sale por su '
        'punto.',
    }


def problema_13_19():
    """j40 Ω (punto abajo, I1 entra arriba) y j30 Ω (punto arriba, I2 entra arriba), mutua j25 Ω."""
    l1, l2, m = 40j, 30j, -25j
    return {
        'Za [Ω]': l1 - m,
        'Zb [Ω]': l2 - m,
        'Zc [Ω]': m,
        'metodo': 'T equivalente con los bornes inferiores comunes: Za = j(ωL1 − ωM), Zb = j(ωL2 − ωM), Zc = jωM, '
        'con M = −25 Ω porque los puntos están en extremos opuestos.',
        'nota': 'I1 entra por el borne sin punto de j40 e I2 por el borne con punto de j30: V1 = j40I1 − j25I2 y '
        'V2 = −j25I1 + j30I2. La T tiene j65 Ω en el primario, j55 Ω en el secundario y −j25 Ω en la rama común '
        '(un capacitor a una frecuencia dada).',
    }


# --- Sección 13.3: energía en un circuito acoplado ---


def _red_13_20():
    omega = 1000.0
    return omega, [
        ('Is', '0', 'a', 3j),
        ('Z4', 'a', '0', 4.0),
        ('L1', 'a', 'b', 10j),
        ('Zc', 'b', '0', -5j),
        ('L2', 'b', 'c', 10j),
        ('K12', 'L1', 'L2', 5j),
        ('Z8', 'c', 'd', 8.0),
        ('Vs', 'd', '0', 20.0),
    ]


def problema_13_20():
    """3∠90° A ∥ 4 Ω; j10 Ω (punto a la izquierda); −j5 Ω a tierra (I3); j10 Ω (punto a la izquierda), 8 Ω, 20∠0° V."""
    omega, red = _red_13_20()
    s = resolver(red)
    i1, i2, i3 = s.i['L1'], s.i['L2'], s.i['Zc']
    inductancia = 10e-3
    matriz = [[inductancia, 0.5 * inductancia], [0.5 * inductancia, inductancia]]
    t = 2e-3
    w = energia(matriz, [instante(i1, omega, t, math.sqrt(2)), instante(i2, omega, t, math.sqrt(2))])
    return {
        'I1 [A]': i1,
        'I2 [A]': i2,
        'I3 [A]': i3,
        'w(2 ms) [J]': w,
        'metodo': 'Nodal con las bobinas como ramas; L1 = L2 = 10 mH, M = 0.5·10 mH; w = ½L1i1² + ½L2i2² + Mi1i2 '
        'con i = √2·Re(I·e^(jωt)) en t = 2 ms.',
        'nota': 'Los dos puntos están a la izquierda e I1 e I2 entran por ellos: la mutua suma (+j5 Ω y +Mi1i2). Los '
        'fasores de las fuentes son eficaces (sin rótulo, desde 11.4); si se leyeran como de pico, la energía sería '
        'la mitad.',
    }


def _red_13_21():
    return [
        ('Vs', 's', '0', fasor(36, 30)),
        ('Z5', 's', 'p', 5.0),
        ('L1', 'p', 'm', 6j),
        ('L2', 'q', 'm', 3j),
        ('K12', 'L1', 'L2', 1j),
        ('Z2', 'm', '0', 2.0),
        ('Zc', 'q', 'r', -4j),
        ('Z4', 'r', '0', 4.0),
    ]


def problema_13_21():
    """36∠30° V, 5 Ω, j6 Ω y j3 Ω (puntos arriba, j1) unidas abajo y a tierra por 2 Ω; −j4 Ω y 4 Ω."""
    s = resolver(_red_13_21())
    return {
        'I1 [A]': s.i['L1'],
        'I2 [A]': s.i['Z4'],
        'P 4 Ω [W]': s.potencia('Z4', RMS).real,
        'con fasor de pico: P 4 Ω [W]': s.potencia('Z4', PICO).real,
        'metodo': 'Mallas horarias: (7 + j6)I1 − 2I2 − jI2 = 36∠30° y −2I1 − jI1 + (6 + j3 − j4)I2 = 0; P = |I2|²·4.',
        'nota': 'I1 baja por j6 y entra por su punto; I2 sube por j3 y sale por el suyo: la mutua lleva −j1. El '
        'enunciado no dice si el fasor de la fuente es de pico o eficaz, y admite las dos lecturas; las corrientes '
        'son las mismas en ambas. La respuesta principal lo toma eficaz, como el libro desde la sección 11.4, así que '
        'P = |I2|²·R sin ½; el valor marcado «con fasor de pico» lo toma de pico, P = ½|I2|²·R, la mitad.',
    }


def _red_13_22():
    return [
        ('Vs', 's', '0', 50.0),
        ('Zc', 's', 'r', -50j),
        ('L1', 's', 'm', 40j),
        ('L2', 'r', 'm', 60j),
        ('L3', '0', 'm', 80j),
        ('K12', 'L1', 'L2', 20j),
        ('K13', 'L1', 'L3', 10j),
        ('K23', 'L2', 'L3', 30j),
        ('Z100', 'r', '0', 100.0),
    ]


def problema_13_22():
    """50∠0° V; −j50 Ω arriba (Io); j40 (punto a la izquierda), j60 (punto a la derecha) y j80 (punto abajo)."""
    s = resolver(_red_13_22())
    return {
        'Io [A]': s.i['Zc'],
        'metodo': 'Nodal con las tres bobinas como ramas y sus tres mutuas (j20, j10, j30 Ω); Io = (Vs − Vr)/(−j50).',
        'nota': 'Los puntos de j40 (izquierda) y j60 (derecha) quedan en los extremos que no tocan el nodo central; '
        'el de j80 queda abajo, en la referencia. Con las corrientes entrando por los puntos, las tres mutuas suman; '
        'cada signo de las ecuaciones de lazo se obtiene al comparar el sentido de la malla con esos puntos.',
    }


def _red_13_23():
    omega = 10.0
    return omega, [
        ('Vs', 's', '0', 12.0),
        ('L1', 's', 'm', zl(0.5, omega)),
        ('Zc', 'm', '0', zc(25e-3, omega)),
        ('L2', 'm', 'n', zl(1, omega)),
        ('K12', 'L1', 'L2', zl(0.2, omega)),
        ('Z5', 'n', '0', 5.0),
    ]


def problema_13_23():
    """12 cos 10t, 0.5 H (punto a la izquierda), 25 mF a tierra, 1 H (punto a la izquierda), 5 Ω; M = 0.2 H."""
    omega, red = _red_13_23()
    s = resolver(red)
    i1, i2 = s.i['L1'], s.i['L2']
    t = 15e-3
    w = energia([[0.5, 0.2], [0.2, 1.0]], [instante(i1, omega, t), instante(i2, omega, t)])
    return {
        'i1(t) [A]': senoide(i1, omega),
        'i2(t) [A]': senoide(i2, omega),
        'w(15 ms) [J]': w,
        'metodo': 'Mallas a ω = 10 (j5, −j4, j10, jωM = j2 Ω; fasores de pico); w = ½(0.5)i1² + ½(1)i2² + 0.2i1i2.',
        'nota': 'i1 e i2 entran por los puntos (los dos a la izquierda de su bobina): la mutua suma.',
    }


def _red_13_24():
    omega = 4.0
    return omega, [
        ('Vs', 's', '0', 12.0),
        ('Z2', 's', 'p', 2.0),
        ('L1', 'p', '0', zl(4, omega)),
        ('L2', 'g', 'q', zl(2, omega)),
        ('K12', 'L1', 'L2', zl(1, omega)),
        ('Zc', 'q', 'g', zc(0.25, omega)),
        ('Z1', 'q', 'g', 1.0),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_24():
    """12 cos 4t, 2 Ω, 4 H (punto arriba) acoplada (1 H) con 2 H (punto abajo) ∥ ¼ F ∥ 1 Ω (vo)."""
    omega, red = _red_13_24()
    s = resolver(red)
    vo = s.vab('q', 'g')
    t = 2.0
    i1, i2 = instante(s.i['L1'], omega, t), instante(s.i['L2'], omega, t)
    return {
        'k': 1 / math.sqrt(4 * 2),
        'Vo [V]': vo,
        'vo(t) [V]': senoide(vo, omega),
        'w(2 s) [J]': energia([[4, 1], [1, 2]], [i1, i2]),
        'metodo': 'k = M/√(L1L2); a ω = 4: j16, j8, jωM = j4, −j1 Ω; nodal con las bobinas como ramas (pico); '
        'w = ½L1i1² + ½L2i2² + Mi1i2 con las corrientes que entran por los puntos.',
        'nota': 'Punto del primario arriba y del secundario abajo; en la energía, i2 es la corriente que entra por el '
        'punto del secundario (sube por la bobina), y con esa referencia el término mutuo es +Mi1i2.',
    }


def _red_13_25(fuente=True):
    omega = 2.0
    red = [
        ('Zc', 'a', 'x', zc(0.5, omega)),
        ('Z2', 'x', '0', 2.0),
        ('Z1', 'a', 'p', 1.0),
        ('L1', 'p', '0', zl(1, omega)),
        ('L2', 'q', 'g', zl(1, omega)),
        ('K12', 'L1', 'L2', zl(0.5, omega)),
        ('Z3', 'q', 'r', 3.0),
        ('L3', 'r', 'g', zl(2, omega)),
        ('Vg', 'g', '0', 0.0),
    ]
    if fuente:
        red += [('Vs', 's', '0', fasor(12, -90)), ('Z4', 's', 'a', 4.0)]
    return omega, red


def problema_13_25():
    """12 sen 2t, 4 Ω hasta a; de a a b: 0.5 F + 2 Ω ∥ (1 Ω + 1 H); la 1 H acoplada (k = 0.5) con 1 H, 3 Ω y 2 H."""
    omega, red = _red_13_25(fuente=False)
    zab = entrada(red, 'a')
    omega, red = _red_13_25()
    io = resolver(red).i['Z4']
    return {
        'Zab [Ω]': zab,
        'Io [A]': io,
        'io(t) [A]': senoide(io, omega),
        'metodo': 'A ω = 2: −j1, j2, j2, j4 y jωM = j1 Ω; Zab = (2 − j1) ∥ [1 + j2 + 1/(3 + j6)]; Io = Vs/(4 + Zab) '
        'con Vs = 12∠−90° (pico).',
        'nota': 'Los dos puntos están arriba; como el secundario no tiene otra conexión, la impedancia reflejada '
        'ω²M²/Z22 no depende de ellos.',
    }


def _red_13_26(punto_abajo=False):
    zm = 0.601 * math.sqrt(20 * 40) * 1j
    secundaria = ('L2', 'g', 'c', 40j) if punto_abajo else ('L2', 'c', 'g', 40j)
    return [
        ('Is', '0', 'a', fasor(4, 60)),
        ('Z50', 'a', '0', 50.0),
        ('Zc', 'a', 'b', -30j),
        ('L1', 'b', '0', 20j),
        secundaria,
        ('K12', 'L1', 'L2', zm),
        ('Z10', 'c', 'g', 10.0),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_26():
    """4∠60° A ∥ 50 Ω, −j30 Ω, j20 Ω (punto arriba), k = 0.601 con j40 Ω (punto arriba) cargada con 10 Ω (Io)."""
    io = resolver(_red_13_26()).i['Z10']
    io_b = resolver(_red_13_26(punto_abajo=True)).i['Z10']
    return {
        'Io [A]': io,
        'Io, punto abajo [A]': io_b,
        'metodo': 'jωM = 0.601√(20·40) j = j17 Ω; nodal con las bobinas como ramas; Io = V10/10.',
        'nota': 'Con los dos puntos arriba, Io sale por el punto del secundario. Al pasar el punto del secundario '
        'abajo, la tensión inducida cambia de signo y Io también (mismo módulo, 180° de diferencia): la impedancia '
        'reflejada no cambia.',
    }


def _red_13_27():
    omega = 20.0
    return omega, [
        ('Vs', 's', '0', 40.0),
        ('Z8', 's', 'p', 8.0),
        ('L1', 'p', '0', zl(1, omega)),
        ('L2', 'q', '0', zl(2, omega)),
        ('K12', 'L1', 'L2', zl(0.5, omega)),
        ('Z50', 'q', '0', 50.0),
        ('Z10', 's', 'q', 10.0),
    ]


def problema_13_27():
    """40 cos 20t; 8 Ω a 1 H (punto arriba); 10 Ω de la fuente a 2 H (punto arriba) ∥ 50 Ω; M = 0.5 H."""
    _, red = _red_13_27()
    s = resolver(red)
    return {
        'P 50 Ω [W]': s.potencia('Z50', PICO).real,
        'metodo': 'A ω = 20: j20, j40, jωM = j10 Ω; nodal con las bobinas como ramas; P = ½|V|²/50 (pico).',
        'nota': 'Las dos bobinas van del borne con punto (arriba) a la línea común de abajo: las corrientes que bajan '
        'por ellas entran por los puntos y la mutua suma.',
    }


def _red_13_28(x, vs=1.0):
    return [
        ('Vs', 's', '0', vs),
        ('Z8', 's', 'p', 8.0),
        ('Zx', 'p', 'q', -1j * x),
        ('L1', 'q', '0', 12j),
        ('L2', 'r', 'g', 15j),
        ('K12', 'L1', 'L2', 10j),
        ('Z20', 'r', 'g', 20.0),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_28():
    """Vs, 8 Ω, −jX, j12 Ω (punto arriba), mutua j10 Ω con j15 Ω (punto arriba) cargada con 20 Ω."""
    reflejada = 10**2 / (20 + 15j)
    x = 12 + reflejada.imag
    return {
        'X [Ω]': x,
        'metodo': 'P20 = |jωM·I1/(20 + j15)|²·20 crece con |I1|: se anula la reactancia de Zent = 8 + j12 − jX + '
        '100/(20 + j15) = 11.2 + j(9.6 − X).',
        'nota': 'La carga de 20 Ω es fija; sólo X se ajusta, y el máximo no depende de Vs ni de los puntos.',
    }


def _k_13_29():
    """Las dos soluciones de k para |I1| = 8 A: |10 + j30 + y(20 − j50)| = 165/8, con y = ω²M²/2900."""
    modulo = 165 / 8
    a, b, c = 2900.0, -2600.0, 1000.0 - modulo**2
    raices = [(-b - math.sqrt(b * b - 4 * a * c)) / (2 * a), (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)]
    return [math.sqrt(2900 * y) / 1000 / math.sqrt(30e-3 * 50e-3) for y in raices]


def _red_13_29(k):
    omega = 1000.0
    m = k * math.sqrt(30e-3 * 50e-3)
    return (
        omega,
        m,
        [
            ('Vs', 's', '0', 165.0),
            ('Z10', 's', 'p', 10.0),
            ('L1', 'p', '0', zl(30e-3, omega)),
            ('L2', 'q', 'g', zl(50e-3, omega)),
            ('K12', 'L1', 'L2', zl(m, omega)),
            ('Z20', 'q', 'g', 20.0),
            ('Vg', 'g', '0', 0.0),
        ],
    )


def problema_13_29():
    """165 cos 1000t, 10 Ω, 30 mH (punto arriba), coeficiente k con 50 mH (punto arriba) cargada con 20 Ω."""
    ks, energias = _k_13_29(), []
    for k in ks:
        omega, m, red = _red_13_29(k)
        s = resolver(red)
        i1, i2 = instante(s.i['L1'], omega, 1.5), instante(s.i['L2'], omega, 1.5)
        energias.append(energia([[30e-3, m], [m, 50e-3]], [i1, i2]))
    return {
        'k': ks,
        'w(1.5 s) [J]': energias,
        'metodo': '½|I1|²·10 = 320 W da |I1| = 8 A y |Zent| = 165/8; Zent = 10 + j30 + ω²M²/(20 + j50) lleva a una '
        'cuadrática en ω²M² con dos raíces; w = ½L1i1² + ½L2i2² + Mi1i2 en t = 1.5 s (pico).',
        'nota': 'Hay dos valores de k que cumplen (los dos menores que 1); se da la energía de cada uno, en el mismo '
        'orden. Con los dos puntos arriba, i2 es la corriente que entra por el punto del secundario.',
    }


def _red_13_30():
    return [
        ('Z40', 'i', 'p', 40j),
        ('Z25', 'p', 'q', 25.0),
        ('L1', 'q', '0', 30j),
        ('L2', 'r', 'g', 20j),
        ('K12', 'L1', 'L2', 10j),
        ('Z8', 'r', 's', 8.0),
        ('Zc', 's', 'g', -6j),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_30():
    """j40 Ω, 25 Ω, j30 Ω (punto arriba), mutua j10 Ω con j20 Ω (punto arriba), 8 Ω y −j6 Ω."""
    reflejada = 10**2 / (20j + 8 - 6j)
    t = 40j + 25 + (30j - 10j) + par(10j, 20j - 10j + 8 - 6j)
    return {
        'Zent a) [Ω]': 40j + 25 + 30j + reflejada,
        'Zent b) [Ω]': t,
        'metodo': 'a) Zent = j40 + 25 + j30 + ω²M²/(j20 + 8 − j6). b) T: j20 Ω y j10 Ω en serie y j10 Ω común: '
        'Zent = j40 + 25 + j20 + j10 ∥ (j10 + 8 − j6).',
        'nota': 'Los dos puntos están arriba, así que la T lleva +M en la rama común; los dos métodos coinciden.',
    }


def problema_13_31():
    """L1 = 15 H y L2 = 20 H con los puntos arriba, M = 5 H."""
    l1, l2, m = 15.0, 20.0, 5.0
    d = l1 * l2 - m**2
    return {
        'T: La, Lb, Lc [H]': [l1 - m, l2 - m, m],
        'Π: LA, LB, LC [H]': [d / (l2 - m), d / (l1 - m), d / m],
        'metodo': 'T: La = L1 − M, Lb = L2 − M, Lc = M. Π: LA = (L1L2 − M²)/(L2 − M), LB = (L1L2 − M²)/(L1 − M), '
        'LC = (L1L2 − M²)/M.',
        'nota': 'La es la rama serie del primario y Lb la del secundario; en la Π, LA y LB son las ramas en paralelo '
        'con cada puerto y LC la rama serie. Los puntos en el mismo extremo dan M positiva.',
    }


def problema_13_32():
    """Dos transformadores La–La y Lb–Lb en cascada (lazo medio con La y Lb), cargados con R; puntos arriba."""
    return {
        'Zent [Ω]': '$\\dfrac{\\omega^2R(L_a^2 + L_aL_b - M_a^2) + j\\omega^3(L_a^2L_b + L_aL_b^2 - L_aM_b^2 - '
        'L_bM_a^2)}{\\omega^2(L_aL_b + L_b^2 - M_b^2) - j\\omega R(L_a + L_b)}$',
        'metodo': 'Se refleja dos veces: Z lazo medio = jωLa + jωLb + ω²Mb²/(R + jωLb) y Zent = jωLa + '
        'ω²Ma²/Z lazo medio; al simplificar se obtiene la expresión pedida.',
        'nota': 'Las pruebas comparan la fórmula con ngspice para valores de ejemplo. Los puntos '
        'no influyen: Ma y Mb aparecen al cuadrado.',
    }


def _red_13_33():
    return [
        ('Z10', 'i', 'p', 10.0),
        ('L1', 'p', '0', 12j),
        ('L2', 'g', 'q', 40j),
        ('K12', 'L1', 'L2', 15j),
        ('Z20', 'q', 'r', 20.0),
        ('Zc', 'r', 'g', -5j),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_33():
    """10 Ω, j12 Ω (punto arriba), mutua j15 Ω con j40 Ω (punto abajo), 20 Ω y −j5 Ω."""
    return {
        'Zent [Ω]': entrada(_red_13_33(), 'i'),
        'metodo': 'Zent = 10 + j12 + ω²M²/(20 + j40 − j5) = 10 + j12 + 225/(20 + j35).',
        'nota': 'El punto del secundario está abajo, pero la impedancia reflejada no depende de los puntos.',
    }


def _red_13_34():
    return [
        ('Z1', 'i', 'p', 1.0),
        ('L1', 'p', 'm', 12j),
        ('L2', 'q', 'm', 10j),
        ('K12', 'L1', 'L2', 6j),
        ('Zc', 'm', '0', -2j),
        ('Z8', 'q', 'r', 8.0),
        ('Zl', 'r', '0', 4j),
    ]


def problema_13_34():
    """1 Ω, j12 Ω y j10 Ω (puntos arriba, mutua j6) unidas abajo y a tierra por −j2 Ω; 8 Ω y j4 Ω."""
    return {
        'Z [Ω]': entrada(_red_13_34(), 'i'),
        'metodo': 'Mallas: (1 + j12 − j2)I1 − (−j2 + j6)I2 = V y −(−j2 + j6)I1 + (j10 − j2 + 8 + j4)I2 = 0; Z = V/I1.',
        'nota': 'Los dos puntos están arriba: la malla 1 baja por j12 (entra por el punto) y la malla 2 sube por j10 '
        '(sale por el punto), así que la mutua aparece con −j6 junto al −(−j2) de la rama común.',
    }


def _red_13_35():
    return [
        ('Vs', 's', '0', 16.0),
        ('Z10', 's', 'p', 10.0),
        ('L1', 'p', '0', 4j),
        ('L2', 'g', 'q', 6j),
        ('K12', 'L1', 'L2', 2j),
        ('Z30', 'q', 'r', 30.0),
        ('L3', 'r', 'g', 20j),
        ('L4', 'u', 'h', 15j),
        ('K34', 'L3', 'L4', 12j),
        ('Z5', 'u', 'w', 5.0),
        ('Zc', 'w', 'h', -4j),
        ('Vg', 'g', '0', 0.0),
        ('Vh', 'h', '0', 0.0),
    ]


def problema_13_35():
    """16∠0° V, 10 Ω, j4 (punto arriba)–j6 (punto abajo) [j2]; 30 Ω; j20–j15 (puntos arriba) [j12]; 5 Ω, −j4 Ω."""
    s = resolver(_red_13_35())
    return {
        'I1 [A]': s.i['L1'],
        'I2 [A]': s.i['Z30'],
        'I3 [A]': s.i['Z5'],
        'metodo': 'Tres mallas horarias acopladas sólo por las mutuas: (10 + j4)I1 + j2I2 = 16, '
        'j2I1 + (30 + j26)I2 − j12I3 = 0, −j12I2 + (5 + j11)I3 = 0.',
        'nota': 'I1 baja por j4 y entra por su punto; I2 sube por j6 y entra por su punto (abajo): +j2. I2 baja por '
        'j20 y entra por su punto; I3 sube por j15 y sale por su punto (arriba): −j12.',
    }


# --- Sección 13.5: transformadores ideales ---

# Los cuatro transformadores de la figura del problema 13.36: borne superior (+) e inferior (−) de cada lado, dónde
# está el punto de cada devanado y si I2 entra (True) o sale (False) por el borne superior del secundario.
CASOS_13_36 = {
    'a': {'punto1': 'arriba', 'punto2': 'abajo', 'i2_entra': True},
    'b': {'punto1': 'abajo', 'punto2': 'arriba', 'i2_entra': False},
    'c': {'punto1': 'abajo', 'punto2': 'abajo', 'i2_entra': False},
    'd': {'punto1': 'abajo', 'punto2': 'abajo', 'i2_entra': True},
}


def relaciones_13_36(caso):
    """(V2/V1, I2/I1·n) de un caso: ±n y ±1/n según los puntos y el sentido de I2 (I1 entra por arriba)."""
    datos = CASOS_13_36[caso]
    s1 = 1 if datos['punto1'] == 'arriba' else -1  # +1 si el + de V1 está en el punto
    s2 = 1 if datos['punto2'] == 'arriba' else -1
    tension = s1 * s2  # V2/V1 = tension·n
    # Corrientes que entran por los puntos: s1·I1 y ±s2·I2; N1·(s1I1) + N2·(e2·s2·I2) = 0.
    e2 = 1 if datos['i2_entra'] else -1
    corriente = -s1 * s2 * e2  # I2/I1 = corriente/n
    return tension, corriente


def problema_13_36():
    """Cuatro transformadores ideales 1:n con I1 entrando por el borne superior y V1, V2 con el + arriba."""
    resultado = {}
    for caso in CASOS_13_36:
        tension, corriente = relaciones_13_36(caso)
        v = 'V2 = nV1' if tension > 0 else 'V2 = −nV1'
        i = 'I2 = I1/n' if corriente > 0 else 'I2 = −I1/n'
        resultado[f'{caso})'] = f'{v}, {i}'
    resultado['metodo'] = (
        'Regla 1: si V1 y V2 tienen el + en el punto (o los dos en el borne sin punto), V2 = nV1; si no, −n. '
        'Regla 2: si I1 e I2 entran las dos por los puntos (o salen las dos), I2 = −I1/n; si no, +I1/n.'
    )
    resultado['nota'] = (
        'a) puntos arriba y abajo, I2 entra arriba (sale por el punto); b) puntos abajo y arriba, I2 sale arriba '
        '(sale por el punto, igual que I1); c) los dos puntos abajo, I2 sale arriba (entra por el punto); d) los dos '
        'abajo, I2 entra arriba (sale por el punto, igual que I1).'
    )
    return resultado


def problema_13_37():
    """Transformador elevador 480/2400 V rms que entrega 50 kW a una carga resistiva."""
    v1, v2, p = 480.0, 2400.0, 50e3
    return {
        'n': v2 / v1,
        'I1 [A]': p / v1,
        'I2 [A]': p / v2,
        'metodo': 'n = V2/V1; con carga resistiva y sin pérdidas, I1 = P/V1 e I2 = P/V2 (rms).',
    }


def problema_13_38():
    """4 kVA, 2300/230 V rms, Zeq = 2∠10° Ω en el primario; carga de fp 0.6 en adelanto."""
    n = 230 / 2300
    zcarga = fasor(230**2 / 4000, -math.degrees(math.acos(0.6)))
    return {
        'ZL [Ω]': zcarga,
        'Zent [Ω]': fasor(2, 10) + zcarga / n**2,
        'metodo': 'ZL = V2²/S∠−53.13° (carga nominal a 230 V); Zent = 2∠10° + ZL/n² con n = 0.1.',
        'nota': 'El enunciado no da el tamaño de la carga: se supone que toma los 4 kVA nominales a 230 V. Con otra '
        'potencia, ZL cambia en proporción inversa.',
    }


def problema_13_39():
    """1200/240 V rms; 60∠−30° Ω en el lado de alta, carga 0.8∠10° Ω en el de baja; 1200 V aplicados."""
    n = 240 / 1200
    i1 = 1200 / (fasor(60, -30) + fasor(0.8, 10) / n**2)
    return {
        'I1 [A]': i1,
        'I2 [A]': i1 / n,
        'metodo': 'La carga reflejada al primario es 0.8∠10°·25 = 20∠10° Ω; I1 = 1200/(60∠−30° + 20∠10°); I2 = I1/n.',
        'nota': 'Corrientes eficaces; I2 con la referencia que sale por el punto del secundario (I1 entra por el del '
        'primario).',
    }


def problema_13_40():
    """Fuente vTh = 10 cos 2000t, RTh = 100 Ω; transformador ideal de relación 5; carga de 200 Ω en el secundario."""
    n = 5.0
    i1 = 10 / (100 + 200 / n**2)
    return {
        'P [W]': 0.5 * i1**2 * 200 / n**2,
        'metodo': 'La carga reflejada es 200/n² = 8 Ω; I1 = 10/108 A de pico y P = ½|I1|²·8.',
        'nota': 'Se toma n = N2/N1 = 5 (elevador). Con n = 1/5 (reductor), la reflejada sería 5000 Ω y P = 9.612 mW.',
    }


def _red_13_41():
    return [
        ('Vs', 's', '0', 14.0),
        ('Z10', 's', 'p', 10.0),
        ('T1', 'p', '0', 'g', 'q', 1 / 3),
        ('Z2', 'q', 'g', 2.0),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_41():
    """14∠0° V, 10 Ω, ideal 3:1 (punto del primario arriba, del secundario abajo), 2 Ω (I2 sale por arriba)."""
    s = resolver(_red_13_41())
    return {
        'I1 [A]': s.i['Z10'],
        'I2 [A]': s.i['Z2'],
        'metodo': 'n = 1/3; reflejada 2/n² = 18 Ω; I1 = 14/28; |I2| = |I1|/n.',
        'nota': 'I1 entra por el punto del primario; I2 sale por el borne superior del secundario, que no tiene punto '
        '(está abajo), es decir, entra por el punto: I2 = −I1/n.',
    }


def _red_13_42():
    return [
        ('Vs', 's', '0', 80.0),
        ('Z50', 's', 'p', 50.0),
        ('Zc', 'p', 'q', -1j),
        ('T1', 'q', '0', 'r', 'g', 2.0),
        ('Zl', 'r', 't', 20j),
        ('Z2', 't', 'g', 2.0),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_42():
    """80∠0° V rms, 50 Ω, −j1 Ω, ideal 1:2 (puntos arriba), j20 Ω y 2 Ω."""
    s = resolver(_red_13_42())
    return {
        'P 2 Ω [W]': s.potencia('Z2', RMS).real,
        'metodo': 'Reflejada (2 + j20)/4 = 0.5 + j5 Ω; I1 = 80/(50.5 + j4); I2 = I1/2; P = |I2|²·2 (rms).',
    }


def _red_13_43():
    return [
        ('Is', '0', 'a', 2.0),
        ('Z10', 'a', '0', 10.0),
        ('T1', 'a', '0', 'b', 'g', 4.0),
        ('Z12', 'b', 'g', 12.0),
        ('Is2', 'g', 'b', 1.0),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_43():
    """2∠0° A ∥ 10 Ω en el primario, ideal 1:4 con puntos arriba, 12 Ω ∥ 1∠0° A en el secundario."""
    s = resolver(_red_13_43())
    return {
        'V1 [V]': s.v['a'],
        'V2 [V]': s.vab('b', 'g'),
        'metodo': 'V2 = 4V1 e I1 = 4I2 (puntos arriba); nodal en los dos lados: 2 = V1/10 + I1 y 1 = V2/12 − I2.',
        'nota': 'V1 y V2 tienen el + en los puntos: V2 = +nV1.',
    }


def problema_13_44():
    """Fuente de cd Vo con R en el primario (punto arriba), Vm cos ωt en el secundario (punto abajo), ideal 1:n."""
    return {
        'i1(t) [A]': '$V_o/R + V_m\\cos(\\omega t)/(nR)$',
        'i2(t) [A]': '$V_m\\cos(\\omega t)/(n^2R)$',
        'metodo': 'Superposición: la cd no se transmite (el primario es un cortocircuito para ella) y da Vo/R sólo en '
        'el primario; en ca, v1 = −v2/n = −(Vm/n)cos ωt, i1 = (Vm/(nR))cos ωt e i2 = i1/n.',
        'nota': 'El punto del primario está arriba y el del secundario abajo, y la fuente tiene el + arriba: '
        'v1 = −v2/n. i1 entra por el punto del primario e i2 entra por el borne sin punto del secundario, así que '
        'i2 = +i1/n. El modelo ideal con fuentes controladas transmitiría también la cd (i2 tendría Vo/(nR)), lo '
        'que no ocurre en un '
        'transformador real.',
    }


def _red_13_45():
    omega = 30.0
    return omega, [
        ('Vs', 's', '0', fasor(4, -90)),
        ('Z48', 's', 'p', 48.0),
        ('T1', 'p', '0', 'g', 'q', 1 / 3),
        ('Zc', 'q', 'r', zc(1 / 120, omega)),
        ('Z8', 'r', 'g', 8.0),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_45():
    """4 sen 30t, 48 Ω, ideal 3:1 (primario punto arriba, secundario punto abajo), 1/120 F y 8 Ω."""
    _, red = _red_13_45()
    s = resolver(red)
    return {
        'P 8 Ω [W]': s.potencia('Z8', PICO).real,
        'metodo': 'A ω = 30, 1/120 F es −j4 Ω; reflejada (8 − j4)·9 = 72 − j36 Ω; I1 = 4/(120 − j36) de pico; '
        'P = ½|I1|²·72.',
        'nota': 'La potencia no depende de los puntos.',
    }


def _red_13_46(punto_arriba=False):
    primario = ('T1', 'q', '0', 'r', 'g', 2.0) if punto_arriba else ('T1', '0', 'q', 'r', 'g', 2.0)
    return [
        ('Vs', 's', '0', fasor(16, 60)),
        ('Zl', 's', 'p', 16j),
        ('Z10', 'p', 'q', 10.0),
        primario,
        ('Z12', 'r', 't', 12.0),
        ('Zc', 't', 'u', -8j),
        ('V2', 'u', 'g', fasor(10, 30)),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_46():
    """16∠60° V, j16 Ω, 10 Ω, ideal 1:2 (punto del primario abajo, del secundario arriba), 12 Ω, −j8 Ω, 10∠30° V."""
    s = resolver(_red_13_46())
    sb = resolver(_red_13_46(punto_arriba=True))
    return {
        'a) I1 [A]': s.i['Zl'],
        'a) I2 [A]': s.i['V2'],
        'b) I1 [A]': sb.i['Zl'],
        'b) I2 [A]': sb.i['V2'],
        'metodo': 'Reflejando el secundario al primario: (12 − j8)/4 y la fuente 10∠30°/n con el signo de los puntos; '
        'I1 = (16∠60° ∓ 5∠30°)/(13 + j14) e I2 = ∓I1/2.',
        'nota': 'a) El punto del primario está abajo y el del secundario arriba: V2 = −2V1 e I2 (sale por el punto '
        'del secundario) vale −I1/2. b) Se pasa el punto del primario arriba: cambian de signo la fuente reflejada '
        'y la relación de corrientes.',
    }


def _red_13_47():
    omega = 3.0
    return omega, [
        ('Vs', 's', '0', 4.0),
        ('Z1', 's', 'a', 1.0),
        ('Z2', 'a', 'p', 2.0),
        ('T1', 'p', '0', 'b', '0', 4.0),
        ('Z5', 'b', '0', 5.0),
        ('Zc', 'a', 'b', zc(1 / 3, omega)),
    ]


def problema_13_47():
    """4 cos 3t, 1 Ω, 2 Ω, ideal 1:4 (puntos arriba) con 5 Ω (v); ⅓ F entre la unión de 1 y 2 Ω y la salida."""
    omega, red = _red_13_47()
    s = resolver(red)
    return {
        'V [V]': s.v['b'],
        'v(t) [V]': senoide(s.v['b'], omega),
        'metodo': 'A ω = 3, ⅓ F es −j1 Ω; nodal con V2 = 4V1 e I1 = 4I2 (fasores de pico); el capacitor une los dos '
        'lados y no se puede reflejar.',
        'nota': 'Los dos puntos están arriba y los dos devanados van a la línea común de abajo.',
    }


def _red_13_48():
    return [
        ('Vs', 's', '0', 100.0),
        ('Z8', 's', 'p', 8.0),
        ('T1', 'p', 'm', 'q', 'm', 0.5),
        ('Zc', 'm', '0', -4j),
        ('Z10', 'q', 'r', 10.0),
        ('Zl', 'r', '0', 6j),
    ]


def problema_13_48():
    """100∠0° V, 8 Ω, ideal 2:1 (puntos arriba), bornes inferiores unidos y a tierra por −j4 Ω (Ix); 10 Ω, j6 Ω."""
    s = resolver(_red_13_48())
    return {
        'Ix [A]': s.i['Zc'],
        'metodo': 'Mallas con V2 = V1/2 e I1 = I2/2 (n = 1/2); la rama −j4 Ω lleva la suma de las dos corrientes que '
        'bajan por los devanados.',
        'nota': 'Los dos puntos están arriba; la corriente del primario entra por su punto y la del secundario sale '
        'por el suyo. Como los dos lados comparten la rama −j4 Ω, no se puede reflejar.',
    }


def _red_13_49():
    omega = 2.0
    return omega, [
        ('Vs', 's', '0', 12.0),
        ('Z2', 's', 'p', 2.0),
        ('T1', 'p', '0', '0', 'q', 3.0),
        ('Z6', 'q', '0', 6.0),
        ('Zc', 'p', 'q', zc(1 / 20, omega)),
    ]


def problema_13_49():
    """12 cos 2t, 2 Ω, ideal 1:3 (punto del primario arriba, del secundario abajo), 6 Ω; 1/20 F entre los de arriba."""
    omega, red = _red_13_49()
    s = resolver(red)
    ix = s.i['Zc']
    return {
        'Ix [A]': ix,
        'ix(t) [A]': senoide(ix, omega),
        'metodo': 'A ω = 2, 1/20 F es −j10 Ω; nodal con V2 = −3V1 (el + del secundario arriba, sin punto); pico.',
        'nota': 'El punto del secundario está abajo, así que la tensión del borne de arriba es −3V1: el capacitor ve '
        'V1 − (−3V1) = 4V1.',
    }


def _red_13_50():
    return [
        ('Z8', 'a', 'p', 8.0),
        ('Zl', 'p', 'q', 12j),
        ('T1', 'q', '0', 'r', 'g', 5.0),
        ('Z24', 'r', 's', 24.0),
        ('T2', 'g', 's', 'u', 'h', 0.25),
        ('Z6', 'u', 'w', 6.0),
        ('Zc', 'w', 'h', -10j),
        ('Vg', 'g', '0', 0.0),
        ('Vh', 'h', '0', 0.0),
    ]


def problema_13_50():
    """8 Ω, j12 Ω, ideal 1:5, 24 Ω, ideal 4:1, 6 Ω y −j10 Ω."""
    return {
        'Zent [Ω]': entrada(_red_13_50(), 'a'),
        'metodo': 'Se refleja dos veces: (6 − j10)·4² = 96 − j160; + 24; ÷ 5² → 4.8 − j6.4; '
        'Zent = 8 + j12 + ese valor.',
        'nota': 'Las impedancias reflejadas no dependen de los puntos.',
    }


def _red_13_51():
    return [
        ('Vs', 's', '0', 24.0),
        ('Z5', 's', 'p', 5.0),
        ('Zc', 'p', 'q', -2j),
        ('T1', 'q', '0', 'r', 'g', 2.0),
        ('Z8', 'r', 't', 8.0),
        ('T2', 'g', 't', 'h', 'u', 3.0),
        ('Z36', 'u', 'w', 36.0),
        ('Zl', 'w', 'h', 18j),
        ('Vg', 'g', '0', 0.0),
        ('Vh', 'h', '0', 0.0),
    ]


def problema_13_51():
    """24∠0° V, 5 Ω, −j2 Ω, ideal 1:2, 8 Ω, ideal 1:3, 36 Ω y j18 Ω."""
    zent = 5 - 2j + (8 + (36 + 18j) / 9) / 4
    return {
        'Zent [Ω]': zent,
        'I1 [A]': 24 / zent,
        'metodo': 'Reflejada: (36 + j18)/9 = 4 + j2; + 8; ÷ 4 → 3 + j0.5; Zent = 5 − j2 + 3 + j0.5 = 8 − j1.5; '
        'I1 = 24/Zent.',
        'nota': 'Los puntos no cambian las impedancias reflejadas.',
    }


def problema_13_52():
    """120∠0° V rms con 40 Ω, ideal 1:n, carga de 10 Ω."""
    n = math.sqrt(10 / 40)
    return {
        'n': n,
        'Pmáx [W]': 120**2 / (4 * 40),
        'metodo': '10/n² = 40 da n = 0.5; Pmáx = V²/(4R) = 120²/160 (rms).',
    }


def problema_13_53():
    """4∠0° A rms ∥ 5 Ω, 3 Ω, ideal 1:n, carga de 200 Ω."""
    vth, rth = 4 * 5.0, 5.0 + 3.0
    n = math.sqrt(200 / rth)
    n10 = 10.0
    i = vth / (rth + 200 / n10**2)
    return {
        'n': n,
        'Pmáx [W]': vth**2 / (4 * rth),
        'P con n = 10 [W]': i**2 * 200 / n10**2,
        'metodo': 'Thévenin del primario: 20 V y 8 Ω; 200/n² = 8 da n = 5; con n = 10 la reflejada es 2 Ω, I = 2 A y '
        'P = 2²·2 (rms).',
    }


def problema_13_54():
    """Amplificador con VTh = 10 V y ZTh = 128 Ω acoplado a 8 Ω con un ideal 1:n."""
    n = math.sqrt(8 / 128)
    i1 = 10 / (128 + 8 / n**2)
    v1 = i1 * 8 / n**2
    return {
        'n': n,
        'I1 [A]': i1,
        'I2 [A]': i1 / n,
        'V1 [V]': v1,
        'V2 [V]': n * v1,
        'metodo': '8/n² = 128 da n = 1/4; I1 = 10/256; I2 = I1/n; V1 = 128·I1 = 5 V; V2 = nV1.',
        'nota': 'Los valores son del mismo tipo que VTh (eficaces si VTh lo es, como en el libro desde 11.4).',
    }


def problema_13_55():
    """Ideal 1:4, 20 Ω en serie, ideal 1:3 y 60 Ω."""
    return {
        'Req [Ω]': (20 + 60 / 3**2) / 4**2,
        'metodo': '60/3² = 6.667 Ω; + 20 Ω; ÷ 4² → Req.',
    }


def _red_13_56():
    return [
        ('Vs', 's', '0', 46.0),
        ('Z2', 's', 'p', 2.0),
        ('T1', 'p', 'm', 'q', 'm', 2.0),
        ('Z5', 'm', '0', 5.0),
        ('Z10', 'q', '0', 10.0),
    ]


def problema_13_56():
    """46∠0° V, 2 Ω, ideal 1:2 (puntos arriba) con los bornes inferiores unidos y a tierra por 5 Ω; 10 Ω."""
    s = resolver(_red_13_56())
    return {
        'P 10 Ω [W]': s.potencia('Z10', RMS).real,
        'metodo': 'Mallas con V2 = 2V1 e I1 = 2I2; el 5 Ω lleva la diferencia de las corrientes de los devanados; '
        'P = |I|²·10 (rms).',
        'nota': 'Los dos puntos están arriba. El fasor de la fuente es eficaz (sin rótulo); con fasor de pico la '
        'potencia sería la mitad.',
    }


def _red_13_57():
    return [
        ('Vs', 's', '0', 60j),
        ('Z2', 's', 'a', 2.0),
        ('T1', 'a', '0', 'b', 'g', 2.0),
        ('Zc', 'b', 'c', -6j),
        ('Z12', 'c', 'g', 12.0),
        ('Zl', 'b', 'g', 3j),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_57():
    """60∠90° V rms, 2 Ω, ideal 1:2 (puntos arriba), (−j6 Ω + 12 Ω) ∥ j3 Ω (Vo)."""
    s = resolver(_red_13_57())
    return {
        'I1 [A]': s.i['Z2'],
        'I2 [A]': -s.i['T1'],
        'V1 [V]': s.v['a'],
        'V2 [V]': s.vab('b', 'g'),
        'Vo [V]': s.vab('b', 'g'),
        'S fuente [VA]': -s.potencia('Vs', RMS),
        'metodo': 'ZL = (12 − j6) ∥ j3; reflejada ZL/4; I1 = 60∠90°/(2 + ZL/4); I2 = I1/2; V2 = 2V1 = Vo; S = VsI1∗.',
        'nota': 'Los dos puntos están arriba, con los + de V1 y V2 en ellos e I2 saliendo por el punto del '
        'secundario: V2 = 2V1 e I2 = I1/2. Vo es la tensión de la bobina, igual a V2.',
    }


def _red_13_58():
    omega = 4.0
    return omega, [
        ('Vs', 's', '0', 80.0),
        ('Z20a', 's', 'p', 20.0),
        ('T1', 'p', '0', '0', 'q', 5.0),
        ('Z100', 'q', '0', 100.0),
        ('Z20b', 's', 'q', 20.0),
    ]


def problema_13_58():
    """80 cos 4t; 20 Ω al primario de un ideal 1:5 (punto arriba); secundario (punto abajo) con 100 Ω; 20 Ω arriba."""
    _, red = _red_13_58()
    s = resolver(red)
    return {
        'P 20 Ω (primario) [W]': s.potencia('Z20a', PICO).real,
        'P 20 Ω (de arriba) [W]': s.potencia('Z20b', PICO).real,
        'P 100 Ω [W]': s.potencia('Z100', PICO).real,
        'metodo': 'Nodal con V(q) = −5V(p) (el + del secundario arriba, sin punto) e I1 = −5·I(sec); P = ½|V|²/R.',
        'nota': 'El punto del secundario está abajo, sobre la línea común: la tensión de su borne superior es −5 '
        'veces la del primario.',
    }


def _red_13_59():
    return [
        ('Vs', 's', '0', 40.0),
        ('Z10', 's', 'p', 10.0),
        ('T1', 'p', 'm', 'q', 'm', 4.0),
        ('Z12', 'm', '0', 12.0),
        ('Z20', 'q', '0', 20.0),
    ]


def problema_13_59():
    """Fuente vs = 40 cos 1000t, 10 Ω, ideal 1:4 (puntos arriba) con los bornes inferiores a tierra por 12 Ω; 20 Ω."""
    s = resolver(_red_13_59())
    return {
        'P 10 Ω [W]': s.potencia('Z10', PICO).real,
        'P 12 Ω [W]': s.potencia('Z12', PICO).real,
        'P 20 Ω [W]': s.potencia('Z20', PICO).real,
        'metodo': 'Mallas con V2 = 4V1 e I1 = 4I2; el 12 Ω es común a los dos lados; P = ½|I|²R (pico).',
    }


def _red_13_60():
    return [
        ('Vs', 's', '0', 120.0),
        ('Z4', 's', 'p', 4.0),
        ('T1', 'p', '0', 'q', 'g', 4.0),
        ('Z10', 'q', 'g', 10.0),
        ('Z5', 'q', 'r', 5.0),
        ('T2', 'r', 'g', 'u', 'h', 2.0),
        ('Z40', 'u', 'h', 40.0),
        ('Vg', 'g', '0', 0.0),
        ('Vh', 'h', '0', 0.0),
    ]


def problema_13_60():
    """120∠0° V, 4 Ω, ideal 1:4, 10 Ω en paralelo, 5 Ω, ideal 1:2, 40 Ω; todos los puntos arriba."""
    s = resolver(_red_13_60())
    return {
        'I1 [A]': s.i['Z4'],
        'I2 [A]': -s.i['T1'],
        'I3 [A]': s.i['Z40'],
        'P 40 Ω [W]': s.potencia('Z40', RMS).real,
        'metodo': '40/2² = 10 Ω; + 5 = 15 Ω ∥ 10 Ω = 6 Ω; ÷ 4² = 0.375 Ω; I1 = 120/4.375; I2 = I1/4; la rama de '
        '15 Ω lleva 10/25 de I2 e I3 es esa corriente dividida por 2; P = |I3|²·40 (rms).',
        'nota': 'Todos los puntos están arriba e I2, I3 salen por ellos: cada una es la anterior dividida por n.',
    }


def _red_13_61():
    return [
        ('Vs', 's', '0', 24.0),
        ('Z2', 's', 'p', 2.0),
        ('T1', 'p', '0', 'g', 'q', 5.0),
        ('Z14', 'q', 'r', 14.0),
        ('Z60', 'r', 'g', 60.0),
        ('T2', 'g', 'r', 'u', 'h', 4 / 3),
        ('Z160', 'u', 'h', 160.0),
        ('Vg', 'g', '0', 0.0),
        ('Vh', 'h', '0', 0.0),
    ]


def problema_13_61():
    """24∠0° V, 2 Ω, ideal 1:5 (punto del secundario abajo; Vo), 14 Ω, 60 Ω ∥ ideal 3:4 (punto abajo/arriba), 160 Ω."""
    s = resolver(_red_13_61())
    return {
        'I1 [A]': s.i['Z2'],
        'I2 [A]': s.i['Z160'],
        'Vo [V]': s.vab('q', 'g'),
        'metodo': '160/(4/3)² = 90 Ω ∥ 60 = 36 Ω; + 14 = 50 Ω; ÷ 25 = 2 Ω; I1 = 24/4 = 6 A; luego V y I lado por lado '
        'con los signos de los puntos.',
        'nota': 'Primer transformador: punto del primario arriba y del secundario abajo, así que Vo (+ arriba) = '
        '−5V1. Segundo: punto del primario abajo y del secundario arriba, de modo que su V2 = −(4/3)·V60.',
    }


def _red_13_62():
    return [
        ('Vs', 's', '0', 40.0),
        ('Zl', 's', 'p', 4j),
        ('Z6', 'p', 'q', 6.0),
        ('T1', 'q', '0', 'g', 'r', 2.5),
        ('Z8', 'r', 't', 8.0),
        ('Zc', 't', 'w', -20j),
        ('T2', 'g', 'w', 'u', 'h', 3.0),
        ('Z18', 'u', 'x', 18.0),
        ('Zl2', 'x', 'h', 45j),
        ('Vg', 'g', '0', 0.0),
        ('Vh', 'h', '0', 0.0),
    ]


def problema_13_62():
    """40∠0° V, j4 Ω, 6 Ω, ideal 2:5, 8 Ω, −j20 Ω, ideal 1:3, 18 Ω y j45 Ω."""
    s = resolver(_red_13_62())
    return {
        'S fuente [VA]': -s.potencia('Vs', RMS),
        'P 18 Ω [W]': s.potencia('Z18', RMS).real,
        'metodo': '(18 + j45)/9 = 2 + j5; + 8 − j20 = 10 − j15; ÷ (5/2)² → 1.6 − j2.4; Zent = 7.6 + j1.6; '
        'S = |Vs|²/Zent∗ (rms); P18 = P de la parte real reflejada.',
        'nota': 'Fasor eficaz (sin rótulo). Los puntos no cambian las potencias.',
    }


def _red_13_63():
    return [
        ('Vs', 's', '0', 12.0),
        ('Z1', 's', 'p', 1.0),
        ('T1', 'p', '0', 'q', 'g', 2.0),
        ('Zc', 'q', 'r', -6j),
        ('Z7', 'r', 't', 7.0),
        ('T2', 't', 'g', 'h', 'u', 3.0),
        ('Z9', 'u', 'w', 9.0),
        ('Zl', 'w', 'h', 18j),
        ('Vg', 'g', '0', 0.0),
        ('Vh', 'h', '0', 0.0),
    ]


def problema_13_63():
    """12∠0° V, 1 Ω, ideal 1:2 (puntos arriba), −j6 Ω, 7 Ω, ideal 1:3 (punto del secundario abajo), 9 Ω, j18 Ω."""
    s = resolver(_red_13_63())
    return {
        'I1 [A]': s.i['Z1'],
        'I2 [A]': s.i['Zc'],
        'I3 [A]': s.i['Z9'],
        'metodo': 'Reflejada: (9 + j18)/9 = 1 + j2; + 7 − j6 = 8 − j4; ÷ 4 = 2 − j1; I1 = 12/(3 − j1); '
        'I2 = I1/2; I3 = −I2/3 por el punto de abajo.',
        'nota': 'La figura rotula I1 también a la malla de la derecha: es I3 (errata). Mallas horarias: I1 entra por '
        'el punto del primero e I2 sale por el del secundario (I2 = I1/2); I2 entra por el punto del segundo primario '
        'e I3 sube por su secundario entrando por el punto de abajo (I3 = −I2/3).',
    }


def problema_13_64():
    """12∠0° V con 8 kΩ, ideal 1:n, carga de 30 kΩ."""
    return {
        'n': math.sqrt(30 / 8),
        'Pmáx [W]': 12**2 / (4 * 8e3),
        'metodo': '30 kΩ/n² = 8 kΩ; Pmáx = V²/(4R) con 12 V eficaces.',
    }


def _red_13_65():
    return [
        ('Vs', 's', '0', 200.0),
        ('Z10', 's', 'a', 10.0),
        ('T1', 'a', '0', '0', 'b', 2.0),
        ('Z50', 'b', 'c', 50.0),
        ('T2', 'c', '0', 'd', '0', 3.0),
        ('Z20', 'd', '0', 20.0),
        ('Z40', 'a', 'd', 40.0),
    ]


def problema_13_65():
    """200 V rms, 10 Ω, ideal 1:2 (punto del secundario abajo), 50 Ω, ideal 1:3 (puntos arriba), 20 Ω; 40 Ω arriba."""
    s = resolver(_red_13_65())
    return {
        'P 20 Ω [W]': s.potencia('Z20', RMS).real,
        'metodo': 'Nodal con las relaciones de los dos ideales como ecuaciones; el 40 Ω une los dos extremos y no se '
        'puede reflejar.',
        'nota': 'Todos los devanados van a la línea común. El secundario del primero tiene el punto abajo: la tensión '
        'de su borne superior es −2 veces la del primario.',
    }


# --- Sección 13.6: autotransformadores ideales ---


def problema_13_66():
    """Autotransformador elevador 1:4 con 420 V en el primario y 120 Ω en el secundario."""
    v2 = 4 * 420.0
    i2 = v2 / 120
    return {
        'V2 [V]': v2,
        'I2 [A]': i2,
        'I1 [A]': 4 * i2,
        'metodo': 'V2 = 4·420 V; I2 = V2/120; sin pérdidas V1I1 = V2I2, así que I1 = 4I2.',
        'nota': 'Se lee 1:4 como la relación de tensiones V1:V2 del autotransformador (elevador).',
    }


def problema_13_67():
    """Autotransformador reductor con toma al 40 %, 400 V, carga de 5 kVA con fp 1."""
    v1, s = 400.0, 5e3
    v2 = 0.4 * v1
    return {
        'V2 [V]': v2,
        'I2 [A]': s / v2,
        'I1 [A]': s / v1,
        'metodo': 'V2 = 0.4·400 V (la toma abarca el 40 % de las vueltas); I2 = S/V2; I1 = S/V1.',
    }


def _red_13_68():
    return [
        ('Vs', 's', '0', fasor(20, 30)),
        ('Zs', 's', 't', 2 - 6j),
        ('T1', 't', '0', 'o', 't', 200 / 80),
        ('ZL', 'o', '0', 10 + 40j),
    ]


def problema_13_68():
    """20∠30° V rms, 2 − j6 Ω a la toma; 80 vueltas de la toma a la línea común y 200 por encima; carga 10 + j40 Ω."""
    s = resolver(_red_13_68())
    i1, i2 = s.i['Zs'], s.i['ZL']
    return {
        'I1 [A]': i1,
        'I2 [A]': i2,
        'Io [A]': i2 - i1,
        'P carga [W]': s.potencia('ZL', RMS).real,
        'metodo': 'Elevador: V2 = (280/80)V1 = 3.5V1; ZL/3.5² reflejada; I1 = 20∠30°/(2 − j6 + ZL/12.25); '
        'I2 = I1/3.5; Io = I2 − I1 (LCK en el devanado); P = |I2|²·10.',
        'nota': 'Los puntos están en el extremo superior de cada parte, de modo que las tensiones de las dos partes '
        'se suman. Se modela con un ideal cuyo primario es la parte común (toma–línea) y cuyo secundario es la parte '
        'serie, n = 200/80.',
    }


def problema_13_69():
    """120∠0° V rms, 75 + j125 Ω a la toma; N2 = 600 vueltas de la toma a la línea común, N1 = 600 por encima; ZL."""
    n1, n2 = 600, 600
    a = 1 + n1 / n2
    zth = 75 + 125j
    return {
        'ZL [Ω]': a**2 * zth.conjugate(),
        'Pmáx [W]': 120**2 / (4 * zth.real),
        'metodo': 'Elevador con V2 = (1 + N1/N2)V1 = 2V1; la carga se ve como ZL/4 desde la fuente; '
        'ZL/4 = (75 + j125)∗; Pmáx = 120²/(4·75).',
    }


def _red_13_70():
    return [
        ('Vs', 's', '0', 120.0),
        ('Zs', 's', 'o', 30 + 12j),
        ('T1', 't', '0', 'o', 't', 1000 / 200),
        ('ZL', 't', '0', 20 - 40j),
    ]


def problema_13_70():
    """120∠0° V rms, 30 + j12 Ω al extremo de 1000 vueltas; toma a 200 vueltas de la línea común; carga 20 − j40 Ω."""
    s = resolver(_red_13_70())
    return {
        'P carga [W]': s.potencia('ZL', RMS).real,
        'metodo': 'Reductor: V2 = (200/1200)V1; la carga se ve como (20 − j40)·36; I1 = 120/(30 + j12 + 720 − j1440); '
        'I2 = 6I1; P = |I2|²·20.',
        'nota': 'Los dos puntos (extremo superior de cada parte) indican que las tensiones de las partes se suman.',
    }


def problema_13_71():
    """Autotransformador: entrada sobre todo el devanado (N1 + N2), carga ZL sobre las N2 vueltas de abajo."""
    return {
        'Zent': '$(1 + N_1/N_2)^2 Z_L$',
        'metodo': 'V1/V2 = (N1 + N2)/N2 y I1/I2 = N2/(N1 + N2); Zent = V1/I1 = [(N1 + N2)/N2]²·V2/I2.',
        'nota': 'Las pruebas comparan la fórmula con ngspice (un ideal entre la parte común y la parte serie).',
    }


# --- Sección 13.7: transformadores trifásicos ---


def problema_13_72():
    """Tres transformadores de 12 470/7200 V rms en Δ-Y alimentados con 12 470 V de línea; 60 MVA."""
    vp, vs, s = 12470.0, 7200.0, 60e6
    i_devanado_p, i_devanado_s = s / 3 / vp, s / 3 / vs
    return {
        'n': vs / vp,
        'I devanado primario [A]': i_devanado_p,
        'I devanado secundario [A]': i_devanado_s,
        'I línea entrada [A]': RAIZ3 * i_devanado_p,
        'I línea salida [A]': i_devanado_s,
        'V línea salida [V]': RAIZ3 * vs,
        'metodo': 'Cada unidad lleva 20 MVA: I = 20 MVA/V del devanado; delta: IL = √3·Ifase; estrella: IL = Ifase; '
        'comprobación: S = √3·VL·IL en los dos lados (rms).',
    }


def _red_13_73():
    n = 1 / 3
    zl_carga = 8 - 6j
    return [
        ('V1', 'l1', '0', fasor(450, 0)),
        ('V2', 'l2', '0', fasor(450, -120)),
        ('V3', 'l3', '0', fasor(450, 120)),
        ('Ta', 'l1', 'l2', 'A', 'N', n),
        ('Tb', 'l2', 'l3', 'B', 'N', n),
        ('Tc', 'l3', 'l1', 'C', 'N', n),
        ('ZA', 'A', '0', zl_carga),
        ('ZB', 'B', '0', zl_carga),
        ('ZC', 'C', '0', zl_carga),
    ]


def problema_13_73():
    """Primarios en delta sobre 450∠0°, ∠−120° y ∠120° V; tres 3:1; secundarios en estrella; carga Y de 8 − j6 Ω."""
    s = resolver(_red_13_73())
    potencia = sum(s.potencia(z, RMS).real for z in ('ZA', 'ZB', 'ZC'))
    return {
        'conexión': 'Δ-Y',
        'I2 [A]': -s.i['V2'],
        'Ic [A]': s.i['ZC'],
        'P carga [W]': potencia,
        'metodo': 'Cada secundario da (VLp)/3: Van = (450√3∠30°)/3 = 259.8∠30° V; Ia = Van/(8 − j6); las líneas del '
        'primario llevan la diferencia de dos corrientes de devanado; P = 3|Ia|²·8 (rms).',
        'nota': 'La figura no tiene puntos: se toma la polaridad que da un sistema equilibrado (el devanado conectado '
        'a las líneas 3 y 1 da la fase c con V3 − V1). Los 450 V se leen como tensiones de fase eficaces de la '
        'fuente; el neutro de la estrella no está unido al de la carga, lo que no influye con carga equilibrada.',
    }


def problema_13_74():
    """Δ-Δ 4:1 con 2.4 kV de línea en el primario; carga de 120 kW con fp 0.8."""
    vlp = 2400.0
    vls = vlp / 4
    s = 120e3 / 0.8
    ils, ilp = s / (RAIZ3 * vls), s / (RAIZ3 * vlp)
    return {
        'conexión': 'Δ-Δ',
        'ILS [A]': ils,
        'IPS [A]': ils / RAIZ3,
        'ILP [A]': ilp,
        'IPP [A]': ilp / RAIZ3,
        'S por fase [kVA]': s / 3 / 1e3,
        'metodo': 'S = 120/0.8 = 150 kVA; VLs = 2400/4 = 600 V; IL = S/(√3·VL) en cada lado; en delta, Ifase = IL/√3; '
        'cada unidad lleva S/3.',
    }


def problema_13_75():
    """Banco Δ-Y que reduce 4500 V de línea a 900 V de línea; carga de 120 kVA."""
    vlp, vls, s = 4500.0, 900.0, 120e3
    return {
        'n': vls / RAIZ3 / vlp,
        'ILp [A]': s / (RAIZ3 * vlp),
        'ILs [A]': s / (RAIZ3 * vls),
        'metodo': 'Cada devanado primario (delta) tiene 4500 V y cada secundario (estrella) 900/√3 V: '
        'n = 900/(√3·4500); IL = S/(√3·VL) en cada lado (rms).',
        'nota': 'El texto dice 120 kVA y la figura 42 kVA (probable errata de uno de los dos); con 42 kVA, '
        'ILp = 5.389 A e ILs = 26.94 A.',
    }


def problema_13_76():
    """Y-Δ con 2640 V de línea; alimentador de 0.05 + j0.1 Ω por fase; carga de 60 kVA, fp 0.85 adelanto, 240 V."""
    vl_carga, s = 240.0, 60e3
    il = s / (RAIZ3 * vl_carga)
    corriente = fasor(il, math.degrees(math.acos(0.85)))
    vfase_sec = vl_carga / RAIZ3 + corriente * (0.05 + 0.1j)
    s_sec = 3 * vfase_sec * corriente.conjugate()
    return {
        'IL carga [A]': il,
        'VL secundario [V]': RAIZ3 * abs(vfase_sec),
        'IL primario [A]': abs(s_sec) / (RAIZ3 * 2640),
        'metodo': 'IL = S/(√3·240); equivalente por fase en estrella: Vs = 240/√3 + IL∠31.79°·(0.05 + j0.1); '
        'VLs = √3|Vs|; el ideal conserva S: ILp = |3VsIL∗|/(√3·2640).',
        'nota': 'Los 240 V se toman en la carga. La fase de la corriente se refiere a la tensión de fase de la carga; '
        'el desfase de 30° de la conexión Y-Δ no cambia los módulos.',
    }


def problema_13_77():
    """Transformador de poste entre un conductor de 13.2 kV de línea y tierra, con 120 V rms; foco de 100 W."""
    vfase = 13.2e3 / RAIZ3
    n = 120 / vfase
    n_rotulo = 120 / 13.2e3
    return {
        'n': n,
        'I línea [A]': 100 / 120 * n,
        'con 13.2 kV en el primario: n': n_rotulo,
        'con 13.2 kV en el primario: I línea [A]': 100 / 120 * n_rotulo,
        'metodo': 'El primario ve la tensión de fase 13.2 kV/√3 = 7621 V; n = 120/7621 (1:63.5); I = (100/120)·n.',
        'nota': 'El enunciado admite dos lecturas. El texto da 13.2 kV como tensión de línea y conecta el primario '
        'entre un conductor y tierra, así que el primario ve la tensión de fase, 13.2 kV/√3: es la respuesta '
        'principal. La figura rotula 13.2 kV sobre el primario; los valores marcados «con 13.2 kV en el primario» '
        'siguen esa lectura, con n = 120/13 200 = 1/110.',
    }


# --- Sección 13.8: análisis con ngspice ---


def _red_13_78(k=0.5):
    return [
        ('Vs', 's', '0', fasor(100, -30)),
        ('Z20', 's', 'p', 20.0),
        ('L1', 'p', 'm', 80j),
        ('L2', 'q', 'm', 60j),
        ('K12', 'L1', 'L2', k * math.sqrt(80 * 60) * 1j),
        ('Z40', 'm', '0', 40.0),
        ('Z50', 'q', '0', 50.0),
    ]


def problema_13_78():
    """100∠−30° V, 20 Ω, j80 Ω y j60 Ω (puntos arriba) unidas abajo y a tierra por 40 Ω; 50 Ω; ω = 1."""
    s = resolver(_red_13_78())
    return {
        'I1 [A]': s.i['L1'],
        'I2 [A]': s.i['Z50'],
        'metodo': 'ngspice con L80 = 80 H, L60 = 60 H y K = 0.5 a ω = 1 (.ac de un punto); coincide con mallas.',
        'nota': 'La figura no da la mutua: se supone k = 0.5 (jωM = j34.64 Ω). I1 baja por j80 y entra por su punto; '
        'I2 sube por j60 y sale por el suyo: la mutua resta en las ecuaciones de malla.',
    }


def _red_13_79():
    return [
        ('V1', 'A', '0', 60.0),
        ('L1', 'A', 'x', 100j),
        ('Z80', 'x', 'B', 80.0),
        ('L2', 'A', 'C', 50j),
        ('L3', 'C', '0', 80j),
        ('K12', 'L1', 'L2', 15j),
        ('K13', 'L1', 'L3', 10j),
        ('Z40', 'C', 'y', 40.0),
        ('Zc', 'y', 'B', -20j),
        ('V2', 'B', '0', 20j),
    ]


def problema_13_79():
    """60∠0° V y 20∠90° V; arriba j100 Ω + 80 Ω; en medio j50 Ω, 40 Ω, −j20 Ω; j80 Ω a tierra; mutuas j15, j10, j0."""
    s = resolver(_red_13_79())
    return {
        'I1 [A]': -s.i['V1'],
        'I2 [A]': s.i['L1'],
        'I3 [A]': -s.i['V2'],
        'metodo': 'ngspice a ω = 1 con L = X henrios y K = M/√(L1L2); la mutua j0 no lleva línea K. Igual al nodal '
        'con las bobinas como ramas.',
        'nota': 'Puntos: j100 a la izquierda, j50 a la izquierda (lado de la fuente de 60 V), j80 arriba (nodo '
        'central). I1 e I3 salen por el + de cada fuente; I2 recorre j100 de izquierda a derecha, entrando por su '
        'punto.',
    }


def problema_13_80():
    """El circuito del problema 13.22, resuelto con ngspice."""
    s = resolver(_red_13_22())
    return {
        'Io [A]': s.i['Zc'],
        'metodo': 'ngspice a ω = 1 con L = 40, 60 y 80 H y K = 20/√2400, 10/√3200 y 30/√4800 (.ac de un punto).',
        'nota': 'Las bobinas se escriben con el borne con punto primero, como en el problema 13.22.',
    }


def _red_13_81():
    omega = 2 * math.pi * 100
    return omega, [
        ('Vs', 's', '0', 120.0),
        ('Z70', 's', 'p', 70.0),
        ('Zc1', 'p', 'q', zc(50e-6, omega)),
        ('L8', 'q', '0', zl(8, omega)),
        ('L4', 'm', 'r', zl(4, omega)),
        ('L2', 'm', 'g', zl(2, omega)),
        ('K84', 'L8', 'L4', zl(2, omega)),
        ('K82', 'L8', 'L2', zl(1, omega)),
        ('Z100', 'r', 't', 100.0),
        ('Z3', 't', 'u', zl(3, omega)),
        ('Z200', 'm', 'u', 200.0),
        ('Zc2', 'u', 'g', zc(60e-6, omega)),
        ('Vg', 'g', '0', 0.0),
    ]


def problema_13_81():
    """120∠0° V a 100 Hz, 70 Ω, 50 µF, 8 H; del otro lado 4 H y 2 H en serie, 100 Ω, 3 H, 200 Ω, 60 µF."""
    _, red = _red_13_81()
    s = resolver(red)
    return {
        'I1 [A]': s.i['Z70'],
        'I2 [A]': s.i['Z100'],
        'I3 [A]': s.i['Zc2'],
        'metodo': 'ngspice .ac a 100 Hz con K = 2/√(8·4) entre 8 H y 4 H y K = 1/√(8·2) entre 8 H y 2 H.',
        'nota': 'Puntos: 8 H arriba; 4 H abajo y 2 H arriba, los dos en el nodo que los une. La figura no da mutua '
        'entre 4 H y 2 H: se toma nula. I2 recorre el 100 Ω hacia la derecha e I3 el conductor inferior hacia la '
        'izquierda (baja por el capacitor de 60 µF). Los dos lados no tienen conexión; se unen las referencias, lo '
        'que no cambia el resultado.',
    }


def _red_13_82():
    return [
        ('V1', 's', '0', fasor(40, 60)),
        ('Z2', 's', 'p', 2.0),
        ('Zc', 'p', 'q', -4j),
        ('T1', 'q', '0', 'r', '0', 2.0),
        ('Zc2', 'r', 'w', -12j),
        ('Z16', 's', 'x', 16.0),
        ('Zl', 'w', 'x', 8j),
        ('Z20', 'w', 'y', 20.0),
        ('V2', 'y', '0', 30.0),
    ]


def problema_13_82():
    """40∠60° V, 2 Ω, −j4 Ω, ideal 1:2 (puntos arriba), −j12 Ω; 16 Ω + j8 Ω (Io) de la fuente; 20 Ω y 30∠0° V."""
    s = resolver(_red_13_82())
    return {
        'V1 [V]': s.v['q'],
        'V2 [V]': s.v['r'],
        'Io [A]': s.i['Zl'],
        'metodo': 'ngspice .ac con el subcircuito ideal (fuente E para V2 = 2V1 y fuente F para I1 = 2I2), a ω = 1.',
        'nota': 'Los dos puntos están arriba y los dos devanados van a la línea común. Io sube por el conductor de la '
        'derecha hacia el j8 Ω.',
    }


def _red_13_83():
    return [
        ('Vs', 's', '0', 6.0),
        ('Z1', 's', 'p', 1.0),
        ('T1', 'p', '0', 'a', 'g', 2.0),
        ('Zc', 'a', 'b', -10j),
        ('Z8', 'b', 'g', 8.0),
        ('Z6', 'b', 'c', 6.0),
        ('Ex', 'c', 'd', 'b', 'g', 2.0),
        ('T2', 'g', 'd', 'h', 'e', 0.5),
        ('Z4', 'e', 'f', 4.0),
        ('Zl', 'f', 'h', 2j),
        ('Vg', 'g', '0', 0.0),
        ('Vh', 'h', '0', 0.0),
    ]


def problema_13_83():
    """6∠0° V, 1 Ω, ideal 1:2 (puntos arriba), −j10 Ω (Ix), 8 Ω (Vx), 6 Ω, 2Vx, ideal 2:1 (puntos abajo), 4 + j2 Ω."""
    s = resolver(_red_13_83())
    return {
        'Ix [A]': s.i['Zc'],
        'Vx [V]': s.vab('b', 'g'),
        'Vo [V]': s.vab('e', 'h'),
        'metodo': 'ngspice .ac con dos subcircuitos ideales (E y F) y la fuente controlada E de ganancia 2.',
        'nota': 'Primer transformador: puntos arriba. Segundo (2:1, n = 1/2): los dos puntos abajo, así que sus '
        'bornes de arriba también se corresponden. La fuente 2Vx tiene el + del lado del 6 Ω.',
    }


def _red_13_84():
    return [
        ('Vs', 's', '0', 440.0),
        ('Z50', 's', 'p', 50.0),
        ('Zl', 'p', 'q', 80j),
        ('T1', 'q', 'm', 'g', 'r', 2.0),
        ('Z40', 'r', 't', 40.0),
        ('Zc', 't', 'g', -30j),
        ('T2', '0', 'm', 'u', 'h', 3.0),
        ('Z60', 'u', 'w', 60.0),
        ('Zl2', 'w', 'h', 50j),
        ('Vg', 'g', '0', 0.0),
        ('Vh', 'h', '0', 0.0),
    ]


def problema_13_84():
    """440∠0° V, 50 Ω, j80 Ω; primarios en serie de un 1:2 y un 1:3; cargas 40 − j30 Ω y 60 + j50 Ω."""
    s = resolver(_red_13_84())
    return {
        'I1 [A]': s.i['Zl'],
        'I2 [A]': s.i['Z40'],
        'I3 [A]': s.i['Z60'],
        'metodo': 'Los primarios en serie llevan la misma I1; cada carga se refleja: (40 − j30)/4 + (60 + j50)/9; '
        'I1 = 440/(50 + j80 + reflejadas); ngspice con dos subcircuitos ideales lo confirma.',
        'nota': 'Primer transformador: punto del primario arriba (I1 entra por él) y del secundario abajo, así que '
        'I2, que sale por el borne de arriba, vale −I1/2. Segundo: punto del primario abajo (I1 entra por el borne '
        'sin punto) y del secundario arriba, de donde sale I3: I3 = −I1/3.',
    }


# --- Sección 13.9: aplicaciones ---


def problema_13_85():
    """Amplificador de 7.2 kΩ acoplado a un altavoz de 8 Ω con un primario de 3000 vueltas."""
    n = math.sqrt(8 / 7200)
    return {
        'N2 [vueltas]': 3000 * n,
        'metodo': 'Acoplamiento: 8/n² = 7200 Ω, n = 1/30; N2 = nN1.',
    }


def problema_13_86():
    """2400 vueltas en el primario y 48 en el secundario; carga de 3 Ω."""
    n = 48 / 2400
    return {
        'Z reflejada [Ω]': 3 / n**2,
        'metodo': 'Z = ZL/n² con n = 48/2400 = 1/50.',
    }


def problema_13_87():
    """Antena de 75 Ω y receptor de 300 Ω."""
    n = math.sqrt(300 / 75)
    return {
        'n': n,
        'con n = N1/N2: n': 1 / n,
        'metodo': 'Con la antena en el primario y el receptor en el secundario: 300/n² = 75 Ω, n = 2 (1:2).',
        'nota': 'El enunciado pide la relación de vueltas sin decir en qué sentido, y admite dos lecturas. La '
        'respuesta principal usa la definición del capítulo, n = N2/N1 = 2; el valor marcado «con n = N1/N2» da la '
        'relación inversa, 0.5: el mismo transformador 1:2, expresado como primario sobre secundario.',
    }


def problema_13_88():
    """Reductor con n = 0.1: 12.6 V rms en la carga resistiva y 2.5 A rms en el primario."""
    i2 = 2.5 / 0.1
    return {
        'I2 [A]': i2,
        'P [W]': 12.6 * i2,
        'metodo': 'I2 = I1/n = 25 A; P = V2I2 (carga resistiva, rms).',
    }


def problema_13_89():
    """Transformador de 240/120 V y 10 kVA."""
    return {
        'n': 120 / 240,
        'I1 [A]': 10e3 / 240,
        'I2 [A]': 10e3 / 120,
        'metodo': 'n = V2/V1; corrientes nominales I = S/V en cada lado.',
    }


def problema_13_90():
    """4 kVA, 2400/240 V rms, 250 vueltas en el secundario (según el enunciado)."""
    n = 240 / 2400
    return {
        'n': n,
        'N2 [vueltas]': 250,
        'N1 [vueltas]': 250 / n,
        'I1 [A]': 4e3 / 2400,
        'I2 [A]': 4e3 / 240,
        'metodo': 'n = 240/2400 = 0.1; N1 = N2/n; I = S/V en cada lado.',
        'nota': 'El enunciado da 250 vueltas en el secundario y pide el número del secundario: probable errata por '
        '«250 vueltas en el primario», que daría N2 = 25 vueltas. Las corrientes no cambian.',
    }


def problema_13_91():
    """Transformador de distribución de 25 000/240 V con 75 A nominales en el primario."""
    s = 25e3 * 75
    return {
        'S [kVA]': s / 1e3,
        'I2 [A]': s / 240,
        'metodo': 'S = V1I1; I2 = S/V2.',
    }


def problema_13_92():
    """Línea de 4800 V rms, 1200 vueltas en el primario y 28 en el secundario, carga de 10 Ω."""
    n = 28 / 1200
    v2 = 4800 * n
    i2 = v2 / 10
    return {
        'V2 [V]': v2,
        'I1 [A]': n * i2,
        'I2 [A]': i2,
        'P [W]': v2 * i2,
        'metodo': 'V2 = nV1 con n = 28/1200; I2 = V2/10; I1 = nI2; P = V2I2 (rms).',
    }


# --- Problemas de mayor extensión ---


def problema_13_93():
    """Cuatro devanados: a-b y c-d de 110 V (puntos en a y en d), e-f de 32 V (punto en e), g-h de 18 V (en g)."""
    return {
        'a)': '14 V con 110 V: primarios en paralelo (a con d, b con c); f unido con h y salida entre e y g (32 − 18)',
        'b)': '50 V con 220 V: primarios en serie (b unido con d, entrada entre a y c); f unido con g y salida entre '
        'e y h (32 + 18)',
        'metodo': 'En paralelo se unen los bornes con punto entre sí; en serie aditiva el borne sin punto de un '
        'devanado se une al borne con punto del otro, y en serie opuesta, los dos bornes sin punto.',
        'nota': 'Las pruebas suman las tensiones de cada conexión con sus signos. En a), unir e con g y tomar la '
        'salida entre f y h también da 14 V.',
    }


def problema_13_94():
    """Transformador de 440/110 V conectado como autotransformador de 550/440 V."""
    v_alta, v_baja = 440.0, 110.0
    return {
        'V salida incorrecta [V]': v_alta - v_baja,
        'V salida correcta [V]': v_alta + v_baja,
        'metodo': 'Con 440 V en el devanado de 440 V, la salida es la suma de los dos devanados en serie: 440 + 110 '
        'si se suman (polaridad aditiva) y 440 − 110 si se oponen.',
        'nota': 'De las cuatro conexiones, dos ponen los devanados en serie aditiva (correctas) y dos en serie '
        'opuesta (incorrectas). Si en cambio se aplican 550 V a la serie, la conexión correcta da 440 V y la '
        'incorrecta 440·550/330 = 733.3 V en el devanado de 440 V.',
    }


def problema_13_95():
    """Transformador de 7200/120 V que alimenta diez focos de 144 Ω en paralelo."""
    n = 120 / 7200
    i2 = 120 / (144 / 10)
    return {
        'n': n,
        'I1 [A]': n * i2,
        'metodo': 'n = 120/7200 = 1/60; los diez focos son 14.4 Ω e I2 = 120/14.4; I1 = nI2.',
    }

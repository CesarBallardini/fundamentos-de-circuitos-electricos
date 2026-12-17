"""Soluciones de los problemas de fin de capítulo del capítulo 10, «Análisis senoidal en estado estable».

Cada función problema_10_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, «a–b» un elemento entre los nodos a y b, y una fuente de corriente «0→a» dirige su corriente hacia a.

Convención de fasores: valor pico y referencia coseno, x(t) = Re{X·e^(jωt)} = |X| cos(ωt + ∠X); una fuente
sen(ωt + θ) es el fasor 1∠(θ − 90°). Los fasores son números complejos de Python; la página de respuestas los imprime
en forma polar. Las funciones del tiempo van además como texto KaTeX entre signos de dólar, generado por las clases
Senoide y Suma, cuyo valor numérico usan las pruebas.

Las redes se resuelven con resolver(), un análisis nodal modificado: las incógnitas son las tensiones de nodo y las
corrientes de las fuentes de tensión (también las controladas y la salida de cada amplificador operacional ideal).
Los problemas de la sección 10.3 se resuelven con matrices de mallas escritas a mano.
"""

import cmath
import math

import numpy as np

TITULO = 'Análisis senoidal en estado estable'
ARCHIVO = 'cap10-analisis-senoidal-en-estado-estable'
SECCIONES = {
    '10.2': range(1, 24),
    '10.3': range(24, 40),
    '10.4': range(40, 49),
    '10.5': range(49, 55),
    '10.6': range(55, 69),
    '10.7': range(69, 81),
    '10.8': range(81, 89),
    '10.9': range(89, 97),
}
PROBLEMAS = range(1, 97)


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


class Senoide:
    """Señal senoidal x(t) = constante + Re{fasor·e^(jωt)}."""

    def __init__(self, fasor, omega, constante=0.0):
        """Fasor (complejo, valor pico, referencia coseno), pulsación [rad/s] y término constante opcional."""
        self.fasor = complex(fasor)
        self.omega = float(omega)
        self.constante = float(constante)

    @property
    def amplitud(self):
        """Valor pico."""
        return abs(self.fasor)

    @property
    def fase(self):
        """Ángulo de fase en grados, en (−180°, 180°], respecto del coseno."""
        return grados(self.fasor)

    def __call__(self, t):
        """Valor en el instante t (escalar o arreglo)."""
        return self.constante + np.real(self.fasor * np.exp(1j * self.omega * np.asarray(t, dtype=float)))

    def _argumento(self):
        """El argumento «30t + 10°» en KaTeX."""
        if self.omega == 1:
            variable = 't'
        elif self.omega >= 1e4 and math.log10(self.omega).is_integer():
            variable = f'10^{{{int(math.log10(self.omega))}}}t'
        else:
            variable = f'{_numero(self.omega)}t'
        fase = round(self.fase, 10)
        if abs(fase) < 1e-9:
            return variable
        return f'{variable} {"-" if fase < 0 else "+"} {_numero(abs(fase))}^\\circ'

    def latex(self):
        r"""La expresión en KaTeX, sin los signos de dólar: «50\cos(30t + 10^\circ)»."""
        amplitud = '' if _numero(self.amplitud) == '1' else _numero(self.amplitud)
        termino = f'{amplitud}\\cos({self._argumento()})'
        if self.constante:
            return f'{_numero(self.constante)} + {termino}'
        return termino

    def texto(self):
        """La expresión entre signos de dólar, para la página."""
        return f'${self.latex()}$'


class Suma:
    """Suma de senoides de distintas pulsaciones más una constante: la respuesta por superposición."""

    def __init__(self, *terminos, constante=0.0):
        """Términos (Senoide sin constante propia) y el término de continua."""
        self.terminos = [x for x in terminos if abs(x.fasor) > 1e-12]
        self.constante = float(constante)

    @property
    def amplitud(self):
        """Cota del valor máximo: suma de los valores pico y del valor de continua."""
        return sum(x.amplitud for x in self.terminos) + abs(self.constante)

    def __call__(self, t):
        """Valor en el instante t (escalar o arreglo)."""
        return self.constante + sum(x(t) for x in self.terminos)

    def latex(self):
        """La expresión en KaTeX, sin los signos de dólar."""
        partes = [_numero(self.constante)] if abs(self.constante) > 1e-12 else []
        return ' + '.join(partes + [x.latex() for x in self.terminos])

    def texto(self):
        """La expresión entre signos de dólar, para la página."""
        return f'${self.latex()}$'


def senoides(n):
    """Las funciones del tiempo calculadas en el problema 10.n, {clave: Senoide o Suma}, para las pruebas."""
    return globals().get(f'_senoides_10_{n}', dict)()


_NODOS = {'Z': (1, 2), 'V': (1, 2), 'I': (1, 2), 'G': (1, 2, 3, 4), 'E': (1, 2, 3, 4), 'F': (1, 2), 'H': (1, 2)}


def resolver(elementos, referencia='0'):  # noqa: C901 (un caso por tipo de elemento, como en SPICE)
    """Análisis nodal modificado de una red fasorial; devuelve {nodo: tensión} y {nombre: corriente}.

    Cada elemento es una tupla cuyo nombre empieza con su tipo, como en SPICE:
    ('Z…', a, b, z) impedancia; ('V…', a, b, v) fuente de tensión con Va − Vb = v; ('I…', a, b, i) fuente de
    corriente que lleva i de a hacia b por dentro (inyecta i en b); ('G…', a, b, c, d, g) corriente g(Vc − Vd) de a
    hacia b; ('E…', a, b, c, d, k) Va − Vb = k(Vc − Vd); ('F…', a, b, 'V…', k) corriente k·I(V…) de a hacia b;
    ('H…', a, b, 'V…', r) Va − Vb = r·I(V…); ('O…', p, m, s) amplificador operacional ideal: Vp = Vm y la salida s
    entrega la corriente que sea necesaria.
    La corriente que se devuelve con el nombre de una impedancia va de a hacia b; la de una fuente de tensión, de a
    hacia b por dentro de la fuente (como en SPICE); la de un amplificador operacional, la que sale por su salida.
    """
    nodos, incognitas = [], []
    for e in elementos:
        posiciones = (1, 2, 3) if e[0][0] == 'O' else _NODOS[e[0][0]]
        for p in posiciones:
            if e[p] != referencia and e[p] not in nodos:
                nodos.append(e[p])
        if e[0][0] in 'VEHO':
            incognitas.append(e[0])
    indice = {n: k for k, n in enumerate(nodos)} | {c: len(nodos) + k for k, c in enumerate(incognitas)}
    dim = len(indice)
    a = np.zeros((dim, dim), dtype=complex)
    rhs = np.zeros(dim, dtype=complex)

    def sumar(fila, columna, valor):
        if fila != referencia and columna != referencia:
            a[indice[fila], indice[columna]] += valor

    for e in elementos:
        tipo, n1, n2 = e[0][0], e[1], e[2]
        if tipo == 'Z':
            y = 1.0 / e[3]
            sumar(n1, n1, y), sumar(n1, n2, -y), sumar(n2, n2, y), sumar(n2, n1, -y)
        elif tipo == 'I':
            if n1 != referencia:
                rhs[indice[n1]] -= e[3]
            if n2 != referencia:
                rhs[indice[n2]] += e[3]
        elif tipo == 'G':
            g = e[5]
            sumar(n1, e[3], g), sumar(n1, e[4], -g), sumar(n2, e[3], -g), sumar(n2, e[4], g)
        elif tipo == 'F':
            sumar(n1, e[3], e[4]), sumar(n2, e[3], -e[4])
        elif tipo in 'VEH':
            sumar(n1, e[0], 1), sumar(n2, e[0], -1), sumar(e[0], n1, 1), sumar(e[0], n2, -1)
            if tipo == 'V':
                rhs[indice[e[0]]] = e[3]
            elif tipo == 'E':
                sumar(e[0], e[3], -e[5]), sumar(e[0], e[4], e[5])
            else:
                sumar(e[0], e[3], -e[4])
        elif tipo == 'O':
            salida = e[3]
            sumar(salida, e[0], -1), sumar(e[0], n1, 1), sumar(e[0], n2, -1)
    x = np.linalg.solve(a, rhs)
    sol = {n: complex(x[indice[n]]) for n in nodos} | {referencia: 0j}
    sol |= {c: complex(x[indice[c]]) for c in incognitas}
    for e in elementos:
        tipo = e[0][0]
        if tipo == 'Z':
            sol[e[0]] = (sol[e[1]] - sol[e[2]]) / e[3]
        elif tipo == 'I':
            sol[e[0]] = complex(e[3])
        elif tipo == 'G':
            sol[e[0]] = e[5] * (sol[e[3]] - sol[e[4]])
    for e in elementos:
        if e[0][0] == 'F':
            sol[e[0]] = e[4] * sol[e[3]]
    return sol


def anular(elementos):
    """La red con las fuentes independientes anuladas (fuentes de tensión en corto, de corriente abiertas)."""
    return [(e[0], e[1], e[2], 0.0) if e[0][0] in 'VI' else e for e in elementos]


def thevenin(elementos, a, b='0'):
    """Equivalente de Thevenin (Vth, Zth) entre a y b.

    Vth es la tensión a circuito abierto Va − Vb; Zth, la tensión entre a y b cuando, con las fuentes independientes
    anuladas, una fuente de prueba inyecta 1 A en a (así también vale con fuentes controladas).
    """
    vth = resolver(elementos)
    prueba = resolver([*anular(elementos), ('Iprueba', b, a, 1.0)])
    return vth[a] - vth[b], prueba[a] - prueba[b]


def mallas(z, v):
    """Corrientes de malla: resuelve Z·I = V."""
    return [complex(i) for i in np.linalg.solve(np.array(z, dtype=complex), np.array(v, dtype=complex))]


def _equivalentes(vth, zth):
    """Claves estándar de los equivalentes de Thevenin y de Norton."""
    return {'Zth [Ω]': zth, 'Vth [V]': vth, 'IN [A]': vth / zth}


# --- Sección 10.2: análisis nodal ---


def _senoides_10_1():
    omega = 10.0
    sol = resolver(
        [
            ('V1', 'a', '0', 2),
            ('Z1', 'a', 'b', 1),
            ('Zc', 'b', '0', zc(1, omega)),
            ('Zl', 'b', '0', zl(1, omega)),
            ('Z2', 'b', '0', 1),
        ]
    )
    return {'i': Senoide(sol['Z1'], omega)}


def problema_10_1():
    """Fuente 2 cos 10t V; nodos a(+), b: a–b 1 Ω (corriente i); b–0 1 F, 1 H y 1 Ω en paralelo."""
    i = _senoides_10_1()['i']
    return {
        'I [A]': i.fasor,
        'i(t) [A]': i.texto(),
        'metodo': 'Nodo b: (2 − Vb)/1 = Vb(j10 + 1/j10 + 1); i = (2 − Vb)/1.',
    }


def problema_10_2():
    """Fuente 4∠0° V, 2 Ω en serie y en derivación −j5 Ω y j4 Ω (Vo sobre j4 Ω)."""
    sol = resolver([('V1', 'a', '0', 4), ('Z1', 'a', 'o', 2), ('Z2', 'o', '0', -5j), ('Z3', 'o', '0', 4j)])
    return {'Vo [V]': sol['o'], 'metodo': 'Nodo o: (4 − Vo)/2 = Vo/(−j5) + Vo/(j4).'}


def _senoides_10_3():
    omega = 4.0
    sol = resolver(
        [
            ('V1', 'a', '0', fasor(16, -90)),
            ('Z1', 'a', 'b', 4),
            ('Z2', 'b', 'A', zc(1 / 12, omega)),
            ('Z3', 'A', '0', 1),
            ('I1', '0', 'A', 2),
            ('Z4', 'A', 'B', zl(2, omega)),
            ('Z5', 'B', '0', 6),
        ]
    )
    return {'vo': Senoide(sol['A'], omega)}


def problema_10_3():
    """ω = 4 rad/s; 16 sen 4t V, 4 Ω y 1/12 F en serie hasta A; A–0 1 Ω (vo) y 2 cos 4t A hacia A; A–0 2 H + 6 Ω."""
    vo = _senoides_10_3()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Fasores 16∠−90° V y 2∠0° A, −j3 Ω y j8 Ω; nodo A: (Vs − Vo)/(4 − j3) + 2 = Vo/1 + Vo/(6 + j8).',
    }


def red_10_4():
    """La red del problema 10.4 a ω = 10³ rad/s (la usan también las pruebas)."""
    omega = 1e3
    return [
        ('V1', 'a', '0', 50),
        ('Vm', 'a', 'm', 0),
        ('Z1', 'm', 'A', 2e3),
        ('Z2', 'A', '0', zl(0.5, omega)),
        ('Z3', 'A', 'B', zc(2e-6, omega)),
        ('H1', 'B', '0', 'Vm', 30),
    ]


def problema_10_4():
    """ω = 10³ rad/s; 50 cos 10³t V, 2 kΩ hasta A (i1); A–0 0.5 H; A–B 2 µF; en B una fuente 30i1 V a tierra."""
    i1 = resolver(red_10_4())['Vm']
    return {
        'I1 [A]': 0.0 if abs(i1) < 1e-12 else i1,
        'i1(t) [A]': 0.0,
        'metodo': 'j500 Ω y −j500 Ω; nodo A: (50 − VA)/2000 = VA/j500 + (VA − 30I1)/(−j500), con I1 = (50 − VA)/2000.',
        'nota': 'La solución VA = 50 V, I1 = 0 cumple la ecuación: con I1 = 0 la fuente controlada es un corto y '
        '0.5 H en paralelo con 2 µF resuenan a 10³ rad/s (impedancia infinita), así que no circula corriente por '
        'los 2 kΩ. Es la respuesta del circuito tal como está impreso.',
    }


def _senoides_10_5():
    omega = 4e3
    sol = resolver(
        [
            ('V1', 'a', '0', 25),
            ('Vm', 'a', 'm', 0),
            ('Z1', 'm', 'A', 2e3),
            ('Z2', 'A', '0', zl(0.25, omega)),
            ('Z3', 'A', 'B', zc(2e-6, omega)),
            ('H1', 'B', '0', 'Vm', 10),
        ]
    )
    return {'io': Senoide(sol['Vm'] * 1e3, omega)}


def problema_10_5():
    """ω = 4000 rad/s; 25 cos 4000t V, 2 kΩ hasta A (io); A–0 0.25 H; A–B 2 µF; en B una fuente 10io V a tierra."""
    io = _senoides_10_5()['io']
    return {
        'Io [mA]': io.fasor,
        'io(t) [mA]': io.texto(),
        'metodo': 'j1000 Ω y −j125 Ω; nodo A con Io = (25 − VA)/2000 y la fuente controlada VB = 10Io.',
    }


def problema_10_6():
    """Fuente 4Vx en A; A–B 20 Ω; 3∠0° A hacia B; B–C j10 Ω; C–0 20 Ω (Vx)."""
    sol = resolver(
        [
            ('E1', 'A', '0', 'C', '0', 4),
            ('Z1', 'A', 'B', 20),
            ('I1', '0', 'B', 3),
            ('Z2', 'B', 'C', 10j),
            ('Z3', 'C', '0', 20),
        ]
    )
    return {
        'Vx [V]': sol['C'],
        'metodo': 'VB = Vx(20 + j10)/20; nodo B: (4Vx − VB)/20 + 3 = Vx/20.',
    }


def problema_10_7():
    """120∠−15° V, 40 Ω y j20 Ω en serie hasta V; de V salen 6∠30° A a tierra; V–0 −j30 Ω y 50 Ω."""
    sol = resolver(
        [
            ('V1', 'a', '0', fasor(120, -15)),
            ('Z1', 'a', 'm', 40),
            ('Z2', 'm', 'v', 20j),
            ('I1', 'v', '0', fasor(6, 30)),
            ('Z3', 'v', '0', -30j),
            ('Z4', 'v', '0', 50),
        ]
    )
    return {
        'V [V]': sol['v'],
        'metodo': 'Nodo V: (120∠−15° − V)/(40 + j20) = 6∠30° + V/(−j30) + V/50.',
    }


def _senoides_10_8():
    omega = 200.0
    sol = resolver(
        [
            ('I1', '0', 'A', fasor(6, 15)),
            ('Z1', 'A', '0', 20),
            ('Z2', 'A', '0', zc(50e-6, omega)),
            ('Z3', 'A', 'B', 40),
            ('Z4', 'B', '0', zl(0.1, omega)),
            ('G1', 'B', 'A', 'A', '0', 0.1),
        ]
    )
    return {'io': Senoide(sol['Z3'], omega)}


def problema_10_8():
    """ω = 200 rad/s; is = 6∠15° A hacia A; A–0 20 Ω y 50 µF (vo); A–B 40 Ω (io); B–0 100 mH; 0.1vo de B hacia A."""
    io = _senoides_10_8()['io']
    return {
        'Io [A]': io.fasor,
        'io(t) [A]': io.texto(),
        'metodo': 'Nodos A y B con −j100 Ω y j20 Ω; la fuente 0.1vo sale de B y entra en A; io = (VA − VB)/40.',
    }


def _senoides_10_9():
    omega = 1e3
    sol = resolver(
        [
            ('V1', 'a', '0', 10),
            ('Z1', 'a', 'A', 20),
            ('Vm', 'A', 'm', 0),
            ('Z2', 'm', '0', 20),
            ('Z3', 'A', 'B', zc(50e-6, omega)),
            ('F1', 'B', '0', 'Vm', 4),
            ('Z4', 'B', 'C', zl(10e-3, omega)),
            ('Z5', 'C', '0', 30),
        ]
    )
    return {'vo': Senoide(sol['C'], omega)}


def problema_10_9():
    """ω = 10³ rad/s; 10 cos 10³t V, 20 Ω hasta A; A–0 20 Ω (io); A–B 50 µF; 4io de B a tierra; B–C 10 mH; C–0 30 Ω."""
    vo = _senoides_10_9()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Nodos A y B con −j20 Ω y j10 Ω, e io = VA/20; vo = VB·30/(30 + j10).',
    }


def _senoides_10_10():
    omega = 2e3
    sol = resolver(
        [
            ('I1', '0', 'A', fasor(36, -90)),
            ('Z1', 'A', '0', 2e3),
            ('Z2', 'A', '0', zl(50e-3, omega)),
            ('Z3', 'A', 'B', zc(2e-6, omega)),
            ('G1', 'B', '0', 'A', '0', 0.1),
            ('Z4', 'B', '0', 4e3),
        ]
    )
    return {'vo': Senoide(sol['B'], omega)}


def problema_10_10():
    """ω = 2 krad/s; 36 sen ωt A hacia A; A–0 2 kΩ y 50 mH (vx); A–B 2 µF; 0.1vx de B a tierra; B–0 4 kΩ (vo)."""
    vo = _senoides_10_10()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Fuente 36∠−90° A, j100 Ω y −j250 Ω; nodos A y B con la fuente 0.1VA saliendo de B.',
        'nota': 'El valor grande de vo se debe a la fuente controlada: 0.1 S por 4 kΩ da una ganancia de 400.',
    }


def problema_10_11():
    """4∠0° V en A; A–C −j5 Ω (Io); A–B 2 Ω; B–C 2 Ω; 2Io hacia B; C–0 j8 Ω."""
    sol = resolver(
        [
            ('V1', 'A', '0', 4),
            ('Z1', 'A', 'x', -5j),
            ('Vm', 'x', 'C', 0),
            ('Z2', 'A', 'B', 2),
            ('Z3', 'B', 'C', 2),
            ('F1', '0', 'B', 'Vm', 2),
            ('Z4', 'C', '0', 8j),
        ]
    )
    return {
        'Io [A]': sol['Vm'],
        'metodo': 'Nodos B y C con Io = (4 − VC)/(−j5): (4 − VB)/2 + 2Io = (VB − VC)/2, e Io + (VB − VC)/2 = VC/j8.',
    }


def _senoides_10_12():
    omega = 1e3
    sol = resolver(
        [
            ('I1', '0', 'A', fasor(20, -90)),
            ('Z1', 'A', '0', 20),
            ('Z2', 'A', 'B', 10),
            ('F1', 'A', 'B', 'Vm', 2),
            ('Z3', 'B', '0', zc(50e-6, omega)),
            ('Z4', 'B', 'm', zl(10e-3, omega)),
            ('Vm', 'm', '0', 0),
        ]
    )
    return {'io': Senoide(sol['Vm'], omega)}


def problema_10_12():
    """ω = 10³ rad/s; 20 sen 1000t A hacia A; A–0 20 Ω; A–B 10 Ω; 2io de A hacia B; B–0 50 µF y 10 mH (io)."""
    io = _senoides_10_12()['io']
    return {
        'Io [A]': io.fasor,
        'io(t) [A]': io.texto(),
        'metodo': 'Fuente 20∠−90° A, −j20 Ω y j10 Ω; nodos A y B con io = VB/j10.',
    }


def problema_10_13():
    """40∠30° V, −j2 Ω hasta B; B–0 3 Ω (Vx); B–C 8 + j6 Ω; C–0 10 Ω; 5∠0° A hacia C."""
    sol = resolver(
        [
            ('V1', 'a', '0', fasor(40, 30)),
            ('Z1', 'a', 'B', -2j),
            ('Z2', 'B', '0', 3),
            ('Z3', 'B', 'C', 8 + 6j),
            ('Z4', 'C', '0', 10),
            ('I1', '0', 'C', 5),
        ]
    )
    return {'Vx [V]': sol['B'], 'metodo': 'Análisis nodal en B y C.'}


def problema_10_14():
    """Nodos 1 y 2: 1–2 j4 Ω y 20∠30° A de 1 hacia 2; 1–0 −j2 Ω y 10 Ω; 2–0 j2 Ω y −j5 Ω."""
    sol = resolver(
        [
            ('Z1', '1', '2', 4j),
            ('I1', '1', '2', fasor(20, 30)),
            ('Z2', '1', '0', -2j),
            ('Z3', '1', '0', 10),
            ('Z4', '2', '0', 2j),
            ('Z5', '2', '0', -5j),
        ]
    )
    return {
        'V1 [V]': sol['1'],
        'V2 [V]': sol['2'],
        'metodo': 'Matriz de admitancias 2×2: nodo 1 con −20∠30° A y nodo 2 con +20∠30° A.',
    }


def problema_10_15():
    """20∠−90° V, 2 Ω hasta A; A–0 −j2 Ω (I); A–B j1 Ω y 5∠0° A de A hacia B; 2I hacia B; B–0 4 Ω."""
    sol = resolver(_red_10_15())
    return {'I [A]': sol['Vm'], 'metodo': 'Nodos A y B con I = VA/(−j2); la fuente 2I entra en B.'}


def _red_10_15():
    return [
        ('V1', 'a', '0', fasor(20, -90)),
        ('Z1', 'a', 'A', 2),
        ('Z2', 'A', 'm', -2j),
        ('Vm', 'm', '0', 0),
        ('Z3', 'A', 'B', 1j),
        ('I1', 'A', 'B', 5),
        ('F1', '0', 'B', 'Vm', 2),
        ('Z4', 'B', '0', 4),
    ]


def problema_10_16():
    """2∠0° A hacia A; A–0 5 Ω; A–B j4 Ω (Vx = VA − VB); B–0 −j3 Ω; 3∠45° A hacia B."""
    sol = resolver(
        [
            ('I1', '0', 'A', 2),
            ('Z1', 'A', '0', 5),
            ('Z2', 'A', 'B', 4j),
            ('Z3', 'B', '0', -3j),
            ('I2', '0', 'B', fasor(3, 45)),
        ]
    )
    return {
        'Vx [V]': sol['A'] - sol['B'],
        'metodo': 'Nodos A y B; Vx es la tensión del inductor j4 Ω, VA − VB.',
        'nota': 'Las marcas + y − de Vx están bajo el inductor j4 Ω: se toma Vx = VA − VB.',
    }


def problema_10_17():
    """100∠20° V en A; A–B j4 Ω; B–0 3 Ω; A–C 1 Ω; C–0 −j2 Ω; B–C 2 Ω (Io de B hacia C)."""
    sol = resolver(
        [
            ('V1', 'A', '0', fasor(100, 20)),
            ('Z1', 'A', 'B', 4j),
            ('Z2', 'B', '0', 3),
            ('Z3', 'A', 'C', 1),
            ('Z4', 'C', '0', -2j),
            ('Z5', 'B', 'C', 2),
        ]
    )
    return {'Io [A]': sol['Z5'], 'metodo': 'Nodos B y C (puente); Io = (VB − VC)/2.'}


def problema_10_18():
    """4∠45° A hacia A; A–0 2 Ω (Vx); A–B 8 + j6 Ω; 2Vx hacia B; B–0 −j1 Ω; B–C 4 + j5 Ω; C–0 −j2 Ω (Vo)."""
    sol = resolver(
        [
            ('I1', '0', 'A', fasor(4, 45)),
            ('Z1', 'A', '0', 2),
            ('Z2', 'A', 'B', 8 + 6j),
            ('G1', '0', 'B', 'A', '0', 2),
            ('Z3', 'B', '0', -1j),
            ('Z4', 'B', 'C', 4 + 5j),
            ('Z5', 'C', '0', -2j),
        ]
    )
    return {'Vo [V]': sol['C'], 'metodo': 'Nodos A, B y C con la fuente controlada 2VA entrando en B.'}


def _red_10_19():
    return [
        ('V1', 'L', 'M', 12),
        ('Z1', 'L', 'R', 2j),
        ('Z2', 'M', 'R', 4),
        ('Z3', 'L', '0', 2),
        ('Z4', 'M', '0', -4j),
        ('G1', '0', 'R', 'L', '0', 0.2),
    ]


def problema_10_19():
    """Fuente 12∠0° V entre L(+) y M; L–R j2 Ω; M–R 4 Ω; L–0 2 Ω (Vo); M–0 −j4 Ω; 0.2Vo hacia R."""
    sol = resolver(_red_10_19())
    return {
        'Vo [V]': sol['L'],
        'metodo': 'Supernodo L–M (VL − VM = 12) y nodo R con la fuente 0.2VL entrando en R.',
    }


def h_10_20(resistencia, inductancia, capacitancia, omega):
    """Vo/Vs del problema 10.20: R en serie y L ∥ C en derivación."""
    zp = par(zl(inductancia, omega), zc(capacitancia, omega))
    return zp / (resistencia + zp)


def problema_10_20():
    """Vs = Vm sen ωt; R en serie; L y C en paralelo a tierra (vo = A sen(ωt + φ))."""
    return {
        'Vo/Vs': r'$\dfrac{j\omega L}{R(1-\omega^2LC)+j\omega L}$',
        'A': r'$\dfrac{V_m\,\omega L}{\sqrt{R^2(1-\omega^2LC)^2+\omega^2L^2}}$',
        'φ': r'$90^\circ-\tan^{-1}\dfrac{\omega L}{R(1-\omega^2LC)}$',
        'metodo': 'L ∥ C = jωL/(1 − ω²LC); divisor de tensión; A es el módulo de Vm·Vo/Vs y φ su ángulo.',
        'nota': 'Como la entrada y la salida se escriben con seno, φ es directamente el ángulo de Vo/Vs; si '
        '1 − ω²LC < 0 la arcotangente se toma en el cuadrante correcto (φ entre −90° y 0°).',
    }


def h_10_21(caso, resistencia, inductancia, capacitancia, omega):
    """Vo/Vi del problema 10.21: a) R + L en serie y C en derivación; b) R + C en serie y L en derivación."""
    zl_, zc_ = zl(inductancia, omega), zc(capacitancia, omega)
    if caso == 'a':
        return zc_ / (resistencia + zl_ + zc_)
    return zl_ / (resistencia + zc_ + zl_)


def problema_10_21():
    """a) R y L en serie, C en derivación (Vo sobre C); b) R y C en serie, L en derivación (Vo sobre L)."""
    return {
        'a) Vo/Vi': r'$\dfrac{1}{1-\omega^2LC+j\omega RC}$',
        'a) ω = 0': 1,
        'a) ω → ∞': 0,
        'a) ω² = 1/LC': r'$-\dfrac{j}{R}\sqrt{L/C}$',
        'b) Vo/Vi': r'$\dfrac{-\omega^2LC}{1-\omega^2LC+j\omega RC}$',
        'b) ω = 0': 0,
        'b) ω → ∞': 1,
        'b) ω² = 1/LC': r'$\dfrac{j}{R}\sqrt{L/C}$',
        'metodo': 'Divisor de tensión; en la resonancia jωL + 1/(jωC) = 0 y sólo queda R en el denominador.',
        'nota': 'a) es un pasabajos y b) un pasaaltos; en la resonancia el módulo vale √(L/C)/R, en cuadratura '
        'con la entrada.',
    }


def h_10_22(r1, r2, inductancia, capacitancia, omega):
    """Vo/Vs del problema 10.22."""
    z = par(r2 + zl(inductancia, omega), zc(capacitancia, omega))
    return z / (r1 + z)


def problema_10_22():
    """Vs y R1 en serie; en derivación la rama R2 + L y el capacitor C (Vo sobre C)."""
    return {
        'Vo/Vs': r'$\dfrac{R_2+j\omega L}{R_1+R_2-\omega^2LCR_1+j\omega(L+R_1R_2C)}$',
        'metodo': 'Z = (R2 + jωL) ∥ 1/(jωC) = (R2 + jωL)/(1 − ω²LC + jωR2C); Vo/Vs = Z/(R1 + Z).',
    }


def h_10_23(resistencia, inductancia, capacitancia, omega):
    """V/Vs del problema 10.23."""
    z = par(zl(inductancia, omega) + zc(capacitancia, omega), zc(capacitancia, omega))
    return z / (resistencia + z)


def problema_10_23():
    """Vs y R en serie; en derivación la rama jωL + 1/(jωC) y otro 1/(jωC) (V sobre este último)."""
    return {
        'V': r'$\dfrac{(1-\omega^2LC)\,V_s}{1-\omega^2LC+j\omega RC(2-\omega^2LC)}$',
        'metodo': 'Nodo V: (Vs − V)/R = jωC·V + V/(jωL + 1/jωC), y 1/(jωL + 1/jωC) = jωC/(1 − ω²LC).',
        'nota': 'En ω² = 1/LC la rama LC serie es un cortocircuito y V = 0.',
    }


# --- Sección 10.3: análisis de lazos ---


def problema_10_24():
    """El circuito del 10.2 (4∠0° V, 2 Ω, −j5 Ω ∥ j4 Ω) por mallas."""
    i1, i2 = mallas([[2 - 5j, 5j], [5j, -5j + 4j]], [4, 0])
    return {
        'I1 [A]': i1,
        'I2 [A]': i2,
        'Vo [V]': 4j * i2,
        'metodo': 'Malla 1: (2 − j5)I1 + j5I2 = 4; malla 2: j5I1 − j1I2 = 0; Vo = j4I2.',
    }


def _senoides_10_25():
    omega = 2.0
    v2 = fasor(6, -90)
    i1, i2 = mallas([[4 - 2j, 2j], [2j, 2j]], [10, -v2])
    return {'io': Senoide(i1 - i2, omega)}


def problema_10_25():
    """ω = 2 rad/s; 10 cos 2t V, 4 Ω hasta A; A–0 0.25 F (io); A–B 2 H; en B la fuente 6 sen 2t V (+ arriba)."""
    io = _senoides_10_25()['io']
    return {
        'Io [A]': io.fasor,
        'io(t) [A]': io.texto(),
        'metodo': 'Mallas horarias con −j2 Ω y j4 Ω: (4 − j2)I1 + j2I2 = 10, j2I1 + j2I2 = −6∠−90°; io = I1 − I2.',
    }


def _senoides_10_26():
    omega = 1e3
    v2 = fasor(20, -90)
    i1, i2 = mallas([[2000 + 400j, -400j], [-400j, 400j - 1000j]], [10, -v2])
    return {'io': Senoide((i1 - i2) * 1e3, omega)}


def problema_10_26():
    """ω = 10³ rad/s; 10 cos 10³t V, 2 kΩ hasta A; A–0 0.4 H (io); A–B 1 µF; en B la fuente 20 sen 10³t V."""
    io = _senoides_10_26()['io']
    return {
        'Io [mA]': io.fasor,
        'io(t) [mA]': io.texto(),
        'metodo': 'j400 Ω y −j1000 Ω; mallas: (2000 + j400)I1 − j400I2 = 10, −j400I1 − j600I2 = −20∠−90°; '
        'io = I1 − I2.',
    }


def problema_10_27():
    """40∠30° V, j10 Ω hasta A; A–0 −j20 Ω; A–B 40 Ω; en B la fuente 50∠0° V. Mallas horarias I1 e I2."""
    i1, i2 = mallas([[10j - 20j, 20j], [20j, 40 - 20j]], [fasor(40, 30), -50])
    return {
        'I1 [A]': i1,
        'I2 [A]': i2,
        'metodo': 'Malla 1: −j10I1 + j20I2 = 40∠30°; malla 2: j20I1 + (40 − j20)I2 = −50.',
    }


def _senoides_10_28():
    omega = 4.0
    z1 = 1 + zl(1, omega)
    zm = zc(1, omega) + 1
    z2 = zl(1, omega) + 1
    i1, i2 = mallas([[z1 + zm, -zm], [-zm, zm + z2]], [10, -fasor(20, -30)])
    return {'i1': Senoide(i1, omega), 'i2': Senoide(i2, omega)}


def problema_10_28():
    """ω = 4 rad/s; v1 = 10 cos 4t, 1 Ω + 1 H hasta A; A–0 1 F + 1 Ω; A–B 1 H + 1 Ω; en B v2 = 20 cos(4t − 30°)."""
    s = _senoides_10_28()
    return {
        'I1 [A]': s['i1'].fasor,
        'i1(t) [A]': s['i1'].texto(),
        'I2 [A]': s['i2'].fasor,
        'i2(t) [A]': s['i2'].texto(),
        'metodo': 'Ramas 1 + j4, 1 − j0.25 (común) y 1 + j4 Ω; matriz de mallas 2×2 con V = [v1, −v2].',
    }


def problema_10_29():
    """Malla 1: 3 Ω, j4 Ω, rama común 2 + j1 Ω y la fuente 30∠20° V; malla 2: 3 Ω, j2 Ω, −j6 Ω y la rama común."""
    zm = 2 + 1j
    i1, i2 = mallas([[3 + 4j + zm, -zm], [-zm, zm + 3 + 2j - 6j]], [fasor(30, 20), 0])
    return {
        'I1 [A]': i1,
        'I2 [A]': i2,
        'metodo': 'Mallas horarias: (5 + j5)I1 − (2 + j1)I2 = 30∠20°; −(2 + j1)I1 + (5 − j3)I2 = 0.',
        'nota': 'La fuente tiene el + a la izquierda: eleva la tensión en el sentido horario de I1.',
    }


def _senoides_10_30():
    omega = 100.0
    vs1, vs2 = fasor(120, 90), 80
    a, b, c = zl(0.3, omega), zl(0.4, omega), zc(50e-6, omega)
    d = zl(0.2, omega) + 10
    i1, i2, i3 = mallas([[20 + a, -a, 0], [-a, a + b + c, -c], [0, -c, c + d]], [vs1, 0, -vs2])
    return {'vo': Senoide(c * (i2 - i3), omega)}


def problema_10_30():
    """ω = 100 rad/s; vs1, 20 Ω hasta A; A–0 300 mH; A–B 400 mH; B–0 50 µF (vo); B–C 200 mH + 10 Ω; en C vs2."""
    vo = _senoides_10_30()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'j30, j40, −j200 y j20 Ω; tres mallas con V = [120∠90°, 0, −80]; vo = −j200(I2 − I3).',
        'nota': 'El enunciado no nombra la incógnita; la figura marca vo sobre el capacitor: se calcula esa tensión.',
    }


def problema_10_31():
    """100∠120° V, 80 Ω hasta A; A–0 −j40 Ω; A–B j60 Ω (Io); B–0 −j40 Ω; B–C 20 Ω; en C 60∠−30° V."""
    i1, i2, i3 = mallas(
        [[80 - 40j, 40j, 0], [40j, -40j + 60j - 40j, 40j], [0, 40j, -40j + 20]],
        [fasor(100, 120), 0, -fasor(60, -30)],
    )
    return {'Io [A]': i2, 'metodo': 'Tres mallas horarias; Io es la corriente de la malla central.'}


def problema_10_32():
    """4∠−30° A hacia A; A–0 2 Ω (Vo); A–B j4 Ω; en B una fuente 3Vo con el − arriba; B–0 −j2 Ω (Io)."""
    i1 = fasor(4, -30)
    i2 = 8 * i1 / (8 + 4j)
    vo = 2 * (i1 - i2)
    io = 3 * vo / 2j
    return {
        'Vo [V]': vo,
        'Io [A]': io,
        'metodo': 'I1 = 4∠−30° (fuente de corriente); malla 2: 2(I2 − I1) + j4I2 − 3Vo = 0 con Vo = 2(I1 − I2); '
        'malla 3: 3Vo − j2I3 = 0, Io = I3.',
        'nota': 'La fuente controlada tiene el − arriba, así que la tensión de B es −3Vo.',
    }


def problema_10_33():
    """El circuito del 10.15 por mallas: fuente de 5∠0° A sobre j1 Ω (malla 2) y 2I entre las mallas 3 y 4."""
    # Incógnitas I1, I3, I4; I2 = 5 A.
    i2 = 5
    i1, i3, i4 = mallas(
        [[2 - 2j, 2j, 0], [2j, -2j + 1j, 4], [-2, 1, 1]],
        [fasor(20, -90), 1j * i2, 0],
    )
    return {
        'I [A]': i1 - i3,
        'metodo': 'I2 = 5 A; malla 1: 2I1 − j2(I1 − I3) = 20∠−90°; '
        'supermalla 3–4: −j2(I3 − I1) + j(I3 − 5) + 4I4 = 0; '
        'I4 − I3 = 2I e I = I1 − I3.',
    }


def problema_10_34():
    """Figura 10.28 por mallas: 40∠90° V, 5 Ω, 8 − j2 Ω, 3∠0° A, 10 + j4 Ω y la carga 20 + j15 Ω (Io)."""
    za, zb, zc_ = 8 - 2j, 10 + 4j, 20 + 15j
    # Incógnitas I1, I2, I3 con I3 − I2 = 3.
    i1, i2, i3 = mallas(
        [[za + zb, -za, -zb], [-(za + zb), 5 + za, zb + zc_], [0, -1, 1]],
        [fasor(40, 90), 0, 3],
    )
    return {
        'Io [A]': i3,
        'metodo': 'Malla 1: (8 − j2)(I1 − I2) + (10 + j4)(I1 − I3) = j40; supermalla 2–3: 5I2 + (8 − j2)(I2 − I1) + '
        '(10 + j4)(I3 − I1) + (20 + j15)I3 = 0; I3 − I2 = 3.',
        'nota': 'Mismo circuito del ejemplo 10.10, resuelto aquí por mallas.',
    }


def problema_10_35():
    """Figura 10.30 por mallas: 20∠0° V, 4 + j2 Ω, 8 Ω, 4∠−90° A, 1 − j3 Ω y la carga 10 − j5 Ω (Io)."""
    za, zb, zd = 4 + 2j, 1 - 3j, 10 - 5j
    # Incógnitas I1, I2, I3 con I3 − I2 = 4∠−90°.
    i1, i2, i3 = mallas(
        [[za + zb + 8, -8, -zb], [-(8 + zb), 8, zb + zd], [0, -1, 1]],
        [0, 20, fasor(4, -90)],
    )
    return {
        'Io [A]': i3,
        'metodo': 'Malla superior: (4 + j2)I1 + (1 − j3)(I1 − I3) + 8(I1 − I2) = 0; supermalla: 8(I2 − I1) + '
        '(1 − j3)(I3 − I1) + (10 − j5)I3 = 20; I3 − I2 = −j4.',
    }


def problema_10_36():
    """4∠90° A de P a TL; TL–M j4 Ω; M–N 2 Ω (Vo); M–TR −j3 Ω; TR–Q 12∠0° V; P–N y N–Q 2 Ω; 2∠0° A de P a Q."""
    i1, i3 = fasor(4, 90), -2
    i2 = (2 * i1 + 2 * i3 - 12) / (4 - 3j)
    return {
        'Vo [V]': 2 * (i1 - i2),
        'metodo': 'Las fuentes de corriente fijan I1 = j4 e I3 = −2; '
        'malla 2: −j3I2 + 12 + 2(I2 − I3) + 2(I2 − I1) = 0; '
        'Vo = 2(I1 − I2).',
    }


def problema_10_37():
    """Fuentes 120∠−90° V (+ arriba) y 120∠−30° V (+ abajo) apiladas; Z = 80 − j35 Ω en T–M, M–B y T–B."""
    z = 80 - 35j
    ia, ib, ic = mallas([[z, 0, -z], [0, z, -z], [-z, -z, 3 * z]], [fasor(120, -90), -fasor(120, -30), 0])
    return {
        'I1 [A]': ia,
        'I2 [A]': ib - ia,
        'I3 [A]': -ib,
        'metodo': 'Mallas horarias IA, IB (izquierda) e IC (derecha); las corrientes de los cables marcados son '
        'I1 = IA, '
        'I2 = IB − IA, I3 = −IB.',
        'nota': 'I1, I2 e I3 se toman como las corrientes de los cables superior, medio e inferior, hacia la '
        'derecha como indican las flechas; suman cero.',
    }


def problema_10_38():
    """10∠90° V (+ en T) entre T y R; 2∠0° A de P a T; T–C 2 Ω; P–C j2 Ω; C–R −j4 Ω; P–0 y R–0 1 Ω; 4∠0° A hacia C."""
    i1 = 2
    # Incógnitas I2, I3, I4 con I4 − I3 = 4.
    i2, i3, i4 = mallas(
        [[2 - 4j, 0, 4j], [4j, 1 + 2j, 1 - 4j], [0, -1, 1]],
        [2 * i1 - fasor(10, 90), 2j * i1, 4],
    )
    return {
        'Io [A]': -i2,
        'metodo': 'I1 = 2 A; malla 2: 2(I2 − 2) + j10 − j4(I2 − I4) = 0; '
        'supermalla 3–4: j2(I3 − 2) + I3 − j4(I4 − I2) '
        '+ I4 = 0; I4 − I3 = 4; Io = −I2.',
        'nota': 'Io es la corriente del cable superior que sale del + de la fuente de tensión hacia la izquierda.',
    }


def problema_10_39():
    """12∠64° V, 20 Ω hasta A; A–B −j15 Ω; B–C j16 Ω; C–0 −j25 Ω; B–0 8 Ω (Ix); A–C 10 Ω por arriba."""
    i1, i2, i3 = mallas(
        [[28 - 15j, -8, 15j], [-8, 8 - 9j, -16j], [15j, -16j, 10 + 1j]],
        [fasor(12, 64), 0, 0],
    )
    return {
        'I1 [A]': i1,
        'I2 [A]': i2,
        'I3 [A]': i3,
        'Ix [A]': i1 - i2,
        'metodo': 'Tres mallas horarias (izquierda, derecha y superior); Ix = I1 − I2.',
    }


# --- Sección 10.4: superposición ---


def _l(nombre, a, b, inductancia, omega):
    """Inductor a la pulsación omega; en continua (omega = 0) es un corto, una fuente de 0 V."""
    return ('V' + nombre, a, b, 0.0) if omega == 0 else ('Z' + nombre, a, b, zl(inductancia, omega))


def _c(nombre, a, b, capacitancia, omega):
    """Capacitor a la pulsación omega; en continua (omega = 0) es un circuito abierto."""
    return ('Z' + nombre, a, b, 1e15 if omega == 0 else zc(capacitancia, omega))


def superponer(red, fuentes):
    """Resuelve red(omega) una vez por fuente, con las demás fuentes independientes anuladas.

    fuentes: {nombre de la fuente: pulsación}. Devuelve {nombre: solución con sólo esa fuente}.
    """
    respuestas = {}
    for activa, omega in fuentes.items():
        elementos = [e if e[0] == activa else anular([e])[0] for e in red(omega)]
        respuestas[activa] = resolver(elementos)
    return respuestas


def red_10_40(omega):
    """La red del problema 10.40 a la pulsación dada."""
    return [
        ('V1', 'a', '0', 10),
        ('Z1', 'a', 'A', 4),
        ('Vm', 'A', 'm', 0),
        _l('L', 'm', '0', 1, omega),
        ('Z2', 'A', 'B', 2),
        ('V2', 'B', '0', 8),
    ]


def _senoides_10_40():
    r = superponer(red_10_40, {'V1': 4.0, 'V2': 0})
    return {'io': Suma(Senoide(r['V1']['Vm'], 4), constante=r['V2']['Vm'].real)}


def problema_10_40():
    """10 cos 4t V, 4 Ω hasta A; A–0 1 H (io); A–B 2 Ω; en B una fuente de 8 V de continua."""
    io = _senoides_10_40()['io']
    return {
        'io(t) [A]': io.texto(),
        'metodo': 'Continua: el inductor es un corto, io = 8/2 = 4 A. Alterna (ω = 4): nodo A con j4 Ω y la fuente de '
        '8 V en corto.',
    }


def _senoides_10_41():
    def h(omega):
        z_r = 2
        return z_r / (z_r + zc(0.25, omega))

    return {'vo': Suma(Senoide(6 * h(2), 2), Senoide(fasor(4, -90) * h(4), 4))}


def problema_10_41():
    """Vs = 6 cos 2t + 4 sen 4t V sobre 0.25 F en serie con 2 Ω (vo sobre el resistor)."""
    vo = _senoides_10_41()['vo']
    return {
        'vo(t) [V]': vo.texto(),
        'metodo': 'Vo/Vs = jωRC/(1 + jωRC) = j0.5ω/(1 + j0.5ω); se aplica a cada término y se suman las respuestas.',
    }


def problema_10_42():
    """20∠0° V, j10 Ω hasta A; A–0 50 Ω; Io por el cable hacia −j40 Ω (a tierra) y 60 Ω + fuente 30∠45° V."""
    elementos = [
        ('V1', 'a', '0', 20),
        ('Z1', 'a', 'A', 10j),
        ('Z2', 'A', '0', 50),
        ('Vm', 'A', 'B', 0),
        ('Z3', 'B', '0', -40j),
        ('Z4', 'B', 'C', 60),
        ('V2', 'C', '0', fasor(30, 45)),
    ]
    r = superponer(lambda _: elementos, {'V1': 1, 'V2': 1})
    return {
        "Io' [A]": r['V1']['Vm'],
        "Io'' [A]": r['V2']['Vm'],
        'Io [A]': r['V1']['Vm'] + r['V2']['Vm'],
        'metodo': 'Superposición: cada fuente con la otra en corto; Io es la corriente que entra en '
        '−j40 Ω ∥ (60 Ω + fuente).',
    }


def red_10_43(_omega=2.0):
    """La red del problema 10.43 a ω = 2 rad/s."""
    return [
        ('I1', '0', 'A', fasor(5, 10)),
        ('Z1', 'A', '0', 8j),
        ('V1', 'B', '0', fasor(10, -60)),
        ('Vm', 'B', 'm', 0),
        ('Z2', 'm', 'A', 3 - 4j),
    ]


def _senoides_10_43():
    r = superponer(red_10_43, {'I1': 2.0, 'V1': 2.0})
    return {'ix': Senoide(r['I1']['Vm'] + r['V1']['Vm'], 2)}


def problema_10_43():
    """ω = 2 rad/s; 5 cos(2t + 10°) A hacia A; A–0 4 H; A–B 1/8 F + 3 Ω (ix de B hacia A); en B 10 cos(2t − 60°) V."""
    ix = _senoides_10_43()['ix']
    return {
        'Ix [A]': ix.fasor,
        'ix(t) [A]': ix.texto(),
        'metodo': 'j8 Ω y 3 − j4 Ω; superposición: división de corriente con la fuente de tensión en corto, y divisor '
        'con la fuente de corriente abierta.',
    }


def red_10_44(omega):
    """La red del problema 10.44 a la pulsación dada."""
    return [
        ('I1', '0', 'A', fasor(12, 10)),
        ('Z1', 'A', '0', 16),
        ('Z2', 'A', 'm', 20),
        _l('L', 'm', 'B', 5, omega),
        ('V1', 'B', '0', fasor(50, -90)),
    ]


def _senoides_10_44():
    r = superponer(red_10_44, {'I1': 6.0, 'V1': 2.0})
    return {'vx': Suma(Senoide(r['I1']['A'], 6), Senoide(r['V1']['A'], 2))}


def problema_10_44():
    """Is = 12 cos(6t + 10°) A hacia A; A–0 16 Ω (vx); A–B 20 Ω + 5 H; en B vs = 50 sen 2t V."""
    vx = _senoides_10_44()['vx']
    return {
        'vx(t) [V]': vx.texto(),
        'metodo': 'ω = 6: Vx = Is·16 ∥ (20 + j30); ω = 2: Vx = 50∠−90°·16/(36 + j10). Se suman en el tiempo.',
    }


def red_10_45(omega):
    """El lazo del problema 10.45 a la pulsación dada."""
    return [
        ('V1', 'a', '0', fasor(16, 30)),
        ('Z1', 'a', 'b', 20),
        ('V2', 'b', 'c', fasor(6, -90)),
        _l('L', 'c', '0', 0.3, omega),
    ]


def _senoides_10_45():
    r = superponer(red_10_45, {'V1': 10.0, 'V2': 4.0})
    return {'i': Suma(Senoide(r['V1']['Z1'], 10), Senoide(r['V2']['Z1'], 4))}


def problema_10_45():
    """Lazo: 16 cos(10t + 30°) V, 20 Ω (i), la fuente 6 sen 4t V (+ hacia el resistor) y 300 mH."""
    i = _senoides_10_45()['i']
    return {
        'i(t) [A]': i.texto(),
        'metodo': 'I = (V1 − V2)/(20 + jωL) para cada pulsación: 16∠30°/(20 + j3) y −6∠−90°/(20 + j1.2).',
        'nota': 'Junto a la fuente de la derecha hay una etiqueta «−j1 Ω» sin elemento dibujado; se la ignora (una '
        'reactancia fija no tiene sentido con dos frecuencias distintas).',
    }


def red_10_46(omega):
    """La red del problema 10.46 a la pulsación dada."""
    return [
        ('V1', 'a', '0', 12),
        ('Z1', 'a', 'A', 6),
        _c('C', 'A', '0', 1 / 12, omega),
        ('I1', '0', 'A', fasor(4, -90)),
        _l('L', 'A', 'B', 2, omega),
        ('V2', 'B', '0', 10),
    ]


def _senoides_10_46():
    r = superponer(red_10_46, {'V1': 3.0, 'I1': 2.0, 'V2': 0})
    return {'vo': Suma(Senoide(r['V1']['A'], 3), Senoide(r['I1']['A'], 2), constante=r['V2']['A'].real)}


def problema_10_46():
    """12 cos 3t V, 6 Ω hasta A; A–0 1/12 F (vo) y 4 sen 2t A hacia A; A–B 2 H; en B 10 V de continua."""
    vo = _senoides_10_46()['vo']
    return {
        'vo(t) [V]': vo.texto(),
        'metodo': 'Continua: vo = 10 V (inductor en corto). ω = 3: nodo A con −j4 y j6 Ω. ω = 2: 4∠−90° A sobre '
        '6 ∥ −j6 ∥ j4 Ω.',
    }


def red_10_47(omega):
    """La red del problema 10.47 a la pulsación dada."""
    return [
        ('V1', 'a', '0', fasor(10, -120)),
        ('Z1', 'a', 'x', 1),
        _c('C', 'x', 'A', 1 / 6, omega),
        ('Z2', 'A', '0', 2),
        ('V2', 'B', 'A', 24),
        ('I1', '0', 'B', 2),
        _l('L', 'B', 'C', 2, omega),
        ('Z3', 'C', '0', 4),
    ]


def _senoides_10_47():
    r = superponer(red_10_47, {'V1': 1.0, 'I1': 3.0, 'V2': 0})
    return {'io': Suma(Senoide(r['V1']['Z3'], 1), Senoide(r['I1']['Z3'], 3), constante=r['V2']['Z3'].real)}


def problema_10_47():
    """10 sen(t − 30°) V, 1 Ω + 1/6 F hasta A; A–0 2 Ω; 24 V de A a B (+ en B); 2 cos 3t A hacia B; B–C 2 H; 4 Ω."""
    io = _senoides_10_47()['io']
    return {
        'io(t) [A]': io.texto(),
        'metodo': 'Continua: io = 24/(2 + 4) = 4 A. ω = 1 (10∠−120° V) y ω = 3 (2∠0° A): A y B quedan unidos por la '
        'fuente de 24 V en corto; división de tensión o de corriente.',
    }


def red_10_48(omega):
    """La red del problema 10.48 a la pulsación dada."""
    return [
        ('V1', 'S', 'L', 50),
        ('I1', '0', 'L', fasor(2, -90)),
        _c('C', 'S', 'T', 20e-6, omega),
        _l('L', 'L', 'M', 40e-3, omega),
        ('Z1', 'M', 'T', 80),
        ('Z2', 'M', '0', 60),
        ('Z3', 'R', 'T', 100),
        ('V2', 'R', '0', 24),
    ]


def _senoides_10_48():
    r = superponer(red_10_48, {'V1': 2000.0, 'I1': 4000.0, 'V2': 0})
    return {
        'io': Suma(
            Senoide(r['V1']['Z3'] * 1e3, 2000), Senoide(r['I1']['Z3'] * 1e3, 4000), constante=r['V2']['Z3'].real * 1e3
        )
    }


def problema_10_48():
    """50 cos 2000t V entre S(+) y L; 2 sen 4000t A hacia L; S–T 20 µF; L–M 40 mH; M–T 80 Ω; M–0 60 Ω.

    T–R 100 Ω (io de R hacia T) y en R una fuente de 24 V de continua.
    """
    io = _senoides_10_48()['io']
    return {
        'io(t) [mA]': io.texto(),
        'metodo': 'Continua: io = 24/(100 + 80 + 60) = 0.1 A. ω = 2000 (−j25, j80 Ω) y ω = 4000 (−j12.5, j160 Ω): '
        'análisis nodal con las otras fuentes anuladas.',
        'nota': 'io sube por los 100 Ω, desde la fuente de 24 V hacia el nodo superior.',
    }


# --- Sección 10.5: transformación de fuentes ---


def _senoides_10_49():
    omega = 200.0
    corriente = fasor(8, -60)
    serie = 3 + zl(5e-3, omega) + zc(1e-3, omega)
    return {'i': Senoide(5 * corriente / (5 + serie), omega)}


def problema_10_49():
    """ω = 200 rad/s; 5 Ω y 8 sen(200t + 30°) A en paralelo; luego 3 Ω, 5 mH y 1 mF en serie (i)."""
    i = _senoides_10_49()['i']
    return {
        'I [A]': i.fasor,
        'i(t) [A]': i.texto(),
        'metodo': 'La fuente 8∠−60° A con 5 Ω en paralelo pasa a 40∠−60° V con 5 Ω en serie; '
        'I = 40∠−60°/(8 + j1 − j5).',
    }


def _senoides_10_50():
    omega = 1e5
    z1 = par(20, zc(0.2e-6, omega))
    v1 = 5 / 20 * z1
    return {'vo': Senoide(v1 * 80 / (z1 + zl(0.4e-3, omega) + 80), omega)}


def problema_10_50():
    """ω = 10⁵ rad/s; 5 cos 10⁵t V, 20 Ω hasta A; A–0 0.2 µF; A–B 0.4 mH; B–0 80 Ω (vo)."""
    vo = _senoides_10_50()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': '5 V con 20 Ω pasa a 0.25 A ∥ 20 Ω ∥ −j50 Ω, y vuelve a fuente de tensión 0.25·(20 ∥ −j50) en serie '
        'con 20 ∥ −j50; divisor con j40 + 80 Ω.',
    }


def problema_10_51():
    """El circuito del 10.42 por transformación de fuentes."""
    is1 = 20 / 10j
    is2 = fasor(30, 45) / 60
    va = (is1 + is2) / (1 / 10j + 1 / 50 + 1 / -40j + 1 / 60)
    return {
        'Io [A]': va / -40j + (va - fasor(30, 45)) / 60,
        'metodo': 'Cada fuente de tensión con su impedancia serie pasa a fuente de corriente (−j2 A ∥ j10 Ω y '
        '0.5∠45° A ∥ 60 Ω); todo queda en paralelo en el nodo A; Io = VA/(−j40) + (VA − 30∠45°)/60.',
    }


def problema_10_52():
    """60∠0° V, 2 + j4 Ω hasta A; A–0 6 Ω; A–B −j2 Ω; B–0 4 − j3 Ω (Ix); 5∠90° A hacia B."""
    z_eq = par(2 + 4j, 6)
    v_eq = 60 / (2 + 4j) * z_eq
    za = z_eq - 2j
    i_total = v_eq / za + fasor(5, 90)
    return {
        'Ix [A]': i_total * par(za, 4 - 3j) / (4 - 3j),
        'metodo': '60 V con 2 + j4 Ω pasa a fuente de corriente; con 6 Ω vuelve a fuente de tensión; '
        'se suma −j2 Ω y se '
        'pasa otra vez a corriente, en paralelo con 5∠90° A; división de corriente con 4 − j3 Ω.',
    }


def problema_10_53():
    """20∠0° V, 4 Ω hasta A; A–0 j2 Ω; A–B −j3 Ω; B–0 2 Ω; B–C j4 Ω; C–0 −j2 Ω (Vo)."""
    z1 = par(4, 2j)
    v1 = 5 * z1
    z2 = z1 - 3j
    z3 = par(z2, 2)
    v3 = v1 / z2 * z3
    return {
        'Vo [V]': v3 * -2j / (z3 + 4j - 2j),
        'metodo': 'Transformaciones sucesivas: 5 A ∥ 4 ∥ j2 Ω, fuente de tensión con −j3 Ω en serie, '
        'fuente de corriente '
        '∥ 2 Ω y, al final, divisor de tensión con j4 y −j2 Ω.',
    }


def problema_10_54():
    """El circuito del 10.7 por transformación de fuentes."""
    zs = 40 + 20j
    corriente = fasor(120, -15) / zs - fasor(6, 30)
    return {
        'V [V]': corriente / (1 / zs + 1 / -30j + 1 / 50),
        'metodo': '120∠−15° V con 40 + j20 Ω pasa a fuente de corriente; se resta la de 6∠30° A que sale del '
        'nodo y se '
        'multiplica por (40 + j20) ∥ −j30 ∥ 50 Ω.',
    }


# --- Sección 10.6: equivalentes de Thevenin y Norton ---


def red_10_55(caso):
    """Las redes a) y b) del problema 10.55 (terminales a y 0)."""
    if caso == 'a':
        return [('V1', 'x', '0', fasor(50, 30)), ('Z1', 'x', 'A', 20j), ('Z2', 'A', '0', -10j), ('Z3', 'A', 'a', 10)]
    return [('I1', '0', 'A', 4), ('Z1', 'A', '0', 8), ('Z2', 'A', 'a', -5j), ('Z3', 'a', '0', 10j)]


def problema_10_55():
    """a) 50∠30° V, j20 Ω, −j10 Ω en derivación y 10 Ω hasta a; b) 4∠0° A ∥ 8 Ω, −j5 Ω hasta a y j10 Ω a tierra."""
    a = _equivalentes(*thevenin(red_10_55('a'), 'a'))
    b = _equivalentes(*thevenin(red_10_55('b'), 'a'))
    return {
        **{f'a) {k}': v for k, v in a.items()},
        **{f'b) {k}': v for k, v in b.items()},
        'metodo': 'Vth a circuito abierto (divisor de tensión o de corriente); Zth con las fuentes anuladas; '
        'ZN = Zth e '
        'IN = Vth/Zth.',
    }


def red_10_56(caso):
    """Las redes a) y b) del problema 10.56 (terminales a y 0)."""
    if caso == 'a':
        return [('Z1', '0', 'm', 6), ('Z2', 'm', 'a', par(4j, -2j)), ('I1', '0', 'a', 2)]
    return [
        ('V1', 'x', '0', fasor(120, 45)),
        ('Z1', 'x', 'A', 30),
        ('Z2', 'A', '0', 60),
        ('Z3', 'A', 'a', 10j),
        ('Z4', 'a', '0', -5j),
    ]


def problema_10_56():
    """a) 2∠0° A entre b y a con 6 Ω + (j4 ∥ −j2) Ω en paralelo; b) 120∠45° V, 30 Ω, 60 Ω, j10 Ω y −j5 Ω en a–b."""
    a = _equivalentes(*thevenin(red_10_56('a'), 'a'))
    b = _equivalentes(*thevenin(red_10_56('b'), 'a'))
    return {
        **{f'a) {k}': v for k, v in a.items()},
        **{f'b) {k}': v for k, v in b.items()},
        'metodo': 'a) Zth = 6 + j4 ∥ (−j2) = 6 − j4 Ω y Vth = 2Zth. b) Zth = −j5 ∥ (j10 + 30 ∥ 60) y Vth por '
        'divisores.',
    }


def red_10_57():
    """La red del problema 10.57 (terminales a y 0)."""
    return [('V1', 'x', '0', fasor(60, 120)), ('Z1', 'x', 'A', 5 - 10j), ('Z2', 'A', '0', 20j), ('Z3', 'A', 'a', 2)]


def problema_10_57():
    """60∠120° V, 5 − j10 Ω hasta A; A–0 j20 Ω; A–a 2 Ω."""
    return {
        **_equivalentes(*thevenin(red_10_57(), 'a')),
        'metodo': 'Zth = 2 + (5 − j10) ∥ j20; Vth = 60∠120°·j20/(5 + j10); IN = Vth/Zth.',
    }


def red_10_58():
    """La red del problema 10.58 (terminales a y 0)."""
    return [('I1', '0', 'a', fasor(5, 45)), ('Z1', 'a', '0', 8 - 6j), ('Z2', 'a', '0', 10j)]


def problema_10_58():
    """5∠45° A hacia a, con 8 − j6 Ω y j10 Ω en paralelo entre a y b."""
    vth, zth = thevenin(red_10_58(), 'a')
    return {
        'Zth [Ω]': zth,
        'Vth [V]': vth,
        'metodo': 'Zth = (8 − j6) ∥ j10; Vth = 5∠45°·Zth.',
    }


def red_10_59():
    """La red del problema 10.59 (salida en s y 0)."""
    return [('G1', '0', 'A', 'A', 'B', 0.2), ('Z1', 'A', '0', 40j), ('Z2', 'A', 'B', -2j), ('Z3', 'B', 's', 10)]


def problema_10_59():
    """0.2Vo hacia A; A–0 j40 Ω; A–B −j2 Ω (Vo = VA − VB); B–salida 10 Ω."""
    _, zsal = thevenin(red_10_59(), 's')
    return {
        'Zsal [Ω]': zsal,
        'metodo': 'Con 1 A entrando por la salida: Vo = j2 (sobre el capacitor), VA = j40(1 + 0.2Vo) y '
        'Zsal = VA + 10 − j2 = −6 + j38 Ω.',
        'nota': 'La parte real negativa se debe a la fuente controlada, que entrega potencia.',
    }


def red_10_60():
    """La red del problema 10.60 (d es el mismo nodo que a; b es 0)."""
    return [
        ('V1', 'x', '0', 20),
        ('Z1', 'x', 'c', 10),
        ('Z2', 'c', '0', 5j),
        ('Z3', 'c', 'a', -4j),
        ('I1', '0', 'a', 4),
        ('Z4', 'a', '0', 4),
    ]


def problema_10_60():
    """20∠0° V, 10 Ω hasta c; c–0 j5 Ω; c–d −j4 Ω; d unido a a; 4∠0° A hacia a; a–b 4 Ω."""
    vab, zab = thevenin(red_10_60(), 'a')
    vcd, zcd = thevenin(red_10_60(), 'c', 'a')
    return {
        'a) Zth [Ω]': zab,
        'a) Vth [V]': vab,
        'b) Zth [Ω]': zcd,
        'b) Vth [V]': vcd,
        'metodo': 'Análisis nodal en c y a para las tensiones a circuito abierto; Zth con las fuentes anuladas '
        '(a–b: 4 ∥ (−j4 + 10 ∥ j5); c–d: −j4 ∥ (10 ∥ j5 + 4)).',
        'nota': 'El terminal d está sobre el cable que lleva a a, así que Vcd = Vc − Va.',
    }


def red_10_61():
    """La red del problema 10.61 (terminales a y 0)."""
    return [
        ('I1', '0', 'A', 2),
        ('Vm', 'A', 'm', 0),
        ('Z1', 'm', '0', -3j),
        ('Z2', 'A', 'a', 4),
        ('F1', '0', 'a', 'Vm', 1.5),
    ]


def problema_10_61():
    """2∠0° A hacia A; A–0 −j3 Ω (Ix); A–a 4 Ω; 1.5Ix hacia a."""
    vth, zth = thevenin(red_10_61(), 'a')
    return {
        'Zth [Ω]': zth,
        'Vth [V]': vth,
        'metodo': 'A circuito abierto la corriente de los 4 Ω es −1.5Ix y la LCK en A da Ix = 2 + 1.5Ix; Zth con una '
        'fuente de prueba de 1 A en a.',
    }


def red_10_62(con_carga=True):
    """La red del problema 10.62 a ω = 1 rad/s; con_carga agrega los 2 Ω de salida."""
    omega = 1.0
    red = [
        ('V1', 'x', '0', 12),
        ('Vm', 'x', 'y', 0),
        ('Z1', 'y', 'A', 4),
        ('Z2', 'A', '0', zc(0.25, omega)),
        ('Z3', 'A', 'B', zl(2, omega)),
        ('F1', 'A', 'B', 'Vm', 3),
        ('Z4', 'B', '0', zc(1 / 8, omega)),
    ]
    return [*red, ('Z5', 'B', '0', 2)] if con_carga else red


def _senoides_10_62():
    vth, zth = thevenin(red_10_62(con_carga=False), 'B')
    return {'vo': Senoide(vth * 2 / (2 + zth), 1)}


def problema_10_62():
    """ω = 1 rad/s; 12 cos t V, 4 Ω hasta A (io); A–0 1/4 F; A–B 2 H; 3io de A hacia B; B–0 1/8 F y 2 Ω (vo)."""
    vth, zth = thevenin(red_10_62(con_carga=False), 'B')
    vo = _senoides_10_62()['vo']
    return {
        'Zth [Ω]': zth,
        'Vth [V]': vth,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Thevenin visto por los 2 Ω (−j4, j2 y −j8 Ω, con la fuente 3io); vo = Vth·2/(2 + Zth).',
    }


def red_10_63():
    """La red del problema 10.63 a ω = 200 rad/s (terminales a y 0)."""
    omega = 200.0
    return [
        ('I1', '0', 'A', fasor(4, 30)),
        ('Z1', 'A', '0', zl(10, omega)),
        ('Z2', 'A', '0', 2e3),
        ('Z3', 'A', 'a', zc(5e-6, omega)),
    ]


def problema_10_63():
    """ω = 200 rad/s; 4 cos(200t + 30°) A con 10 H y 2 kΩ en paralelo; 5 µF hasta a."""
    vth, zth = thevenin(red_10_63(), 'a')
    return {
        'ZN [Ω]': zth,
        'IN [A]': vth / zth,
        'metodo': 'j2000 ∥ 2000 Ω en serie con −j1000 Ω; IN es la corriente de cortocircuito (división de corriente).',
    }


def red_10_64():
    """La red del problema 10.64 (terminales a y b)."""
    return [
        ('I1', '0', 'T', fasor(3, 60)),
        ('Z1', 'T', 'a', 60),
        ('Z2', 'a', '0', 80j),
        ('Z3', 'T', 'b', 40),
        ('Z4', 'b', '0', -30j),
    ]


def problema_10_64():
    """3∠60° A alimenta dos ramas en paralelo: 60 Ω + j80 Ω (a entre ambos) y 40 Ω − j30 Ω (b entre ambos)."""
    vth, zth = thevenin(red_10_64(), 'a', 'b')
    return {
        'ZN [Ω]': zth,
        'IN [A]': vth / zth,
        'metodo': 'Con la fuente abierta, entre a y b quedan 60 + 40 Ω en paralelo con j80 − j30 Ω: ZN = 100 ∥ j50. '
        'Va − Vb a circuito abierto con la corriente repartida entre las dos ramas; IN = Vth/ZN.',
    }


def red_10_65(con_carga=True):
    """La red del problema 10.65 a ω = 2 rad/s; con_carga agrega el inductor de 4 H entre M y 0."""
    omega = 2.0
    red = [
        ('Z1', 'TL', '0', zc(0.25, omega)),
        ('Z2', 'TL', 'M', 2),
        ('V1', 'M', 'TR', 5),
        ('Z3', 'TR', '0', zc(0.5, omega)),
    ]
    return [*red, ('Z4', 'M', '0', zl(4, omega))] if con_carga else red


def _senoides_10_65():
    vth, zth = thevenin(red_10_65(con_carga=False), 'M')
    corriente_n = vth / zth
    return {'io': Senoide(corriente_n * zth / (zth + zl(4, 2)), 2)}


def problema_10_65():
    """ω = 2 rad/s; 1/4 F a tierra, 2 Ω hasta M; M–0 4 H (io); 5 cos 2t V de M (+) a TR; TR–0 1/2 F."""
    vth, zth = thevenin(red_10_65(con_carga=False), 'M')
    io = _senoides_10_65()['io']
    return {
        'ZN [Ω]': zth,
        'IN [A]': vth / zth,
        'io(t) [A]': io.texto(),
        'metodo': 'Norton visto por el inductor: ZN = (2 − j2) ∥ (−j1), IN = corriente de cortocircuito; '
        'io = IN·ZN/(ZN + j8).',
    }


def red_10_66():
    """La red del problema 10.66 a ω = 10 rad/s (terminales a y 0)."""
    omega = 10.0
    return [
        ('I1', '0', 'A', fasor(2, -90)),
        ('Z1', 'A', '0', 10),
        ('Z2', 'A', 'X', zc(10e-3, omega)),
        ('V1', 'a', 'X', 12),
        ('Z3', 'a', '0', zl(0.5, omega)),
        ('G1', '0', 'a', 'A', '0', 2),
    ]


def problema_10_66():
    """ω = 10 rad/s; 2 sen ωt A hacia A; A–0 10 Ω (vo); A–X 10 mF; 12 cos ωt V de X a a (+ en a).

    Además a–0 1/2 H y la fuente controlada 2vo hacia a.
    """
    return {
        **_equivalentes(*thevenin(red_10_66(), 'a')),
        'metodo': 'Fasores 2∠−90° A y 12∠0° V, −j10 Ω y j5 Ω; Vth por análisis nodal con la fuente 2vo; '
        'Zth con 1 A de '
        'prueba y las fuentes independientes anuladas.',
    }


def red_10_67():
    """El puente del problema 10.67 (a = L, b = R)."""
    return [
        ('V1', 'T', '0', fasor(60, 45)),
        ('Z1', 'T', 'L', 13 - 5j),
        ('Z2', 'T', 'R', 12),
        ('Z3', 'L', '0', 10),
        ('Z4', 'R', '0', 8 + 6j),
    ]


def problema_10_67():
    """Puente: 60∠45° V entre T y 0; T–a 13 − j5 Ω; T–b 12 Ω; a–0 10 Ω; b–0 8 + j6 Ω."""
    vth, zth = thevenin(red_10_67(), 'L', 'R')
    return {
        **_equivalentes(vth, zth),
        'metodo': 'Vth = Va − Vb con dos divisores de tensión; Zth = (13 − j5) ∥ 10 + 12 ∥ (8 + j6) con la '
        'fuente en corto.',
    }


def red_10_68():
    """La red del problema 10.68 a ω = 10 rad/s (terminales a y 0)."""
    omega = 10.0
    return [
        ('V1', 'x', '0', fasor(6, -90)),
        ('Vm', 'x', 'y', 0),
        ('Z1', 'y', 'A', 4),
        ('E1', 'A', '0', 'a', '0', 1 / 3),
        ('F1', '0', 'a', 'Vm', 4),
        ('Z2', 'a', '0', zc(1 / 20, omega)),
        ('Z3', 'a', '0', zl(1, omega)),
    ]


def problema_10_68():
    """ω = 10 rad/s; 6 sen 10t V, 4 Ω (io) y la fuente vo/3; aparte, 4io hacia a con 1/20 F y 1 H a tierra (vo)."""
    vth, zth = thevenin(red_10_68(), 'a')
    return {
        'Zth [Ω]': zth,
        'Vth [V]': vth,
        'metodo': 'Las dos partes se acoplan sólo por las fuentes controladas: io = (Vs − vo/3)/4 y vo = 4io·Zp con '
        'Zp = −j2 ∥ j10 = −j2.5 Ω; con 1 A de prueba, Zth = Zp/(1 + Zp/3).',
    }


# --- Sección 10.7: circuitos de ca con amplificadores operacionales ---


def h_10_69(resistencia, capacitancia, omega):
    """Vo/Vs del derivador del problema 10.69, resuelto con un amplificador operacional ideal."""
    sol = resolver(
        [
            ('V1', 's', '0', 1),
            ('Z1', 's', 'n', zc(capacitancia, omega)),
            ('Z2', 'n', 'o', resistencia),
            ('O1', '0', 'n', 'o'),
        ]
    )
    return sol['o']


def problema_10_69():
    """Derivador inversor: C en la entrada y R en la realimentación; vs = Vm sen ωt con ω = 1/RC."""
    return {
        'Vo/Vs': r'$-j\omega RC$',
        'vo(t)': r'$V_m\cos(\omega t + 180^\circ) = -V_m\cos\omega t$',
        'metodo': 'Vo/Vs = −R/(1/jωC) = −jωRC; con ωRC = 1 y Vs = Vm∠−90°, Vo = −j·Vm∠−90° = Vm∠180°.',
    }


def _senoides_10_70():
    omega = 4e4
    sol = resolver(
        [
            ('V1', 's', '0', 2),
            ('Z1', 's', 'n', 50e3),
            ('Z2', 'n', 'o', 100e3),
            ('Z3', 'n', 'o', zc(10e-9, omega)),
            ('O1', '0', 'n', 'o'),
        ]
    )
    return {'vo': Senoide(sol['o'], omega)}


def problema_10_70():
    """Integrador con pérdidas: 50 kΩ de entrada, 100 kΩ ∥ 10 nF de realimentación; vs = 2 cos(4×10⁴t) V."""
    vo = _senoides_10_70()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Inversor: Vo = −(Zf/50k)·Vs con Zf = 100k ∥ (−j2.5k) Ω.',
    }


def _senoides_10_71():
    omega = 2.0
    sol = resolver(
        [
            ('V1', 's', '0', fasor(8, 30)),
            ('O1', 's', 'n', 'o'),
            ('Z1', 'o', 'n', 10e3),
            ('Z2', 'o', 'n', zc(0.5e-6, omega)),
            ('Z3', 'n', '0', 2e3),
        ]
    )
    return {'vo': Senoide(sol['o'], omega)}


def problema_10_71():
    """No inversor: la fuente 8 cos(2t + 30°) V en la entrada +; 10 kΩ ∥ 0.5 µF de realimentación y 2 kΩ a tierra."""
    vo = _senoides_10_71()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Vo = (1 + Zf/2k)·Vs con Zf = 10k ∥ (−j10⁶) Ω; a 2 rad/s el capacitor casi no influye.',
    }


def _senoides_10_72():
    omega = 1e4
    sol = resolver(
        [
            ('V1', 's', '0', 4),
            ('Z1', 's', 'A', 50e3),
            ('Z2', 'A', '0', zc(1e-9, omega)),
            ('O1', 'A', 'o', 'o'),
            ('Z3', 'o', '0', 100e3),
        ]
    )
    return {'io': Senoide(sol['Z3'] * 1e6, omega)}


def problema_10_72():
    """Vs = 4 cos 10⁴t V, 50 kΩ hasta A; A–0 1 nF; seguidor de tensión desde A; salida–0 100 kΩ (io)."""
    io = _senoides_10_72()['io']
    return {
        'Io [µA]': io.fasor,
        'io(t) [µA]': io.texto(),
        'metodo': 'El seguidor copia VA = Vs·(−j10⁵)/(50k − j10⁵) sin cargar el RC; io = VA/100k.',
    }


def red_10_73(omega=5000.0):
    """La red del problema 10.73 con Vs = 1 V (Vm mide Is)."""
    return [
        ('V1', 's', '0', 1),
        ('Vm', 's', 'x', 0),
        ('Z1', 'x', 'M', 10e3),
        ('Z2', 'M', 'P', 20e3),
        ('Z3', 'P', '0', zc(20e-9, omega)),
        ('Z4', 'M', 'o', zc(10e-9, omega)),
        ('O1', 'P', 'o', 'o'),
    ]


def problema_10_73():
    """Sallen-Key: Vs, R1 hasta M; M–P R2; P–0 C2; M–salida C1; seguidor desde P. R1 = 10 kΩ, R2 = 20 kΩ."""
    sol = resolver(red_10_73())
    return {
        'Zen [kΩ]': 1 / sol['Vm'] / 1e3,
        'metodo': 'Con Vs = 1 V: VP = Vo (seguidor), nodo P: (VM − Vo)/R2 = jωC2·Vo, nodo M con C1 hacia Vo; '
        'Zen = Vs/Is.',
    }


def h_10_74(r1, c1, r2, c2, omega):
    """Av del problema 10.74."""
    return -(r2 + zc(c2, omega)) / (r1 + zc(c1, omega))


def problema_10_74():
    """Inversor: entrada R1 + C1 en serie; realimentación R2 + C2 en serie."""
    return {
        'Av': r'$-\dfrac{C_1}{C_2}\cdot\dfrac{1+j\omega R_2C_2}{1+j\omega R_1C_1}$',
        'ω = 0': r'$-C_1/C_2$',
        'ω → ∞': r'$-R_2/R_1$',
        'ω = 1/R1C1': r'$-\dfrac{C_1}{C_2}\cdot\dfrac{1+jR_2C_2/R_1C_1}{1+j}$',
        'ω = 1/R2C2': r'$-\dfrac{C_1}{C_2}\cdot\dfrac{1+j}{1+jR_1C_1/R_2C_2}$',
        'metodo': 'Av = −(R2 + 1/jωC2)/(R1 + 1/jωC1); se multiplica arriba y abajo por jω y se evalúa en cada caso.',
    }


def red_10_75(omega=2000.0):
    """La red del problema 10.75 con vs = 1 V."""
    return [
        ('V1', 's', '0', 1),
        ('Z1', 's', 'M', zc(1e-9, omega)),
        ('Z2', 'M', 'P', zc(1e-9, omega)),
        ('Z3', 'P', '0', 100e3),
        ('Z4', 'M', 'o', 100e3),
        ('O1', 'P', 'N', 'o'),
        ('Z5', 'N', 'o', 40e3),
        ('Z6', 'N', '0', 20e3),
    ]


def problema_10_75():
    """Pasaaltos de Sallen-Key con ganancia 1 + R4/R3 = 3: C1 = C2 = 1 nF, R1 = R2 = 100 kΩ, ω = 2000 rad/s."""
    g = resolver(red_10_75())['o']
    return {
        'ganancia |Vo/Vs|': abs(g),
        'desfase [°]': grados(g),
        'metodo': 'Análisis nodal en M y P con VN = VP y Vo = 3VP; con estos valores Vo/Vs = 3s²/(s² + ω0²), '
        'ω0 = 1/RC = 10⁴ rad/s, que en ω = 2000 da −0.125.',
        'nota': 'La salida queda en oposición de fase con la entrada. Con ganancia 3 el término de amortiguamiento '
        '(3 − K)ω0s se anula: el filtro está en el límite de oscilación.',
    }


def red_10_76():
    """La red del problema 10.76."""
    return [
        ('V1', 'x', '0', fasor(2, 30)),
        ('Z1', 'x', 'M', -4e3j),
        ('Z2', 'M', 'P', 10e3),
        ('Z3', 'P', '0', -2e3j),
        ('O1', 'P', 'o', 'o'),
        ('Z4', 'M', 'o', 20e3),
    ]


def problema_10_76():
    """2∠30° V, −j4 kΩ hasta M; M–P 10 kΩ; P–0 −j2 kΩ; seguidor desde P; M–salida 20 kΩ (Io hacia la salida)."""
    sol = resolver(red_10_76())
    return {
        'Vo [V]': sol['o'],
        'Io [mA]': sol['Z4'] * 1e3,
        'metodo': 'VP = Vo; nodo P: (VM − Vo)/10k = Vo/(−j2k); '
        'nodo M: (Vs − VM)/(−j4k) = (VM − Vo)/10k + (VM − Vo)/20k.',
    }


def h_10_77(r1, c1, r2, c2, r3, omega):
    """Vo/Vs del problema 10.77."""
    vp = 1 / (1 + 1j * omega * r1 * c1)
    return vp * (1 + par(r2, zc(c2, omega)) / r3)


def problema_10_77():
    """No inversor: Vs, R1 hasta la entrada + y C1 a tierra; R3 de la entrada − a tierra; R2 ∥ C2 de realimentación."""
    return {
        'Vo/Vs': r'$\dfrac{R_2+R_3+j\omega R_2R_3C_2}{R_3(1+j\omega R_1C_1)(1+j\omega R_2C_2)}$',
        'metodo': 'VP = Vs/(1 + jωR1C1); Vo = VP(1 + Zf/R3) con Zf = R2/(1 + jωR2C2).',
    }


def _senoides_10_78():
    omega = 400.0
    sol = resolver(
        [
            ('V1', 'x', '0', fasor(2, -90)),
            ('Z1', 'x', 'A', 10e3),
            ('Z2', 'A', '0', zc(0.25e-6, omega)),
            ('Z3', 'A', 'P', zc(0.5e-6, omega)),
            ('Z4', 'P', '0', 10e3),
            ('O1', 'P', 'N', 'o'),
            ('Z5', 'N', 'o', 40e3),
            ('Z6', 'N', '0', 20e3),
            ('Z7', 'A', 'o', 20e3),
        ]
    )
    return {'vo': Senoide(sol['o'], omega)}


def problema_10_78():
    """2 sen 400t V, 10 kΩ hasta A; A–0 0.25 µF; A–P 0.5 µF; P–0 10 kΩ; no inversor de ganancia 3; A–salida 20 kΩ."""
    vo = _senoides_10_78()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Fuente 2∠−90° V, −j10 kΩ y −j5 kΩ; Vo = 3VP; análisis nodal en A y P.',
    }


def _senoides_10_79():
    omega = 1e3
    sol = resolver(
        [
            ('V1', 'x', '0', 5),
            ('Z1', 'x', 'n1', 10e3),
            ('Z2', 'n1', 'o1', 20e3),
            ('Z3', 'n1', 'o1', zc(0.1e-6, omega)),
            ('O1', '0', 'n1', 'o1'),
            ('Z4', 'o1', 'n2', zc(0.2e-6, omega)),
            ('Z5', 'n2', 'o', 40e3),
            ('O2', '0', 'n2', 'o'),
        ]
    )
    return {'vo': Senoide(sol['o'], omega)}


def problema_10_79():
    """Dos inversores en cascada: 10 kΩ con 20 kΩ ∥ 0.1 µF; luego 0.2 µF con 40 kΩ. Entrada 5 cos 10³t V."""
    vo = _senoides_10_79()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Vo1 = −(20k ∥ −j10k)/10k·Vs; Vo = −40k/(−j5k)·Vo1.',
    }


def _senoides_10_80():
    omega = 1e3
    sol = resolver(
        [
            ('V1', 's', '0', fasor(4, -60)),
            ('Z1', 's', 'n1', zc(0.1e-6, omega)),
            ('Z2', 'n1', 'o1', 20e3),
            ('Z3', 'n1', 'o', 50e3),
            ('O1', '0', 'n1', 'o1'),
            ('Z4', 'o1', 'n2', 10e3),
            ('Z5', 'n2', 'o', zc(0.2e-6, omega)),
            ('O2', '0', 'n2', 'o'),
        ]
    )
    return {'vo': Senoide(sol['o'], omega)}


def problema_10_80():
    """Vs = 4 cos(1000t − 60°) V; 0.1 µF a la entrada − del primero, con 20 kΩ de realimentación.

    El segundo integra con 10 kΩ y 0.2 µF; 50 kΩ llevan la salida a la entrada − del primero.
    """
    vo = _senoides_10_80()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Entrada − del segundo: Vo1/10k + jωC2·Vo = 0, Vo1 = −j2Vo; entrada − del primero: '
        'jωC1Vs + Vo1/20k + Vo/50k = 0.',
    }


# --- Sección 10.8: análisis de ca con PSpice (aquí con ngspice) ---


def red_10_81():
    """La red del problema 10.81 a ω = 1 rad/s."""
    return [
        ('V1', 'T', 'M', 24),
        ('I1', '0', 'M', 4),
        ('Z1', 'M', 'Q', 10),
        ('Z2', 'T', 'R', -2j),
        ('Z3', 'R', 'Q', 30),
        ('Z4', 'Q', '0', 4j),
        ('Z5', 'R', 'S', 25),
        ('Z6', 'S', '0', 40),
    ]


def problema_10_81():
    """ω = 1 rad/s; 24∠0° V de M a T; 4∠0° A hacia M; M–Q 10 Ω; T–R −j2 Ω; R–Q 30 Ω; Q–0 j4 Ω; R–S–0 25 y 40 Ω."""
    return {
        'Vo [V]': resolver(red_10_81())['S'],
        'metodo': 'Análisis .ac de un punto en ngspice; aquí, nodal modificado.',
    }


def problema_10_82():
    """El circuito del 10.19 con el simulador."""
    return {
        'Vo [V]': resolver(_red_10_19())['L'],
        'metodo': 'Simulación .ac a ω = 1 rad/s (j2 Ω → 2 H, −j4 Ω → 0.25 F); coincide con el 10.19.',
    }


def red_10_83(omega=1e3):
    """La red del problema 10.83."""
    return [
        ('I1', '0', 'T', 2),
        ('Z1', 'T', 'R', 2),
        ('Z2', 'T', '0', 4),
        ('Z3', 'T', 'B', 6),
        ('Z4', 'B', 'R', 8),
        ('Z5', 'B', '0', zl(10e-3, omega)),
        ('Z6', 'R', '0', zc(4e-6, omega)),
    ]


def _senoides_10_83():
    return {'vo': Senoide(resolver(red_10_83())['R'], 1e3)}


def problema_10_83():
    """ω = 10³ rad/s; is = 2 cos 10³t A hacia T; T–R 2 Ω; T–0 4 Ω; T–B 6 Ω; B–R 8 Ω; B–0 10 mH; R–0 4 µF (vo)."""
    vo = _senoides_10_83()['vo']
    return {
        'Vo [V]': vo.fasor,
        'vo(t) [V]': vo.texto(),
        'metodo': 'Simulación .ac de un punto a 159.2 Hz; j10 Ω y −j250 Ω.',
    }


def red_10_84():
    """La red del problema 10.84 (ω = 1 rad/s para el simulador)."""
    return [
        ('Z1', 'T', 'A', -2j),
        ('I1', '0', 'A', 3),
        ('Z2', 'A', 'B', 4j),
        ('G1', 'T', 'B', 'B', '0', 2),
        ('Z3', 'B', '0', 1),
        ('Z4', 'T', '0', 2),
    ]


def problema_10_84():
    """T–A −j2 Ω; 3∠0° A hacia A; A–B j4 Ω; 2Vx de T hacia B; B–0 1 Ω (Vx); T–0 2 Ω (Vo)."""
    return {'Vo [V]': resolver(red_10_84())['T'], 'metodo': 'Simulación .ac a ω = 1 rad/s con una fuente G para 2Vx.'}


def red_10_85():
    """La red del problema 10.85 (ω = 1 rad/s para el simulador)."""
    return [
        ('Z1', 'T', 'A', 2),
        ('I1', '0', 'A', 2),
        ('Z2', 'A', 'B', 1),
        ('G1', 'T', 'B', 'A', 'B', 0.25),
        ('Z3', 'B', 'C', -1j),
        ('Z4', 'B', '0', 1j),
        ('Z5', 'T', 'C', 1),
        ('Z6', 'C', '0', 2),
    ]


def problema_10_85():
    """T–A 2 Ω; 2∠0° A hacia A; A–B 1 Ω (Vx); 0.25Vx de T hacia B; B–C −j1 Ω; B–0 j1 Ω; T–C 1 Ω (Vo); C–0 2 Ω."""
    sol = resolver(red_10_85())
    return {
        'Vo [V]': sol['T'] - sol['C'],
        'metodo': 'Simulación .ac a ω = 1 rad/s; Vo es la tensión del resistor de 1 Ω.',
    }


def red_10_86():
    """La red del problema 10.86 (ω = 1 rad/s para el simulador)."""
    return [
        ('V1', '1', '0', fasor(60, 30)),
        ('Z1', '1', '2', 10j),
        ('Z2', '2', '0', -4j),
        ('Z3', '2', '3', 10j),
        ('Z4', '3', '0', -4j),
        ('Z5', '1', '3', 8),
        ('I1', '0', '3', 4),
    ]


def problema_10_86():
    """V1 = 60∠30° V; 1–2 y 2–3 j10 Ω; 2–0 y 3–0 −j4 Ω; 1–3 8 Ω; 4∠0° A hacia 3."""
    sol = resolver(red_10_86())
    return {
        'V1 [V]': sol['1'],
        'V2 [V]': sol['2'],
        'V3 [V]': sol['3'],
        'metodo': 'Simulación .ac a ω = 1 rad/s; V1 es la propia fuente.',
    }


def red_10_87():
    """La red del problema 10.87 (ω = 1 rad/s para el simulador)."""
    return [
        ('I1', '0', '1', 4),
        ('Z1', '1', '0', 8),
        ('Z2', '1', 'm', -4j),
        ('Z3', 'm', '2', 2),
        ('Z4', '2', '0', 6j),
        ('Z5', '2', '3', 1),
        ('Z6', '3', '0', -2j),
        ('I2', '3', '0', 2),
        ('Z7', '1', '3', 10j),
    ]


def problema_10_87():
    """4∠0° A hacia 1; 1–0 8 Ω; 1–2 −j4 + 2 Ω; 2–0 j6 Ω; 2–3 1 Ω; 3–0 −j2 Ω; 2∠0° A sale de 3; 1–3 j10 Ω."""
    sol = resolver(red_10_87())
    return {
        'V1 [V]': sol['1'],
        'V2 [V]': sol['2'],
        'V3 [V]': sol['3'],
        'metodo': 'Simulación .ac a ω = 1 rad/s (reactancias como L y C de ese valor).',
    }


def red_10_88(omega=4.0):
    """La red del problema 10.88."""
    return [
        ('V1', 'x', '0', 6),
        ('Z1', 'x', 'y', 4),
        ('Z2', 'y', 'A', zc(20e-3, omega)),
        ('Vm', 'A', 'z', 0),
        ('E1', 'z', '0', 'C', '0', 0.5),
        ('F1', 'B', '0', 'Vm', 4),
        ('Z3', 'B', '0', 10),
        ('Z4', 'B', 'C', zl(2, omega)),
        ('Z5', 'C', '0', zc(25e-3, omega)),
    ]


def _senoides_10_88():
    sol = resolver(red_10_88())
    return {'vo': Senoide(sol['C'], 4), 'io': Senoide(sol['Vm'], 4)}


def problema_10_88():
    """ω = 4 rad/s; 6 cos 4t V, 4 Ω y 20 mF hasta la fuente 0.5vo (io).

    Aparte, 4io sale de B hacia tierra; B–0 10 Ω; B–C 2 H; C–0 25 mF (vo).
    """
    s = _senoides_10_88()
    return {
        'vo(t) [V]': s['vo'].texto(),
        'io(t) [A]': s['io'].texto(),
        'metodo': 'Simulación .ac de un punto (ω = 4 rad/s) con una fuente E para 0.5vo y una F para 4io.',
        'nota': 'La fuente 4io extrae corriente del nodo B hacia tierra (flecha hacia abajo).',
    }


# --- Sección 10.9: aplicaciones ---


def red_10_89(r1, r2, r3, r4, capacitancia, omega):
    """El simulador de inductancia del problema 10.89 con Ven = 1 V."""
    return [
        ('V1', 'n5', '0', 1),
        ('Z1', '0', 'n1', r1),
        ('Z2', 'n1', 'n2', r2),
        ('Z3', 'n2', 'n3', r3),
        ('Z4', 'n3', 'n4', zc(capacitancia, omega)),
        ('Z5', 'n4', 'n5', r4),
        ('O1', 'n5', 'n1', 'n2'),
        ('O2', 'n5', 'n3', 'n4'),
    ]


def problema_10_89():
    """Simulador de inductancia con dos amplificadores: R1, R2, R3, C y R4 en cadena; las entradas + en la entrada."""
    sol = resolver(red_10_89(1e3, 1e3, 1e3, 1e3, 1e-6, 1e3))
    return {
        'Leq': r'$\dfrac{R_1R_3R_4}{R_2}C$',
        'ejemplo Zen [Ω]': 1 / -sol['V1'],
        'metodo': 'Las entradas − copian Ven; nodo n1: Ven/R1 = (V2 − Ven)/R2; '
        'nodo n3: (V2 − Ven)/R3 = jωC(Ven − V4); '
        'Ien = (Ven − V4)/R4 = Ven·R2/(jωCR1R3R4).',
        'nota': 'El ejemplo usa R1 = R2 = R3 = R4 = 1 kΩ, C = 1 µF y ω = 1000 rad/s: Leq = 1 H y Zen = j1000 Ω.',
    }


def h_10_90(resistencia, capacitancia, omega):
    """VL/Vi del brazo RC del puente de Wien del problema 10.90."""
    zs = resistencia + zc(capacitancia, omega)
    zp = par(resistencia, zc(capacitancia, omega))
    return zp / (zs + zp)


def problema_10_90():
    """Puente de Wien: brazo R + C en serie sobre R ∥ C, y brazo R1 sobre R2; Vo entre los puntos medios."""
    return {
        'VL/Vi': r'$\dfrac{1}{3+j(\omega RC-1/\omega RC)}$',
        'f0': r'$\dfrac{1}{2\pi RC}$',
        'VL/Vi en f0': 1 / 3,
        'Av': 3,
        'metodo': 'El brazo RC da 1/(3 + j(ωRC − 1/ωRC)), real (desfase cero) cuando ωRC = 1; allí vale 1/3 y se '
        'requiere una ganancia 3 para compensarlo.',
        'nota': 'El enunciado imprime f = ½π RC; la frecuencia correcta es f = 1/(2πRC). Vo = VL − VR2 también queda '
        'en fase con Vi en esa frecuencia, porque el brazo R1–R2 es resistivo.',
    }


def problema_10_91():
    """Oscilador: no inversor de ganancia 1 + 80k/20k; realimentación 0.4 mH, 2 nF y R en serie sobre 10 kΩ."""
    inductancia, capacitancia = 0.4e-3, 2e-9
    omega0 = 1 / math.sqrt(inductancia * capacitancia)
    ganancia = 1 + 80 / 20
    return {
        'a) f0 [kHz]': omega0 / (2 * math.pi) / 1e3,
        'b) R [kΩ]': 10 * (ganancia - 1),
        'metodo': 'β = 10k/(10k + R + jωL + 1/jωC) es real en ω = 1/√(LC); oscila si 5β ≥ 1, es decir R ≤ 40 kΩ.',
        'nota': 'El enunciado pide el valor mínimo, pero 40 kΩ es el valor límite: con R menor la ganancia de lazo '
        'supera 1 (la oscilación crece) y con R mayor no hay oscilación; es un máximo.',
    }


def problema_10_92():
    """Oscilador: no inversor de ganancia 1 + 1M/100k; Ro de la salida a la entrada +, con 10 µH ∥ 2 nF ∥ 10 kΩ."""
    inductancia, capacitancia = 10e-6, 2e-9
    omega0 = 1 / math.sqrt(inductancia * capacitancia)
    ganancia = 1 + 1e6 / 100e3
    return {
        'a) Ro [kΩ]': 10 * (ganancia - 1),
        'b) f0 [MHz]': omega0 / (2 * math.pi) / 1e6,
        'metodo': 'El tanque LC ∥ 10 kΩ es resistivo (10 kΩ) en ω = 1/√(LC); oscila si 11·10k/(10k + Ro) ≥ 1, '
        'es decir '
        'Ro ≤ 100 kΩ.',
        'nota': 'Igual que en el 10.91, el valor pedido como mínimo es el límite superior de Ro: con Ro mayor la '
        'ganancia de lazo es menor que 1.',
    }


def problema_10_93():
    """Colpitts: inversor Rf/Ri; de la salida, C1 a tierra, L hasta X, C2 de X a tierra y Ri de X a la entrada −."""
    return {
        'f0': r'$\dfrac{1}{2\pi\sqrt{LC_T}},\ C_T=\dfrac{C_1C_2}{C_1+C_2}$',
        'condición de ganancia': r'$R_f/R_i \ge C_2/C_1$',
        'metodo': 'La parte imaginaria de la red de realimentación se anula cuando jωL + 1/jωC1 + 1/jωC2 = 0, '
        'ω² = (C1 + C2)/(LC1C2); allí VX/Vo = −C1/C2 y el inversor debe compensarlo.',
        'nota': 'Con un amplificador ideal (salida de impedancia nula) C1 no influiría; la condición de la sugerencia '
        'equivale a suponer una resistencia de salida finita, y así lo verifican las pruebas.',
    }


def problema_10_94():
    """Diseño de un oscilador de Colpitts de 50 kHz con el circuito del 10.93."""
    c1 = c2 = 20e-9
    ct = c1 * c2 / (c1 + c2)
    inductancia = 1 / ((2 * math.pi * 50e3) ** 2 * ct)
    return {
        'C1 [nF]': c1 * 1e9,
        'C2 [nF]': c2 * 1e9,
        'L [mH]': inductancia * 1e3,
        'Ri [kΩ]': 100,
        'Rf [kΩ]': 120,
        'f0 [kHz]': 1 / (2 * math.pi * math.sqrt(inductancia * ct)) / 1e3,
        'metodo': 'Se eligen C1 = C2 = 20 nF (CT = 10 nF) y L = 1/((2π·50 kHz)²CT); Ri = 100 kΩ ≫ XC2 = 159 Ω y '
        'Rf/Ri = 1.2 > C2/C1 = 1 para que arranque.',
        'nota': 'Es un diseño posible entre muchos; cualquier L, C1, C2 con LCT = 1/(2π·50 kHz)² sirve. Ri debe ser '
        'mucho mayor que XC2: con Ri = 10 kΩ la carga ya desplaza la frecuencia cerca de un 1 %.',
    }


def problema_10_95():
    """Hartley: inversor Rf/Ri; de la salida, L1 a tierra, C hasta X, L2 de X a tierra y Ri de X a la entrada −."""
    return {
        'f0': r'$\dfrac{1}{2\pi\sqrt{C(L_1+L_2)}}$',
        'condición de ganancia': r'$R_f/R_i \ge L_1/L_2$',
        'metodo': 'La red se vuelve resistiva cuando jω(L1 + L2) + 1/jωC = 0, ω² = 1/(C(L1 + L2)); '
        'allí VX/Vo = −L2/L1.',
    }


def h_10_96(resistencia, inductancia, omega):
    """V2/Vo de la red de realimentación del problema 10.96 (sin carga en V2)."""
    sol = resolver(
        [
            ('V1', 'o', '0', 1),
            ('Z1', 'o', 'M', zl(inductancia, omega)),
            ('Z2', 'M', '0', resistencia),
            ('Z3', 'M', 'v2', resistencia),
            ('Z4', 'v2', '0', zl(inductancia, omega)),
        ]
    )
    return sol['v2']


def problema_10_96():
    """Oscilador: no inversor 1 + R2/R1 con la entrada + en V2; red Vo–L–M, M–R a tierra, M–R–V2, V2–L a tierra."""
    return {
        'a) V2/Vo': r'$\dfrac{1}{3+j(\omega L/R-R/\omega L)}$',
        'b) f0': r'$\dfrac{R}{2\pi L}$',
        'c) relación': r'$R_2 = 2R_1$',
        'metodo': 'Con x = jωL: VM/Vo = R(R + x)/(R² + 3Rx + x²) y V2/VM = x/(R + x), '
        'de donde V2/Vo = Rx/(R² + 3Rx + x²); '
        'es real en ωL = R y vale 1/3, así que la ganancia 1 + R2/R1 debe ser 3.',
        'nota': 'R2 = 2R1 mantiene la oscilación; un R2 algo mayor la hace arrancar.',
    }

"""Soluciones de los problemas de fin de capítulo del capítulo 14, «Respuestas en frecuencia».

Cada función problema_14_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, «a–b» un elemento entre los nodos a y b, y una fuente de corriente «0→a» inyecta su corriente en a.

Funciones de transferencia: se obtienen en forma exacta. Red plantea el análisis nodal modificado de la red con
matrices G + sC de números racionales (Fraction), calcula por la regla de Cramer los determinantes, que son
polinomios en s (eliminación de Bareiss, sin divisiones inexactas), y simplifica el cociente con el máximo común
divisor de numerador y denominador. El resultado es un Racional: un cociente de polinomios en s con coeficientes
exactos, que se evalúa en s = jω y se escribe en KaTeX. Las respuestas dan H(s) con s = jω; el denominador va
mónico (coeficiente principal 1).

Diagramas de Bode: Bode.de(H) factoriza H en la forma estándar del libro, K·(jω)^N·Π(1 + jω/z)·Π[1 + j2ζω/ωn +
(jω/ωn)²], con los exponentes negativos para los polos; da las frecuencias de esquina, las pendientes de la
asíntota de magnitud en cada tramo (en dB/década), y el valor exacto de |H| (en dB) y de la fase en las esquinas.
Las frecuencias angulares van en rad/s y las frecuencias en Hz, como lo pida cada problema.

Elementos de Red, como en SPICE (el tipo es la primera letra del nombre): R, L, C (valor en Ω, H, F), V e I
(fuentes independientes; I lleva su corriente de a hacia b por dentro), E, G, F, H (fuentes controladas) y O, un
amplificador operacional ideal ('Ox', no_inversora, inversora, salida): V(+) = V(−) y la corriente de salida es la
que haga falta.
"""

import cmath
import math
from fractions import Fraction

import numpy as np

TITULO = 'Respuestas en frecuencia'
ARCHIVO = 'cap14-respuestas-en-frecuencia'
SECCIONES = {
    '14.2': range(1, 7),
    '14.3': range(7, 9),
    '14.4': range(9, 25),
    '14.5': range(25, 31),
    '14.6': range(31, 47),
    '14.7': range(47, 60),
    '14.8': range(60, 71),
    '14.9': range(71, 84),
    '14.10': range(84, 93),
    '14.12': range(93, 98),
    'Mayor extensión': range(98, 105),
}
PROBLEMAS = range(1, 105)

RAIZ2 = math.sqrt(2)
DB_MEDIA_POTENCIA = 20 * math.log10(1 / RAIZ2)  # −3.0103 dB


# --- Números y textos ---


def fr(x):
    """Un número exacto: los float se toman por su escritura decimal (0.1 es 1/10)."""
    if isinstance(x, Fraction):
        return x
    if isinstance(x, float):
        return Fraction(repr(x))
    return Fraction(x)


def _numero(x):
    """Número con 4 cifras significativas, apto para KaTeX."""
    x = float(x)
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return rf'{mantisa}\times 10^{{{int(exponente)}}}'
    return texto


def grados(z):
    """Ángulo de un complejo, en grados, en (−180°, 180°]."""
    angulo = math.degrees(cmath.phase(complex(z)))
    return 180.0 if angulo <= -180.0 + 1e-9 else angulo


def db(x):
    """Módulo en decibeles: 20·log10|x|."""
    return 20 * math.log10(abs(x))


def desde_db(decibeles):
    """El módulo que corresponde a una ganancia en dB."""
    return 10 ** (decibeles / 20)


def hz(omega):
    """Frecuencia en Hz de una pulsación en rad/s."""
    return omega / (2 * math.pi)


def rad(f):
    """Pulsación en rad/s de una frecuencia en Hz."""
    return 2 * math.pi * f


# --- Polinomios con coeficientes exactos ---


class Poli:
    """Polinomio en s con coeficientes Fraction, del término independiente al de mayor grado."""

    def __init__(self, coeficientes):
        """Guarda los datos y normaliza la representación."""
        c = [fr(x) for x in coeficientes]
        while c and c[-1] == 0:
            c.pop()
        self.c = c

    @classmethod
    def constante(cls, x):
        """El polinomio constante x."""
        return cls([x])

    @property
    def grado(self):
        """Grado del polinomio (−1 para el polinomio nulo)."""
        return len(self.c) - 1

    def es_cero(self):
        """Si es el polinomio nulo."""
        return not self.c

    def __add__(self, otro):
        """Suma."""
        otro = otro if isinstance(otro, Poli) else Poli.constante(otro)
        n = max(len(self.c), len(otro.c))
        return Poli([(self.c[k] if k < len(self.c) else 0) + (otro.c[k] if k < len(otro.c) else 0) for k in range(n)])

    def __neg__(self):
        """Opuesto."""
        return Poli([-x for x in self.c])

    def __sub__(self, otro):
        """Resta."""
        return self + (-(otro if isinstance(otro, Poli) else Poli.constante(otro)))

    def __mul__(self, otro):
        """Producto."""
        otro = otro if isinstance(otro, Poli) else Poli.constante(otro)
        if self.es_cero() or otro.es_cero():
            return Poli([])
        c = [Fraction(0)] * (len(self.c) + len(otro.c) - 1)
        for i, a in enumerate(self.c):
            for j, b in enumerate(otro.c):
                c[i + j] += a * b
        return Poli(c)

    __rmul__ = __mul__

    def __pow__(self, n):
        """Potencia entera no negativa."""
        resultado = Poli([1])
        for _ in range(n):
            resultado = resultado * self
        return resultado

    def divmod(self, otro):
        """Cociente y resto de la división por otro polinomio (no nulo)."""
        resto = list(self.c)
        cociente = [Fraction(0)] * max(len(resto) - len(otro.c) + 1, 1)
        while len(resto) >= len(otro.c) and any(resto):
            factor = resto[-1] / otro.c[-1]
            k = len(resto) - len(otro.c)
            cociente[k] = factor
            for i, b in enumerate(otro.c):
                resto[i + k] -= factor * b
            resto.pop()
            while resto and resto[-1] == 0:
                resto.pop()
        return Poli(cociente), Poli(resto)

    def exacta(self, otro):
        """División que debe ser exacta (falla si queda resto)."""
        cociente, resto = self.divmod(otro)
        if not resto.es_cero():
            raise ValueError('división inexacta')
        return cociente

    def monico(self):
        """El polinomio dividido por su coeficiente principal."""
        return Poli([x / self.c[-1] for x in self.c])

    def __call__(self, s):
        """Valor en un s complejo."""
        valor = 0j
        for x in reversed(self.c):
            valor = valor * s + float(x)
        return valor

    def flotantes(self):
        """Coeficientes en float, del de mayor grado al término independiente (como numpy y scipy)."""
        return [float(x) for x in reversed(self.c)]

    def derivada(self):
        """Derivada respecto de s."""
        return Poli([k * x for k, x in enumerate(self.c)][1:])

    def raices(self):
        """Raíces con su multiplicidad: [(raíz compleja, m)].

        La descomposición libre de cuadrados (algoritmo de Yun, exacto) separa las raíces repetidas, y numpy halla
        las de cada factor, que son simples.
        """
        if self.grado < 1:
            return []
        resultado = []
        a = mcd(self, self.derivada())
        b = self.exacta(a)
        d = self.derivada().exacta(a) - b.derivada()
        m = 1
        while b.grado > 0:
            factor = mcd(b, d)
            b = b.exacta(factor)
            d = d.exacta(factor) - b.derivada()
            if factor.grado > 0:
                resultado += [(complex(r), m) for r in np.roots(factor.flotantes())]
            m += 1
        return resultado

    def latex(self, variable='s'):
        """El polinomio en KaTeX, del término de mayor grado al independiente."""
        partes = []
        for k in range(self.grado, -1, -1):
            x = float(self.c[k])
            if x == 0:
                continue
            potencia = '' if k == 0 else variable if k == 1 else f'{variable}^{{{k}}}'
            modulo = '' if abs(x) == 1 and k > 0 else _numero(abs(x))
            separador = ' ' if modulo and potencia and modulo[-1] == '}' else ''
            termino = f'{modulo}{separador}{potencia}'
            if not partes:
                partes.append(('-' if x < 0 else '') + termino)
            else:
                partes.append(('- ' if x < 0 else '+ ') + termino)
        return ' '.join(partes) if partes else '0'


def mcd(a, b):
    """Máximo común divisor mónico de dos polinomios (algoritmo de Euclides, exacto)."""
    while not b.es_cero():
        a, b = b, a.divmod(b)[1]
    return a.monico()


S = Poli([0, 1])


class Racional:
    """Cociente de polinomios en s, simplificado y con denominador mónico."""

    def __init__(self, num, den=None):
        """Guarda los datos y normaliza la representación."""
        num = num if isinstance(num, Poli) else Poli.constante(num)
        den = Poli([1]) if den is None else den if isinstance(den, Poli) else Poli.constante(den)
        if not num.es_cero():
            comun = mcd(num, den)
            num, den = num.exacta(comun), den.exacta(comun)
        principal = den.c[-1]
        self.num = Poli([x / principal for x in num.c])
        self.den = Poli([x / principal for x in den.c])

    @classmethod
    def de(cls, x):
        """Convierte un número o un polinomio en Racional."""
        return x if isinstance(x, Racional) else cls(x)

    def __add__(self, otro):
        """Suma."""
        otro = Racional.de(otro)
        return Racional(self.num * otro.den + otro.num * self.den, self.den * otro.den)

    __radd__ = __add__

    def __neg__(self):
        """Opuesto."""
        return Racional(-self.num, self.den)

    def __sub__(self, otro):
        """Resta."""
        return self + (-Racional.de(otro))

    def __rsub__(self, otro):
        """Resta con el Racional a la derecha."""
        return Racional.de(otro) - self

    def __mul__(self, otro):
        """Producto."""
        otro = Racional.de(otro)
        return Racional(self.num * otro.num, self.den * otro.den)

    __rmul__ = __mul__

    def __truediv__(self, otro):
        """Cociente."""
        otro = Racional.de(otro)
        return Racional(self.num * otro.den, self.den * otro.num)

    def __rtruediv__(self, otro):
        """Cociente con el Racional en el denominador."""
        return Racional.de(otro) / self

    def __call__(self, s):
        """Valor en un s complejo."""
        return self.num(s) / self.den(s)

    def en(self, omega):
        """Valor en s = jω."""
        return self(1j * omega)

    def igual(self, otro):
        """Si dos funciones racionales son idénticas (comparación exacta)."""
        otro = Racional.de(otro)
        return (self.num * otro.den - otro.num * self.den).es_cero()

    def latex(self, variable='s'):
        """H en KaTeX, entre signos de dólar."""
        signo, num = '', self.num
        if num.c and all(x <= 0 for x in num.c):
            signo, num = '-', -num
        if self.den.grado == 0:
            return f'${signo}{num.latex(variable)}$'
        return rf'${signo}\frac{{{num.latex(variable)}}}{{{self.den.latex(variable)}}}$'

    def ceros(self):
        """Ceros con su multiplicidad: [(raíz, m)]."""
        return self.num.raices()

    def polos(self):
        """Polos con su multiplicidad: [(raíz, m)]."""
        return self.den.raices()


def resistencia(r):
    """Impedancia de una resistencia, como Racional."""
    return Racional(r)


def bobina(inductancia):
    """Impedancia sL, como Racional."""
    return Racional(Poli([0, inductancia]))


def capacitor(capacitancia):
    """Impedancia 1/(sC), como Racional."""
    return Racional(1, Poli([0, capacitancia]))


def paralelo(*impedancias):
    """Impedancia equivalente de impedancias en paralelo (Racional)."""
    return 1 / sum((1 / Racional.de(z) for z in impedancias), Racional(0))


# --- Análisis nodal modificado exacto ---


def determinante(matriz):
    """Determinante de una matriz cuadrada de polinomios (eliminación de Bareiss, sin divisiones inexactas)."""
    m = [list(fila) for fila in matriz]
    n = len(m)
    if n == 0:
        return Poli([1])
    signo = 1
    previo = Poli([1])
    for k in range(n - 1):
        if m[k][k].es_cero():
            fila = next((i for i in range(k + 1, n) if not m[i][k].es_cero()), None)
            if fila is None:
                return Poli([])
            m[k], m[fila] = m[fila], m[k]
            signo = -signo
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[k][k] * m[i][j] - m[i][k] * m[k][j]).exacta(previo)
        previo = m[k][k]
    return m[n - 1][n - 1] * signo


class Red:
    """Red lineal descrita como en SPICE; transferencia() da cualquier tensión o corriente como Racional en s."""

    RAMAS = 'VEHLO'

    def __init__(self, elementos):
        """Guarda los datos y normaliza la representación."""
        self.elementos = {e[0]: e for e in elementos}
        nodos = []
        for e in elementos:
            extremos = e[1:5] if e[0][0] in 'EG' else e[1:4] if e[0][0] == 'O' else e[1:3]
            for nodo in extremos:
                if nodo != '0' and nodo not in nodos:
                    nodos.append(nodo)
        ramas = [e[0] for e in elementos if e[0][0] in self.RAMAS]
        self.indice = {n: k for k, n in enumerate(nodos)} | {r: len(nodos) + k for k, r in enumerate(ramas)}
        tam = len(self.indice)
        self.g = [[Fraction(0)] * tam for _ in range(tam)]
        self.c = [[Fraction(0)] * tam for _ in range(tam)]
        self.b = [Fraction(0)] * tam
        for e in elementos:
            getattr(self, f'_{e[0][0].lower()}')(e)
        self.a = [[Poli([self.g[i][j], self.c[i][j]]) for j in range(tam)] for i in range(tam)]
        self.delta = determinante(self.a)
        if self.delta.es_cero():
            raise ValueError('red sin solución única')

    def _poner(self, matriz, fila, columna, valor):
        if fila != '0' and columna != '0':
            matriz[self.indice[fila]][self.indice[columna]] += fr(valor)

    def _admitancia(self, matriz, a, b, y):
        for p, q, signo in ((a, a, 1), (b, b, 1), (a, b, -1), (b, a, -1)):
            self._poner(matriz, p, q, signo * fr(y))

    def _rama(self, nombre, p, n):
        """La corriente de rama sale de p hacia el elemento y vuelve por n."""
        self._poner(self.g, p, nombre, 1)
        self._poner(self.g, n, nombre, -1)

    def _tension(self, fila, p, n, ganancia=1):
        self._poner(self.g, fila, p, ganancia)
        self._poner(self.g, fila, n, -fr(ganancia))

    def _r(self, e):
        self._admitancia(self.g, e[1], e[2], 1 / fr(e[3]))

    def _c(self, e):
        self._admitancia(self.c, e[1], e[2], e[3])

    def _l(self, e):
        nombre, a, b, valor = e
        self._rama(nombre, a, b)
        self._tension(nombre, a, b)
        self._poner(self.c, nombre, nombre, -fr(valor))

    def _v(self, e):
        nombre, p, n, valor = e
        self._rama(nombre, p, n)
        self._tension(nombre, p, n)
        self.b[self.indice[nombre]] += fr(valor)

    def _i(self, e):
        _, a, b, valor = e
        for nodo, signo in ((a, -1), (b, 1)):
            if nodo != '0':
                self.b[self.indice[nodo]] += signo * fr(valor)

    def _e(self, e):
        nombre, p, n, cp, cn, ganancia = e
        self._rama(nombre, p, n)
        self._tension(nombre, p, n)
        self._tension(nombre, cp, cn, -fr(ganancia))

    def _g(self, e):
        _, p, n, cp, cn, ganancia = e
        for nodo, signo in ((p, 1), (n, -1)):
            self._poner(self.g, nodo, cp, signo * fr(ganancia))
            self._poner(self.g, nodo, cn, -signo * fr(ganancia))

    def _f(self, e):
        _, p, n, control, ganancia = e
        self._poner(self.g, p, control, ganancia)
        self._poner(self.g, n, control, -fr(ganancia))

    def _h(self, e):
        nombre, p, n, control, ganancia = e
        self._rama(nombre, p, n)
        self._tension(nombre, p, n)
        self._poner(self.g, nombre, control, -fr(ganancia))

    def _o(self, e):
        nombre, mas, menos, salida = e
        self._poner(self.g, salida, nombre, 1)
        self._tension(nombre, mas, menos)

    def _incognita(self, nombre):
        """Numerador de Cramer de una incógnita (tensión de nodo o corriente de rama)."""
        if nombre == '0':
            return Poli([])
        k = self.indice[nombre]
        a = [list(fila) for fila in self.a]
        for i, x in enumerate(self.b):
            a[i][k] = Poli([x])
        return determinante(a)

    def tension(self, a, b='0'):
        """V(a) − V(b) como Racional en s."""
        return Racional(self._incognita(a) - self._incognita(b), self.delta)

    def corriente(self, nombre):
        """Corriente de un elemento: la de rama (V, E, H, L, O) o la de una R o una C, de su primer nodo al segundo."""
        e = self.elementos[nombre]
        if nombre[0] in self.RAMAS:
            return Racional(self._incognita(nombre), self.delta)
        v = self.tension(e[1], e[2])
        return v * (Racional(Poli([0, e[3]])) if nombre[0] == 'C' else Racional(1, e[3]))


def impedancia_entrada(elementos, a, b='0'):
    """Impedancia vista entre a y b: la tensión que produce una fuente de prueba de 1 A que entra por a."""
    return Red([*elementos, ('Iprueba', b, a, 1)]).tension(a, b)


# --- Diagramas de Bode ---


class Bode:
    """Forma estándar K·(jω)^N·Π(1 + jω/z)^n·Π[1 + j2ζω/ωn + (jω/ωn)²]^n de una función de transferencia."""

    def __init__(self, k, origen=0, simples=(), cuadraticos=()):
        """simples: [(z, n)], n > 0 para ceros y n < 0 para polos; cuadraticos: [(ωn, ζ, n)]."""
        self.k = float(k)
        self.origen = origen
        self.simples = sorted((float(z), n) for z, n in simples)
        self.cuadraticos = sorted((float(wn), float(zeta), n) for wn, zeta, n in cuadraticos)

    @classmethod
    def de(cls, h, tolerancia=1e-6):
        """Factoriza un Racional (raíces del semiplano izquierdo o en el origen)."""
        h = Racional.de(h)
        origen, simples, cuadraticos = 0, [], []
        for raices, signo in ((h.ceros(), 1), (h.polos(), -1)):
            for r, m in raices:
                if abs(r) < 1e-12:
                    origen += signo * m
                elif abs(r.imag) <= tolerancia * abs(r):  # (s − r) = −r·(1 + s/(−r))
                    simples.append((-r.real, signo * m))
                elif r.imag > 0:  # (s − r)(s − r̄) = |r|²·[1 + 2ζs/|r| + (s/|r|)²]
                    cuadraticos.append((abs(r), -r.real / abs(r), signo * m))
        k = float(h.num.c[-1]) / float(h.den.c[-1])
        for z, n in simples:
            k *= z**n
        for wn, _, n in cuadraticos:
            k *= wn ** (2 * n)
        return cls(k, origen, simples, cuadraticos)

    def __call__(self, omega):
        """H(jω) de la forma estándar."""
        jw = 1j * omega
        h = self.k * jw**self.origen
        for z, n in self.simples:
            h *= (1 + jw / z) ** n
        for wn, zeta, n in self.cuadraticos:
            h *= (1 + 2j * zeta * omega / wn + (jw / wn) ** 2) ** n
        return h

    def esquinas(self):
        """Frecuencias de esquina, de menor a mayor."""
        return sorted([z for z, _ in self.simples] + [wn for wn, _, _ in self.cuadraticos])

    def pendientes(self):
        """Pendiente de la asíntota de magnitud en cada tramo, en dB/década (uno más que esquinas)."""
        cambios = {}
        for z, n in self.simples:
            cambios[z] = cambios.get(z, 0) + 20 * n
        for wn, _, n in self.cuadraticos:
            cambios[wn] = cambios.get(wn, 0) + 40 * n
        pendiente = 20 * self.origen
        resultado = [pendiente]
        for w in sorted(cambios):
            pendiente += cambios[w]
            resultado.append(pendiente)
        return resultado

    def asintota_db(self, omega):
        """Magnitud asintótica (rectas) en dB."""
        valor = 20 * math.log10(abs(self.k)) + 20 * self.origen * math.log10(omega)
        for z, n in self.simples:
            valor += 20 * n * max(0.0, math.log10(omega / z))
        for wn, _, n in self.cuadraticos:
            valor += 40 * n * max(0.0, math.log10(omega / wn))
        return valor

    def fase(self, omega):
        """Fase de H(jω) en grados, continua desde ω → 0 (sin saltos de 360°)."""
        valor = 90 * self.origen + (180 if self.k < 0 else 0)
        for z, n in self.simples:
            valor += n * math.degrees(math.atan(omega / z))
        for wn, zeta, n in self.cuadraticos:
            valor += n * math.degrees(math.atan2(2 * zeta * omega / wn, 1 - (omega / wn) ** 2))
        return valor

    def fases_limite(self):
        """Fase en ω → 0 y en ω → ∞, en grados."""
        baja = 90 * self.origen + (180 if self.k < 0 else 0)
        alta = baja + sum(90 * n for _, n in self.simples) + sum(180 * n for _, _, n in self.cuadraticos)
        return [float(baja), float(alta)]

    def latex(self, variable=r'j\omega'):
        """La forma estándar en KaTeX, entre signos de dólar."""
        arriba, abajo = [], []

        def poner(texto, n):
            destino = arriba if n > 0 else abajo
            destino.append(texto if abs(n) == 1 else f'{texto}^{{{abs(n)}}}')

        if self.origen:
            poner(variable if abs(self.origen) == 1 else f'({variable})', self.origen)
        for z, n in self.simples:
            poner(f'(1 + {variable})' if z == 1 else f'(1 + {variable}/{_numero(z)})', n)
        for wn, zeta, n in self.cuadraticos:
            lineal = _numero(2 * zeta / wn)
            lineal = '' if lineal == '1' else lineal
            cuadrado = variable if _numero(wn) == '1' else f'{variable}/{_numero(wn)}'
            poner(rf'\left[1 + j{lineal}\omega + ({cuadrado})^{{2}}\right]', n)
        k = '' if abs(self.k - 1) < 1e-12 and (arriba or abajo) else _numero(self.k)
        numerador = k + ''.join(arriba) if arriba else k or '1'
        if not abajo:
            return f'${numerador}$'
        return rf'$\frac{{{numerador}}}{{{"".join(abajo)}}}$'

    def respuesta(self):
        """Las magnitudes de un diagrama de Bode para el dict de una solución."""
        esquinas = self.esquinas()
        return {
            'forma estándar': self.latex(),
            'esquinas [rad/s]': esquinas,
            'pendientes de la asíntota [dB/década]': self.pendientes(),
            '|H| en las esquinas [dB]': [db(self(w)) for w in esquinas],
            'fase en las esquinas [°]': [self.fase(w) for w in esquinas],
            'fase en ω → 0 y en ω → ∞ [°]': self.fases_limite(),
        }


def bode(h, metodo, nota=None):
    """Solución estándar de un problema de diagrama de Bode."""
    resultado = Bode.de(h).respuesta()
    resultado['metodo'] = metodo
    if nota:
        resultado['nota'] = nota
    return resultado


def h_de(num, den):
    """Racional a partir de coeficientes del de mayor grado al independiente (como numpy)."""
    return Racional(Poli(list(reversed(num))), Poli(list(reversed(den))))


def producto(*factores):
    """Producto de polinomios dados por sus coeficientes (de mayor grado al independiente)."""
    p = Poli([1])
    for f in factores:
        p = p * Poli(list(reversed(f)))
    return p


def h_respuesta(h, clave='H(s)'):
    """H como texto y sus valores en cd y a frecuencia infinita."""
    h = Racional.de(h)
    infinito = float(h.num.c[-1]) if h.num.grado == h.den.grado else 0.0 if h.num.grado < h.den.grado else math.inf
    cero = h.num.c[0] if h.num.c else Fraction(0)
    return {clave: h.latex(), 'H(0)': float(cero / h.den.c[0]) if h.den.c[0] != 0 else math.inf, 'H(∞)': infinito}


# --- Sección 14.2: función de transferencia ---


def h_14_1(omega, r, c):
    """H(jω) del problema 14.1 (C en serie, salida en R)."""
    x = 1j * omega * r * c
    return x / (1 + x)


def problema_14_1():
    """Fuente vi; C entre la entrada y o; R de o a 0; la salida es la tensión de R.

    Divisor de tensión: H = R/(R + 1/jωC) = jωRC/(1 + jωRC), y con ω0 = 1/RC queda en función de ω/ω0.
    """
    return {
        'H(ω)': r'$\frac{j\omega/\omega_0}{1 + j\omega/\omega_0}$',
        'H(0)': 0.0,
        'H(∞)': 1.0,
        'metodo': 'Divisor de tensión entre C y R; es un pasaaltas con esquina en ω0 = 1/RC.',
    }


def red_14_2():
    """La red del problema 14.2, como Red."""
    return Red([('V1', 'in', '0', 1), ('R10', 'in', 'a', 10), ('R2', 'a', 'b', 2), ('C1', 'b', '0', Fraction(1, 8))])


def problema_14_2():
    """Fuente; 10 Ω de la entrada a a; 2 Ω de a a b; 1/8 F de b a 0; la salida es la tensión del resistor de 2 Ω.

    Divisor de tensión: H = 2/(12 + 8/s) = 2s/(12s + 8).
    """
    h = red_14_2().tension('a', 'b')
    return {
        **h_respuesta(h),
        'metodo': 'Divisor de tensión: Vo = 2·I con I = Vi/(12 + 8/s).',
        'nota': 'La figura rotula la fuente como Vo; se toma como la entrada Vi. Vo es la tensión del resistor de '
        '2 Ω solo, como marcan sus signos.',
    }


def red_14_3():
    """La red del problema 14.3, como Red."""
    return Red(
        [
            ('V1', 'in', '0', 1),
            ('R2', 'in', 'a', 2),
            ('C1', 'a', '0', '0.1'),
            ('C2', 'a', 'b', '0.2'),
            ('R5', 'b', '0', 5),
        ]
    )


def problema_14_3():
    """Fuente; 2 Ω de la entrada a a; 0.1 F de a a 0; 0.2 F de a a b; 5 Ω de b a 0 (salida).

    Nodos a y b con impedancias en s; H = Vb/Vi.
    """
    return {**h_respuesta(red_14_3().tension('b')), 'metodo': 'Análisis nodal en s (exacto).'}


def h_14_4(omega, r, ind, c, caso):
    """H(jω) de los circuitos a) y b) del problema 14.4."""
    jw = 1j * omega
    if caso == 'a':
        return 1 / (1 + jw * ind / r + jw * jw * ind * c)
    return (jw * r * c + jw * jw * ind * c) / (1 + jw * r * c + jw * jw * ind * c)


def problema_14_4():
    """a) L en serie; C y R en paralelo a la salida. b) C en serie; R y L en serie a la salida.

    a) Divisor con Z = R ∥ (1/jωC): H = 1/(1 − ω²LC + jωL/R). b) Divisor con Z = R + jωL contra 1/jωC:
    H = (jωRC − ω²LC)/(1 − ω²LC + jωRC).
    """
    return {
        'a) H(ω)': r'$\frac{R}{R - \omega^2 RLC + j\omega L}$',
        'b) H(ω)': r'$\frac{j\omega RC - \omega^2 LC}{1 - \omega^2 LC + j\omega RC}$',
        'metodo': 'Divisores de tensión; a) es un pasabajas de segundo orden y b) un pasaaltas.',
    }


def h_14_5(s, rs, r, ind, c, caso):
    """H(s) de los circuitos a) y b) del problema 14.5 (s complejo)."""
    if caso == 'a':
        return s * r * ind / (rs * r + s * ind * (r + rs))
    return r / (s * s * r * ind * c + s * ind + r)


def problema_14_5():
    """a) Rs en serie; R y L en paralelo a la salida. b) L en serie; R y C en paralelo a la salida.

    a) R ∥ sL = sRL/(R + sL) contra Rs. b) R ∥ (1/sC) = R/(1 + sRC) contra sL.
    """
    return {
        'a) H(s)': r'$\frac{sRL}{R R_s + sL(R + R_s)}$',
        'b) H(s)': r'$\frac{R}{s^2 RLC + sL + R}$',
        'metodo': 'Divisores de tensión con las impedancias en s.',
    }


def red_14_6():
    """La red del problema 14.6, como Red."""
    return Red(
        [
            ('I1', '0', 'a', 1),
            ('R1', 'a', '0', 1),
            ('L1', 'a', 'b', 1),
            ('L2', 'b', '0', 1),
            ('Ro', 'b', '0', 1),
        ]
    )


def problema_14_6():
    """Fuente Is 0→a; 1 Ω de a a 0; 1 H de a a b; 1 H y 1 Ω de b a 0; Io es la corriente del último resistor.

    Divisor de corriente en s; H = Io/Is.
    """
    return {**h_respuesta(red_14_6().corriente('Ro')), 'metodo': 'Análisis nodal en s; Io = Vb/1 Ω.'}


# --- Sección 14.3: la escala de decibeles ---


def problema_14_7():
    """Ganancias en dB dadas; |H| = 10^(HdB/20)."""
    return {
        'a) |H|': desde_db(0.05),
        'b) |H|': desde_db(-6.2),
        'c) |H|': desde_db(104.7),
        'metodo': 'Definición del decibel para tensiones: HdB = 20·log10|H|.',
        'nota': 'En c) se entiende 104.7 dB.',
    }


def problema_14_8():
    """Cuatro funciones evaluadas en ω = 1 rad/s: 0.05, 125, 10jω/(2 + jω) y 3/(1 + jω) + 6/(2 + jω)."""
    valores = [0.05, 125, 10j / (2 + 1j), 3 / (1 + 1j) + 6 / (2 + 1j)]
    resultado = {}
    for parte, h in zip('abcd', valores, strict=True):
        resultado[f'{parte}) HdB [dB]'] = db(h)
        resultado[f'{parte}) fase [°]'] = grados(h)
    return {
        **resultado,
        'metodo': 'Se evalúa cada H en jω = j y se toma 20·log10|H| y el ángulo.',
    }


# --- Sección 14.4: diagramas de Bode ---

FIGURA_BODE = 'Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.'


def problema_14_9():
    """H(ω) = 10/((1 + jω)(10 + jω))."""
    return bode(h_de([10], [1, 11, 10]), FIGURA_BODE)


def problema_14_10():
    """H(jω) = 50/(jω(5 + jω))."""
    return bode(h_de([50], [1, 5, 0]), FIGURA_BODE)


def problema_14_11():
    """H(ω) = (10 + jω)/(jω(2 + jω))."""
    return bode(h_de([1, 10], [1, 2, 0]), FIGURA_BODE)


def problema_14_12():
    """T(s) = (s + 1)/(s(s + 10))."""
    return bode(h_de([1, 1], [1, 10, 0]), FIGURA_BODE)


def problema_14_13():
    """G(s) = (s + 1)/(s²(s + 10))."""
    return bode(h_de([1, 1], [1, 10, 0, 0]), FIGURA_BODE)


def problema_14_14():
    """H(ω) = 50(jω + 1)/(jω(−ω² + 10jω + 25)); el factor cuadrático es (jω + 5)², un polo doble en 5."""
    return bode(h_de([50, 50], [1, 10, 25, 0]), FIGURA_BODE)


def problema_14_15():
    """H(s) = 40(s + 1)/((s + 2)(s + 10))."""
    return bode(h_de([40, 40], [1, 12, 20]), FIGURA_BODE)


def problema_14_16():
    """H(s) = 10/(s(s² + s + 16)): un polo en el origen y un polo cuadrático con ωn = 4 y ζ = 1/8."""
    return bode(
        h_de([10], [1, 1, 16, 0]),
        'Polo en el origen y polo cuadrático (ωn = 4 rad/s, ζ = 0.125): −40 dB/década más desde ωn.',
        nota='Con ζ = 0.125 la curva real tiene un pico de casi 12 dB sobre la asíntota cerca de 4 rad/s.',
    )


def problema_14_17():
    """G(s) = s/((s + 2)²(s + 1))."""
    return bode(h_de([1, 0], producto([1, 2], [1, 2], [1, 1]).flotantes()), FIGURA_BODE)


OMEGAS_14_18 = [0.5, 0.75, 1.0, 2.0, 5.0, 10.0]


def problema_14_18():
    """H(s) = (7s² + s + 4)/(s³ + 8s² + 14s + 5), entre 0 y 10 rad/s.

    En vez de un gráfico se dan |H| y la fase en algunos puntos y el mínimo de |H|, que produce el par de ceros
    complejos poco amortiguados (ωn = √(4/7), ζ ≈ 0.09).
    """
    h = h_de([7, 1, 4], [1, 8, 14, 5])
    omegas = np.linspace(0.3, 1.2, 90001)
    modulos = np.abs(h.num(1j * omegas) / h.den(1j * omegas))
    minimo = float(omegas[np.argmin(modulos)])
    return {
        'H(0)': h(0).real,
        'ω [rad/s]': OMEGAS_14_18,
        '|H| [dB]': [db(h.en(w)) for w in OMEGAS_14_18],
        'fase [°]': [grados(h.en(w)) for w in OMEGAS_14_18],
        'ω del mínimo de |H| [rad/s]': minimo,
        '|H| mínimo [dB]': db(h.en(minimo)),
        'metodo': 'Se evalúa H(jω) (en lugar de MATLAB, con Python); el mínimo, en una grilla fina.',
    }


def problema_14_19():
    """H(s) = 100s/((s + 10)(s + 20)(s + 40)); se piden las asíntotas."""
    return bode(h_de([100, 0], producto([1, 10], [1, 20], [1, 40]).flotantes()), FIGURA_BODE)


def problema_14_20():
    """H(ω) = 10jω/((jω + 1)(jω + 5)²(jω + 40))."""
    return bode(h_de([10, 0], producto([1, 1], [1, 5], [1, 5], [1, 40]).flotantes()), FIGURA_BODE)


def problema_14_21():
    """H(s) = s(s + 20)/((s + 1)(s² + 60s + 400)); el cuadrático tiene raíces reales (ζ = 1.5)."""
    return bode(
        h_de([1, 20, 0], producto([1, 1], [1, 60, 400]).flotantes()),
        FIGURA_BODE,
        nota='s² + 60s + 400 = (s + 7.639)(s + 52.36): con ζ = 1.5 se trata como dos polos reales.',
    )


def bode_14_22():
    """La forma estándar leída del diagrama del problema 14.22."""
    return Bode(10, 0, [(2, 1), (20, -1), (100, -1)])


def problema_14_22():
    """Bode de magnitud dado por sus asíntotas (figura del problema).

    20 dB hasta 2 rad/s, sube 20 dB/década hasta 40 dB en 20 rad/s, plano hasta 100 rad/s y después baja
    20 dB/década.
    Nivel inicial 20 dB → K = 10; cero en 2, polo en 20 (que aplana) y polo en 100.
    """
    return {
        'H(ω)': bode_14_22().latex(),
        'metodo': 'Cada cambio de pendiente es un cero (+20) o un polo (−20); el nivel de cd da K.',
    }


def bode_14_23():
    """La forma estándar leída del diagrama del problema 14.23."""
    return Bode(1, 1, [(1, -1), (10, -2)])


def problema_14_23():
    """Bode de magnitud: sube 20 dB/década hasta 0 dB en 1 rad/s, plano hasta 10 rad/s, después −40 dB/década.

    Un cero en el origen (la recta de +20 dB/década pasa por 0 dB en ω = 1, así que K = 1), un polo en 1 y un polo
    doble en 10.
    """
    return {
        'H(ω)': bode_14_23().latex(),
        'metodo': 'Pendiente inicial de +20: cero en el origen; −20 en 1 (polo) y −40 en 10 (polo doble).',
        'nota': 'La asíntota no distingue un polo doble real de un par complejo en 10 rad/s; se toma el polo doble.',
    }


def bode_14_24(lectura='rotulos'):
    """Las dos lecturas de la figura del problema 14.24."""
    if lectura == 'rotulos':
        return Bode(100, 0, [(50, -1), (500, 1), (2122, -1)])
    return Bode(100, 0, [(50, -2), (500, 2), (2122, -1)])


def problema_14_24():
    """Bode de magnitud de un preamplificador, dado por sus asíntotas.

    40 dB hasta 50 rad/s, baja hasta 0 dB en 500, plano hasta 2122 y después baja; las dos rectas en bajada
    llevan el rótulo «20 dB/década».
    Con las pendientes rotuladas: K = 100, polo en 50, cero en 500 y polo en 2122.
    """
    return {
        'H(s)': bode_14_24().latex('s'),
        'metodo': 'Esquinas leídas del diagrama y pendientes según los rótulos (−20 dB/década).',
        'nota': 'La figura no es coherente: bajar de 40 a 0 dB entre 50 y 500 (una década) exige −40 dB/década, '
        'no 20. Con los rótulos (es la forma de un preamplificador de fonocaptor) el tramo medio queda en 20 dB; '
        'si se respetan los niveles, H = 100(1 + s/500)²/((1 + s/50)²(1 + s/2122)). La esquina impresa «2,122» '
        'se lee 2122.',
    }


# --- Sección 14.5: resonancia en serie ---


def serie(r, ind, c):
    """ω0, Q y B de un RLC en serie."""
    omega0 = 1 / math.sqrt(ind * c)
    return omega0, omega0 * ind / r, r / ind


def paralelo_rlc(r, ind, c):
    """ω0, Q y B de un RLC en paralelo."""
    omega0 = 1 / math.sqrt(ind * c)
    return omega0, omega0 * r * c, 1 / (r * c)


def media_potencia(omega0, b):
    """ω1 y ω2 exactas: ∓B/2 + √(ω0² + (B/2)²)."""
    raiz = math.sqrt(omega0**2 + (b / 2) ** 2)
    return raiz - b / 2, raiz + b / 2


FACTORES_14_25 = [0.25, 0.5, 1, 2, 4]


def problema_14_25():
    """RLC en serie con R = 2 kΩ, L = 40 mH y C = 1 µF; Z = R + j(ωL − 1/ωC) en ω0/4, ω0/2, ω0, 2ω0 y 4ω0."""
    r, ind, c = 2000, 0.04, 1e-6
    omega0 = 1 / math.sqrt(ind * c)
    return {
        'ω0 [rad/s]': omega0,
        'Z en ω0/4, ω0/2, ω0, 2ω0, 4ω0 [Ω]': [
            complex(r, f * omega0 * ind - 1 / (f * omega0 * c)) for f in FACTORES_14_25
        ],
        'metodo': 'Z = R + j(ωL − 1/ωC) con ω0 = 1/√(LC) = 5000 rad/s.',
    }


def problema_14_26():
    """Bobina (3 Ω y 100 mH) en serie con 50 pF y 6 Ω, alimentada con 110 V eficaces: RLC en serie con R = 9 Ω."""
    omega0, q, b = serie(9, 0.1, 50e-12)
    return {
        'ω0 [rad/s]': omega0,
        'Q': q,
        'B [rad/s]': b,
        'metodo': 'R total = 3 + 6 Ω; ω0 = 1/√(LC), Q = ω0L/R, B = R/L.',
    }


def problema_14_27():
    """Diseño de un RLC en serie con ω0 = 40 rad/s y B = 10 rad/s: se elige R = 10 Ω, L = R/B y C = 1/(ω0²L)."""
    r = 10
    ind = r / 10
    c = 1 / (40**2 * ind)
    return {
        'R [Ω]': r,
        'L [H]': ind,
        'C [F]': c,
        'Q': 40 / 10,
        'metodo': 'B = R/L da L con la R elegida; ω0 = 1/√(LC) da C.',
        'nota': 'Diseño posible con R = 10 Ω elegida; cualquier R sirve con L = R/10 y C = 1/(1600L).',
    }


def problema_14_28():
    """RLC en serie con B = 20 rad/s, ω0 = 1000 rad/s y R = 10 Ω."""
    ind = 10 / 20
    c = 1 / (1000**2 * ind)
    return {
        'L [H]': ind,
        'C [F]': c,
        'Q': 1000 / 20,
        'metodo': 'L = R/B, C = 1/(ω0²L), Q = ω0/B.',
    }


def problema_14_29():
    """Fuente vs con 12 kΩ en serie; en paralelo a la salida, 45 kΩ, 1 µF y 60 mH.

    Vista desde el capacitor, la red equivale a un RLC en paralelo con R = 12 kΩ ∥ 45 kΩ (Thevenin de la fuente y
    los dos resistores).
    """
    r = 12e3 * 45e3 / (12e3 + 45e3)
    omega0, q, b = paralelo_rlc(r, 0.06, 1e-6)
    return {
        'R equivalente [Ω]': r,
        'ω0 [rad/s]': omega0,
        'Q': q,
        'B [rad/s]': b,
        'metodo': 'Thevenin de la fuente: RLC en paralelo con R = 12 k ∥ 45 k; ω0 = 1/√(LC), Q = ω0RC, B = 1/RC.',
        'nota': 'La pulsación a de la fuente no interviene: ω0, Q y B son propios del circuito.',
    }


def problema_14_30():
    """Bobina de 10 mH y 20 Ω en serie con un capacitor; generador de 120 V eficaces; resonancia en 15 kHz."""
    ind, r = 0.01, 20
    omega0 = rad(15e3)
    return {
        'C [F]': 1 / (omega0**2 * ind),
        'I [A eficaces]': 120 / r,
        'Q': omega0 * ind / r,
        'metodo': 'En resonancia las reactancias se anulan: I = V/R; C = 1/(ω0²L), Q = ω0L/R.',
    }


# --- Sección 14.6: resonancia en paralelo ---


def problema_14_31():
    """Diseño de un RLC en paralelo con ω0 = 10 rad/s, Q = 20 y R = 10 Ω."""
    c = 20 / (10 * 10)
    ind = 1 / (10**2 * c)
    return {
        'C [F]': c,
        'L [H]': ind,
        'B [rad/s]': 10 / 20,
        'metodo': 'Q = ω0RC da C; ω0 = 1/√(LC) da L; B = ω0/Q.',
    }


def problema_14_32():
    """RLC en paralelo con R = 60 Ω, L = 1 mH y C = 50 µF."""
    omega0, q, b = paralelo_rlc(60, 1e-3, 50e-6)
    return {'Q': q, 'ω0 [rad/s]': omega0, 'B [rad/s]': b, 'metodo': 'ω0 = 1/√(LC), Q = ω0RC, B = 1/RC.'}


def problema_14_33():
    """Resonante en paralelo con Q = 120 y ω0 = 6 × 10⁶ rad/s."""
    b = 6e6 / 120
    omega1, omega2 = media_potencia(6e6, b)
    return {
        'B [rad/s]': b,
        'ω1 [rad/s]': omega1,
        'ω2 [rad/s]': omega2,
        'metodo': 'B = ω0/Q; ω1,2 = ∓B/2 + √(ω0² + (B/2)²).',
    }


def problema_14_34():
    """RLC en paralelo que resuena en 5.6 MHz con Q = 80 y R = 40 kΩ."""
    omega0 = rad(5.6e6)
    return {
        'L [H]': 40e3 / (omega0 * 80),
        'C [F]': 80 / (omega0 * 40e3),
        'metodo': 'Q = R/(ω0L) = ω0RC.',
    }


def problema_14_35():
    """RLC en paralelo con R = 5 kΩ, L = 8 mH y C = 60 µF."""
    omega0, q, b = paralelo_rlc(5e3, 8e-3, 60e-6)
    return {'ω0 [rad/s]': omega0, 'B [rad/s]': b, 'Q': q, 'metodo': 'ω0 = 1/√(LC), B = 1/RC, Q = ω0/B.'}


def problema_14_36():
    """RLC en paralelo con admitancia de 25 mS en resonancia, Q = 80 y ω0 = 200 krad/s."""
    omega0, q = 2e5, 80
    r = 1 / 25e-3
    c = q / (omega0 * r)
    ind = 1 / (omega0**2 * c)
    b = omega0 / q
    omega1, omega2 = media_potencia(omega0, b)
    return {
        'R [Ω]': r,
        'L [H]': ind,
        'C [F]': c,
        'B [rad/s]': b,
        'ω1 [rad/s]': omega1,
        'ω2 [rad/s]': omega2,
        'metodo': 'En resonancia Y = 1/R; Q = ω0RC; L = 1/(ω0²C); B = ω0/Q.',
        'nota': 'Se entiende «la mitad de la banda» como la frecuencia de resonancia, donde Y es real.',
    }


def problema_14_37():
    """Los elementos del 14.25 (2 kΩ, 40 mH, 1 µF) en paralelo: Z = 1/(1/R + j(ωC − 1/ωL))."""
    r, ind, c = 2000, 0.04, 1e-6
    omega0 = 1 / math.sqrt(ind * c)
    return {
        'ω0 [rad/s]': omega0,
        'Z en ω0/4, ω0/2, ω0, 2ω0, 4ω0 [Ω]': [
            1 / complex(1 / r, f * omega0 * c - 1 / (f * omega0 * ind)) for f in FACTORES_14_25
        ],
        'metodo': 'Y = 1/R + j(ωC − 1/ωL) y Z = 1/Y.',
    }


def omega_14_38(r, ind, c):
    """Resonancia de L en paralelo con (R + C en serie): 1/√(LC − R²C²)."""
    return 1 / math.sqrt(ind * c - (r * c) ** 2)


def problema_14_38():
    """Entre los bornes, L en paralelo con la rama C en serie con R.

    Y = 1/(jωL) + 1/(R + 1/jωC); igualando a cero su parte imaginaria, R² + 1/(ω²C²) = L/C.
    """
    return {
        'ω0': r'$\frac{1}{\sqrt{LC - R^2C^2}}$',
        'metodo': 'Parte imaginaria de la admitancia de entrada igual a cero.',
        'nota': 'Existe sólo si R² < L/C.',
    }


def problema_14_39():
    """Tanque: fuente de corriente Io cos ωt con (40 mH en serie con 50 Ω) en paralelo con 1 µF.

    Y = jωC + 1/(R + jωL) es real en ω0² = 1/(LC) − R²/L².
    """
    r, ind, c = 50, 0.04, 1e-6
    omega0 = math.sqrt(1 / (ind * c) - (r / ind) ** 2)
    return {
        'ω0 [rad/s]': omega0,
        'f0 [Hz]': hz(omega0),
        'Z(ω0) [Ω]': (r**2 + (omega0 * ind) ** 2) / r,
        'metodo': 'Parte imaginaria de la admitancia igual a cero (factor de potencia unitario).',
        'nota': 'El máximo de |Z| (y de la tensión) está a una frecuencia algo mayor; véase el problema 14.91.',
    }


def problema_14_40():
    """Resonante en paralelo con R = 2 kΩ y frecuencias de media potencia de 86 y 90 kHz."""
    f1, f2, r = 86e3, 90e3, 2e3
    b = rad(f2 - f1)
    c = 1 / (r * b)
    omega0 = math.sqrt(rad(f1) * rad(f2))
    ind = 1 / (omega0**2 * c)
    return {
        'C [F]': c,
        'L [H]': ind,
        'f0 [Hz]': hz(omega0),
        'B [rad/s]': b,
        'Q': omega0 / b,
        'metodo': 'B = ω2 − ω1 = 1/RC; ω0 = √(ω1ω2); L = 1/(ω0²C); Q = ω0/B.',
    }


def problema_14_41():
    """Entre los bornes, 20 µF y 25 kΩ en paralelo con la rama de 5 mH y 10 mH en serie (L = 15 mH).

    b) Un capacitor Cs en serie con el de 20 µF reduce la capacidad total; B = 1/RC se duplica si C se reduce a la
    mitad, 10 µF, lo que requiere Cs = 20 µF.
    """
    r, ind, c = 25e3, 15e-3, 20e-6
    omega0, q, b = paralelo_rlc(r, ind, c)
    c_total = c / 2
    return {
        'ω0 [rad/s]': omega0,
        'Q': q,
        'B [rad/s]': b,
        'b) C en serie [F]': 1 / (1 / c_total - 1 / c),
        'metodo': 'RLC en paralelo con L = 5 + 10 mH; B = 1/RC.',
    }


def problema_14_42():
    """a) 2 Ω, 1 H, 0.4 F y 6 Ω en serie. b) 20 mH, 2 kΩ y (3 µF en serie con 6 µF) en paralelo."""
    a = serie(8, 1, 0.4)
    b = paralelo_rlc(2000, 0.02, 2e-6)
    return {
        'a) ω0 [rad/s]': a[0],
        'a) Q': a[1],
        'a) B [rad/s]': a[2],
        'b) ω0 [rad/s]': b[0],
        'b) Q': b[1],
        'b) B [rad/s]': b[2],
        'metodo': 'a) RLC en serie con R = 8 Ω; b) RLC en paralelo con C = 3 ∥ 6 µF en serie = 2 µF.',
    }


def omega_14_43(r, ind, c, caso):
    """Resonancias de los circuitos a) y b) del problema 14.43."""
    if caso == 'a':
        return math.sqrt(1 / (ind * c) - (r / ind) ** 2)
    return 1 / math.sqrt(ind * c)


def problema_14_43():
    """a) C en paralelo con la rama L + R en serie. b) R en paralelo con la rama C + L en serie."""
    return {
        'a) ω0': r'$\sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}$',
        'b) ω0': r'$\frac{1}{\sqrt{LC}}$',
        'metodo': 'Parte imaginaria de la admitancia (o impedancia) de entrada igual a cero.',
        'nota': 'En b) la rama LC en serie se anula en 1/√(LC) y la entrada queda en cortocircuito.',
    }


ELEMENTOS_14_44 = [('R1', 'a', '0', 1), ('L1', 'a', '0', '0.02'), ('C1', 'a', 'b', '9e-6'), ('R2', 'b', '0', '0.1')]


def problema_14_44():
    """Entre los bornes, 1 Ω, 20 mH y la rama de 9 µF en serie con 0.1 Ω, en paralelo.

    Como en el 14.38, la parte imaginaria de Y se anula en ω0 = 1/√(LC − R²C²) con R = 0.1 Ω.
    """
    omega0 = omega_14_38(0.1, 0.02, 9e-6)
    z = impedancia_entrada(ELEMENTOS_14_44, 'a').en(omega0)
    return {
        'ω0 [rad/s]': omega0,
        'Zen(ω0) [Ω]': z.real,
        'metodo': 'Im Y = 0 en ω0 = 1/√(LC − R²C²); Zen = 1/Re Y.',
        'nota': f'Zen(ω0) = {z.real:.6f} Ω, apenas menos de 1 Ω: la rama del capacitor casi no consume.',
    }


def problema_14_45():
    """Fuente Vs con 30 kΩ en serie; a la salida, 50 µF, 10 mH y 50 kΩ en paralelo.

    Vista desde la bobina, RLC en paralelo con R = 30 kΩ ∥ 50 kΩ.
    """
    r = 30e3 * 50e3 / 80e3
    omega0, q, b = paralelo_rlc(r, 0.01, 50e-6)
    return {
        'ω0 [rad/s]': omega0,
        'B [rad/s]': b,
        'Q': q,
        'metodo': 'Thevenin de la fuente: R = 30 k ∥ 50 k = 18.75 kΩ; ω0 = 1/√(LC), B = 1/RC.',
    }


def red_14_46():
    """La red del problema 14.46, como Red."""
    return Red(
        [
            ('I1', '0', 'a', 1),
            ('R1', 'a', '0', 1),
            ('L1', 'a', '0', 1),
            ('R2', 'a', 'b', 1),
            ('C1', 'b', '0', 1),
            ('R3', 'b', '0', 1),
        ]
    )


def problema_14_46():
    """Fuente I 0→a; 1 Ω y 1 H de a a 0; 1 Ω de a a b; 1 F y 1 Ω de b a 0 (salida Vo)."""
    h = red_14_46().tension('b')
    return {
        'H(s)': h.latex(),
        '|H(j1)|': abs(h.en(1)),
        'metodo': 'Análisis nodal en s; H = Vo/I.',
    }


# --- Sección 14.7: filtros pasivos ---


def pasabanda(h):
    """ω0, B y máximo de un pasabanda de segundo orden H = ks/(s² + as + b): √b, a y k/a."""
    h = Racional.de(h)
    if not (h.den.grado == 2 and h.num.grado == 1 and h.num.c[0] == 0):
        raise ValueError('no es de la forma ks/(s² + as + b)')
    k, a, b = (float(x) for x in (h.num.c[1], h.den.c[1], h.den.c[0]))
    return math.sqrt(b), a, k / a


def problema_14_47():
    """L en serie y R a la salida: H = R/(R + jωL), que vale 1 en cd y 0 a frecuencia infinita."""
    return {
        'H(s)': r'$\frac{R}{R + sL}$',
        'fc [Hz]': hz(10e3 / 2e-3),
        'metodo': 'H(0) = 1 y H(∞) = 0: pasabajas; |H| = 1/√2 en ωc = R/L.',
    }


def red_14_48():
    """La red del problema 14.48, como Red."""
    return Red([('V1', 'in', '0', 1), ('L1', 'in', 'a', 1), ('R1', 'a', '0', '0.25'), ('C1', 'a', '0', 1)])


def problema_14_48():
    """1 H en serie; 0.25 Ω y 1 F en paralelo a la salida.

    H = 1/(s² + 4s + 1): H(0) = 1 y H(∞) = 0, un pasabajas. Su corte se obtiene de (1 − ω²)² + 16ω² = 2.
    """
    h = red_14_48().tension('a')
    return {
        **h_respuesta(h),
        'ωc [rad/s]': math.sqrt(-7 + math.sqrt(50)),
        'metodo': 'Divisor de tensión en s; ωc de |H|² = 1/2, es decir ω⁴ + 14ω² − 1 = 0.',
    }


def problema_14_49():
    """H(ω) = 4/(2 + j10ω) = 2/(1 + j5ω): pasabajas con ωc = 1/5 rad/s."""
    h = 4 / (2 + 10j * 2)
    return {
        'ωc [rad/s]': 0.2,
        'HdB en ω = 2 [dB]': db(h),
        'fase en ω = 2 [°]': grados(h),
        'metodo': 'Forma 2/(1 + jω/ωc) con ωc = 0.2 rad/s; se evalúa en ω = 2.',
    }


def problema_14_50():
    """200 Ω en serie y la salida en 0.1 H: H = jωL/(R + jωL), un pasaaltas."""
    return {
        'tipo': 'pasaaltas',
        'fc [Hz]': hz(200 / 0.1),
        'metodo': 'H(0) = 0 y H(∞) = 1; ωc = R/L = 2000 rad/s.',
    }


def problema_14_51():
    """Pasabajas RL (L en serie, salida en R) con L = 40 mH y fc = 5 kHz: R = ωcL."""
    return {
        'R [Ω]': rad(5e3) * 0.04,
        'metodo': 'ωc = R/L.',
        'nota': 'La bobina va en serie y la salida se toma sobre R.',
    }


def problema_14_52():
    """Pasaaltas RL (R en serie, salida en L) con fc = 100 kHz y L = 40 mH: R = ωcL."""
    return {'R [Ω]': rad(100e3) * 0.04, 'metodo': 'ωc = R/L.'}


def problema_14_53():
    """Pasabanda RLC en serie (salida en R) con esquinas en 10 y 11 kHz y C = 80 pF."""
    omega1, omega2 = rad(10e3), rad(11e3)
    omega0 = math.sqrt(omega1 * omega2)
    ind = 1 / (omega0**2 * 80e-12)
    return {
        'R [Ω]': (omega2 - omega1) * ind,
        'L [H]': ind,
        'Q': omega0 / (omega2 - omega1),
        'metodo': 'ω0 = √(ω1ω2) = 1/√(LC); B = ω2 − ω1 = R/L; Q = ω0/B.',
    }


def problema_14_54():
    """Rechazabanda pasivo con ω0 = 10 rad/s y Q = 20: RLC en serie con la salida en la rama LC.

    Se elige R = 10 Ω; B = ω0/Q = 0.5 rad/s = R/L, y C = 1/(ω0²L).
    """
    r = 10
    ind = r / (10 / 20)
    c = 1 / (10**2 * ind)
    return {
        'R [Ω]': r,
        'L [H]': ind,
        'C [F]': c,
        'metodo': 'H = (s² + ω0²)/(s² + sR/L + ω0²); B = R/L = ω0/Q.',
        'nota': 'Diseño posible con R = 10 Ω elegida; cualquier R sirve con L = 2R H y C = 1/(100L).',
    }


def problema_14_55():
    """Pasabanda RLC en serie con R = 10 Ω, L = 25 mH y C = 0.4 µF."""
    omega0, q, b = serie(10, 0.025, 0.4e-6)
    omega1, omega2 = media_potencia(omega0, b)
    return {
        'ω1 [rad/s]': omega1,
        'ω2 [rad/s]': omega2,
        'f1 [Hz]': hz(omega1),
        'f2 [Hz]': hz(omega2),
        'Q': q,
        'metodo': 'ω0 = 1/√(LC) = 10⁴ rad/s, B = R/L = 400 rad/s; ω1,2 = ∓B/2 + √(ω0² + (B/2)²).',
    }


def problema_14_56():
    """Demostración con un RLC en serie: salida en R (pasabanda) y salida en la rama LC (rechazabanda).

    a) H = R/(R + sL + 1/sC) = s(R/L)/(s² + sR/L + 1/LC), con B = R/L y ω0² = 1/LC.
    b) H = (sL + 1/sC)/(R + sL + 1/sC) = (s² + 1/LC)/(s² + sR/L + 1/LC).
    """
    return {
        'a) H(s)': r'$\frac{sB}{s^{2} + sB + \omega_0^{2}}$',
        'b) H(s)': r'$\frac{s^{2} + \omega_0^{2}}{s^{2} + sB + \omega_0^{2}}$',
        'metodo': 'Divisor de tensión del RLC en serie, multiplicando por s/L; B = R/L y ω0² = 1/LC.',
        'nota': 'En a) H(jω0) = 1 y |H| = 1/√2 donde ω² − ω0² = ±ωB, de modo que B es el ancho de banda; en b) '
        'H(jω0) = 0.',
    }


def red_14_57(caso):
    """La red del problema 14.57, como Red."""
    if caso == 'a':
        lineas = [('R1', 'in', 'a', 1), ('C1', 'a', '0', 1), ('C2', 'a', 'b', 1), ('R2', 'b', '0', 1)]
    else:
        lineas = [('L1', 'in', 'a', 1), ('R1', 'a', '0', 1), ('R2', 'a', 'b', 1), ('L2', 'b', '0', 1)]
    return Red([('V1', 'in', '0', 1), *lineas])


def problema_14_57():
    """Dos escaleras de dos secciones, a) RC y b) RL.

    a) 1 Ω en serie, 1 F a tierra, 1 F en serie y 1 Ω de salida. b) 1 H en serie, 1 Ω a tierra, 1 Ω en serie y
    1 H de salida.
    Los dos dan H = s/(s² + 3s + 1): un pasabanda de segundo orden con ω0 = 1 rad/s y B = 3 rad/s.
    """
    ha, hb = red_14_57('a').tension('b'), red_14_57('b').tension('b')
    omega0a, ba, maximo = pasabanda(ha)
    omega0b, bb, _ = pasabanda(hb)
    return {
        'a) H(s)': ha.latex(),
        'a) ω0 [rad/s]': omega0a,
        'a) B [rad/s]': ba,
        'b) H(s)': hb.latex(),
        'b) ω0 [rad/s]': omega0b,
        'b) B [rad/s]': bb,
        'H máximo': maximo,
        'metodo': 'Análisis nodal en s; con H = ks/(s² + as + b), ω0 = √b y B = a.',
    }


def problema_14_58():
    """Rechazabanda RLC en serie con R = 2 kΩ, L = 0.1 H y C = 40 pF."""
    omega0, q, b = serie(2e3, 0.1, 40e-12)
    omega1, omega2 = media_potencia(omega0, b)
    return {
        'ω0 [rad/s]': omega0,
        'ω1 [rad/s]': omega1,
        'ω2 [rad/s]': omega2,
        'Q': q,
        'metodo': 'ω0 = 1/√(LC), B = R/L; ω1,2 = ∓B/2 + √(ω0² + (B/2)²); Q = ω0/B.',
    }


def red_14_59():
    """La red del problema 14.59, como Red."""
    return Red(
        [
            ('V1', 'in', '0', 1),
            ('R6', 'in', 'a', 6),
            ('R4', 'a', '0', 4),
            ('C1', 'a', 'b', '4e-6'),
            ('L1', 'b', '0', '1e-3'),
        ]
    )


def problema_14_59():
    """6 Ω en serie; 4 Ω a tierra; la salida es la rama de 4 µF en serie con 1 mH.

    Thevenin de la fuente con los dos resistores: 0.4 Vi detrás de 2.4 Ω; con la rama LC forma un rechazabanda con
    ω0 = 1/√(LC) y B = R/L.
    """
    r = 6 * 4 / 10
    omega0, q, b = serie(r, 1e-3, 4e-6)
    return {
        'ω0 [rad/s]': omega0,
        'B [rad/s]': b,
        'f0 [Hz]': hz(omega0),
        'B [Hz]': hz(b),
        'H(s)': red_14_59().tension('a').latex(),
        'metodo': 'Thevenin: 0.4Vi y 2.4 Ω; H = 0.4(s² + ω0²)/(s² + sB + ω0²) con B = 2.4/L.',
    }


# --- Sección 14.8: filtros activos ---


def problema_14_60():
    """Pasaaltas de primer orden con ganancia 10 en la banda de paso y corte en 50 rad/s."""
    return {
        'H(s)': r'$\frac{10s}{s + 50}$',
        'metodo': 'H = K·s/(s + ωc), con H(∞) = K y |H| = K/√2 en ωc.',
        'nota': 'Un pasaaltas inversor da −10s/(s + 50), con el mismo módulo.',
    }


def problema_14_61():
    """a) R en serie y C a tierra, con un seguidor. b) C en serie y R a tierra, con un seguidor."""
    return {
        'a) H(s)': r'$\frac{1}{1 + sRC}$',
        'b) H(s)': r'$\frac{sRC}{1 + sRC}$',
        'metodo': 'El seguidor no carga al divisor RC: Vo = V(+).',
    }


FRECUENCIAS_14_62 = [200.0, 2e3, 10e3]


def problema_14_62():
    """El pasaaltas con seguidor del 14.61 b) con corte en 1 kHz y entrada de 120 mV."""
    salidas = [0.12 * (f / 1e3) / math.sqrt(1 + (f / 1e3) ** 2) for f in FRECUENCIAS_14_62]
    return {
        'Vo en 200 Hz, 2 kHz y 10 kHz [V]': salidas,
        'metodo': '|H| = (f/fc)/√(1 + (f/fc)²) con fc = 1/(2πRC) = 1 kHz.',
    }


def red_14_63():
    """La red del problema 14.63, como Red."""
    return Red(
        [
            ('V1', 'in', '0', 1),
            ('C1', 'in', 'x', '1e-6'),
            ('R1', 'x', 'n', '1e5'),
            ('R2', 'n', 'o', '1e7'),
            ('O1', '0', 'n', 'o'),
        ]
    )


def problema_14_63():
    """Pasaaltas activo H = −100s/(s + 10) con C = 1 µF: inversor con Ri y C en serie a la entrada y Rf.

    H = −Rf/(Ri + 1/sC) = −(Rf/Ri)·s/(s + 1/RiC): 1/RiC = 10 da Ri = 100 kΩ y Rf/Ri = 100 da Rf = 10 MΩ.
    """
    return {
        'Ri [Ω]': 1e5,
        'Rf [Ω]': 1e7,
        'C [F]': 1e-6,
        'H(s) del diseño': red_14_63().tension('o').latex(),
        'metodo': 'Amplificador inversor con Zi = Ri + 1/sC y Zf = Rf.',
    }


def h_14_64(s, ri, ci, rf, cf):
    """H(s) del filtro del problema 14.64."""
    return -s * rf * ci / ((1 + s * rf * cf) * (1 + s * ri * ci))


def problema_14_64():
    """Inversor con Ri en serie con Ci a la entrada y Rf en paralelo con Cf en la realimentación."""
    return {
        'H(s)': r'$-\frac{sR_fC_i}{(1 + sR_fC_f)(1 + sR_iC_i)}$',
        'tipo': 'pasabanda',
        'metodo': 'H = −Zf/Zi con Zi = Ri + 1/sCi y Zf = Rf ∥ 1/sCf; H(0) = H(∞) = 0.',
    }


def problema_14_65():
    """C en serie y R a tierra en la entrada no inversora; amplificador no inversor con Rf y Ri.

    V(+) = Vi·jωRC/(1 + jωRC) y Vo = (1 + Rf/Ri)·V(+).
    """
    return {
        'H(ω)': r'$\left(1 + \frac{R_f}{R_i}\right)\frac{j\omega RC}{1 + j\omega RC}$',
        'metodo': 'Divisor CR en la entrada no inversora por la ganancia del no inversor.',
        'nota': 'Coincide con la expresión del enunciado (verificado numéricamente en las pruebas).',
    }


def h_14_66(s, r1, r2, r3, r4, c):
    """H(s) de la expresión del enunciado del problema 14.66."""
    return r4 / (r3 + r4) * (s + (1 / (r1 * c)) * (r1 / r2 - r3 / r4)) / (s + 1 / (r2 * c))


def problema_14_66():
    """R1 de vs a la entrada inversora, R3 y R4 dividen vs en la no inversora, R2 ∥ C en la realimentación.

    V(+) = k·vs con k = R4/(R3 + R4); en la entrada inversora, (vs − V+)/R1 + (vo − V+)(1/R2 + sC) = 0, que lleva
    a la expresión del enunciado. H(∞) = k y H(0) = k(1 − R2R3/(R1R4)).
    """
    return {
        'a) H(s)': r'$\frac{R_4}{R_3 + R_4}\cdot\frac{s + (1/R_1C)(R_1/R_2 - R_3/R_4)}{s + 1/R_2C}$',
        'b) pasaaltas si': '$R_1R_4 = R_2R_3$',
        'c) pasabajas si': r'$R_4 = 0$ (o $R_3 \to \infty$)',
        'metodo': 'Nodo inversor con V(−) = V(+); se impone H(0) = 0 para el pasaaltas y H(∞) = 0 para el pasabajas.',
        'nota': 'En c) la entrada no inversora queda a tierra y H = −(R2/R1)/(1 + sR2C), un pasabajas inversor.',
    }


def problema_14_67():
    """Pasabajas activo con ganancia 0.25 y esquina en 500 Hz: inversor con Ri y Rf ∥ Cf.

    H = −(Rf/Ri)/(1 + sRfCf); se elige Cf = 0.1 µF, Rf = 1/(ωcCf) y Ri = Rf/0.25.
    """
    cf = 0.1e-6
    rf = 1 / (rad(500) * cf)
    return {
        'Cf [F]': cf,
        'Rf [Ω]': rf,
        'Ri [Ω]': rf / 0.25,
        'metodo': 'ωc = 1/RfCf y ganancia de cd Rf/Ri.',
        'nota': 'Diseño posible con Cf = 0.1 µF elegido; hay otras elecciones válidas.',
    }


def problema_14_68():
    """Pasaaltas activo con ganancia de alta frecuencia 5 y esquina en 200 Hz: inversor con Ri y Ci en serie y Rf.

    H = −(Rf/Ri)·sRiCi/(1 + sRiCi); se elige Ci = 0.1 µF, Ri = 1/(ωcCi) y Rf = 5Ri.
    """
    ci = 0.1e-6
    ri = 1 / (rad(200) * ci)
    return {
        'Ci [F]': ci,
        'Ri [Ω]': ri,
        'Rf [Ω]': 5 * ri,
        'metodo': 'ωc = 1/RiCi y ganancia de alta frecuencia Rf/Ri.',
        'nota': 'Diseño posible con Ci = 0.1 µF elegido; hay otras elecciones válidas.',
    }


def problema_14_69():
    """Inversor con R y C en serie a la entrada y Rf: H = −(Rf/R)·sRC/(1 + sRC).

    a) 3 dB menos en 2 kHz que en 10 MHz: la esquina es 2 kHz, RC = 1/(2π·2000). b) A 100 MHz, muy por encima de
    la esquina, H ≈ −Rf/R, y la salida 10 sen(…+180°) para una entrada 4 sen(…) requiere Rf/R = 2.5.
    """
    r = 10e3
    return {
        'R [Ω]': r,
        'C [F]': 1 / (rad(2e3) * r),
        'Rf [Ω]': 2.5 * r,
        'metodo': 'Esquina 1/RC en 2 kHz; ganancia de alta frecuencia −Rf/R = −2.5 (el signo da los 180°).',
        'nota': 'Diseño posible con R = 10 kΩ elegida; el desfase en 100 MHz es 180° más 0.001°.',
    }


def h_14_70(s, r1, r2, c1, c2):
    """H(s) del Butterworth (Sallen-Key de ganancia unitaria) del problema 14.70."""
    return 1 / (s * s * r1 * r2 * c1 * c2 + s * (r1 + r2) * c2 + 1)


def problema_14_70():
    """Sallen-Key: R1 de la entrada a a; R2 de a a b; C2 de b a 0; C1 de a a la salida; seguidor en b.

    En b: Va = Vb(1 + sR2C2); en a: (Vi − Va)/R1 = (Va − Vb)/R2 + sC1(Va − Vo), con Vo = Vb.
    """
    return {
        'a) H(s)': r'$\frac{1}{s^{2}R_1R_2C_1C_2 + s(R_1 + R_2)C_2 + 1}$',
        'b) H(0) y H(∞)': [1.0, 0.0],
        'metodo': 'Nodal en a y b con el seguidor; H(0) = 1 y H(∞) = 0: pasabajas de segundo orden.',
    }


# --- Búsquedas numéricas sobre |H(jω)| ---


def _modulo(h, omega):
    return abs(Racional.de(h).en(omega)) if not callable(h) or isinstance(h, Racional) else abs(h(omega))


def maximos(h, omega1, omega2, puntos=20001):
    """Máximos locales de |H(jω)| entre omega1 y omega2: [(ω, |H|)], refinados por sección áurea en log ω."""
    x = np.logspace(math.log10(omega1), math.log10(omega2), puntos)
    y = np.array([_modulo(h, w) for w in x])
    resultado = []
    for k in range(1, puntos - 1):
        if y[k] >= y[k - 1] and y[k] > y[k + 1]:
            a, b = math.log10(x[k - 1]), math.log10(x[k + 1])
            phi = (math.sqrt(5) - 1) / 2
            for _ in range(100):
                c, d = b - phi * (b - a), a + phi * (b - a)
                if _modulo(h, 10**c) > _modulo(h, 10**d):
                    b = d
                else:
                    a = c
            w = 10 ** ((a + b) / 2)
            resultado.append((w, _modulo(h, w)))
    return resultado


def cruces(h, nivel, omega1, omega2, puntos=20001):
    """Pulsaciones entre omega1 y omega2 donde |H(jω)| = nivel (bisección en log ω)."""
    x = np.logspace(math.log10(omega1), math.log10(omega2), puntos)
    y = np.array([_modulo(h, w) for w in x]) - nivel
    resultado = []
    for k in range(puntos - 1):
        if y[k] == 0 or y[k] * y[k + 1] < 0:
            a, b = math.log10(x[k]), math.log10(x[k + 1])
            fa = y[k]
            for _ in range(200):
                m = (a + b) / 2
                fm = _modulo(h, 10**m) - nivel
                if fa * fm <= 0:
                    b = m
                else:
                    a, fa = m, fm
            resultado.append(10 ** ((a + b) / 2))
    return resultado


# --- Sección 14.9: escalamiento ---


def escalar(elementos, km, kf):
    """Copia de una red escalada: R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf); las ganancias no cambian."""
    nuevos = []
    for e in elementos:
        tipo = e[0][0]
        if tipo == 'R':
            nuevos.append((*e[:3], fr(e[3]) * fr(km)))
        elif tipo == 'L':
            nuevos.append((*e[:3], fr(e[3]) * fr(km) / fr(kf)))
        elif tipo == 'C':
            nuevos.append((*e[:3], fr(e[3]) / (fr(km) * fr(kf))))
        else:
            nuevos.append(e)
    return nuevos


ELEMENTOS_14_79_FIG = [('R50', 'a', '0', 50), ('L1', 'a', '0', '0.04'), ('C1', 'a', '0', '1e-6')]


def problema_14_71():
    """Escalar el tanque del 14.39 (40 mH en serie con 50 Ω, en paralelo con 1 µF) para que L = 1 H y C = 1 F.

    (Km/Kf)·0.04 = 1 y 10⁻⁶/(KmKf) = 1 dan Km² = 25 × 10⁻⁶.
    """
    km = math.sqrt(25e-6)
    kf = km / 25
    return {
        'Km': km,
        'Kf': kf,
        "R' [Ω]": 50 * km,
        "L' [H]": 0.04 * km / kf,
        "C' [F]": 1e-6 / (km * kf),
        "ω0' [rad/s]": math.sqrt(1 / (0.04 * 1e-6) - (50 / 0.04) ** 2) * kf,
        'metodo': "L' = (Km/Kf)L y C' = C/(KmKf), resueltas juntas.",
        'nota': 'El enunciado remite a la figura 14.76, que es un diagrama de Bode sin bobina ni capacitor; se '
        'supone la figura 14.79 (el tanque de 40 mH, 50 Ω y 1 µF), la que tiene una bobina y un capacitor.',
    }


def problema_14_72():
    """Escalar 4 mH y 20 µF hasta 1 H y 2 F: (Km/Kf)·4 × 10⁻³ = 1 y 20 × 10⁻⁶/(KmKf) = 2."""
    producto_k = 20e-6 / 2
    cociente_k = 1 / 4e-3
    km = math.sqrt(producto_k * cociente_k)
    return {'Km': km, 'Kf': producto_k / km, 'metodo': 'KmKf = 10⁻⁵ y Km/Kf = 250.'}


def problema_14_73():
    """Valores originales que, escalados con Km = 800 y Kf = 1000, dan 12 kΩ, 40 µH y 300 nF."""
    km, kf = 800, 1000
    return {
        'R [Ω]': 12e3 / km,
        'L [H]': 40e-6 * kf / km,
        'C [F]': 300e-9 * km * kf,
        'metodo': "Se invierten R' = KmR, L' = (Km/Kf)L y C' = C/(KmKf).",
    }


def problema_14_74():
    """R1 = 3 Ω, R2 = 10 Ω, L = 2 H y C = 0.1 F escalados con Km = 100 y Kf = 10⁶."""
    km, kf = 100, 1e6
    return {
        "R1' [Ω]": 3 * km,
        "R2' [Ω]": 10 * km,
        "L' [H]": 2 * km / kf,
        "C' [F]": 0.1 / (km * kf),
        'metodo': "R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf).",
    }


def problema_14_75():
    """R = 20 Ω, L = 4 H y C = 1 F escalados con Km = 10 y Kf = 10⁵."""
    km, kf = 10, 1e5
    return {
        "R' [Ω]": 20 * km,
        "L' [H]": 4 * km / kf,
        "C' [F]": 1 / (km * kf),
        'metodo': "R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf).",
    }


def problema_14_76():
    """RLC en paralelo con 5 kΩ, 10 mH y 20 µF escalado con Km = 500 y Kf = 10⁵."""
    km, kf = 500, 1e5
    return {
        "R' [Ω]": 5e3 * km,
        "L' [H]": 10e-3 * km / kf,
        "C' [F]": 20e-6 / (km * kf),
        'metodo': "R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf).",
    }


def problema_14_77():
    """RLC en serie con R = 10 Ω, ω0 = 40 rad/s y B = 5 rad/s: L = R/B y C = 1/(ω0²L), escalados de tres maneras."""
    ind = 10 / 5
    c = 1 / (40**2 * ind)
    casos = {'a)': (600, 1), 'b)': (1, 1000), 'c)': (40, 1e5)}
    resultado = {'L [H]': ind, 'C [F]': c}
    for nombre, (km, kf) in casos.items():
        resultado[f"{nombre} L' [H]"] = ind * km / kf
        resultado[f"{nombre} C' [F]"] = c / (km * kf)
    resultado['metodo'] = "L = R/B, C = 1/(ω0²L); L' = (Km/Kf)L, C' = C/(KmKf)."
    return resultado


def problema_14_78():
    """La red del 14.46 (resistores de 1 Ω, 1 H y 1 F) con Km = 1000 y Kf = 10⁴."""
    km, kf = 1000, 1e4
    return {
        "R' [Ω]": km,
        "L' [H]": km / kf,
        "C' [F]": 1 / (km * kf),
        'metodo': "R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf); la respuesta queda igual en ω' = Kfω.",
        'nota': 'Se interpreta «escalar los elementos sensibles a la frecuencia por 10⁴» como Kf = 10⁴ y Km = 1000.',
    }


def elementos_14_79(km=1, kf=1):
    """Elementos de la red del problema 14.79, escalados con Km y Kf."""
    base = [
        ('R5', 'in', 'a', 5),
        ('R4', 'a', 'b', 4),
        ('E1', 'a', 'b', 'c', '0', 3),
        ('C1', 'b', 'c', '0.1'),
        ('L1', 'c', '0', 2),
    ]
    return escalar(base, km, kf)


def problema_14_79():
    """5 Ω en serie; entre a y b, 4 Ω en paralelo con una fuente 3Vo (+ en a); 0.1 F de b a c; 2 H de c a 0 (Vo).

    La fuente fija V(a) − V(b) = 3Vo, así que el resistor de 4 Ω no cambia Zen; con I la corriente de entrada,
    Vo = 2sI y Zen = 5 + 3·2s + 10/s + 2s.
    """
    z = impedancia_entrada(elementos_14_79(), 'in')
    z2 = impedancia_entrada(elementos_14_79(10, 100), 'in')
    return {
        'a) Zen(s) [Ω]': z.latex(),
        'b) Zen(s) [Ω]': z2.latex(),
        'b) ω0 [rad/s]': math.sqrt(1e4 / 0.8),
        'metodo': 'Zen = (8s² + 5s + 10)/s; escalado: R×10, L×0.1, C×10⁻³; ω0 donde Im Zen = 0.',
    }


def elementos_14_80(km=1, kf=1):
    """Elementos de la red del problema 14.80, escalados con Km y Kf."""
    base = [
        ('Vx', 'a', 'm', 0),
        ('C1', 'm', '0', '0.5'),
        ('L1', 'a', 'c', 1),
        ('R1', 'c', '0', 2),
        ('F1', '0', 'c', 'Vx', '0.5'),
    ]
    return escalar(base, km, kf)


def problema_14_80():
    """0.5 F de a a b (Ix hacia abajo); 1 H de a a c; 2 Ω y una fuente 0.5Ix hacia c, de c a b.

    a) Km = 200 y Kf = 10⁴: 400 Ω, 20 mH, 0.25 µF; la fuente 0.5Ix no cambia. b) ZTh del circuito escalado en
    ω = 10⁴ rad/s, que es 200 veces la del original en 1 rad/s.
    """
    z = impedancia_entrada(elementos_14_80(200, 1e4), 'a').en(1e4)
    return {
        "a) R' [Ω]": 400,
        "a) L' [H]": 0.02,
        "a) C' [F]": 0.25e-6,
        'b) ZTh [Ω]': z,
        'metodo': 'Escalamiento de cada elemento; ZTh con una fuente de prueba en a-b.',
    }


def elementos_14_81(kf=1):
    """Elementos de la red del problema 14.81, escalados con Km y Kf."""
    return escalar(
        [('C1', 'a', '0', '1e-3'), ('R1', 'a', 'x', '0.4'), ('L1', 'x', '0', '0.4'), ('Rg', 'a', '0', 1000)], 1, kf
    )


def problema_14_81():
    """C ∥ (R + L) ∥ G con Z(s) = 1000(s + 1)/((s + 1 + j50)(s + 1 − j50)).

    Z = (s + R/L)/(C[s² + s(R/L + G/C) + (1 + GR)/(LC)]); comparando con 1000(s + 1)/(s² + 2s + 2501): C = 1 mF,
    R/L = 1, G/C = 1 y (1 + GR)/(LC) = 2501.
    """
    c = 1e-3
    g = c
    ind = 1 / (2501 * c - g)
    return {
        'a) R [Ω]': ind,
        'a) L [H]': ind,
        'a) C [F]': c,
        'a) G [S]': g,
        "b) L' [H]": ind / 1000,
        "b) C' [F]": c / 1000,
        'metodo': 'Se iguala Z(s) de la red con la dada; b) Kf = 1000 (R y G no cambian).',
    }


def problema_14_82():
    """Pasabajas inversor: 1 Ω a la entrada y 2 Ω ∥ 1 F en la realimentación; se escala con Kf = 200 y C' = 1 µF.

    C' = C/(KmKf) da Km = 1/(200 × 10⁻⁶) = 5000.
    """
    kf = 200
    km = 1 / (1e-6 * kf)
    return {
        'Km': km,
        "Ri' [Ω]": km,
        "Rf' [Ω]": 2 * km,
        "Cf' [F]": 1e-6,
        'metodo': "Kf = 200/1; Km de C' = C/(KmKf).",
        'nota': 'El circuito dibujado tiene su esquina en 1/(RfCf) = 0.5 rad/s, no en 1 rad/s; con Kf = 200 pasa a '
        "100 rad/s. Para alcanzar 200 rad/s se requieren Kf = 400 y Km = 2500 (Ri' = 2.5 kΩ, Rf' = 5 kΩ).",
    }


def problema_14_83():
    """Sallen-Key con 10 kΩ, 20 kΩ, 1 µF (a la salida) y 5 µF (a tierra), escalado con Km = 100 y Kf = 10⁵."""
    km, kf = 100, 1e5
    return {
        "R1' [Ω]": 10e3 * km,
        "R2' [Ω]": 20e3 * km,
        "C1' [F]": 1e-6 / (km * kf),
        "C2' [F]": 5e-6 / (km * kf),
        'metodo': "R' = KmR, C' = C/(KmKf); el amplificador no cambia.",
    }


# --- Sección 14.10: respuesta en frecuencia con PSpice (aquí, Python y ngspice) ---


def red_14_84():
    """La red del problema 14.84, como Red."""
    return Red([('V1', 'in', '0', 1), ('R1', 'in', 'a', 4000), ('C1', 'a', 'o', '1e-6'), ('R2', 'o', '0', 1000)])


def problema_14_84():
    """4 kΩ y 1 µF en serie, salida en 1 kΩ: pasaaltas con H(∞) = 0.2 y esquina en 1/((R1 + R2)C)."""
    h = red_14_84().tension('o')
    return {
        **h_respuesta(h),
        'fc [Hz]': hz(1 / (5000 * 1e-6)),
        'metodo': 'Divisor de tensión en s; barrido de ca en ngspice como comprobación.',
    }


def red_14_85():
    """La red del problema 14.85, como Red."""
    return Red(
        [
            ('I1', '0', 'a', 1),
            ('R1', 'a', '0', 200),
            ('C1', 'a', 'b', '10e-9'),
            ('L1', 'b', '0', '30e-3'),
            ('R2', 'b', '0', 100),
        ]
    )


def problema_14_85():
    """Fuente Is 0→a; 200 Ω de a a 0; 10 nF de a a b; 30 mH y 100 Ω de b a 0 (salida). H = Vo/Is.

    H(0) = 0 y H(∞) = 200 ∥ 100 Ω: un pasaaltas de segundo orden con dos polos reales.
    """
    h = red_14_85().tension('b')
    alta = float(h.num.c[-1])
    (omega_c,) = cruces(h, alta / RAIZ2, 1e2, 1e8)
    bode_h = Bode.de(h)
    return {
        'H(s) [Ω]': h.latex(),
        'forma estándar': bode_h.latex(),
        'esquinas [rad/s]': bode_h.esquinas(),
        'pendientes de la asíntota [dB/década]': bode_h.pendientes(),
        'H(∞) [Ω]': alta,
        'ωc (−3 dB) [rad/s]': omega_c,
        'fase en ω → 0 y en ω → ∞ [°]': bode_h.fases_limite(),
        'metodo': 'Nodal en s y forma estándar de Bode; ωc donde |H| = H(∞)/√2, confirmado con ngspice.',
    }


def red_14_86():
    """La red del problema 14.86, como Red."""
    return Red(
        [
            ('V1', 'in', '0', 100),
            ('R1', 'in', 'a', 1000),
            ('C1', 'a', '0', '0.5e-6'),
            ('R2', 'a', 'b', 1000),
            ('G1', '0', 'b', 'a', '0', '0.1'),
            ('R3', 'b', 'c', 1000),
            ('L1', 'c', '0', '1e-3'),
        ]
    )


FRECUENCIAS_14_86 = [1.0, 100.0, 1e3, 10e3]


def problema_14_86():
    """100∠0° V con 1 kΩ; 0.5 µF de a a 0 (Vo); 1 kΩ de a a b; fuente 0.1Vo hacia b; 1 kΩ y 1 mH de b a 0 (I)."""
    i = red_14_86().corriente('L1')
    return {
        'I(s) [A]': i.latex(),
        'I en 1 Hz, 100 Hz, 1 kHz y 10 kHz [A]': [i.en(rad(f)) for f in FRECUENCIAS_14_86],
        'metodo': 'Nodal en s con la fuente controlada; barrido lineal de 1 Hz a 10 kHz en ngspice.',
        'nota': 'La fuente controlada realimenta positivamente: H(s) tiene un polo en s = +1.019 × 10⁵ s⁻¹, así que '
        'el régimen senoidal no se alcanzaría en la práctica; la respuesta en frecuencia es la formal, la misma '
        'que da un análisis de ca.',
    }


def red_14_87():
    """La red del problema 14.87, como Red."""
    return Red(
        [
            ('V1', 'in', '0', 1),
            ('C1', 'in', 'a', 1),
            ('R1', 'a', '0', 1),
            ('C2', 'a', 'b', 1),
            ('R2', 'b', '0', 1),
            ('C3', 'b', 'c', 1),
            ('R3', 'c', '0', 1),
        ]
    )


def problema_14_87():
    """Escalera de tres secciones con 1 F en serie y 1 Ω a tierra; salida en el último resistor."""
    h = red_14_87().tension('c')
    (omega0,) = cruces(h, 1 / RAIZ2, 1e-2, 1e3)
    return {
        **h_respuesta(h),
        'tipo': 'pasaaltas',
        'ω0 [rad/s]': omega0,
        'f0 [Hz]': hz(omega0),
        'metodo': 'Nodal en s; H(0) = 0 y H(∞) = 1; ω0 donde |H| = 1/√2.',
    }


def red_14_88():
    """La red del problema 14.88, como Red."""
    return Red(
        [
            ('V1', 'in', '0', 1),
            ('R1', 'in', 'm', 1),
            ('L1', 'm', 'a', 2),
            ('C1', 'a', '0', 1),
            ('L2', 'a', '0', 1),
            ('C2', 'a', 'b', 2),
            ('R2', 'b', '0', 1),
        ]
    )


def problema_14_88():
    """1∠0° V; 1 Ω y 2 H en serie hasta a; 1 F y 1 H de a a 0; 2 F de a a b; 1 Ω de b a 0 (Vo)."""
    h = red_14_88().tension('b')
    picos = maximos(h, 1e-3, 1e3)
    return {
        **h_respuesta(h),
        'ω de los máximos [rad/s]': [w for w, _ in picos],
        '|H| en los máximos [dB]': [db(m) for _, m in picos],
        **{k: v for k, v in Bode.de(h).respuesta().items() if k in ('forma estándar', 'esquinas [rad/s]')},
        'metodo': 'Nodal en s; forma estándar de Bode y máximo de |H| buscado numéricamente.',
    }


def red_14_89():
    """La red del problema 14.89, como Red."""
    return Red(
        [
            ('I1', '0', 'a', 1),
            ('R1', 'a', '0', 10),
            ('R2', 'a', 'b', 50),
            ('C1', 'a', 'b', '10e-6'),
            ('R3', 'b', '0', 20),
            ('L1', 'b', '0', '4e-3'),
        ]
    )


FRECUENCIAS_14_89 = [100.0, 200.0, 500.0, 1000.0]


def problema_14_89():
    """1∠0° A hacia a; 10 Ω de a a 0; 50 Ω ∥ 10 µF de a a b; 20 Ω y 4 mH de b a 0 (Vo)."""
    h = red_14_89().tension('b')
    return {
        'Vo(s) [V]': h.latex(),
        '|Vo| en 100, 200, 500 y 1000 Hz [V]': [abs(h.en(rad(f))) for f in FRECUENCIAS_14_89],
        'metodo': 'Nodal en s; |Vo| crece con f en todo el intervalo.',
    }


def red_14_90():
    """La red del problema 14.90, como Red."""
    return Red([('V1', 'in', '0', 1), ('R1', 'in', 'o', 100), ('L1', 'o', '0', '2e-3'), ('R2', 'o', '0', 100)])


def problema_14_90():
    """R1 = 100 Ω en serie; L = 2 mH y R2 = 100 Ω en paralelo a la salida (figura 14.40)."""
    h = red_14_90().tension('o')
    omega_c = 100 * 100 / (200 * 2e-3)
    return {
        **h_respuesta(h),
        'fc [Hz]': hz(omega_c),
        '|H| en 1 Hz, 1 kHz y 100 kHz': [abs(h.en(rad(f))) for f in (1.0, 1e3, 1e5)],
        'metodo': 'Pasaaltas: H = (R2/(R1 + R2))·s/(s + ωc), ωc = R1R2/((R1 + R2)L) = 25 krad/s.',
    }


def red_14_91():
    """La red del problema 14.91, como Red."""
    return Red([('I1', '0', 'a', 1), ('L1', 'a', 'x', '0.04'), ('R1', 'x', '0', 50), ('C1', 'a', '0', '1e-6')])


def problema_14_91():
    """Tanque del 14.39: la tensión del capacitor por unidad de Io es Z(jω) = (R + jωL)/(1 − ω²LC + jωRC)."""
    h = red_14_91().tension('a')
    (omega_max, maximo), *_ = maximos(h, 1e2, 1e6)
    omega0 = problema_14_39()['ω0 [rad/s]']
    return {
        'V/Io(s) [Ω]': h.latex(),
        'ω de fase nula [rad/s]': omega0,
        'ω del máximo de |V| [rad/s]': omega_max,
        'f del máximo [Hz]': hz(omega_max),
        '|V/Io| máximo [Ω]': maximo,
        'metodo': 'Z de entrada del tanque; barrido de ca en ngspice.',
        'nota': 'Con Q ≈ 4 las dos «resonancias» difieren: fase nula en 4841 rad/s y máximo de |V| a mayor '
        'frecuencia.',
    }


def problema_14_92():
    """La red del 14.46: H = Vo/I = 0.5s/(s + 1)², con máximo 0.25 en ω = 1 rad/s.

    |H| = 0.5ω/(1 + ω²) = 0.25/√2 en ω = √2 ∓ 1.
    """
    h = red_14_46().tension('b')
    (omega_max, maximo), *_ = maximos(h, 1e-3, 1e3)
    omega1, omega2 = cruces(h, maximo / RAIZ2, 1e-3, 1e3)
    return {
        'ω del máximo [rad/s]': omega_max,
        '|H| máximo [Ω]': maximo,
        'ω1 [rad/s]': omega1,
        'ω2 [rad/s]': omega2,
        'metodo': 'Nodal en s; máximo y media potencia de |H|, confirmados con ngspice.',
    }


# --- Sección 14.12: aplicaciones ---


def red_14_93(r=1, c=1):
    """La red del problema 14.93, como Red."""
    return Red(
        [('V1', 'in', '0', 1), ('R1', 'in', 'x', r), ('C1', 'x', '0', c), ('C2', 'in', 'y', c), ('R2', 'y', '0', r)]
    )


def problema_14_93():
    """Puente: R arriba y C abajo en una rama, C arriba y R abajo en la otra; Vo entre los dos puntos medios.

    V(x) = Vs/(1 + sRC) y V(y) = Vs·sRC/(1 + sRC).
    """
    return {
        'H(s)': r'$\frac{1 - sRC}{1 + sRC}$',
        '|H|': 1.0,
        'metodo': 'Dos divisores; |H| = 1 a toda frecuencia y la fase es −2·arctan(ωRC): un desfasador.',
    }


def problema_14_94():
    """Pasaaltas RC con 10 pF, 30 pF, 1.8 kΩ y 3.3 kΩ disponibles: el menor RC posible.

    El menor R es 1.8 k ∥ 3.3 k y el menor C, 10 pF en serie con 30 pF.
    """
    r = 1.8e3 * 3.3e3 / 5.1e3
    c = 10e-12 * 30e-12 / 40e-12
    return {
        'R [Ω]': r,
        'C [F]': c,
        'fc [Hz]': hz(1 / (r * c)),
        'metodo': 'fc = 1/(2πRC) es máxima con el menor RC: resistores en paralelo y capacitores en serie.',
        'nota': 'Si sólo se puede usar un elemento de cada tipo, 1.8 kΩ y 10 pF dan 8.842 MHz.',
    }


def problema_14_95():
    """Antena en serie: capacitor de 40 a 360 pF, bobina de 240 µH con 12 Ω."""
    ind, r = 240e-6, 12
    extremos = [1 / math.sqrt(ind * c) for c in (360e-12, 40e-12)]
    return {
        'a) f mínima y máxima [Hz]': [hz(w) for w in extremos],
        'b) Q en cada extremo': [w * ind / r for w in extremos],
        'metodo': 'f0 = 1/(2π√(LC)) con cada extremo de C; Q = ω0L/R.',
    }


def h_14_96(s, ri, c1, ind, c2, rl):
    """H(s) del separador pasabajas del problema 14.96."""
    den = s**3 * ri * rl * ind * c1 * c2 + s**2 * ind * (rl * c2 + ri * c1) + s * (ind + ri * rl * (c1 + c2)) + ri + rl
    return rl / den


def problema_14_96():
    """Ri en serie; C1 a tierra; L en serie; C2 y RL a tierra (salida)."""
    return {
        'H(ω)': r'$\frac{R_L}{(R_i + R_L) - \omega^{2}L(R_LC_2 + R_iC_1)'
        r' + j\omega\left[L + R_iR_L(C_1 + C_2) - \omega^{2}R_iR_LLC_1C_2\right]}$',
        'metodo': 'Nodal en los dos nodos: Va = Vo(1 + sL/RL + s²LC2) y (Vi − Va)/Ri = sC1Va + Vo(1/RL + sC2).',
    }


def h_14_97(s, ri, c1, ind, c2, rl):
    """H(s) del separador pasaaltas del problema 14.97."""
    den = s**3 * ind * c1 * c2 * (ri + rl) + s**2 * (ind * (c1 + c2) + ri * rl * c1 * c2) + s * (ri * c1 + rl * c2) + 1
    return s**3 * ind * c1 * c2 * rl / den


def problema_14_97():
    """Ri y C1 en serie; L a tierra; C2 en serie; RL a tierra (salida)."""
    return {
        'H(s)': r'$\frac{s^{3}LC_1C_2R_L}{s^{3}LC_1C_2(R_i + R_L)'
        r' + s^{2}\left[L(C_1 + C_2) + R_iR_LC_1C_2\right] + s(R_iC_1 + R_LC_2) + 1}$',
        'metodo': 'Nodal en los dos nodos, con s = jω; H(0) = 0 y H(∞) = RL/(Ri + RL).',
    }


# --- Problemas de mayor extensión ---


def problema_14_98():
    """Curva resonante con media potencia en 432 y 454 Hz y Q = 20: f0 = Q·B."""
    return {
        'f0 [Hz]': 20 * (454 - 432),
        'metodo': 'B = f2 − f1 = 22 Hz y f0 = QB.',
        'nota': 'Los datos no son del todo coherentes: √(432·454) = 442.9 Hz daría Q = 20.13.',
    }


def problema_14_99():
    """Circuito en serie con R = 100 Ω, XC = 5 kΩ y XL = 300 Ω a 2 MHz."""
    f = 2e6
    ind = 300 / rad(f)
    f0 = f * math.sqrt(5000 / 300)
    return {
        'f0 [Hz]': f0,
        'B [rad/s]': 100 / ind,
        'B [Hz]': hz(100 / ind),
        'metodo': 'XL ∝ f y XC ∝ 1/f: f0 = f·√(XC/XL); L = XL/ω y B = R/L.',
    }


def problema_14_100():
    """Pasabajas RC con esquina en 20 kHz y C = 0.5 µF: R = 1/(ωcC)."""
    return {'R [Ω]': 1 / (rad(20e3) * 0.5e-6), 'metodo': 'ωc = 1/RC.'}


def problema_14_101():
    """Pasaaltas RC con corte en 15 Hz y C = 10 µF: R = 1/(ωcC)."""
    return {'R [Ω]': 1 / (rad(15) * 10e-6), 'metodo': 'ωc = 1/RC.'}


def red_14_102(rs, rl):
    """La red del problema 14.102, como Red."""
    elementos = [('V1', 'in', '0', 1), ('Rs', 'in', 'a', rs), ('R1', 'a', 'o', 4000), ('C1', 'o', '0', '40e-9')]
    if rl is not None:
        elementos.append(('RL', 'o', '0', rl))
    return Red(elementos)


def problema_14_102():
    """Fuente con Rs; R = 4 kΩ en serie; C = 40 nF y RL a la salida. a) Rs = 0 y RL infinita; b) 1 kΩ y 5 kΩ.

    La C ve el Thevenin (Rs + R) ∥ RL: fc = 1/(2πC·(Rs + R) ∥ RL).
    """
    c = 40e-9
    rb = 5e3 * 5e3 / 10e3
    return {
        'a) fc [Hz]': hz(1 / (4e3 * c)),
        'b) fc [Hz]': hz(1 / (rb * c)),
        'metodo': 'Pasabajas de primer orden: ωc = 1/(RTh·C).',
        'nota': 'En b) la ganancia de cd baja a RL/(Rs + R + RL) = 0.5.',
    }


def h_14_103(s, r1, r2, c):
    """H(s) del compensador de adelanto del problema 14.103."""
    return r2 * (1 + s * r1 * c) / (r1 + r2 + s * r1 * r2 * c)


def problema_14_103():
    """R1 ∥ C en serie y R2 a la salida."""
    return {
        'H(s)': r'$\frac{R_2(1 + sR_1C)}{R_1 + R_2 + sR_1R_2C}$',
        'metodo': 'Divisor de tensión con Z = R1/(1 + sR1C) contra R2.',
        'nota': 'Cero en 1/(R1C) y polo en (R1 + R2)/(R1R2C), más alto: adelanta la fase.',
    }


def red_14_104():
    """La red del problema 14.104, como Red."""
    return Red(
        [
            ('V1', 'in', '0', 1),
            ('R1', 'in', 'm', 40),
            ('L1', 'm', 'n', '1.24e-3'),
            ('C1', 'n', 'a', '0.2e-6'),
            ('C2', 'a', '0', '2e-6'),
            ('R2', 'a', 'q', 4),
            ('L2', 'q', '0', '0.124e-3'),
        ]
    )


def problema_14_104():
    """Doble sintonía: 40 Ω, 1.24 mH y 0.2 µF en serie; a la salida, 2 µF en paralelo con (4 Ω + 0.124 mH)."""
    h = red_14_104().tension('a')
    picos = maximos(h, 1e3, 1e6)
    global_max = max(m for _, m in picos)
    banda = cruces(h, global_max / RAIZ2, 1e3, 1e6)
    return {
        'Vo(s) [V]': h.latex(),
        'ω de los máximos [rad/s]': [w for w, _ in picos],
        '|Vo| en los máximos [V]': [m for _, m in picos],
        'ω de media potencia [rad/s]': banda,
        'metodo': 'Nodal en s; máximos y cruces de |Vo| buscados numéricamente y confirmados con ngspice.',
        'nota': 'Las dos ramas sintonizan en 1/√(LC) = 63.5 krad/s (10.1 kHz).',
    }

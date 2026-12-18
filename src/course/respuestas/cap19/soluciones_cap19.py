"""Soluciones de los problemas de fin de capítulo del capítulo 19, «Redes de dos puertos».

Cada función problema_19_N() resuelve un problema y devuelve un dict con las magnitudes pedidas, más 'metodo' y, si
corresponde, 'nota'. Las corrientes de los puertos entran a la red por el borne + de cada puerto, como en el libro.

Los cálculos se hacen sin álgebra simbólica, con piezas propias:

- Circuito: el análisis nodal modificado de un circuito lineal en un punto s (s = jω para un fasor, s = 0 en cd, o
  un s cualquiera para comprobar una función de s). Elementos: impedancias y admitancias, fuentes independientes,
  las cuatro fuentes controladas, bobinas acopladas, el transformador ideal y el amplificador operacional ideal. Los
  dos puertos agregan sus corrientes I1 e I2 como incógnitas.
- Los parámetros se calculan como los define el libro: se fijan las dos variables independientes del conjunto (para
  z11 y z21, I1 = 1 A con el puerto 2 abierto, I2 = 0) y se resuelve el circuito.
- Red: una red de dos puertos guardada como dos soluciones independientes de sus variables (V1, I1, V2, I2). De ahí
  se obtiene cualquiera de los seis conjuntos (z, y, h, g, T, t), o el aviso de que no existe; las conexiones serie,
  paralelo, cascada, serie-paralelo y paralelo-serie; y la red cargada (fuente con impedancia y carga).
- Racional: cociente de polinomios en s (numpy.poly1d), para las respuestas en función de s, con su texto KaTeX.
"""

import cmath
import math

import numpy as np

TITULO = 'Redes de dos puertos'
ARCHIVO = 'cap19-redes-de-dos-puertos'
SECCIONES = {
    '19.2': range(1, 17),
    '19.3': range(17, 30),
    '19.4': range(30, 43),
    '19.5': range(43, 52),
    '19.6': range(52, 65),
    '19.7': range(65, 76),
    '19.8': range(76, 88),
    '19.9': range(88, 99),
    'Mayor extensión': range(99, 100),
}
PROBLEMAS = range(1, 100)


def ang(modulo, grados):
    """Fasor en forma exponencial a partir del módulo y el ángulo en grados."""
    return cmath.rect(modulo, math.radians(grados))


def numero(x):
    """Un valor limpio para la página: float si es real, complex si no; anula las partes del orden del redondeo."""
    x = complex(x)
    escala = abs(x)
    re = 0.0 if abs(x.real) <= 1e-11 * escala else x.real
    im = 0.0 if abs(x.imag) <= 1e-11 * escala else x.imag
    return complex(re, im) if im else float(re)


# --- Números y polinomios en texto KaTeX ---


def _numero_tex(x):
    """Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def _potencia(variable, k):
    """«s», «s^{2}»; vacío si k = 0."""
    if k == 0:
        return ''
    return variable if k == 1 else f'{variable}^{{{k}}}'


def poli_tex(coeficientes, variable='s'):
    """Texto de un polinomio de coeficientes en potencias decrecientes: [1, 4, 13] → «s^{2} + 4s + 13»."""
    grado = len(coeficientes) - 1
    mayor = max((abs(c) for c in coeficientes), default=0.0)
    texto = ''
    for k, c in enumerate(coeficientes):
        c = float(c)
        if c == 0 or abs(c) <= 1e-10 * mayor:
            continue
        factor = _potencia(variable, grado - k)
        modulo = _numero_tex(abs(c))
        cuerpo = modulo if not factor else ('' if modulo == '1' else modulo) + factor
        if not texto:
            texto = f'-{cuerpo}' if c < 0 else cuerpo
        else:
            texto += f' {"-" if c < 0 else "+"} {cuerpo}'
    return texto or '0'


# --- Cocientes de polinomios en s ---


def _poli(coeficientes):
    """numpy.poly1d real, sin ceros a la izquierda del orden del redondeo."""
    c = np.real_if_close(np.atleast_1d(np.asarray(coeficientes, dtype=complex)), tol=1e6).astype(float)
    mayor = np.max(np.abs(c)) if c.size else 0.0
    while c.size > 1 and abs(c[0]) <= 1e-12 * mayor:
        c = c[1:]
    return np.poly1d(c)


class Racional:
    """Cociente N(s)/D(s) de polinomios reales, con el denominador mónico y sin factores comunes."""

    def __init__(self, num, den=(1.0,)):
        """Guarda el cociente, cancela las raíces comunes y deja mónico el denominador."""
        num, den = _poli(num), _poli(den)
        if not np.any(den.coeffs):
            raise ZeroDivisionError('denominador nulo')
        if np.any(num.coeffs) and num.order > 0 and den.order > 0:
            num, den = self._cancelar(num, den)
        k = den.coeffs[0]
        self.num = _poli(num.coeffs / k)
        self.den = _poli(den.coeffs / k)

    @staticmethod
    def _cancelar(num, den):
        """Divide numerador y denominador por su máximo común divisor (algoritmo de Euclides con tolerancia)."""
        a = _poli(num.coeffs / np.max(np.abs(num.coeffs)))
        b = _poli(den.coeffs / np.max(np.abs(den.coeffs)))
        if a.order < b.order:
            a, b = b, a
        while b.order > 0:
            _, resto = np.polydiv(a.coeffs, b.coeffs)
            if np.max(np.abs(resto)) <= 1e-9 * np.max(np.abs(a.coeffs)):
                mcd = _poli(b.coeffs / b.coeffs[0])
                num = _poli(np.polydiv(num.coeffs, mcd.coeffs)[0])
                den = _poli(np.polydiv(den.coeffs, mcd.coeffs)[0])
                return num, den
            a, b = b, _poli(resto / np.max(np.abs(resto)))
        return num, den

    @staticmethod
    def de(x):
        """Convierte un número en Racional constante."""
        return x if isinstance(x, Racional) else Racional([x])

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
        """Valor en un punto s."""
        return self.num(s) / self.den(s)

    def tex(self):
        """Texto KaTeX entre signos de dólar."""
        if self.den.order == 0:
            return f'${poli_tex(self.num.coeffs)}$'
        return rf'$\frac{{{poli_tex(self.num.coeffs)}}}{{{poli_tex(self.den.coeffs)}}}$'


S = Racional([1.0, 0.0])  # la variable s


def inv2(m):
    """Inversa de una matriz de 2 × 2 de Racional (o de números)."""
    delta = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return [[m[1][1] / delta, -m[0][1] / delta], [-m[1][0] / delta, m[0][0] / delta]]


def mul2(a, b):
    """Producto de dos matrices de 2 × 2 de Racional (o de números)."""
    return [[a[i][0] * b[0][j] + a[i][1] * b[1][j] for j in range(2)] for i in range(2)]


def serie_s(z):
    """Matriz de transmisión de una impedancia en serie."""
    return [[Racional([1.0]), Racional.de(z)], [Racional([0.0]), Racional([1.0])]]


def derivacion_s(y):
    """Matriz de transmisión de una admitancia en derivación."""
    return [[Racional([1.0]), Racional([0.0])], [Racional.de(y), Racional([1.0])]]


def cascada_s(*bloques):
    """Producto de matrices de transmisión en s."""
    total = bloques[0]
    for b in bloques[1:]:
        total = mul2(total, b)
    return total


# --- Análisis nodal modificado ---


def _suma(*expresiones):
    """Suma de expresiones lineales {variable: coeficiente}."""
    total = {}
    for e in expresiones:
        for var, c in e.items():
            total[var] = total.get(var, 0) + c
    return total


def _escala(expresion, k):
    """Una expresión lineal multiplicada por k."""
    return {var: k * c for var, c in expresion.items()}


def dif(a, b):
    """La expresión Va − Vb (el nodo '0' es la referencia)."""
    e = {}
    if a != '0':
        e[('v', a)] = 1
    if b != '0':
        e[('v', b)] = e.get(('v', b), 0) - 1
    return e


def corriente(nombre):
    """La expresión de una corriente auxiliar."""
    return {('i', nombre): 1}


class NoExisteError(ValueError):
    """El conjunto de parámetros pedido no existe para esta red."""


class Circuito:
    """Circuito lineal en un punto s, resuelto por análisis nodal modificado.

    Las fuentes de tipo tensión, los inductores, los transformadores y los amplificadores operacionales agregan su
    corriente como incógnita (de su primer borne al segundo, por dentro del elemento). Las fuentes de corriente se
    dan con el nodo del que sale la corriente y el nodo al que entra, como la flecha de la figura.
    """

    def __init__(self, s=0j):
        """Circuito vacío evaluado en s."""
        self.s = complex(s)
        self.kcl = {}
        self.inyectada = {}
        self.filas = []
        self.aux = []
        self.p1 = self.p2 = None

    def _nodo(self, n):
        if n != '0' and n not in self.kcl:
            self.kcl[n] = {}
            self.inyectada[n] = 0j

    def _sale(self, nodo, expresion):
        """Suma la expresión a las corrientes que salen del nodo."""
        if nodo == '0':
            return
        self._nodo(nodo)
        self.kcl[nodo] = _suma(self.kcl[nodo], expresion)

    def adm(self, a, b, y):
        """Admitancia y entre a y b."""
        self._nodo(a)
        self._nodo(b)
        self._sale(a, _escala(dif(a, b), y))
        self._sale(b, _escala(dif(a, b), -y))

    def imp(self, a, b, z):
        """Impedancia z (no nula) entre a y b."""
        self.adm(a, b, 1 / complex(z))

    def r(self, a, b, valor):
        """Resistor."""
        self.imp(a, b, valor)

    def c(self, a, b, valor):
        """Capacitor de valor en F (admitancia sC)."""
        self.adm(a, b, self.s * valor)

    def _rama(self, nombre, a, b, ecuacion, rhs=0):
        """Elemento con corriente incógnita nombre, de a a b por dentro, y su ecuación."""
        self._nodo(a)
        self._nodo(b)
        self.aux.append(nombre)
        self._sale(a, corriente(nombre))
        self._sale(b, _escala(corriente(nombre), -1))
        self.filas.append((ecuacion, rhs))

    def inductor(self, nombre, a, b, valor):
        """Inductor de valor en H (Va − Vb = sL·i, válido también en cd)."""
        self._rama(nombre, a, b, _suma(dif(a, b), _escala(corriente(nombre), -self.s * valor)))

    def sensor(self, nombre, a, b):
        """Cortocircuito que mide la corriente de a a b."""
        self._rama(nombre, a, b, dif(a, b))

    def fuente_v(self, nombre, a, b, valor):
        """Fuente de tensión independiente: Va − Vb = valor."""
        self._rama(nombre, a, b, dif(a, b), valor)

    def fuente_i(self, de, a, valor):
        """Fuente de corriente independiente que lleva valor del nodo de al nodo a (la flecha apunta a a)."""
        for n, signo in ((a, 1), (de, -1)):
            if n != '0':
                self._nodo(n)
                self.inyectada[n] += signo * valor

    def vcvs(self, nombre, a, b, ca, cb, k):
        """Fuente de tensión controlada por tensión: Va − Vb = k·(Vca − Vcb)."""
        self._rama(nombre, a, b, _suma(dif(a, b), _escala(dif(ca, cb), -k)))

    def ccvs(self, nombre, a, b, control, k):
        """Fuente de tensión controlada por corriente: Va − Vb = k·i(control)."""
        self._rama(nombre, a, b, _suma(dif(a, b), _escala(corriente(control), -k)))

    def vccs(self, de, a, ca, cb, g):
        """Fuente de corriente g·(Vca − Vcb) del nodo de al nodo a."""
        self._nodo(de)
        self._nodo(a)
        self._sale(a, _escala(dif(ca, cb), -g))
        self._sale(de, _escala(dif(ca, cb), g))

    def cccs(self, de, a, control, k):
        """Fuente de corriente k·i(control) del nodo de al nodo a."""
        self._nodo(de)
        self._nodo(a)
        self._sale(a, _escala(corriente(control), -k))
        self._sale(de, _escala(corriente(control), k))

    def acopladas(self, nombre, a1, b1, a2, b2, z1, z2, zm):
        """Bobinas acopladas con puntos en a1 y a2: V1 = z1·i1 + zm·i2, V2 = zm·i1 + z2·i2 (impedancias)."""
        i1, i2 = nombre + '1', nombre + '2'
        self._rama(i1, a1, b1, {})
        self._rama(i2, a2, b2, {})
        self.filas[-2] = (_suma(dif(a1, b1), _escala(corriente(i1), -z1), _escala(corriente(i2), -zm)), 0)
        self.filas[-1] = (_suma(dif(a2, b2), _escala(corriente(i1), -zm), _escala(corriente(i2), -z2)), 0)

    def trafo(self, nombre, p1, p2, s1, s2, n):
        """Transformador ideal 1:n con puntos en p1 y s1: Vs = n·Vp e Ip = −n·Is (corrientes que entran al punto)."""
        ip, is_ = nombre + 'p', nombre + 's'
        self._rama(ip, p1, p2, {})
        self._rama(is_, s1, s2, {})
        self.filas[-2] = (_suma(dif(s1, s2), _escala(dif(p1, p2), -n)), 0)
        self.filas[-1] = (_suma(corriente(ip), _escala(corriente(is_), n)), 0)

    def opamp(self, nombre, mas, menos, salida):
        """Amplificador operacional ideal: V+ = V−, sin corriente de entrada; la salida da la corriente necesaria."""
        self._nodo(salida)
        self.aux.append(nombre)
        self._sale(salida, corriente(nombre))
        self.filas.append((dif(mas, menos), 0))

    def puertos(self, p1, p2):
        """Declara los puertos (borne +, borne −); I1 e I2 entran por el borne +."""
        self.p1, self.p2 = p1, p2
        for nombre, (a, b) in (('I1', p1), ('I2', p2)):
            self._nodo(a)
            self._nodo(b)
            self.aux.append(nombre)
            self._sale(a, _escala(corriente(nombre), -1))
            self._sale(b, corriente(nombre))
        return self

    def variable(self, nombre):
        """Expresión de V1, I1, V2 o I2 (con '-' delante, la opuesta)."""
        signo = -1 if nombre.startswith('-') else 1
        nombre = nombre.lstrip('-')
        e = dif(*(self.p1 if nombre == 'V1' else self.p2)) if nombre[0] == 'V' else corriente(nombre)
        return _escala(e, signo)

    def resolver(self, extra=()):
        """Resuelve con las ecuaciones extra [(expresión, valor)]; devuelve {('v', nodo) o ('i', nombre): valor}."""
        nodos = sorted(self.kcl)
        variables = [('v', n) for n in nodos] + [('i', a) for a in self.aux]
        indice = {v: k for k, v in enumerate(variables)}
        filas = [(self.kcl[n], self.inyectada[n]) for n in nodos] + self.filas + list(extra)
        a = np.zeros((len(filas), len(variables)), dtype=complex)
        b = np.zeros(len(filas), dtype=complex)
        for k, (expresion, valor) in enumerate(filas):
            for var, c in expresion.items():
                a[k, indice[var]] += c
            b[k] = valor
        if a.shape[0] != a.shape[1] or np.linalg.cond(a) > 1e13:
            raise NoExisteError('el circuito no tiene solución única con esas condiciones')
        x = np.linalg.solve(a, b)
        return {v: x[indice[v]] for v in variables}

    def valor(self, solucion, expresion):
        """Valor de una expresión lineal en una solución."""
        return sum(c * solucion[var] for var, c in expresion.items())

    def v(self, solucion, a, b='0'):
        """Tensión Va − Vb de una solución."""
        return self.valor(solucion, dif(a, b))


# --- Redes de dos puertos ---

VARIABLES = {
    'z': (('I1', 'I2'), ('V1', 'V2')),
    'y': (('V1', 'V2'), ('I1', 'I2')),
    'h': (('I1', 'V2'), ('V1', 'I2')),
    'g': (('V1', 'I2'), ('I1', 'V2')),
    'T': (('V2', '-I2'), ('V1', 'I1')),
    't': (('V1', '-I1'), ('V2', 'I2')),
}
FILA = {'V1': 0, 'I1': 1, 'V2': 2, 'I2': 3}
NOMBRES = {
    'z': ('z11', 'z12', 'z21', 'z22'),
    'y': ('y11', 'y12', 'y21', 'y22'),
    'h': ('h11', 'h12', 'h21', 'h22'),
    'g': ('g11', 'g12', 'g21', 'g22'),
    'T': ('A', 'B', 'C', 'D'),
    't': ('a', 'b', 'c', 'd'),
}
UNIDADES = {
    'z': ('Ω', 'Ω', 'Ω', 'Ω'),
    'y': ('S', 'S', 'S', 'S'),
    'h': ('Ω', '', '', 'S'),
    'g': ('S', '', '', 'Ω'),
    'T': ('', 'Ω', 'S', ''),
    't': ('', 'Ω', 'S', ''),
}


def _fila(nombre):
    """Fila de W y signo de una variable de puerto ('-I2' → fila de I2, signo −1)."""
    return FILA[nombre.lstrip('-')], (-1 if nombre.startswith('-') else 1)


class Red:
    """Red de dos puertos: W, de 4 × 2, cuyas columnas son dos soluciones independientes de (V1, I1, V2, I2)."""

    def __init__(self, w):
        """Guarda una base ortonormal del espacio de soluciones."""
        q, _ = np.linalg.qr(np.asarray(w, dtype=complex))
        self.w = q

    @classmethod
    def de(cls, tipo, m):
        """Red a partir de un conjunto de parámetros: las variables dependientes son m por las independientes."""
        independientes, dependientes = VARIABLES[tipo]
        m = np.asarray(m, dtype=complex)
        w = np.zeros((4, 2), dtype=complex)
        for j in range(2):
            for k, nombre in enumerate(independientes):
                f, signo = _fila(nombre)
                w[f, j] = signo * (1.0 if k == j else 0.0)
            for k, nombre in enumerate(dependientes):
                f, signo = _fila(nombre)
                w[f, j] = signo * m[k, j]
        return cls(w)

    @classmethod
    def de_circuito(cls, circuito):
        """Red de un Circuito con puertos: se excita según la definición del primer conjunto que existe."""
        for tipo in ('z', 'y', 'h', 'g', 'T', 't'):
            try:
                return cls.de(tipo, parametros_circuito(circuito, tipo))
            except NoExisteError:
                continue
        raise NoExisteError('la red no tiene ningún conjunto de parámetros')

    def _filas(self, nombres):
        return np.array([signo * self.w[f] for f, signo in map(_fila, nombres)])

    def existe(self, tipo):
        """Si el conjunto existe: las dos variables independientes deben poder fijarse a voluntad.

        Se mide el seno del ángulo entre las dos filas de W de esas variables, que no depende de su escala.
        """
        u = self._filas(VARIABLES[tipo][0])
        normas = np.linalg.norm(u, axis=1)
        if np.any(normas <= 1e-12):
            return False
        return abs(np.linalg.det(u)) > 1e-9 * normas[0] * normas[1]

    def param(self, tipo):
        """Matriz de 2 × 2 del conjunto pedido ('z', 'y', 'h', 'g', 'T' o 't')."""
        if not self.existe(tipo):
            raise NoExisteError(f'los parámetros {tipo} no existen para esta red')
        independientes, dependientes = VARIABLES[tipo]
        return self._filas(dependientes) @ np.linalg.inv(self._filas(independientes))

    def extremos(self, puerto1, puerto2):
        """Variables (V1, I1, V2, I2) con una condición lineal en cada puerto: (a, b, r) significa a·V + b·I = r."""
        a1, b1, r1 = puerto1
        a2, b2, r2 = puerto2
        condiciones = np.array([[a1, b1, 0, 0], [0, 0, a2, b2]], dtype=complex)
        x = self.w @ np.linalg.solve(condiciones @ self.w, np.array([r1, r2], dtype=complex))
        return dict(zip(('V1', 'I1', 'V2', 'I2'), x, strict=True))

    def cargada(self, vs=1.0, zs=0.0, zl=None):
        """Fuente vs con zs en serie en el puerto 1 y carga zl en el puerto 2 (None: abierto)."""
        return self.extremos((1, zs, vs), (0, 1, 0) if zl is None else (1, zl, 0))

    def zent(self, zl=None):
        """Impedancia de entrada con la carga zl en el puerto 2."""
        x = self.cargada(1.0, 0.0, zl)
        return x['V1'] / x['I1']

    def thevenin2(self, vs=1.0, zs=0.0):
        """Equivalente de Thevenin en el puerto 2 con la fuente vs y zs en el puerto 1: (VTh, ZTh)."""
        vth = self.cargada(vs, zs, None)['V2']
        zth = self.extremos((1, zs, 0), (0, 1, 1))['V2']
        return vth, zth

    def reciproca(self):
        """Si la red es recíproca (z12 = z21, o el criterio equivalente del conjunto que exista)."""
        for tipo, (i, j, signo) in (('z', (0, 1, 1)), ('y', (0, 1, 1)), ('h', (0, 1, -1)), ('g', (0, 1, -1))):
            if self.existe(tipo):
                m = self.param(tipo)
                return abs(m[i, j] - signo * m[j, i]) <= 1e-9 * max(1.0, np.max(np.abs(m)))
        m = self.param('T')
        return abs(np.linalg.det(m) - 1) <= 1e-9


def parametros_circuito(circuito, tipo):
    """Parámetros por definición: se fija una variable independiente en 1 y la otra en 0, y se resuelve dos veces."""
    independientes, dependientes = VARIABLES[tipo]
    m = np.zeros((2, 2), dtype=complex)
    for j in range(2):
        extra = [(circuito.variable(nombre), 1.0 if k == j else 0.0) for k, nombre in enumerate(independientes)]
        solucion = circuito.resolver(extra)
        for k, nombre in enumerate(dependientes):
            m[k, j] = circuito.valor(solucion, circuito.variable(nombre))
    return m


def serie(*redes):
    """Conexión en serie: se suman los parámetros z."""
    return Red.de('z', sum(r.param('z') for r in redes))


def paralelo(*redes):
    """Conexión en paralelo: se suman los parámetros y."""
    return Red.de('y', sum(r.param('y') for r in redes))


def serie_paralelo(*redes):
    """Entradas en serie y salidas en paralelo: se suman los parámetros h."""
    return Red.de('h', sum(r.param('h') for r in redes))


def paralelo_serie(*redes):
    """Entradas en paralelo y salidas en serie: se suman los parámetros g."""
    return Red.de('g', sum(r.param('g') for r in redes))


def cascada(*redes):
    """Conexión en cascada: se multiplican las matrices de transmisión."""
    total = np.eye(2, dtype=complex)
    for r in redes:
        total = total @ r.param('T')
    return Red.de('T', total)


def matriz(tipo, m, prefijo='', sufijo=''):
    """Las cuatro entradas de un conjunto como claves del resultado: {'z11 [Ω]': …}."""
    racional = isinstance(m[0][0], Racional)
    if not racional:
        m = np.asarray(m, dtype=complex)
        m = np.where(np.abs(m) <= 1e-10 * np.max(np.abs(m)), 0, m)
    salida = {}
    for k, (nombre, unidad) in enumerate(zip(NOMBRES[tipo], UNIDADES[tipo], strict=True)):
        valor = m[k // 2][k % 2]
        valor = valor.tex() if racional else numero(valor)
        clave = f'{prefijo}{nombre}{sufijo}'
        salida[f'{clave} [{unidad}]' if unidad else clave] = valor
    return salida


def coseno(fasor, omega, variable='t'):
    """Texto KaTeX de A·cos(ωt + φ) para un fasor de pico."""
    fase = math.degrees(cmath.phase(fasor))
    signo = '-' if fase < 0 else '+'
    return rf'${_numero_tex(abs(fasor))}\cos({_numero_tex(omega)}{variable} {signo} {_numero_tex(abs(fase))}^\circ)$'


def _g4(x):
    """Número real con 4 cifras significativas y el signo menos tipográfico, para los textos."""
    return f'{numero(x):.4g}'.replace('-', '−')


def red_de(circuito):
    """Red de un Circuito con puertos (forma abreviada)."""
    return Red.de_circuito(circuito)


def _reciproca(red, tipo='z'):
    """Texto corto sobre la reciprocidad, con el criterio del conjunto."""
    criterio = {
        'z': 'z12 = z21',
        'y': 'y12 = y21',
        'h': 'h12 = −h21',
        'g': 'g12 = −g21',
        'T': 'AD − BC = 1',
        't': 'ad − bc = 1',
    }[tipo]
    return f'recíproca ({criterio})' if red.reciproca() else f'no recíproca ({criterio} no se cumple)'


# --- Sección 19.2: parámetros de impedancia ---


def circuito_19_1(s=0j):
    """1 Ω de 1 a a, 6 Ω de a a 0, 4 Ω de a a 2 y 2 Ω de 2 a 0."""
    c = Circuito(s)
    c.r('1', 'a', 1)
    c.r('a', '0', 6)
    c.r('a', '2', 4)
    c.r('2', '0', 2)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_1():
    """Una T de 1 Ω y 6 Ω seguida de 4 Ω en serie y 2 Ω en derivación en la salida.

    Con el puerto 2 abierto, z11 = 1 + 6 ∥ 6 = 4 Ω y la tensión de salida es la mitad de la de a.
    """
    red = red_de(circuito_19_1())
    return {
        **matriz('z', red.param('z')),
        'metodo': f'Análisis nodal con un puerto abierto y 1 A en el otro; red {_reciproca(red)}.',
    }


def circuito_19_2(s=0j):
    """Escalera de 1 Ω en las dos líneas: 4 resistores arriba, 4 abajo y 3 travesaños de 1 Ω."""
    c = Circuito(s)
    arriba = ['1', 'a', 'b', 'c', '2']
    abajo = ['0', 'd', 'e', 'f', '2m']
    for k in range(4):
        c.r(arriba[k], arriba[k + 1], 1)
        c.r(abajo[k], abajo[k + 1], 1)
    for x, y in zip(arriba[1:4], abajo[1:4], strict=True):
        c.r(x, y, 1)
    return c.puertos(('1', '0'), ('2', '2m'))


def problema_19_2():
    """Escalera simétrica de resistores de 1 Ω en las líneas superior e inferior, con tres travesaños de 1 Ω.

    Los bornes inferiores de los dos puertos son nodos distintos: la corriente de cada puerto vuelve por su propio
    borne. Análisis nodal con el borne inferior del puerto 1 como referencia.
    """
    red = red_de(circuito_19_2())
    return {
        **matriz('z', red.param('z')),
        'metodo': f'Análisis nodal (puerto abierto, 1 A en el otro); red simétrica y {_reciproca(red)}.',
    }


def circuito_19_3(s=0j):
    """4 Ω de 1 a a, j6 Ω de a a 0 y −j10 Ω de a a 2."""
    c = Circuito(s)
    c.imp('1', 'a', 4)
    c.imp('a', '0', 6j)
    c.imp('a', '2', -10j)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_3():
    """Una T: 4 Ω en serie en la entrada, j6 Ω en derivación y −j10 Ω en serie en la salida.

    z11 = 4 + j6, z22 = j6 − j10 = −j4 y z12 = z21 = j6, la rama común.
    """
    red = red_de(circuito_19_3())
    return {**matriz('z', red.param('z')), 'metodo': 'Red T: zii = rama serie + rama común; z12 = z21 = rama común.'}


def circuito_19_4(s=0j):
    """12 Ω de 1 a 0, j10 Ω de 1 a 2 y −j5 Ω de 2 a 0."""
    c = Circuito(s)
    c.imp('1', '0', 12)
    c.imp('1', '2', 10j)
    c.imp('2', '0', -5j)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_4():
    """Una π: 12 Ω en derivación en la entrada, j10 Ω en serie y −j5 Ω en derivación en la salida.

    Con el puerto 2 abierto, z11 = 12 ∥ (j10 − j5) y V2 se obtiene del divisor entre j10 y −j5.
    """
    red = red_de(circuito_19_4())
    return {
        **matriz('z', red.param('z')),
        'metodo': f'Análisis nodal con un puerto abierto y 1 A en el otro; red {_reciproca(red)}.',
    }


def circuito_19_5(s):
    """1 Ω y 1 F de 1 a 0; 1 Ω y 1 H en serie de 1 a 2; 1 F de 2 a 0."""
    c = Circuito(s)
    c.r('1', '0', 1)
    c.c('1', '0', 1)
    c.r('1', 'a', 1)
    c.inductor('L', 'a', '2', 1)
    c.c('2', '0', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def z_19_5():
    """Parámetros z en s de la π: Ya = 1 + s, Zb = 1 + s, Yc = s; z = y⁻¹."""
    ya, zb, yc = 1 + S, 1 + S, S
    y = [[ya + 1 / zb, -1 / zb], [-1 / zb, 1 / zb + yc]]
    return inv2(y)


def problema_19_5():
    """Una π en s: en la entrada 1 Ω ∥ 1 F, en serie 1 Ω + 1 H, en la salida 1 F.

    Los parámetros y de la π son inmediatos (y11 = Ya + Yb, y12 = −Yb, y22 = Yb + Yc) y z es su inversa; el
    denominador común es Δy·(1 + s) = s³ + 2s² + 3s + 1.
    """
    return {
        **matriz('z', z_19_5(), sufijo='(s)'),
        'metodo': 'Parámetros y de la π, invertidos (z = y⁻¹), con impedancias en s.',
    }


def circuito_19_6(s=0j):
    """5 Ω de 1 a a, 20 Ω de a a 0, 10 Ω de a a b y una fuente V2 − Vb = 4·I1 de b a 2."""
    c = Circuito(s)
    c.r('1', 'a', 5)
    c.r('a', '0', 20)
    c.r('a', 'b', 10)
    c.ccvs('H', '2', 'b', 'I1', 4)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_6():
    """T de 5 Ω, 20 Ω (común) y 10 Ω, con una fuente de tensión 4·I1 en serie en la salida (+ del lado del puerto).

    Puerto 2 abierto: V1 = 25·I1 y V2 = 20·I1 + 4·I1. Puerto 1 abierto: V1 = 20·I2 y V2 = 30·I2.
    """
    red = red_de(circuito_19_6())
    return {
        **matriz('z', red.param('z')),
        'metodo': f'Mallas con un puerto abierto; la fuente controlada hace la red {_reciproca(red)}.',
    }


def circuito_19_7(s=0j):
    """20 Ω de 1 a a, 50 Ω de a a 0 (vx), 100 Ω de a a 2, 60 Ω de 2 a c y Vc = −12·vx."""
    c = Circuito(s)
    c.r('1', 'a', 20)
    c.r('a', '0', 50)
    c.r('a', '2', 100)
    c.r('2', 'c', 60)
    c.vcvs('E', 'c', '0', 'a', '0', -12)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_7():
    """Problema 19.7.

    20 Ω en serie en la entrada, 50 Ω en derivación (vx), 100 Ω en serie hasta el puerto 2, y del puerto 2 a
    tierra 60 Ω en serie con una fuente de tensión 12·vx con el − arriba (el nodo intermedio queda en −12·vx).
    """
    red = red_de(circuito_19_7())
    return {
        **matriz('z', red.param('z')),
        'metodo': f'Análisis nodal con un puerto abierto y 1 A en el otro; red {_reciproca(red)}.',
    }


def circuito_19_8(s=0j):
    """−j2 Ω de 1 a a; bobinas j6 (a–m) y j8 (b–m) con puntos en a y b, M = j4; 10 Ω de m a 0; 5 Ω de b a 2."""
    c = Circuito(s)
    c.imp('1', 'a', -2j)
    c.acopladas('K', 'a', 'm', 'b', 'm', 6j, 8j, 4j)
    c.imp('m', '0', 10)
    c.imp('b', '2', 5)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_8():
    """Problema 19.8.

    Bobinas acopladas en T: −j2 Ω y la bobina j6 Ω del lado 1, la bobina j8 Ω y 5 Ω del lado 2, M = j4 Ω, con
    los puntos arriba, y la unión inferior de las bobinas a tierra por 10 Ω.

    Puerto 2 abierto: sólo circula I1 por −j2, j6 y 10 Ω, y la bobina 2 suma jωM·I1. Es una T con
    z12 = 10 + j4.
    """
    red = red_de(circuito_19_8())
    return {
        **matriz('z', red.param('z')),
        'metodo': f'Mallas con las tensiones mutuas (jωM·I); red {_reciproca(red)}.',
    }


def problema_19_9():
    """[y] = [0.5, −0.2; −0.2, 0.4] S; z = y⁻¹ con Δy = 0.2 − 0.04 = 0.16."""
    y = np.array([[0.5, -0.2], [-0.2, 0.4]])
    return {**matriz('z', np.linalg.inv(y)), 'metodo': 'z = y⁻¹: z11 = y22/Δy, z12 = −y12/Δy, z22 = y11/Δy.'}


def circuito_19_10a(s=0j):
    """El diseño de 19.10 a): fuente 15·I2 y 20 Ω en serie en la entrada, 5 Ω común y 5 Ω en serie en la salida."""
    c = Circuito(s)
    c.ccvs('H', '1', 'x', 'I2', 15)
    c.r('x', 'a', 20)
    c.r('a', '0', 5)
    c.r('a', '2', 5)
    return c.puertos(('1', '0'), ('2', '0'))


def circuito_19_10b(s):
    """El diseño de 19.10 b): 1 Ω y 0.5 F en serie en la entrada, 1 F común, 2 H en serie en la salida."""
    c = Circuito(s)
    c.r('1', 'x', 1)
    c.c('x', 'a', 0.5)
    c.c('a', '0', 1)
    c.inductor('L', 'a', '2', 2)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_10():
    """Problema 19.10.

    a) [z] = [25, 20; 5, 10] Ω, no recíproca: una T de resistores con una fuente controlada que aporta la
    diferencia z12 − z21 = 15 Ω. Con la rama común igual a z21 = 5 Ω, las ramas serie son z11 − z21 = 20 Ω y
    z22 − z21 = 5 Ω, y la fuente 15·I2 va en serie en la entrada: V1 = 20·I1 + 5·(I1 + I2) + 15·I2.

    b) [z] recíproca en s: T con rama común z12 = 1/s (1 F), rama de entrada z11 − z12 = 1 + 2/s (1 Ω y 0.5 F en
    serie) y rama de salida z22 − z12 = 2s (2 H).
    """
    return {
        'a) red': 'T con 20 Ω en serie en la entrada, 5 Ω en la rama común, 5 Ω en serie en la salida y una fuente '
        'de tensión 15·I2 en serie con el puerto 1 (+ del lado del borne)',
        'b) red': 'T con 1 Ω y 0.5 F en serie en la entrada, 1 F en la rama común y 2 H en serie en la salida',
        'metodo': 'Equivalente en T (rama común = z12 o z21) más una fuente controlada por la diferencia z12 − z21.',
        'nota': 'Hay otras redes con los mismos parámetros; en a) se eligió la rama común igual a z21 para que '
        'todos los resistores sean positivos.',
    }


def circuito_19_11(s=1j):
    """La T de 19.11 a ω = 1 rad/s: 1 Ω + 5 H, rama común 5 Ω + 0.5 F, salida 3 Ω + 1 H."""
    c = Circuito(s)
    c.r('1', 'x', 1)
    c.inductor('L1', 'x', 'a', 5)
    c.r('a', 'y', 5)
    c.c('y', '0', 0.5)
    c.r('a', 'z', 3)
    c.inductor('L2', 'z', '2', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_11():
    """Problema 19.11.

    [z] = [6 + j3, 5 − j2; 5 − j2, 8 − j] Ω, recíproca: equivalente en T con Z3 = z12, Z1 = z11 − z12 y
    Z2 = z22 − z12.
    """
    z = np.array([[6 + 3j, 5 - 2j], [5 - 2j, 8 - 1j]])
    z1, z2, z3 = z[0, 0] - z[0, 1], z[1, 1] - z[0, 1], z[0, 1]
    return {
        'Z1 (serie, entrada) [Ω]': numero(z1),
        'Z3 (rama común) [Ω]': numero(z3),
        'Z2 (serie, salida) [Ω]': numero(z2),
        'a ω = 1 rad/s': '1 Ω + 5 H; 5 Ω + 0.5 F; 3 Ω + 1 H',
        'metodo': 'Equivalente en T de una red recíproca: z11 − z12, z12 y z22 − z12.',
        'nota': 'El enunciado no da la frecuencia: los elementos se dan para ω = 1 rad/s '
        '(jX → L = X H; −jX → C = 1/X F).',
    }


def problema_19_12():
    """Problema 19.12.

    Fuente de 3 A con 4 Ω en paralelo y 2 Ω en serie hacia el puerto 1; [z] = [10, −6; −4, 12] Ω; 10 Ω en el
    puerto 2.

    El Norton (3 A, 4 Ω) más los 2 Ω es un Thevenin de 12 V con 6 Ω: V1 = 12 − 6·I1 y V2 = −10·I2, con las dos
    ecuaciones z.
    """
    x = Red.de('z', [[10, -6], [-4, 12]]).cargada(12.0, 6.0, 10.0)
    return {
        'I1 [A]': numero(x['I1']),
        'I2 [A]': numero(x['I2']),
        'V1 [V]': numero(x['V1']),
        'V2 [V]': numero(x['V2']),
        'metodo': 'Fuente reducida a su Thevenin (12 V, 6 Ω) y carga V2 = −10·I2 con las ecuaciones z.',
    }


def problema_19_13():
    """50∠0° V eficaces con 10 Ω; [z] = [40, 60; 80, 100] Ω; carga ZL = 5 + j4 Ω.

    P = |I2|²·Re(ZL) con I2 de la red cargada (valores eficaces).
    """
    zl = 5 + 4j
    x = Red.de('z', [[40, 60], [80, 100]]).cargada(50.0, 10.0, zl)
    return {
        'I2 [A]': numero(x['I2']),
        'P [W]': numero(abs(x['I2']) ** 2 * zl.real),
        'metodo': 'Ecuaciones z con V1 = 50 − 10·I1 y V2 = −ZL·I2; P = |I2|²·Re(ZL).',
        'nota': 'La tensión es eficaz, como indica el enunciado, así que la potencia no lleva el factor ½.',
    }


def problema_19_14():
    """Thevenin en el puerto 2 de una red z alimentada por Vs con Zs.

    Con I2 = 0, V1 = z11·I1 y Vs = (Zs + z11)·I1: VTh = z21·I1 = z21·Vs/(z11 + Zs). Con Vs = 0, V1 = −Zs·I1, de la
    primera ecuación I1 = −z12·I2/(z11 + Zs), y la segunda da V2/I2 = z22 − z12·z21/(z11 + Zs).
    """
    return {
        'ZTh': r'$\mathbf{z}_{22} - \frac{\mathbf{z}_{12}\mathbf{z}_{21}}{\mathbf{z}_{11} + \mathbf{Z}_s}$',
        'VTh': r'$\frac{\mathbf{z}_{21}}{\mathbf{z}_{11} + \mathbf{Z}_s}\mathbf{V}_s$',
        'metodo': 'VTh con el puerto 2 abierto (I2 = 0); ZTh con Vs anulada y una fuente de prueba en el puerto 2.',
    }


def problema_19_15():
    """[z] = [40, 60; 80, 120] Ω, fuente de 120 V eficaces con 10 Ω.

    ZTh = 120 − 60·80/50 = 24 Ω y VTh = 80·120/50 = 192 V; la carga óptima es ZL = ZTh* y Pmax = |VTh|²/(4·RTh).
    """
    vth, zth = Red.de('z', [[40, 60], [80, 120]]).thevenin2(120.0, 10.0)
    return {
        'ZL [Ω]': numero(np.conj(zth)),
        'Pmax [W]': numero(abs(vth) ** 2 / (4 * zth.real)),
        'metodo': 'Thevenin en el puerto 2 con las fórmulas de 19.14; máxima transferencia con ZL igual al '
        'conjugado de ZTh.',
        'nota': 'Tensión eficaz: Pmax = VTh²/(4·RTh) sin el factor ½.',
    }


def problema_19_16():
    """Fuente 15 cos 2t V con 5 Ω; z11 = 10 Ω, z12 = z21 = j6 Ω, z22 = 4 Ω a ω = 2 rad/s; carga de 2 H (j4 Ω).

    ZTh = 4 − (j6)²/15 = 6.4 Ω y VTh = j6·15/15 = j6 V; vo es el divisor entre ZTh y j4 Ω.
    """
    red = Red.de('z', [[10, 6j], [6j, 4]])
    vth, zth = red.thevenin2(15.0, 5.0)
    vo = vth * 4j / (zth + 4j)
    return {
        'VTh [V]': numero(vth),
        'ZTh [Ω]': numero(zth),
        'Vo [V]': numero(vo),
        'vo(t) [V]': coseno(vo, 2),
        'metodo': 'Thevenin en a-b con las fórmulas de 19.14 y divisor de tensión con ZL = jωL = j4 Ω.',
        'nota': 'Fasores de pico, porque la fuente se da como función del tiempo.',
    }


# --- Sección 19.3: parámetros de admitancia ---


def circuito_19_17(s=0j):
    """Celosía: 4 Ω de 1 a 2, 6 Ω de 0 a 2m, 2 Ω de 1 a 2m y 8 Ω de 0 a 2 (los bornes − son 0 y 2m)."""
    c = Circuito(s)
    c.r('1', '2', 4)
    c.r('0', '2m', 6)
    c.r('1', '2m', 2)
    c.r('0', '2', 8)
    return c.puertos(('1', '0'), ('2', '2m'))


def problema_19_17():
    """Problema 19.17.

    Red en celosía: 4 Ω entre los bornes superiores, 6 Ω entre los inferiores y dos diagonales, 2 Ω del borne +
    del puerto 1 al borne − del puerto 2 y 8 Ω del borne − del puerto 1 al borne + del puerto 2.

    Con el puerto 2 abierto la celosía es un puente: z11 = (4 + 6) ∥ (2 + 8) = 5 Ω y V2 es la diferencia de dos
    divisores.
    """
    red = red_de(circuito_19_17())
    return {
        **matriz('z', red.param('z')),
        **matriz('y', red.param('y')),
        'metodo': f'Análisis nodal del puente con un puerto abierto (z) o en corto (y); red {_reciproca(red)}.',
    }


def circuito_19_18(s=0j):
    """6 Ω de 1 a a, 6 Ω de a a 0, 3 Ω de a a 2 y 3 Ω de 2 a 0."""
    c = Circuito(s)
    c.r('1', 'a', 6)
    c.r('a', '0', 6)
    c.r('a', '2', 3)
    c.r('2', '0', 3)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_18():
    """6 Ω en serie, 6 Ω en derivación, 3 Ω en serie y 3 Ω en derivación en la salida.

    Con el puerto 2 en corto, el de 3 Ω de la salida no conduce: y11 = 1/(6 + 6 ∥ 3) = 1/8 S.
    """
    red = red_de(circuito_19_18())
    return {
        **matriz('y', red.param('y')),
        'metodo': f'Análisis nodal con un puerto en corto y 1 V en el otro; red {_reciproca(red, "y")}.',
    }


def circuito_19_19(s):
    """1 F entre los bornes del puerto 1; 1 Ω de 1 a 2 y 1 Ω de 0 a 2m; 1 H entre los bornes del puerto 2."""
    c = Circuito(s)
    c.c('1', '0', 1)
    c.r('1', '2', 1)
    c.r('0', '2m', 1)
    c.inductor('L', '2', '2m', 1)
    return c.puertos(('1', '0'), ('2', '2m'))


def y_19_19():
    """Parámetros y en s: con un puerto en corto, la corriente del otro va por C (o L) y por los dos resistores."""
    return [[S + 0.5, Racional([-0.5])], [Racional([-0.5]), 0.5 + 1 / S]]


def problema_19_19():
    """Problema 19.19.

    Capacitor de 1 F en el puerto 1, inductor de 1 H en el puerto 2, unidos por un resistor de 1 Ω en la línea
    de arriba y otro en la de abajo.

    Con el puerto 2 en corto, el inductor queda en corto y el puerto 1 ve el capacitor en paralelo con 2 Ω: y11 =
    s + 1/2 e y21 = −1/2. Con el puerto 1 en corto, y22 = 1/s + 1/2.
    """
    return {
        **matriz('y', y_19_19(), sufijo='(s)'),
        'metodo': 'Definición de y con un puerto en cortocircuito, con admitancias en s; red recíproca.',
    }


def circuito_19_20(s=0j):
    """4 Ω de 1 a 0, 2 Ω de 1 a 2, 6 Ω de 2 a 0 (ix hacia abajo) y una fuente 3·ix del nodo 1 al nodo 2."""
    c = Circuito(s)
    c.r('1', '0', 4)
    c.r('1', '2', 2)
    c.sensor('ix', '2', 'x')
    c.r('x', '0', 6)
    c.cccs('1', '2', 'ix', 3)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_20():
    """Problema 19.20.

    π de 4 Ω, 2 Ω y 6 Ω con una fuente de corriente 3·ix que sale del nodo de entrada y entra al de salida, con
    ix la corriente hacia abajo por el de 6 Ω.

    Puerto 2 en corto: ix = 0, y11 = 1/4 + 1/2 e y21 = −1/2. Puerto 1 en corto: ix = V2/6, I1 = −V2/2 − 3·ix.
    """
    red = red_de(circuito_19_20())
    return {
        **matriz('y', red.param('y')),
        'metodo': f'Análisis nodal con un puerto en corto; la fuente controlada hace la red {_reciproca(red, "y")}.',
    }


def circuito_19_21(s=0j):
    """5 Ω de 1 a 0, 10 Ω de 2 a 0 y una fuente 0.2·V1 del nodo 1 al nodo 2."""
    c = Circuito(s)
    c.r('1', '0', 5)
    c.r('2', '0', 10)
    c.vccs('1', '2', '1', '0', 0.2)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_21():
    """5 Ω en el puerto 1, 10 Ω en el puerto 2 y una fuente de corriente 0.2·V1 que va del puerto 1 al 2.

    I1 = V1/5 + 0.2·V1 e I2 = V2/10 − 0.2·V1: y11 = 0.4, y12 = 0, y21 = −0.2, y22 = 0.1 S.
    """
    red = red_de(circuito_19_21())
    return {
        **matriz('y', red.param('y')),
        'circuito equivalente': 'en el puerto 1, 2.5 Ω (y11 = 0.4 S) solo, porque y12 = 0; en el puerto 2, 10 Ω '
        '(y22 = 0.1 S) en paralelo con una fuente de corriente y21·V1 = −0.2·V1 que entra por el borne +',
        'metodo': 'LCK en los dos nodos; el modelo y es una admitancia y una fuente controlada por puerto.',
    }


def circuito_19_22(s=0j):
    """5 Ω de 1 a 0, 5 Ω de 1 a 2, fuente 0.5·V2 del nodo 2 a 0 y 2 Ω de 2 a 0."""
    c = Circuito(s)
    c.r('1', '0', 5)
    c.r('1', '2', 5)
    c.vccs('2', '0', '2', '0', 0.5)
    c.r('2', '0', 2)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_22():
    """π de 5 Ω (entrada), 5 Ω (serie) y 2 Ω (salida), con una fuente de corriente 0.5·V2 hacia tierra en la salida.

    La fuente se comporta como una conductancia de 0.5 S en la salida: y22 = 1/5 + 0.5 + 1/2 = 1.2 S.
    """
    red = red_de(circuito_19_22())
    return {
        **matriz('y', red.param('y')),
        'metodo': f'LCK con un puerto en corto y 1 V en el otro; red {_reciproca(red, "y")}, '
        'porque la fuente sólo depende de V2.',
    }


def circuito_19_23(s):
    """1 Ω de 1 a 0; 1 F y 1 Ω en paralelo de 1 a 2; 1 H de 2 a 0."""
    c = Circuito(s)
    c.r('1', '0', 1)
    c.c('1', '2', 1)
    c.r('1', '2', 1)
    c.inductor('L', '2', '0', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def y_19_23():
    """Parámetros y en s de la π: Ya = 1, Yb = s + 1, Yc = 1/s."""
    yb = S + 1
    return [[1 + yb, -yb], [-yb, yb + 1 / S]]


def v2_19_23():
    """V2(s) con la fuente 2/s, 1 Ω en serie y 2 Ω de carga: V2 = Vs·(−y21)/[(1 + y11)(y22 + 1/2) − y12·y21]."""
    y = y_19_23()
    return (2 / S) * (-y[1][0]) / ((1 + y[0][0]) * (y[1][1] + 0.5) - y[0][1] * y[1][0])


def problema_19_23():
    """Problema 19.23.

    a) π en s: 1 Ω en la entrada, 1 F ∥ 1 Ω en serie y 1 H en la salida. b) Fuente 2u(t) con 1 Ω en serie y
    carga de 2 Ω.

    b) Con V1 = Vs − I1 e I2 = −V2/2 en las ecuaciones y queda V2/Vs = s(s + 1)/(2.5s² + 4.5s + 3), y con
    Vs = 2/s se cancela la s.
    """
    return {
        **matriz('y', y_19_23(), prefijo='a) ', sufijo='(s)'),
        'b) V2(s)': v2_19_23().tex(),
        'metodo': 'y de la π con admitancias en s; la red cargada con V1 = Vs − 1·I1 e I2 = −V2/2.',
    }


def circuito_pi(ya, yb, yc, s=0j):
    """π de admitancias: ya en el puerto 1, yb en serie y yc en el puerto 2."""
    c = Circuito(s)
    c.adm('1', '0', ya)
    c.adm('1', '2', yb)
    c.adm('2', '0', yc)
    return c.puertos(('1', '0'), ('2', '0'))


def _pi_de_y(y):
    """Admitancias de la π equivalente de una red recíproca: (y11 + y12, −y12, y22 + y12)."""
    return y[0][0] + y[0][1], -y[0][1], y[1][1] + y[0][1]


def problema_19_24():
    """[y] = [1/2, −1/4; −1/4, 3/8] S, recíproca: equivalente π.

    Rama serie 1/(−y12) = 4 Ω; derivación de entrada 1/(y11 + y12) = 4 Ω; de salida 1/(y22 + y12) = 8 Ω.
    """
    ya, yb, yc = _pi_de_y([[1 / 2, -1 / 4], [-1 / 4, 3 / 8]])
    return {
        'R derivación en el puerto 1 [Ω]': 1 / ya,
        'R en serie [Ω]': 1 / yb,
        'R derivación en el puerto 2 [Ω]': 1 / yc,
        'metodo': 'Equivalente π de una red recíproca: −y12 en serie, y11 + y12 y y22 + y12 en derivación.',
    }


def problema_19_25():
    """[y] = [1, −0.5; −0.5, 1.5] S, recíproca: equivalente π de 2 Ω en serie, 2 Ω en la entrada y 1 Ω en la salida."""
    ya, yb, yc = _pi_de_y([[1, -0.5], [-0.5, 1.5]])
    return {
        'R derivación en el puerto 1 [Ω]': 1 / ya,
        'R en serie [Ω]': 1 / yb,
        'R derivación en el puerto 2 [Ω]': 1 / yc,
        'metodo': 'Equivalente π: −y12 = 0.5 S en serie, y11 + y12 = 0.5 S y y22 + y12 = 1 S en derivación.',
        'nota': 'Es la red más simple con esos parámetros; hay otras equivalentes.',
    }


def circuito_19_26(s=0j):
    """2 Ω de 1 a a, 1 Ω de a a 0 (Vx), 4 Ω de a a 2 y una fuente 2·Vx del nodo 2 al nodo a."""
    c = Circuito(s)
    c.r('1', 'a', 2)
    c.r('a', '0', 1)
    c.r('a', '2', 4)
    c.vccs('2', 'a', 'a', '0', 2)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_26():
    """Problema 19.26.

    T de 2 Ω, 1 Ω (común, con Vx) y 4 Ω, con una fuente de corriente 2·Vx en paralelo con el de 4 Ω que lleva
    corriente desde el puerto 2 hacia el nodo central.
    """
    red = red_de(circuito_19_26())
    return {
        **matriz('y', red.param('y')),
        'metodo': f'Análisis nodal con un puerto en corto y 1 V en el otro; red {_reciproca(red, "y")}.',
    }


def circuito_19_27(s=0j):
    """4 Ω de 1 a a; Va = −0.1·V2; fuente 20·I1 del nodo 2 a 0; 10 Ω de 2 a 0."""
    c = Circuito(s)
    c.r('1', 'a', 4)
    c.vcvs('E', 'a', '0', '2', '0', -0.1)
    c.cccs('2', '0', 'I1', 20)
    c.r('2', '0', 10)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_27():
    """Problema 19.27.

    Entrada: 4 Ω en serie con una fuente de tensión 0.1·V2 con el − arriba. Salida: una fuente de corriente
    20·I1 hacia abajo en paralelo con 10 Ω.

    I1 = (V1 + 0.1·V2)/4 e I2 = 20·I1 + V2/10.
    """
    red = red_de(circuito_19_27())
    return {
        **matriz('y', red.param('y')),
        'metodo': f'Una ecuación por puerto (malla de entrada, LCK en la salida); red {_reciproca(red, "y")}.',
    }


def problema_19_28():
    """Problema 19.28.

    La red de 19.1 con una fuente de 1 A de cd en el puerto 1 y el puerto 2 abierto; potencia del resistor de 2 Ω
    del puerto 2.

    Con I2 = 0, la segunda ecuación y da V2 = −y21·V1/y22, y la primera, 1 A = (y11 − y12·y21/y22)·V1.
    """
    y = red_de(circuito_19_1()).param('y')
    v1 = 1 / (y[0, 0] - y[0, 1] * y[1, 0] / y[1, 1])
    v2 = -y[1, 0] * v1 / y[1, 1]
    c = circuito_19_1()
    sol = c.resolver([(c.variable('I1'), 1.0), (c.variable('I2'), 0.0)])
    return {
        **matriz('y', y),
        'V2 [V]': numero(v2),
        'P [W]': numero(v2**2 / 2),
        'P por análisis directo [W]': numero(c.v(sol, '2') ** 2 / 2),
        'metodo': 'Ecuaciones y con I1 = 1 A e I2 = 0; el análisis nodal directo da la misma tensión en el de 2 Ω.',
        'nota': 'Se toma el puerto 2 abierto, porque el enunciado no le conecta nada.',
    }


def circuito_19_29(s=0j):
    """Puente: 3 Ω de 1 a m, 1 Ω de m a 0, 3 Ω de m a 2 y 3 Ω de 1 a 2."""
    c = Circuito(s)
    c.r('1', 'm', 3)
    c.r('m', '0', 1)
    c.r('m', '2', 3)
    c.r('1', '2', 3)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_29():
    """T de 3 Ω, 1 Ω y 3 Ω puenteada por 3 Ω entre los puertos; fuentes I1 = 10 A e I2 = −4 A.

    a) [V1, V2] = y⁻¹·[I1, I2]. b) Análisis nodal directo con las dos fuentes de corriente.
    """
    red = red_de(circuito_19_29())
    y = red.param('y')
    v = np.linalg.solve(y, [10, -4])
    c = Circuito()
    c.r('1', 'm', 3)
    c.r('m', '0', 1)
    c.r('m', '2', 3)
    c.r('1', '2', 3)
    c.fuente_i('0', '1', 10)
    c.fuente_i('0', '2', -4)
    sol = c.resolver()
    return {
        **matriz('y', y),
        'a) V1 [V]': numero(v[0]),
        'a) V2 [V]': numero(v[1]),
        'b) V1 [V]': numero(c.v(sol, '1')),
        'b) V2 [V]': numero(c.v(sol, '2')),
        'metodo': 'a) Ecuaciones y resueltas para V1 y V2; b) análisis nodal directo con las fuentes: coinciden.',
    }


# --- Sección 19.4: parámetros híbridos ---


def problema_19_30():
    """a) 60 Ω en derivación en la entrada y 40 Ω en serie. b) 10 Ω en serie y 20 Ω en derivación en la salida.

    a) Salida en corto: h11 = 60 ∥ 40 = 24 Ω y el divisor de corriente da h21 = −0.6; entrada abierta: h12 = 0.6 y
    h22 = 1/100 S. b) Salida en corto: h11 = 10 Ω, h21 = −1; entrada abierta: h12 = 1, h22 = 1/20 S.
    """
    a = red_de(circuito_pi(1 / 60, 1 / 40, 0))
    c = Circuito()
    c.r('1', '2', 10)
    c.r('2', '0', 20)
    b = red_de(c.puertos(('1', '0'), ('2', '0')))
    return {
        **matriz('h', a.param('h'), prefijo='a) '),
        **matriz('h', b.param('h'), prefijo='b) '),
        'metodo': 'Definición de h: salida en corto (h11, h21) y entrada abierta (h12, h22); h12 = −h21, recíprocas.',
    }


def circuito_19_31(s=0j):
    """1 Ω de 1 a a, 2 Ω de a a 0, 2 Ω de a a b, fuente 4·I1 de 0 a b y 1 Ω de b a 2."""
    c = Circuito(s)
    c.r('1', 'a', 1)
    c.r('a', '0', 2)
    c.r('a', 'b', 2)
    c.cccs('0', 'b', 'I1', 4)
    c.r('b', '2', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_31():
    """Problema 19.31.

    1 Ω en serie, 2 Ω en derivación, 2 Ω en serie hasta un nodo con una fuente de corriente 4·I1 que entra desde
    tierra, y 1 Ω en serie hasta el puerto 2.
    """
    red = red_de(circuito_19_31())
    return {
        **matriz('h', red.param('h')),
        'metodo': f'Análisis nodal con la salida en corto (h11, h21) y la entrada abierta (h12, h22); '
        f'red {_reciproca(red, "h")}.',
    }


def circuito_19_32(s):
    """1 Ω y 1 H en serie de 1 a a, 1 F de a a 0 y 1 H de a a 2."""
    c = Circuito(s)
    c.r('1', 'x', 1)
    c.inductor('L1', 'x', 'a', 1)
    c.c('a', '0', 1)
    c.inductor('L2', 'a', '2', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def h_19_32():
    """Parámetros h de la T en s: Z1 = 1 + s, Zc = 1/s (común), Z2 = s."""
    z1, zc, z2 = 1 + S, 1 / S, S
    h12 = zc / (zc + z2)
    return [[z1 + z2 * zc / (z2 + zc), h12], [-h12, 1 / (z2 + zc)]]


def problema_19_32():
    """T en s: 1 Ω + 1 H en serie en la entrada, 1 F en derivación y 1 H en serie en la salida.

    h11 = Z1 + Z2 ∥ Zc, h12 = −h21 = Zc/(Zc + Z2) = 1/(s² + 1), h22 = 1/(Z2 + Zc); g = h⁻¹.
    """
    h = h_19_32()
    return {
        **matriz('h', h, sufijo='(s)'),
        **matriz('g', inv2(h), sufijo='(s)'),
        'metodo': 'h de la T con impedancias en s (corto y abierto en la salida); g como inversa de h.',
    }


def circuito_19_33(s=0j):
    """5 Ω de 1 a 0, 4 + j6 Ω de 1 a 2 y −j3 Ω de 2 a 0."""
    c = Circuito(s)
    c.imp('1', '0', 5)
    c.imp('1', '2', 4 + 6j)
    c.imp('2', '0', -3j)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_33():
    """π: 5 Ω en la entrada, 4 Ω + j6 Ω en serie, −j3 Ω en la salida.

    Salida en corto: h11 = 5 ∥ (4 + j6) y h21 = −5/(9 + j6); entrada abierta: h12 = 5/(9 + j6) y
    h22 = 1/(−j3) + 1/(9 + j6).
    """
    red = red_de(circuito_19_33())
    return {**matriz('h', red.param('h')), 'metodo': 'Definición de h con divisores; red recíproca (h12 = −h21).'}


def circuito_19_34(s=0j):
    """10 Ω de 1 a a, 100 Ω de a a 0 (Vx), 300 Ω de a a 2, 50 Ω de c a 2 y Vc = −10·Vx."""
    c = Circuito(s)
    c.r('1', 'a', 10)
    c.r('a', '0', 100)
    c.r('a', '2', 300)
    c.r('c', '2', 50)
    c.vcvs('E', 'c', '0', 'a', '0', -10)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_34():
    """Problema 19.34.

    10 Ω en serie hasta un nodo con 100 Ω a tierra (Vx); de ese nodo, 300 Ω al puerto 2; del puerto 2, 50 Ω hasta
    una fuente de tensión 10·Vx con el − arriba.
    """
    red = red_de(circuito_19_34())
    return {
        **matriz('h', red.param('h')),
        **matriz('g', red.param('g')),
        'metodo': f'Análisis nodal con un puerto en corto y el otro abierto; g = h⁻¹; red {_reciproca(red, "h")}.',
    }


def circuito_19_35(s=0j):
    """1 Ω de 1 a a, transformador ideal 1:2 (a–0 primario, b–0 secundario, puntos arriba), 4 Ω de b a 2."""
    c = Circuito(s)
    c.r('1', 'a', 1)
    c.trafo('T', 'a', '0', 'b', '0', 2)
    c.r('b', '2', 4)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_35():
    """1 Ω, un transformador ideal 1:2 y 4 Ω en serie en el secundario.

    Salida en corto: los 4 Ω pasan al primario como 4/2² = 1 Ω, h11 = 2 Ω, e I2 = −I1/2. Entrada abierta: no hay
    corriente, V1 = V2/2 y h22 = 0.
    """
    red = red_de(circuito_19_35())
    return {
        **matriz('h', red.param('h')),
        'metodo': 'Transformador ideal (V2 = 2·V1, I2 = −I1/2) con la salida en corto o la entrada abierta.',
    }


def problema_19_36():
    """[h] = [16 Ω, 3; −2, 0.01 S]; fuente de 10 V con 4 Ω; carga de 25 Ω.

    Con V1 = 10 − 4·I1 y V2 = −25·I2 en las ecuaciones h se obtienen las cuatro variables de los puertos.
    """
    x = Red.de('h', [[16, 3], [-2, 0.01]]).cargada(10.0, 4.0, 25.0)
    return {
        'a) V2/V1': numero(x['V2'] / x['V1']),
        'b) I2/I1': numero(x['I2'] / x['I1']),
        'c) I1/V1 [S]': numero(x['I1'] / x['V1']),
        'd) V2/I1 [Ω]': numero(x['V2'] / x['I1']),
        'metodo': 'Ecuaciones h con la carga: I2 = h21·I1/(1 + h22·ZL), V2 = −ZL·I2, V1 = h11·I1 + h12·V2.',
    }


def problema_19_37():
    """La red de 19.18 con 10 V de cd en el puerto 1 y 5 Ω en el puerto 2.

    h de la red; con V2 = −5·I2: I2 = h21·I1/(1 + 5·h22) y V1 = h11·I1 + h12·V2 = 10 V.
    """
    red = red_de(circuito_19_18())
    x = red.cargada(10.0, 0.0, 5.0)
    c = Circuito()
    c.fuente_v('Vs', 'f', '0', 10)
    for a, b, r in (('f', 'a', 6), ('a', '0', 6), ('a', '2', 3), ('2', '0', 3), ('2', '0', 5)):
        c.r(a, b, r)
    return {
        **matriz('h', red.param('h')),
        'V (5 Ω) [V]': numero(x['V2']),
        'V por análisis directo [V]': numero(c.v(c.resolver(), '2')),
        'metodo': 'Ecuaciones h con V1 = 10 V y V2 = −5·I2; el análisis nodal directo da el mismo resultado.',
    }


def problema_19_38():
    """[h] = [600 Ω, 0.04; 30, 2 mS], Zs = 2 kΩ, ZL = 400 Ω.

    Zent = h11 − h12·h21·ZL/(1 + h22·ZL); Zsal = (Zs + h11)/[(Zs + h11)·h22 − h12·h21].
    """
    red = Red.de('h', [[600, 0.04], [30, 2e-3]])
    return {
        'Zent [Ω]': numero(red.zent(400.0)),
        'Zsal [Ω]': numero(red.thevenin2(0.0, 2000.0)[1]),
        'metodo': 'Zent con la carga en las ecuaciones h; Zsal con Vs anulada y una fuente de prueba en la salida.',
    }


def problema_19_39():
    """T de R1 (entrada), R2 (común) y R3 (salida).

    Salida abierta: I1 = V1/(R1 + R2) y V2 = R2·V1/(R1 + R2). Entrada en corto: I1 = −R2·I2/(R1 + R2) y
    V2 = (R3 + R1 ∥ R2)·I2.
    """
    return {
        'g11 [S]': r'$\frac{1}{R_1 + R_2}$',
        'g12': r'$-\frac{R_2}{R_1 + R_2}$',
        'g21': r'$\frac{R_2}{R_1 + R_2}$',
        'g22 [Ω]': r'$R_3 + \frac{R_1 R_2}{R_1 + R_2}$',
        'metodo': 'Definición de g: salida abierta (g11, g21) y entrada en corto (g12, g22).',
    }


def g_19_39(r1, r2, r3):
    """Los g de 19.39 con valores numéricos (para comprobar las fórmulas)."""
    return np.array([[1 / (r1 + r2), -r2 / (r1 + r2)], [r2 / (r1 + r2), r3 + r1 * r2 / (r1 + r2)]])


def circuito_19_40(s=0j):
    """−j6 Ω de 1 a a, 12 Ω de a a 0 y j10 Ω de a a 2."""
    c = Circuito(s)
    c.imp('1', 'a', -6j)
    c.imp('a', '0', 12)
    c.imp('a', '2', 10j)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_40():
    """T de −j6 Ω, 12 Ω (común) y j10 Ω: las fórmulas de 19.39 con impedancias."""
    red = red_de(circuito_19_40())
    return {**matriz('g', red.param('g')), 'metodo': 'Fórmulas de g de la T (19.39) con Z1 = −j6, Z2 = 12, Z3 = j10.'}


def problema_19_41():
    """Red g alimentada por Vs con Zs y cargada con ZL.

    I1 = g11·V1 + g12·I2 y V2 = g21·V1 + g22·I2 = −ZL·I2. De la segunda, V1 = −(ZL + g22)·I2/g21; en la primera,
    I1 = −(g11·ZL + Δg)·I2/g21. Con Vs = V1 + Zs·I1 = (1 + g11·Zs)·V1 + g12·Zs·I2 se llega a V2/Vs.
    """
    return {
        'I2/I1': r'$\frac{-\mathbf{g}_{21}}{\mathbf{g}_{11}\mathbf{Z}_L + \Delta_g}$',
        'V2/Vs': r'$\frac{\mathbf{g}_{21}\mathbf{Z}_L}'
        r'{(1 + \mathbf{g}_{11}\mathbf{Z}_s)(\mathbf{g}_{22} + \mathbf{Z}_L)'
        r' - \mathbf{g}_{21}\mathbf{g}_{12}\mathbf{Z}_s}$',
        'metodo': 'Se elimina V1 entre las dos ecuaciones g con V2 = −ZL·I2 y Vs = V1 + Zs·I1.',
    }


def problema_19_42():
    """h11 = 600 Ω, h12 = 10⁻³, h21 = 120, h22 = 2 µS: el modelo híbrido."""
    return {
        'entrada': '600 Ω en serie con una fuente de tensión controlada 10⁻³·V2 (+ hacia el borne +)',
        'salida': 'fuente de corriente controlada 120·I1 con la flecha del borne + al borne − (así I2 = h21·I1 con '
        'la salida en corto), en paralelo con 1/h22 = 500 kΩ',
        'metodo': 'Modelo de la figura 19.20: Thevenin (h11, h12·V2) en la entrada y Norton (h21·I1, h22) en la '
        'salida.',
    }


def circuito_19_42(s=0j):
    """El modelo h de 19.42 como Circuito."""
    c = Circuito(s)
    c.r('1', 'a', 600)
    c.vcvs('E', 'a', '0', '2', '0', 1e-3)
    c.cccs('2', '0', 'I1', 120)
    c.adm('2', '0', 2e-6)
    return c.puertos(('1', '0'), ('2', '0'))


# --- Sección 19.5: parámetros de transmisión ---


def problema_19_43():
    """Problema 19.43.

    a) Una impedancia Z en serie: V1 = V2 − Z·I2 e I1 = −I2. b) Una admitancia Y en derivación: V1 = V2 e
    I1 = Y·V2 − I2.
    """
    return {
        'a) matriz T': r'$\begin{bmatrix} 1 & \mathbf{Z} \\ 0 & 1 \end{bmatrix}$',
        'b) matriz T': r'$\begin{bmatrix} 1 & 0 \\ \mathbf{Y} & 1 \end{bmatrix}$',
        'metodo': 'Ensayos de la definición: salida abierta (A, C) y en corto (B, D); las dos cumplen AD − BC = 1.',
        'nota': 'La impedancia en serie no tiene parámetros z (C = 0) y la admitancia en derivación no tiene y '
        '(B = 0).',
    }


def circuito_19_44(s=0j):
    """−j10 Ω de 1 a a, −j20 Ω de a a 2, j15 Ω de 1 a 2 y 20 Ω de a a 0."""
    c = Circuito(s)
    c.imp('1', 'a', -10j)
    c.imp('a', '2', -20j)
    c.imp('1', '2', 15j)
    c.imp('a', '0', 20)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_44():
    """T de −j10 Ω y −j20 Ω con 20 Ω en la rama común, puenteada por j15 Ω entre los dos puertos."""
    red = red_de(circuito_19_44())
    return {
        **matriz('T', red.param('T')),
        'metodo': f'Análisis nodal con la salida abierta (A, C) y en corto (B, D); red {_reciproca(red, "T")}.',
    }


def circuito_19_45(s=0j):
    """−j2 Ω de 1 a 2 y 4 Ω de 2 a 0."""
    c = Circuito(s)
    c.imp('1', '2', -2j)
    c.imp('2', '0', 4)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_45():
    """−j2 Ω en serie y 4 Ω en derivación en la salida: [1, −j2; 0, 1]·[1, 0; 1/4, 1]."""
    red = red_de(circuito_19_45())
    return {
        **matriz('T', red.param('T')),
        'metodo': 'Cascada de una impedancia en serie y una admitancia en derivación.',
    }


def circuito_19_46(s=0j):
    """1 Ω de 1 a a, 2 Ω de a a 0 (Ix hacia abajo), 1 Ω de a a 2 y una fuente 4·Ix de 0 al nodo 2."""
    c = Circuito(s)
    c.r('1', 'a', 1)
    c.sensor('Ix', 'a', 'x')
    c.r('x', '0', 2)
    c.r('a', '2', 1)
    c.cccs('0', '2', 'Ix', 4)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_46():
    """Problema 19.46.

    T de 1 Ω, 2 Ω (común, con Ix hacia abajo) y 1 Ω, con una fuente de corriente 4·Ix que entra al puerto 2
    desde tierra.
    """
    red = red_de(circuito_19_46())
    return {
        **matriz('T', red.param('T')),
        'metodo': f'Análisis nodal con la salida abierta y en corto; red {_reciproca(red, "T")}.',
    }


def circuito_19_47(s=0j):
    """1 Ω de 1 a a; 2 Ω de a a 0 (Vx); fuente Va = 5·Vx en el mismo nodo; 6 Ω y 4 Ω de a a 2."""
    c = Circuito(s)
    c.r('1', 'a', 1)
    c.r('a', '0', 2)
    c.vcvs('E', 'a', '0', 'a', '0', 5)
    c.r('a', '2', 6)
    c.r('a', '2', 4)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_47():
    """Problema 19.47.

    1 Ω en serie hasta un nodo del que bajan a tierra 2 Ω (Vx) y una fuente de tensión 5·Vx, y del que salen
    6 Ω y 4 Ω en paralelo hasta el puerto 2.

    La fuente está entre los mismos dos nodos que el resistor: impone Vx = 5·Vx, es decir Vx = 0. El nodo queda
    a tierra: el puerto 1 ve 1 Ω y el puerto 2 ve 6 ∥ 4 = 2.4 Ω, sin ninguna transferencia entre ellos.
    """
    red = red_de(circuito_19_47())
    return {
        'A, B, C, D': 'no existen (no hay transferencia: z12 = z21 = 0)',
        **matriz('z', red.param('z')),
        'metodo': 'Análisis nodal: la fuente 5·Vx en paralelo con el resistor de Vx fuerza Vx = 0.',
        'nota': 'Tal como está dibujada, la red no transmite nada de un puerto al otro y sus parámetros de '
        'transmisión no existen (A = V1/V2 con I2 = 0 sería infinito); se dan los z, que sí existen. Es probable '
        'que la figura tenga la fuente o el resistor en otro lugar.',
    }


def problema_19_48():
    """A = 4, B = 30 Ω, C = 0.1 S, D = 1.5.

    a) Salida en corto (V2 = 0): V1 = −B·I2 e I1 = −D·I2, Zent = B/D. b) Salida abierta (I2 = 0): Zent = A/C.
    """
    red = Red.de('T', [[4, 30], [0.1, 1.5]])
    return {
        'a) Zent [Ω]': numero(red.zent(0.0)),
        'b) Zent [Ω]': numero(red.zent(None)),
        'metodo': 'Ecuaciones de transmisión con V2 = 0 (Zent = B/D) y con I2 = 0 (Zent = A/C).',
        'nota': 'AD − BC = 3: la red no es recíproca. El escaneo del enunciado sólo muestra los incisos a) y b).',
    }


def circuito_19_49(s):
    """1 Ω y 1 F de 1 a 0, 1 F de 1 a 2, 1 F y 1 Ω de 2 a 0."""
    c = Circuito(s)
    c.r('1', '0', 1)
    c.c('1', '0', 1)
    c.c('1', '2', 1)
    c.c('2', '0', 1)
    c.r('2', '0', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def t_19_49():
    """T en s: derivación 1 + s, serie 1/s, derivación 1 + s."""
    return cascada_s(derivacion_s(1 + S), serie_s(1 / S), derivacion_s(1 + S))


def problema_19_49():
    """π en s: 1 Ω ∥ 1 F en cada puerto y 1 F en serie.

    Cascada de tres bloques: [1, 0; 1 + s, 1]·[1, 1/s; 0, 1]·[1, 0; 1 + s, 1].
    """
    return {
        **matriz('T', t_19_49(), sufijo='(s)'),
        'metodo': 'Producto de las matrices de transmisión de los tres bloques; AD − BC = 1 (recíproca).',
    }


def circuito_19_50(s):
    """2 Ω de 1 a a, 1/4 F de a a 0 y 1 H de a a 2."""
    c = Circuito(s)
    c.r('1', 'a', 2)
    c.c('a', '0', 0.25)
    c.inductor('L', 'a', '2', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def tt_19_50():
    """Parámetros t en s: es la matriz de transmisión de la red recorrida desde el puerto 2 (1 H, 1/4 F, 2 Ω)."""
    return cascada_s(serie_s(S), derivacion_s(S / 4), serie_s(2))


def problema_19_50():
    """T en s: 2 Ω en serie, 1/4 F en derivación y 1 H en serie.

    [V2; I2] = [t]·[V1; −I1] es la ecuación de transmisión de la red vista desde el puerto 2, así que [t] es el
    producto de los bloques en el orden inverso: 1 H en serie, s/4 en derivación, 2 Ω en serie.
    """
    return {
        **matriz('t', tt_19_50(), sufijo='(s)'),
        'metodo': 'Cascada de bloques recorrida del puerto 2 al 1 (la red invertida); ad − bc = 1.',
    }


def circuito_19_51(s=0j):
    """1 Ω de 1 a a; bobinas j2 (a–0) y j1 (b–0) con puntos arriba, M = j1; −j3 Ω de b a 2."""
    c = Circuito(s)
    c.imp('1', 'a', 1)
    c.acopladas('K', 'a', '0', 'b', '0', 2j, 1j, 1j)
    c.imp('b', '2', -3j)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_51():
    """1 Ω, bobinas acopladas j2 Ω y j1 Ω con M = j1 Ω (puntos arriba, bornes inferiores a tierra) y −j3 Ω."""
    red = red_de(circuito_19_51())
    return {
        **matriz('t', red.param('t')),
        'metodo': 'Puerto 1 abierto (a, c) y en corto (b, d) con 1 V en el puerto 2; ad − bc = 1 (recíproca).',
    }


# --- Sección 19.6: relaciones entre parámetros ---


def h_19_52(r1, r2, r3):
    """Los h de la T (para comprobar las fórmulas)."""
    return np.array([[r1 + r2 * r3 / (r2 + r3), r2 / (r2 + r3)], [-r2 / (r2 + r3), 1 / (r2 + r3)]])


def t_19_52(r1, r2, r3):
    """La matriz de transmisión de la T (para comprobar las fórmulas)."""
    return np.array([[1 + r1 / r2, r3 + r1 / r2 * (r2 + r3)], [1 / r2, 1 + r3 / r2]])


def problema_19_52():
    """T de R1 (entrada), R2 (común) y R3 (salida).

    a) Salida en corto: R1 + R2 ∥ R3 y el divisor de corriente I2 = −R2·I1/(R2 + R3). Entrada abierta: V1 es la
    tensión de R2, V1 = R2·V2/(R2 + R3), y la salida ve R2 + R3.
    b) Salida abierta: A = V1/V2 = (R1 + R2)/R2, C = 1/R2. Salida en corto: B = R1 + R3 + R1·R3/R2 y
    D = (R2 + R3)/R2.
    """
    return {
        'a) h11 [Ω]': r'$R_1 + \frac{R_2 R_3}{R_2 + R_3}$',
        'a) h12, h21': r'$\pm\frac{R_2}{R_2 + R_3}$',
        'a) h22 [S]': r'$\frac{1}{R_2 + R_3}$',
        'b) A, B, C, D': r'$1 + \frac{R_1}{R_2},\ R_3 + \frac{R_1}{R_2}(R_2 + R_3),\ '
        r'\frac{1}{R_2},\ 1 + \frac{R_3}{R_2}$',
        'metodo': 'Ensayos de la definición sobre la T con divisores de tensión y de corriente.',
        'nota': 'El enunciado imprime h11 = R1 + R2·R3/(R1 + R3); el denominador correcto es R2 + R3, porque con la '
        'salida en corto R2 y R3 quedan en paralelo. Los otros siete parámetros coinciden con los impresos.',
    }


def problema_19_53():
    """Problema 19.53.

    Parámetros z a partir de ABCD: con I2 = 0, V1 = A·V2 e I1 = C·V2 dan z11 = A/C y z21 = 1/C. Con I1 = 0, la segunda
    ecuación da V2 = D·I2/C, y la primera, V1 = (AD/C − B)·I2.
    """
    return {
        'z11 [Ω]': r'$\frac{\mathbf{A}}{\mathbf{C}}$',
        'z12 [Ω]': r'$\frac{\mathbf{A}\mathbf{D} - \mathbf{B}\mathbf{C}}{\mathbf{C}}$',
        'z21 [Ω]': r'$\frac{1}{\mathbf{C}}$',
        'z22 [Ω]': r'$\frac{\mathbf{D}}{\mathbf{C}}$',
        'metodo': 'Se despejan V1 y V2 de las ecuaciones de transmisión en función de I1 e I2.',
        'nota': 'Existen si C ≠ 0.',
    }


def problema_19_54():
    """Problema 19.54.

    T a partir de y: se despeja V1 de la segunda ecuación y, V1 = −(y22/y21)·V2 + (1/y21)·I2, y en la primera,
    I1 = y11·V1 + y12·V2 = −(Δy/y21)·V2 + (y11/y21)·I2. Comparando con V1 = A·V2 − B·I2 e I1 = C·V2 − D·I2
    resultan los cuatro.
    """
    return {
        'A': r'$-\frac{\mathbf{y}_{22}}{\mathbf{y}_{21}}$',
        'B [Ω]': r'$-\frac{1}{\mathbf{y}_{21}}$',
        'C [S]': r'$-\frac{\Delta_y}{\mathbf{y}_{21}}$',
        'D': r'$-\frac{\mathbf{y}_{11}}{\mathbf{y}_{21}}$',
        'metodo': 'De I2 = y21·V1 + y22·V2 se obtiene V1 en función de V2 y −I2; se reemplaza en la de I1.',
    }


def problema_19_55():
    """Problema 19.55.

    Parámetros g a partir de z: de V1 = z11·I1 + z12·I2 resulta I1 = V1/z11 − (z12/z11)·I2, y en la segunda ecuación z,
    V2 = (z21/z11)·V1 + (Δz/z11)·I2.
    """
    return {
        'g11 [S]': r'$\frac{1}{\mathbf{z}_{11}}$',
        'g12': r'$-\frac{\mathbf{z}_{12}}{\mathbf{z}_{11}}$',
        'g21': r'$\frac{\mathbf{z}_{21}}{\mathbf{z}_{11}}$',
        'g22 [Ω]': r'$\frac{\Delta_z}{\mathbf{z}_{11}}$',
        'metodo': 'Se despeja I1 de la primera ecuación z y se reemplaza en la segunda.',
    }


def problema_19_56():
    """Fuente con 1 kΩ, red h = [500 Ω, 10⁻⁴; 100, 2·10⁻⁶ S] y carga de 2 kΩ.

    Ganancia de la red A = −h21·ZL/(h11 + Δh·ZL) y Zent = h11 − h12·h21·ZL/(1 + h22·ZL); Vo/Vs = A·Zent/(Zent + Zs).
    """
    x = Red.de('h', [[500, 1e-4], [100, 2e-6]]).cargada(1.0, 1000.0, 2000.0)
    return {'Vo/Vs': numero(x['V2']), 'metodo': 'Ecuaciones h con V1 = Vs − 1000·I1 y V2 = −2000·I2.'}


def problema_19_57():
    """[T] = [3, 20 Ω; 1 S, 7], con ΔT = 21 − 20 = 1 (recíproca)."""
    red = Red.de('T', [[3, 20], [1, 7]])
    return {
        **matriz('z', red.param('z')),
        **matriz('y', red.param('y')),
        **matriz('h', red.param('h')),
        **matriz('g', red.param('g')),
        **matriz('t', red.param('t')),
        'metodo': 'Fórmulas de la tabla 19.1 desde T (z = [A, ΔT; 1, D]/C, …); ΔT = 1, red recíproca.',
    }


def problema_19_58():
    """V1 = I1 + 2·V2 e I2 = −2·I1 + 0.4·V2: son las ecuaciones h, [h] = [1 Ω, 2; −2, 0.4 S], con Δh = 4.4."""
    red = Red.de('h', [[1, 2], [-2, 0.4]])
    return {
        **matriz('y', red.param('y'), prefijo='a) '),
        **matriz('T', red.param('T'), prefijo='b) '),
        'metodo': 'Se reconocen los h y se convierten: y = [1, −h12; h21, Δh]/h11 y T = [−Δh, −h11; −h22, −1]/h21.',
    }


def problema_19_59():
    """[g] = [0.06 S, −0.4; 0.2, 2 Ω]; Δg = 0.12 + 0.08 = 0.2."""
    red = Red.de('g', [[0.06, -0.4], [0.2, 2]])
    return {
        **matriz('z', red.param('z'), prefijo='a) '),
        **matriz('y', red.param('y'), prefijo='b) '),
        **matriz('h', red.param('h'), prefijo='c) '),
        **matriz('T', red.param('T'), prefijo='d) '),
        'metodo': 'Tabla de conversiones desde g (h = g⁻¹, z = [1, −g12; g21, Δg]/g11, …); '
        f'red {_reciproca(red, "g")}.',
    }


def circuito_19_60(s=1e6j):
    """La T de 19.60: 2 kΩ + 3 mH, 2 kΩ en la rama común, 3 kΩ + 1 nF."""
    c = Circuito(s)
    c.r('1', 'x', 2000)
    c.inductor('L', 'x', 'a', 3e-3)
    c.r('a', '0', 2000)
    c.r('a', 'y', 3000)
    c.c('y', '2', 1e-9)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_60():
    """[z] = [4 + j3, 2; 2, 5 − j] kΩ a ω = 10⁶ rad/s, recíproca.

    Z1 = z11 − z12 = 2 + j3 kΩ (2 kΩ y 3 mH), Z3 = z12 = 2 kΩ, Z2 = z22 − z12 = 3 − j1 kΩ (3 kΩ y 1/(10⁶·10³) =
    1 nF).
    """
    return {
        'rama de entrada': '2 kΩ en serie con 3 mH',
        'rama común': '2 kΩ',
        'rama de salida': '3 kΩ en serie con 1 nF',
        'metodo': 'Equivalente en T de una red recíproca, con jωL = j3 kΩ y 1/(ωC) = 1 kΩ a ω = 10⁶ rad/s.',
    }


def circuito_19_61(s=0j):
    """T de 1 Ω (1–a, a–2, a–0) puenteada por 1 Ω de 1 a 2."""
    c = Circuito(s)
    c.r('1', 'a', 1)
    c.r('a', '2', 1)
    c.r('a', '0', 1)
    c.r('1', '2', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_61():
    """T de tres resistores de 1 Ω puenteada por otro de 1 Ω entre los puertos.

    Puerto 2 abierto: del puerto 1 al nodo central hay dos caminos, el brazo de 1 Ω y el puente más el brazo de
    salida (2 Ω), y después la rama común: z11 = (1 ∥ 2) + 1 = 5/3 Ω. La red es simétrica.
    """
    red = red_de(circuito_19_61())
    return {
        **matriz('z', red.param('z'), prefijo='a) '),
        **matriz('h', red.param('h'), prefijo='b) '),
        **matriz('T', red.param('T'), prefijo='c) '),
        'metodo': 'Análisis nodal con un puerto abierto (z) y conversiones de la tabla 19.1; red simétrica y '
        'recíproca.',
    }


def circuito_19_62(s=0j):
    """Circuito del problema 19.62.

    10 kΩ de 1 a n, 30 kΩ de n a 0, AO con + en n, − en x y salida o; 50 kΩ de o a x; 20 kΩ de x a 0; 40 kΩ de
    o a 2.
    """
    c = Circuito(s)
    c.r('1', 'n', 10e3)
    c.r('n', '0', 30e3)
    c.opamp('AO', 'n', 'x', 'o')
    c.r('o', 'x', 50e3)
    c.r('x', '0', 20e3)
    c.r('o', '2', 40e3)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_62():
    """Problema 19.62.

    Divisor de 10 kΩ y 30 kΩ a la entrada no inversora de un amplificador no inversor (50 kΩ y 20 kΩ, ganancia
    3.5), con 40 kΩ en serie a la salida.

    z11 = 40 kΩ; z12 = 0 (nada vuelve a la entrada); z21 = 3.5·30 kΩ = 105 kΩ; z22 = 40 kΩ (la salida del AO es
    una fuente ideal). T desde z: A = z11/z21, B = Δz/z21, C = 1/z21, D = z22/z21.
    """
    red = red_de(circuito_19_62())
    return {
        **matriz('z', red.param('z')),
        **matriz('T', red.param('T')),
        'metodo': 'AO ideal (V+ = V−, sin corriente de entrada) con un puerto abierto; T con la tabla 19.1.',
    }


def circuito_19_63(s=0j):
    """4 Ω de 1 a 0, transformador ideal 1:3 de (1, 0) a (2, 0) con puntos arriba, 9 Ω de 2 a 0."""
    c = Circuito(s)
    c.r('1', '0', 4)
    c.trafo('T', '1', '0', '2', '0', 3)
    c.r('2', '0', 9)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_63():
    """4 Ω en paralelo con el primario de un transformador ideal 1:3 y 9 Ω en paralelo con el secundario.

    Puerto 2 abierto: los 9 Ω pasan al primario como 1 Ω: z11 = 4 ∥ 1 = 0.8 Ω y V2 = 3·V1. Puerto 1 abierto: los
    4 Ω pasan al secundario como 36 Ω: z22 = 9 ∥ 36 = 7.2 Ω.
    """
    red = red_de(circuito_19_63())
    return {
        **matriz('z', red.param('z')),
        'metodo': 'Impedancias reflejadas por el transformador (n² = 9) con un puerto abierto; '
        f'red {_reciproca(red)}.',
    }


def circuito_19_64(s=1000j):
    """20 kΩ de 1 a n, 1 µF de n a 0, 10 kΩ de n a m, AO con − en m, + a tierra y salida 2, 40 kΩ de m a 2."""
    c = Circuito(s)
    c.r('1', 'n', 20e3)
    c.c('n', '0', 1e-6)
    c.r('n', 'm', 10e3)
    c.opamp('AO', '0', 'm', '2')
    c.r('m', '2', 40e3)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_64():
    """20 kΩ en serie, 1 µF en derivación y un inversor (10 kΩ, 40 kΩ) cuya salida es el puerto 2, a ω = 1000 rad/s.

    La salida de un AO ideal es una fuente de tensión: V2 = −4·Vn sin importar I2, e I1 sólo depende de V1. Las
    dos ecuaciones de la red son I1 = g11·V1 y V2 = g21·V1.
    """
    red = red_de(circuito_19_64())
    return {
        'y, h': 'no existen',
        **matriz('g', red.param('g')),
        **matriz('z', red.param('z')),
        'metodo': 'Análisis nodal a ω = 1000 rad/s con el AO ideal; se buscan los conjuntos que existen.',
        'nota': 'Con un AO ideal la salida no se puede poner en corto ni imponerle una tensión: los parámetros y y '
        'h, que piden V2 = 0 o V2 independiente de V1, no existen. Se dan los g (g12 = g22 = 0) y los z, que '
        'describen la misma red; con un AO real (ganancia y resistencia de salida finitas) los y existirían.',
    }


# --- Sección 19.7: interconexión de redes ---


def circuito_19_65(s=0j):
    """Circuito del problema 19.65.

    El circuito tal como está dibujado: 2 Ω de 1 a 2, 2 Ω de 2 a u; el lazo cerrado une u con los dos extremos
    (l1, l2) del resistor horizontal de 1 Ω; 1 Ω de l2 a 0.
    """
    c = Circuito(s)
    c.r('1', '2', 2)
    c.r('2', 'u', 2)
    c.sensor('lazo1', 'u', 'l1')
    c.sensor('lazo2', 'u', 'l2')
    c.r('l1', 'l2', 1)
    c.r('l2', '0', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_65():
    """Problema 19.65.

    Red de arriba: 2 Ω en serie y 2 Ω en derivación; red de abajo: 1 Ω en serie y 1 Ω en derivación en la salida.
    Están en serie: los dos bornes inferiores de la de arriba son un solo nodo, unido por un lazo cerrado a los dos
    bornes superiores de la de abajo.

    Ese lazo pone en corto el resistor serie de la red de abajo, así que la condición de puerto no se cumple y los
    z no se suman. El circuito real es 2 Ω del puerto 1 al 2 y, del puerto 2 a tierra, 2 Ω + 1 Ω: z = [5, 3; 3, 3].
    """
    red = red_de(circuito_19_65())
    arriba = Red.de('z', [[4, 2], [2, 2]])
    abajo = Red.de('z', [[2, 1], [1, 1]])
    ingenuo = serie(arriba, abajo).param('y')
    return {
        **matriz('y', red.param('y')),
        'metodo': 'Análisis nodal del circuito completo tal como está dibujado (puerto en corto, 1 V en el otro).',
        'nota': f'La suma de los z ([4, 2; 2, 2] + [2, 1; 1, 1]) daría y11 = {_g4(ingenuo[0, 0])} S, '
        f'y12 = {_g4(ingenuo[0, 1])} S, y22 = {_g4(ingenuo[1, 1])} S, pero no es válida: el lazo une los '
        'dos bornes superiores de la red de abajo y cortocircuita su resistor serie de 1 Ω, de modo que la corriente '
        'que entra a esa red por un borne no sale por el otro del mismo puerto.',
    }


def red_19_66():
    """La red y (y12 = y21 = 0) en serie con la T degenerada de 100 Ω en la rama común."""
    return serie(Red.de('y', [[2e-3, 0], [0, 10e-3]]), Red.de('z', [[100, 100], [100, 100]]))


def problema_19_66():
    """Problema 19.66.

    Red y con y12 = y21 = 0, y11 = 2 mS, y22 = 10 mS, cuyos dos bornes inferiores van a un nodo común y de ahí a
    tierra por 100 Ω; fuente con 60 Ω, carga de 300 Ω.

    Es la conexión en serie de la red y (z = [500, 0; 0, 100] Ω) con la red de un resistor común de 100 Ω
    (z = [100, 100; 100, 100]): z = [600, 100; 100, 200]. Con V1 = Vs − 60·I1 y V2 = −300·I2,
    I2 = −0.2·I1 y Vs = 640·I1.
    """
    x = red_19_66().cargada(1.0, 60.0, 300.0)
    return {
        **matriz('z', red_19_66().param('z')),
        'Vo/Vs': numero(x['V2']),
        'metodo': 'Conexión en serie (suma de z) y red cargada con la fuente de 60 Ω y los 300 Ω.',
    }


def circuito_t(z1, z3, z2, s=0j, x='', c=None):
    """T de impedancias z1 (entrada), z3 (común) y z2 (salida), entre 1, 2 y 0 (o con nodos sufijados)."""
    c = c or Circuito(s)
    c.imp('1', 'm' + x, z1)
    c.imp('m' + x, '0', z3)
    c.imp('m' + x, '2', z2)
    return c


def problema_19_67():
    """Tres T iguales de 30 Ω (entrada), 10 Ω (común) y 40 Ω (salida) en paralelo.

    Cada una: z = [40, 10; 10, 50], y = z⁻¹; las tres en paralelo: y total = 3·y (todas comparten la línea inferior,
    así que la conexión es válida); T con la tabla: A = −y22/y21, B = −1/y21, C = −Δy/y21, D = −y11/y21.
    """
    una = red_de(circuito_t(30, 10, 40).puertos(('1', '0'), ('2', '0')))
    total = paralelo(una, una, una)
    return {
        **matriz('T', total.param('T')),
        'metodo': 'Conexión en paralelo (suma de y) y conversión a transmisión; AD − BC = 1.',
    }


def circuito_19_68(s=0j):
    """Las dos π en paralelo: 2 Ω y 1 Ω de 1 a 2, 2 Ω y 1 Ω de 1 a 0, 2 Ω y 1 Ω de 2 a 0."""
    c = Circuito(s)
    for r in (2, 1):
        c.r('1', '2', r)
        c.r('1', '0', r)
        c.r('2', '0', r)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_68():
    """Dos π en paralelo: una de 2 Ω en sus tres ramas y otra de 1 Ω.

    y de cada π: [1, −0.5; −0.5, 1] y [2, −1; −1, 2] S; en paralelo, y = [3, −1.5; −1.5, 3] S, y de ahí h
    (h11 = 1/y11, h12 = −y12/y11, h21 = y21/y11, h22 = Δy/y11).
    """
    pi2 = red_de(circuito_pi(0.5, 0.5, 0.5))
    pi1 = red_de(circuito_pi(1, 1, 1))
    total = paralelo(pi2, pi1)
    return {
        **matriz('h', total.param('h')),
        'metodo': 'Conexión en paralelo (suma de y) y conversión a h; las dos π comparten la línea inferior.',
    }


def circuito_19_69(s):
    """Circuito del problema 19.69.

    Arriba: 2 Ω de 1 a a, transformador ideal 2:1 (a–0 primario, b–0 secundario), 1 F de b a 2. Abajo: 2 Ω de 1 a
    2 y 1 H de 2 a 0.
    """
    c = Circuito(s)
    c.r('1', 'a', 2)
    c.trafo('T', 'a', '0', 'b', '0', 0.5)
    c.c('b', '2', 1)
    c.r('1', '2', 2)
    c.inductor('L', '2', '0', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def y_19_69():
    """Parámetros y en s de las dos redes y su suma.

    Arriba: Vp = 2·Vs, Is = −2·Ip; V1 = 2·I1 + 2·(V2 − I2/s) con I2 = −2·I1 da I1 = s(V1 − 2V2)/(2s + 4).
    Abajo: 2 Ω en serie y 1 H en derivación en la salida.
    """
    k = S / (2 * S + 4)
    arriba = [[k, -2 * k], [-2 * k, 4 * k]]
    abajo = [[Racional([0.5]), Racional([-0.5])], [Racional([-0.5]), 0.5 + 1 / S]]
    return [[arriba[i][j] + abajo[i][j] for j in range(2)] for i in range(2)]


def problema_19_69():
    """Problema 19.69.

    Dos redes en paralelo: arriba, 2 Ω, un transformador ideal 2:1 y 1 F en serie con el secundario; abajo, 2 Ω
    entre los puertos y 1 H del puerto 2 a tierra. Comparten la línea inferior.
    """
    return {
        **matriz('y', y_19_69(), sufijo='(s)'),
        'metodo': 'Suma de los y de las dos redes (paralelo), cada una con impedancias en s; el transformador '
        'refleja el capacitor al primario con n² = 4.',
    }


def problema_19_70():
    """Entradas en paralelo y salidas en serie de dos redes z: [25, 20; 5, 10] Ω y [50, 25; 25, 30] Ω.

    En la conexión paralelo-serie se suman los g: g = [1, −z12; z21, Δz]/z11 de cada una.
    """
    a = Red.de('z', [[25, 20], [5, 10]])
    b = Red.de('z', [[50, 25], [25, 30]])
    return {
        **matriz('g', paralelo_serie(a, b).param('g')),
        'metodo': 'Conexión paralelo-serie: suma de los parámetros g de las dos redes (g desde z con la tabla 19.1).',
        'nota': 'Se supone que las dos redes cumplen la condición de puerto en la conexión (cajas de dos puertos).',
    }


def circuito_19_71(s=0j):
    """Circuito del problema 19.71.

    El circuito completo: T de 8 Ω, 10 Ω y 6 Ω entre 1, 2 y g = 0 (el borne − del puerto 1); 4 Ω de 1 a q,
    5 Ω de q a 0, primario de q (punto) a p, 2 Ω de p a 0; secundario 1:2 de 0 (punto) a 2m (borne − del puerto 2).
    """
    c = Circuito(s)
    c.r('1', 'x', 8)
    c.r('x', '0', 10)
    c.r('x', '2', 6)
    c.r('1', 'q', 4)
    c.r('q', '0', 5)
    c.trafo('T', 'q', 'p', '0', '2m', 2)
    c.r('p', '0', 2)
    return c.puertos(('1', '0'), ('2', '2m'))


def _red_inferior_19_71():
    """La red de abajo sola: 4 Ω, 5 Ω, primario con 2 Ω en serie y secundario 1:2 como puerto 2."""
    c = Circuito()
    c.r('1', 'q', 4)
    c.r('q', '0', 5)
    c.trafo('T', 'q', 'p', 's', '0', 2)
    c.r('p', '0', 2)
    return red_de(c.puertos(('1', '0'), ('s', '0')))


def problema_19_71():
    """Problema 19.71.

    Dos redes con las entradas en paralelo y las salidas en serie: arriba una T de 8 Ω, 10 Ω y 6 Ω; abajo 4 Ω en
    serie, 5 Ω en derivación y el primario de un transformador 1:2 con 2 Ω en serie, cuyo secundario forma la
    parte inferior del puerto 2.

    g de cada red, suma (paralelo-serie) y z = [1, −g12; g21, Δg]/g11; se comprueba con el análisis nodal del
    circuito completo.
    """
    arriba = red_de(circuito_t(8, 10, 6).puertos(('1', '0'), ('2', '0')))
    suma = paralelo_serie(arriba, _red_inferior_19_71())
    return {
        **matriz('z', suma.param('z')),
        'metodo': 'Suma de los g (entradas en paralelo, salidas en serie) y conversión a z; el análisis nodal del '
        'circuito completo da el mismo resultado, porque el transformador aísla el secundario.',
    }


def problema_19_72():
    """Entradas en serie y salidas en paralelo de dos redes h: [25 Ω, 4; −4, 1 S] y [16 Ω, 1; −1, 0.5 S].

    En la conexión serie-paralelo se suman los h: h = [41, 5; −5, 1.5]; z = [Δh, h12; −h21, 1]/h22.
    """
    a = Red.de('h', [[25, 4], [-4, 1]])
    b = Red.de('h', [[16, 1], [-1, 0.5]])
    return {
        **matriz('z', serie_paralelo(a, b).param('z')),
        'metodo': 'Conexión serie-paralelo: suma de los h y conversión a z con la tabla 19.1.',
        'nota': 'Se supone que las dos redes cumplen la condición de puerto en la conexión.',
    }


def circuito_19_73(s=0j):
    """Tres copias de la red de 19.6 en cascada, cada fuente controlada por la corriente de entrada de su etapa."""
    c = Circuito(s)
    nodos = ['1', 'n1', 'n2', '2']
    for k in range(3):
        a, b = nodos[k], nodos[k + 1]
        c.sensor(f'i{k}', a, f'e{k}')
        c.r(f'e{k}', f'a{k}', 5)
        c.r(f'a{k}', '0', 20)
        c.r(f'a{k}', f'b{k}', 10)
        c.ccvs(f'H{k}', b, f'b{k}', f'i{k}', 4)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_73():
    """Tres copias de la red de 19.6 (z = [25, 20; 24, 30] Ω) en cascada: T total = T³ y z desde T."""
    una = red_de(circuito_19_6())
    total = cascada(una, una, una)
    return {
        **matriz('z', total.param('z')),
        'metodo': 'T de una etapa desde z (A = z11/z21, …), elevada al cubo, y vuelta a z.',
    }


def t_19_74():
    """T en s: derivación 1, serie s, derivación s, serie s, derivación 1 + s."""
    return cascada_s(derivacion_s(1), serie_s(S), derivacion_s(S), serie_s(S), derivacion_s(1 + S))


def circuito_19_74(s):
    """1 Ω de 1 a 0, 1 H de 1 a a, 1 F de a a 0, 1 H de a a 2, 1 Ω y 1 F de 2 a 0."""
    c = Circuito(s)
    c.r('1', '0', 1)
    c.inductor('L1', '1', 'a', 1)
    c.c('a', '0', 1)
    c.inductor('L2', 'a', '2', 1)
    c.r('2', '0', 1)
    c.c('2', '0', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_74():
    """Escalera en s: 1 Ω en derivación, 1 H en serie, 1 F en derivación, 1 H en serie y 1 Ω ∥ 1 F en la salida.

    Cascada de los cinco bloques de 19.43.
    """
    return {
        **matriz('T', t_19_74(), sufijo='(s)'),
        'metodo': 'Producto de las matrices de transmisión de los bloques serie y derivación; AD − BC = 1.',
    }


def red_19_75():
    """Na (z = [8, 6; 4, 5] Ω) en cascada con Nb (y = [8, −4; 2, 10] S)."""
    return cascada(Red.de('z', [[8, 6], [4, 5]]), Red.de('y', [[8, -4], [2, 10]]))


def problema_19_75():
    """Na con [z] = [8, 6; 4, 5] Ω y Nb con [y] = [8, −4; 2, 10] S en cascada; fuente ideal Vi y carga de 2 Ω.

    Ta = [z11, Δz; 1, z22]/z21 y Tb = −[y22, 1; Δy, y11]/y21; T = Ta·Tb; y desde T. b) Vo/Vi = ZL/(A·ZL + B).
    """
    red = red_19_75()
    x = red.cargada(1.0, 0.0, 2.0)
    return {
        **matriz('y', red.param('y'), prefijo='a) '),
        'b) Vo/Vi': numero(x['V2']),
        'metodo': 'Cascada: producto de las matrices de transmisión; ganancia de la red cargada con 2 Ω.',
    }


# --- Sección 19.8: cálculo de los parámetros con un simulador ---


def circuito_19_76(s=0j):
    """Circuito del problema 19.76.

    6 Ω de 1 a 0, 1 Ω de 1 a a, 4 Ω de a a b, 4 Ω de b a c, 1 Ω de c a 2, 6 Ω de 2 a 0, 8 Ω de a a c, 10 Ω de
    a, b y c a m, 2 Ω de m a 0.
    """
    c = Circuito(s)
    for a, b, r in (
        ('1', '0', 6),
        ('1', 'a', 1),
        ('a', 'b', 4),
        ('b', 'c', 4),
        ('c', '2', 1),
        ('2', '0', 6),
        ('a', 'c', 8),
        ('a', 'm', 10),
        ('b', 'm', 10),
        ('c', 'm', 10),
        ('m', '0', 2),
    ):
        c.r(a, b, r)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_76():
    """Problema 19.76.

    Red resistiva simétrica: 6 Ω en cada puerto, 1 Ω, dos de 4 Ω y 1 Ω en serie, 8 Ω puenteando los dos de 4 Ω,
    y tres de 10 Ω de los nodos intermedios a un nodo común que baja a tierra por 2 Ω.
    """
    red = red_de(circuito_19_76())
    return {
        **matriz('z', red.param('z')),
        'metodo': 'Análisis nodal con un puerto abierto y 1 A en el otro (en ngspice, .op con fuentes de 1 A).',
    }


def circuito_19_77(s=1j):
    """Circuito del problema 19.77.

    Puente: puerto 1 entre t (arriba) y 0 (abajo), puerto 2 entre l (izquierda, +) y r (derecha, −); 1 F de t a
    l, 1 Ω de t a r, 2 Ω de l a 0, 1 H de r a 0.
    """
    c = Circuito(s)
    c.c('1', 'l', 1)
    c.r('1', 'r', 1)
    c.r('l', '0', 2)
    c.inductor('L', 'r', '0', 1)
    return c.puertos(('1', '0'), ('l', 'r'))


def problema_19_77():
    """Problema 19.77.

    Puente de 1 F, 1 Ω, 2 Ω y 1 H: el puerto 1 entre los vértices superior e inferior y el puerto 2 entre los
    laterales (+ a la izquierda), a ω = 1 rad/s.
    """
    red = red_de(circuito_19_77())
    return {
        **matriz('h', red.param('h')),
        'metodo': 'Análisis nodal a ω = 1 rad/s con la salida en corto y la entrada abierta (en ngspice, .ac).',
    }


def circuito_19_78(s=4j):
    """4 Ω de 1 a a, 4 Ω de a a 2, 1/8 F de a a 0 y 1 H de 1 a 2."""
    c = Circuito(s)
    c.r('1', 'a', 4)
    c.r('a', '2', 4)
    c.c('a', '0', 1 / 8)
    c.inductor('L', '1', '2', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_78():
    """T de 4 Ω, 1/8 F (común) y 4 Ω, puenteada por 1 H, a ω = 4 rad/s (−j2 Ω y j4 Ω)."""
    red = red_de(circuito_19_78())
    return {
        **matriz('h', red.param('h')),
        'metodo': 'Análisis nodal a ω = 4 rad/s con la salida en corto y la entrada abierta.',
    }


def circuito_19_79(s=2j):
    """1 Ω de 1 a a, 2 H de a a 0, 2 Ω de a a b, 0.25 F de b a 2, 4 Ω de 2 a 0."""
    c = Circuito(s)
    c.r('1', 'a', 1)
    c.inductor('L', 'a', '0', 2)
    c.r('a', 'b', 2)
    c.c('b', '2', 0.25)
    c.r('2', '0', 4)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_79():
    """1 Ω en serie, 2 H en derivación, 2 Ω y 0.25 F en serie y 4 Ω en derivación en la salida, a ω = 2 rad/s."""
    red = red_de(circuito_19_79())
    return {
        **matriz('z', red.param('z')),
        'metodo': 'Análisis nodal a ω = 2 rad/s (j4 Ω y −j2 Ω) con un puerto abierto.',
    }


def problema_19_80():
    """La red de 19.7, ahora con el simulador: los mismos parámetros z."""
    red = red_de(circuito_19_7())
    return {
        **matriz('z', red.param('z')),
        'metodo': 'Como en 19.7; ngspice (.op con 1 A en un puerto y el otro abierto) da los mismos valores.',
    }


def problema_19_81():
    """La red de 19.26, ahora con el simulador: los mismos parámetros y."""
    red = red_de(circuito_19_26())
    return {
        **matriz('y', red.param('y')),
        'metodo': 'Como en 19.26; ngspice (.op con 1 V en un puerto y el otro en corto) da los mismos valores.',
    }


def problema_19_82():
    """La red de 19.31, ahora con el simulador: los mismos parámetros h."""
    red = red_de(circuito_19_31())
    return {
        **matriz('h', red.param('h')),
        'metodo': 'Como en 19.31; ngspice da los mismos valores.',
    }


def problema_19_83():
    """La red de 19.47, ahora con el simulador: tampoco hay parámetros de transmisión."""
    red = red_de(circuito_19_47())
    return {
        'A, B, C, D': 'no existen',
        **matriz('z', red.param('z')),
        'metodo': 'Como en 19.47: con la salida abierta y 1 V en la entrada, ngspice da V2 = 0, y A = V1/V2 no '
        'existe.',
        'nota': 'La fuente 5·Vx en paralelo con el resistor de Vx anula Vx; el simulador muestra lo mismo que el '
        'análisis a mano.',
    }


def circuito_19_84(s=0j):
    """2 Ω de 1 a 0, 1 Ω de 1 a m, 1 Ω de m a 2, 1 Ω de 1 a 2 (Vo = V1 − V2), fuente Vo/2 de m a 0, 2 Ω de 2 a 0."""
    c = Circuito(s)
    c.r('1', '0', 2)
    c.r('1', 'm', 1)
    c.r('m', '2', 1)
    c.r('1', '2', 1)
    c.vccs('m', '0', '1', '2', 0.5)
    c.r('2', '0', 2)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_84():
    """Problema 19.84.

    2 Ω en cada puerto; entre los puertos, dos de 1 Ω en serie con un nodo central del que baja una fuente de
    corriente Vo/2, y otro de 1 Ω en paralelo con ellos, cuya tensión es Vo.
    """
    red = red_de(circuito_19_84())
    return {
        **matriz('T', red.param('T')),
        'metodo': f'Análisis nodal con la salida abierta y en corto (ngspice: .op con una fuente G); '
        f'red {_reciproca(red, "T")}.',
    }


def circuito_19_85(s=1j):
    """1 H de 1 a 0, 1 Ω de 1 a a, 1 F de a a 0, 1 H de a a 2, 1 F de 2 a 0, 1 Ω de 1 a 2."""
    c = Circuito(s)
    c.inductor('L1', '1', '0', 1)
    c.r('1', 'a', 1)
    c.c('a', '0', 1)
    c.inductor('L2', 'a', '2', 1)
    c.c('2', '0', 1)
    c.r('1', '2', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_85():
    """Problema 19.85.

    1 H en la entrada, 1 Ω y 1 H en serie con 1 F en el nodo intermedio, 1 F en la salida, y 1 Ω entre los
    puertos, a ω = 1 rad/s.
    """
    red = red_de(circuito_19_85())
    return {
        **matriz('T', red.param('T')),
        'metodo': 'Análisis nodal a ω = 1 rad/s con la salida abierta y en corto; AD − BC = 1.',
    }


def circuito_19_86(s=0j):
    """1 Ω de 1 a 0, 2 Ω de 1 a a, 3 Ω de a a 2 y una fuente 5·ix de 0 a 2 (ix = I1); la de 2 A se anula."""
    c = Circuito(s)
    c.r('1', '0', 1)
    c.r('1', 'a', 2)
    c.r('a', '2', 3)
    c.cccs('0', '2', 'I1', 5)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_86():
    """Problema 19.86.

    1 Ω en derivación, 2 Ω en serie, una fuente independiente de 2 A hacia tierra, 3 Ω en serie y una fuente
    5·ix que entra al puerto 2 desde tierra, con ix la corriente de entrada.

    Los parámetros describen la parte lineal sin fuentes independientes: la de 2 A se abre.
    """
    red = red_de(circuito_19_86())
    return {
        **matriz('g', red.param('g')),
        'metodo': 'Análisis nodal con la salida abierta (g11, g21) y la entrada en corto (g12, g22).',
        'nota': 'La fuente independiente de 2 A no forma parte de los parámetros (se anula, queda abierta); en la '
        'red real agrega términos constantes a las ecuaciones de los puertos.',
    }


def circuito_19_87(s=1j):
    """1 Ω de 1 a a, −j2 Ω de a a 0, 1 Ω y j2 Ω en paralelo de a a b, −j2 Ω de b a 0, 1 Ω de b a 2."""
    c = Circuito(s)
    c.imp('1', 'a', 1)
    c.imp('a', '0', -2j)
    c.imp('a', 'b', 1)
    c.imp('a', 'b', 2j)
    c.imp('b', '0', -2j)
    c.imp('b', '2', 1)
    return c.puertos(('1', '0'), ('2', '0'))


def problema_19_87():
    """1 Ω en serie, −j2 Ω en derivación, 1 Ω ∥ j2 Ω en serie, −j2 Ω en derivación y 1 Ω en serie, a ω = 1 rad/s."""
    red = red_de(circuito_19_87())
    return {
        **matriz('t', red.param('t')),
        'metodo': 'Puerto 1 abierto (a, c) y en corto (b, d) con 1 V en el puerto 2; red simétrica y recíproca.',
    }


# --- Sección 19.9: aplicaciones ---


def problema_19_88():
    """Amplificador de emisor común descrito con parámetros y, fuente con Rs (Ys = 1/Rs) y carga RL (YL = 1/RL).

    Con I2 = −YL·V2, la segunda ecuación y da Av = V2/V1 = −y21/(y22 + YL); en la primera,
    I1 = (y11 − y12·y21/(y22 + YL))·V1, de donde Zent = V1/I1 y Ai = I2/I1 = −YL·V2/I1. Para Zsal se anula la
    fuente (I1 = −Ys·V1) y se despeja V2/I2 de las dos ecuaciones.
    """
    return {
        'Zent': r'$\frac{\mathbf{y}_{22} + Y_L}{\Delta_y + \mathbf{y}_{11}Y_L}$',
        'Zsal': r'$\frac{\mathbf{y}_{11} + Y_s}{\Delta_y + \mathbf{y}_{22}Y_s}$',
        'Ai = I2/I1': r'$\frac{\mathbf{y}_{21}Y_L}{\Delta_y + \mathbf{y}_{11}Y_L}$',
        'Av = V2/V1': r'$-\frac{\mathbf{y}_{21}}{\mathbf{y}_{22} + Y_L}$',
        'metodo': 'Ecuaciones y con la carga (I2 = −V2/RL) y, para Zsal, con la fuente anulada (I1 = −V1/Rs).',
        'nota': 'YL = 1/RL, Ys = 1/Rs y Δy = y11·y22 − y12·y21; en emisor común y11 = yie, y12 = yre, y21 = yfe y '
        'y22 = yoe.',
    }


def transistor(hie, hre, hfe, hoe):
    """Red de dos puertos de un transistor en emisor común dado por sus parámetros h."""
    return Red.de('h', [[hie, hre], [hfe, hoe]])


def problema_19_89():
    """Transistor con hie = 2640 Ω, hre = 2.6·10⁻⁴, hfe = 72, hoe = 16 µS, RL = 100 kΩ.

    Av = −hfe·RL/(hie + Δh·RL), con Δh = hie·hoe − hre·hfe = 0.02352: Av = −7.2·10⁶/4992.
    """
    x = transistor(2640, 2.6e-4, 72, 16e-6).cargada(1.0, 0.0, 100e3)
    av = x['V2'] / x['V1']
    return {
        'Av': numero(av),
        'ganancia [dB]': numero(20 * math.log10(abs(av))),
        'metodo': 'Av = V2/V1 de la red h cargada con RL; en decibeles, 20·log10|Av|.',
        'nota': 'El signo menos de Av indica la inversión de fase del emisor común; los decibeles usan el módulo.',
    }


def problema_19_90():
    """Transistor con hfe = 120, hie = 2 kΩ, hre = 10⁻⁴, hoe = 20 µS; Zent = 1.5 kΩ; fuente de 4 mV con 600 Ω.

    a) Zent = hie − hre·hfe·RL/(1 + hoe·RL) = 1500 da 0.012·RL = 500·(1 + 2·10⁻⁵·RL), RL = 250 kΩ.
    b) Av = −hfe·RL/(hie + Δh·RL), Ai = hfe/(1 + hoe·RL), Zsal = (Rs + hie)/[(Rs + hie)·hoe − hre·hfe].
    c) V1 = 4 mV·1500/2100 y Vcarga = Av·V1.
    """
    hie, hre, hfe, hoe = 2e3, 1e-4, 120, 20e-6
    rl = (hie - 1500) / (hre * hfe - (hie - 1500) * hoe)
    red = transistor(hie, hre, hfe, hoe)
    x = red.cargada(4e-3, 600.0, rl)
    return {
        'a) RL [Ω]': numero(rl),
        'b) Av': numero(x['V2'] / x['V1']),
        'b) Ai': numero(x['I2'] / x['I1']),
        'b) Zsal [Ω]': numero(red.thevenin2(0.0, 600.0)[1]),
        'c) Vcarga [V]': numero(x['V2']),
        'metodo': 'Fórmulas de la red h cargada (sección 19.9); RL se despeja de la de Zent, que es lineal en RL.',
        'nota': 'Av = V2/V1 y Ai = I2/I1 con I2 la corriente que entra al colector, como en el libro.',
    }


def problema_19_91():
    """Transistor con hfe = 80, hie = 1.2 kΩ, hre = 1.5·10⁻⁴, hoe = 20 µS; Rs = 2 kΩ y RL = 2.4 kΩ.

    Red h cargada; la ganancia pedida es desde la fuente, Vo/Vs, y la corriente Io baja por la carga (Io = −I2).
    """
    red = transistor(1.2e3, 1.5e-4, 80, 20e-6)
    x = red.cargada(1.0, 2e3, 2.4e3)
    return {
        'a) Av = Vo/Vs': numero(x['V2']),
        'b) Ai = Io/Ii': numero(-x['I2'] / x['I1']),
        'c) Zent [Ω]': numero(x['V1'] / x['I1']),
        'd) Zsal [Ω]': numero(red.thevenin2(0.0, 2e3)[1]),
        'metodo': 'Ecuaciones h con V1 = Vs − 2000·I1 y V2 = −2400·I2; Zsal con Vs anulada.',
        'nota': 'En la figura Io baja por la carga, es decir, sale del colector: Io = −I2 y Ai es negativa. Con la '
        'convención del libro (I2 entrando al colector) sería +76.34.',
    }


def circuito_transistor_re(hie, hre, hfe, hoe, re, s=0j):
    """Transistor (modelo h de emisor común entre b, c y e) con RE de e a tierra; puertos (b, 0) y (c, 0)."""
    c = Circuito(s)
    c.sensor('ib', 'b', 'b1')
    c.r('b1', 'x', hie)
    c.vcvs('Ehre', 'x', 'e', 'c', 'e', hre)
    c.cccs('c', 'e', 'ib', hfe)
    c.adm('c', 'e', hoe)
    c.r('e', '0', re)
    return c.puertos(('b', '0'), ('c', '0'))


def _amplificador_re(hie, hre, hfe, hoe, rs, re, rc):
    """Av, Ai, Zent y Zsal de un emisor común con RE sin desacoplar, fuente con Rs y carga Rc."""
    red = red_de(circuito_transistor_re(hie, hre, hfe, hoe, re))
    x = red.cargada(1.0, rs, rc)
    return {
        'Av = Vc/Vb': numero(x['V2'] / x['V1']),
        'Ai = Ic/Ib': numero(x['I2'] / x['I1']),
        'Zent [Ω]': numero(x['V1'] / x['I1']),
        'Zsal [Ω]': numero(red.thevenin2(0.0, rs)[1]),
        'Vo/Vs': numero(x['V2']),
        'metodo': 'Modelo h del transistor con el resistor de emisor; red de dos puertos base-tierra y '
        'colector-tierra resuelta por análisis nodal, cargada con la fuente y la carga.',
        'nota': 'Como en la sección 19.9, Av = V2/V1 (colector/base), Ai = I2/I1 (corriente que entra al colector '
        'sobre la de base) y Zsal es la de Thevenin vista desde la carga con Vs anulada; Vo/Vs es la ganancia desde '
        'la fuente.',
    }


def problema_19_92():
    """Transistor con hie = 4 kΩ, hre = 10⁻⁴, hfe = 100, hoe = 30 µS; Rs = 1.2 kΩ, RE = 240 Ω y carga de 4 kΩ."""
    return _amplificador_re(4e3, 1e-4, 100, 30e-6, 1.2e3, 240, 4e3)


def problema_19_93():
    """Transistor con hie = 2 kΩ, hre = 2.5·10⁻⁴, hfe = 150, hoe = 10 µS; Rs = 1 kΩ, RE = 0.2 kΩ, carga de 3.8 kΩ."""
    resultado = _amplificador_re(2e3, 2.5e-4, 150, 10e-6, 1e3, 200, 3.8e3)
    resultado['nota'] += (
        ' Zsal resulta negativa con estos datos: la realimentación interna hre·hfe = 0.0375 supera a (Rs + hie)·hoe = '
        '0.03 (sin RE la fórmula del libro ya daría 3000/(0.03 − 0.0375) < 0), y el resistor de emisor no alcanza a '
        'compensarla. Es el resultado del modelo con los valores impresos.'
    )
    return resultado


def problema_19_94():
    """Dos etapas iguales con [h] = [200 Ω, 0; 100, 10⁻⁶ S] en cascada y carga de 4 kΩ.

    T de cada etapa: [−Δh, −h11; −h22, −1]/h21; total T², y Av = ZL/(A·ZL + B), Zent = (A·ZL + B)/(C·ZL + D).
    """
    etapa = transistor(200, 0, 100, 1e-6)
    total = cascada(etapa, etapa)
    x = total.cargada(1.0, 0.0, 4e3)
    return {
        'Av': numero(x['V2'] / x['V1']),
        'Zent [Ω]': numero(x['V1'] / x['I1']),
        'metodo': 'Cascada de las dos etapas (producto de matrices de transmisión) cargada con 4 kΩ.',
    }


def fraccion_continua(num, den):
    """Cocientes k·s de la fracción continua de num/den alrededor de s → ∞ (primera forma de Cauer).

    Cada paso divide el polinomio de mayor grado por el otro: el cociente es k·s y el resto sigue. Devuelve la lista
    de los k (alternan impedancia y admitancia).
    """
    a, b = _poli(num), _poli(den)
    cocientes = []
    while np.any(b.coeffs) and b.order >= 0:
        q, resto = np.polydiv(a.coeffs, b.coeffs)
        q = _poli(q)
        cocientes.append(float(q.coeffs[0]) if q.order == 1 else float('nan'))
        resto = _poli(np.where(np.abs(resto) <= 1e-9 * np.max(np.abs(a.coeffs)), 0, resto))
        if not np.any(resto.coeffs):
            break
        a, b = b, resto
    return cocientes


def escalera_19_95():
    """Escalera del problema 19.95.

    Elementos de 19.95: desde el puerto 2, L = 1 H en serie, C = 0.2 F en derivación, L = 25/17 H en serie y
    C = 17/40 F en serie hasta el puerto 1 (y22 se mide con el puerto 1 en corto).
    """
    return fraccion_continua([1, 0, 10, 0, 8], [1, 0, 5, 0])


def t_19_95():
    """T en s de la escalera de 19.95, del puerto 1 al 2."""
    l1, c2, l3, c4 = escalera_19_95()
    return cascada_s(serie_s(1 / (c4 * S)), serie_s(l3 * S), derivacion_s(c2 * S), serie_s(l1 * S))


def problema_19_95():
    """y22 = (s³ + 5s)/(s⁴ + 10s² + 8): la admitancia vista desde el puerto 2 con el puerto 1 en corto.

    1/y22 = s + (5s² + 8)/(s³ + 5s): 1 H en serie. (s³ + 5s)/(5s² + 8) = 0.2s + 3.4s/(5s² + 8): 0.2 F en derivación.
    (5s² + 8)/(3.4s) = (25/17)s + 1/[(17/40)s]: 25/17 H en serie y 17/40 F en serie hasta el puerto 1.
    """
    l1, c2, l3, c4 = escalera_19_95()
    return {
        'L junto al puerto 2 [H]': l1,
        'C en derivación [F]': c2,
        'L en serie [H]': l3,
        'C en serie junto al puerto 1 [F]': c4,
        'metodo': 'Fracción continua de 1/y22 (forma de Cauer): cada cociente k·s es un elemento serie o derivación.',
        'nota': 'Orden desde el puerto 2: 1 H en serie, 0.2 F en derivación, 1.471 H en serie y 0.425 F en serie '
        'hasta el puerto 1. Sólo se pide y22, así que hay otras escaleras válidas.',
    }


BUTTERWORTH_4 = [1, 2.613, 3.414, 2.613, 1]


def escalera_19_96():
    """Elementos de 19.96 (Butterworth de cuarto orden, carga de 1 Ω): fracción continua de y22 = par/impar."""
    d = np.array(BUTTERWORTH_4, dtype=float)
    par = d * np.array([1, 0, 1, 0, 1])
    impar = d * np.array([0, 1, 0, 1, 0])
    return fraccion_continua(par, impar[1:])


def t_19_96():
    """T en s de la escalera de 19.96, de la fuente a la carga: L1, C2, L3 y C4."""
    c4, l3, c2, l1 = escalera_19_96()
    return cascada_s(serie_s(l1 * S), derivacion_s(c2 * S), serie_s(l3 * S), derivacion_s(c4 * S))


def problema_19_96():
    """H(s) = 1/(s⁴ + 2.613s³ + 3.414s² + 2.613s + 1), pasabajas de Butterworth de cuarto orden.

    Como en el ejemplo 19.18 (fuente ideal, carga de 1 Ω): H = −y21/(1 + y22), con el denominador partido en su
    parte par (s⁴ + 3.414s² + 1) y su parte impar (2.613s³ + 2.613s); y22 = par/impar. La fracción continua de y22
    da, desde la carga, C4 en derivación, L3 en serie, C2 en derivación y L1 en serie.
    """
    c4, l3, c2, l1 = escalera_19_96()
    return {
        'L1 (serie, junto a la fuente) [H]': l1,
        'C2 (derivación) [F]': c2,
        'L3 (serie) [H]': l3,
        'C4 (derivación, junto a la carga) [F]': c4,
        'metodo': 'Síntesis de la sección 19.9: y22 = parte par/parte impar del denominador y fracción continua.',
        'nota': 'El enunciado imprime «2.613s²» en el segundo término; debe ser 2.613s³, porque el polinomio de '
        'Butterworth de cuarto orden tiene los coeficientes 1, 2.613, 3.414, 2.613 y 1. Se supone fuente ideal y '
        'carga de 1 Ω, como en el ejemplo del libro.',
    }


def escalera_19_97():
    """C1, L2 y C3 de 19.97: H = s³/[s³ + (1/C1 + 1/C3)s² + s/(C1·L2) + 1/(C1·L2·C3)] con la carga de 1 Ω."""
    c3 = 12 / 24  # 1/C3 = [1/(C1·L2·C3)]/[1/(C1·L2)]
    c1 = 1 / (6 - 1 / c3)
    l2 = 1 / (12 * c1)
    return c1, l2, c3


def t_19_97():
    """T en s de la escalera de 19.97: C1 en serie, L2 en derivación, C3 en serie."""
    c1, l2, c3 = escalera_19_97()
    return cascada_s(serie_s(1 / (c1 * S)), derivacion_s(1 / (l2 * S)), serie_s(1 / (c3 * S)))


def problema_19_97():
    """Escalera de la figura: C1 en serie, L2 en derivación, C3 en serie y la carga de 1 Ω.

    Con la matriz de transmisión de los tres bloques, H = 1/(A + B) para la carga de 1 Ω, y resulta
    H = s³/[s³ + (1/C1 + 1/C3)s² + s/(C1·L2) + 1/(C1·L2·C3)]. Igualando con s³ + 6s² + 12s + 24: 1/C3 = 24/12 = 2,
    1/C1 = 6 − 2 = 4 y L2 = 1/(12·C1).
    """
    c1, l2, c3 = escalera_19_97()
    return {
        'C1 [F]': c1,
        'L2 [H]': l2,
        'C3 [F]': c3,
        'metodo': 'Se iguala la H de la escalera (transmisión en cascada, carga de 1 Ω) con la pedida, coeficiente a '
        'coeficiente.',
        'nota': 'El enunciado imprime el denominador como s³ + 6s + 12s + 24; se toma s³ + 6s² + 12s + 24. Tal como '
        'está impreso (sin término en s²) no se puede realizar con esta escalera, porque el coeficiente de s² es '
        '1/C1 + 1/C3, siempre positivo.',
    }


def red_19_98():
    """Las dos etapas iguales de 19.98 en cascada."""
    etapa = Red.de('h', [[2e3, 0.004], [200, 500e-6]])
    return cascada(etapa, etapa)


def problema_19_98():
    """Dos bloques iguales con [h] = [2 kΩ, 0.004; 200, 500 µS] en cascada, fuente con 1 Ω y carga de 20 kΩ.

    T total = T², y la red cargada da Vo/Vs = ZL/[A·ZL + B + Rs·(C·ZL + D)]; Vs = 16 V/(Vo/Vs).
    """
    x = red_19_98().cargada(1.0, 1.0, 20e3)
    return {
        'Vo/Vs': numero(x['V2']),
        'Vs [V]': numero(16 / x['V2']),
        'metodo': 'Cascada de los dos bloques (producto de matrices de transmisión) con la fuente de 1 Ω y la carga.',
        'nota': 'El signo de Vs resulta de las dos inversiones de fase: la ganancia de cada etapa es negativa y la '
        'de las '
        'dos juntas, positiva.',
    }


# --- Problemas de mayor extensión ---


def problema_19_99():
    """Problema 19.99.

    T (Z1 de a a n, Z2 de n a c, Z3 de n a la línea inferior b-d) y π (Zb entre a y c, Zc del lado a-b, Za del
    lado c-d), equivalentes.

    z de la T: [Z1 + Z3, Z3; Z3, Z2 + Z3]. z de la π, con Σ = Za + Zb + Zc: z11 = Zc(Za + Zb)/Σ, z12 = z21 = ZaZc/Σ,
    z22 = Za(Zb + Zc)/Σ. Igualando: Z3 = ZcZa/Σ, Z1 = z11 − z12 = ZbZc/Σ y Z2 = z22 − z12 = ZaZb/Σ. Con estas tres,
    Z1Z2 + Z2Z3 + Z3Z1 = ZaZbZc(Za + Zb + Zc)/Σ² = ZaZbZc/Σ, y al dividir por cada una resulta la rama de la π opuesta.
    """
    return {
        'Δ → Y (9.68)': r'$\mathbf{Z}_1 = \frac{\mathbf{Z}_b\mathbf{Z}_c}{\Sigma},\ '
        r'\mathbf{Z}_2 = \frac{\mathbf{Z}_a\mathbf{Z}_b}{\Sigma},\ '
        r'\mathbf{Z}_3 = \frac{\mathbf{Z}_c\mathbf{Z}_a}{\Sigma},\ '
        r'\Sigma = \mathbf{Z}_a + \mathbf{Z}_b + \mathbf{Z}_c$',
        'Y → Δ (9.67)': r'$\mathbf{Z}_a = \frac{N}{\mathbf{Z}_1},\ \mathbf{Z}_b = \frac{N}{\mathbf{Z}_3},\ '
        r'\mathbf{Z}_c = \frac{N}{\mathbf{Z}_2},\ N = \mathbf{Z}_1\mathbf{Z}_2 + \mathbf{Z}_2\mathbf{Z}_3 + '
        r'\mathbf{Z}_3\mathbf{Z}_1$',
        'metodo': 'Se igualan los parámetros z de las dos redes (la T da z directamente; la π, con divisores) y se '
        'despejan las impedancias de una en función de las de la otra.',
        'nota': 'Son las ecuaciones (9.67) y (9.68): cada rama de la π es N dividido por la rama de la T que no la '
        'toca, y cada rama de la T es el producto de las dos ramas de la π que llegan a su nodo sobre Σ. Con las '
        'letras de la figura 19.135, Zb (entre a y c) queda frente a Z3 y Zc (del lado a-b) frente a Z2, por eso '
        'Z2 y Z3 aparecen intercambiados respecto de la numeración del capítulo 9, en la que Za, Zb y Zc quedan '
        'frente a Z1, Z2 y Z3.',
    }

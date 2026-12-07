"""Soluciones de los problemas de fin de capítulo del capítulo 16, «Aplicaciones de la transformada de Laplace».

Cada función problema_16_N() resuelve un problema y devuelve un dict con las magnitudes pedidas, más 'metodo' y, si
corresponde, 'nota'. Las transformadas y las funciones del tiempo van como texto entre signos de dólar; como en el
libro, una respuesta del tiempo vale para t > 0 (o t ≥ 0) y f(t) significa f(t)u(t). Junto a cada función del tiempo
va su valor en uno o dos instantes, para que se pueda comprobar sin reescribir la fórmula.

Las cuentas se hacen sin álgebra simbólica, con piezas propias:

- Transformada, Termino, inversa() y Senal: la transformada como suma de términos K·N(s)/D(s)·e^(−Ts), su inversa por
  fracciones parciales (residuos con la serie de Taylor en cada polo) y la función del tiempo resultante, con su
  texto KaTeX y su valor numérico (las mismas piezas del capítulo 15).
- Circuito: el análisis nodal modificado del circuito transformado. Cada elemento se reemplaza por su modelo en s
  (R, sL con la fuente L·i(0), 1/(sC) con la fuente C·v(0)), las incógnitas son las tensiones de nodo y las
  corrientes de las fuentes de tensión, los inductores, las fuentes controladas por tensión y los amplificadores
  operacionales ideales; los coeficientes son polinomios en s de grado 0 o 1. La regla de Cramer, con los
  determinantes desarrollados por cofactores sobre polinomios, da cada respuesta como cociente de polinomios, sin
  evaluar en puntos: la respuesta es N(s)/Δ(s) por la transformada de cada fuente (y de cada condición inicial,
  que es una constante en s, es decir un impulso). Los factores comunes de N y D se cancelan comparando las raíces.
- Variables de estado: matrices A, B, C y D con NumPy; los autovalores con numpy.linalg.eigvals, y la función de
  transferencia C(sI − A)⁻¹B + D con el polinomio característico y la matriz adjunta (Faddeev–LeVerrier).
"""

import cmath
import math

import numpy as np

TITULO = 'Aplicaciones de la transformada de Laplace'
ARCHIVO = 'cap16-aplicaciones-de-la-transformada-de-laplace'
SECCIONES = {
    '16.2 y 16.3': range(1, 30),
    '16.4': range(30, 43),
    '16.5': range(43, 53),
    '16.6': range(53, 60),
    'Mayor extensión': range(60, 63),
}
PROBLEMAS = range(1, 63)

PI = math.pi
TOL = 1e-9  # dos polos más cercanos que esto (relativo) se toman como uno repetido

# --- Números y polinomios en texto KaTeX ---


def _numero(x):
    """Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def _con_pi(x):
    """Un número, o un múltiplo entero de π escrito con π (2π, π)."""
    k = x / PI
    if abs(x) > 1e-12 and abs(k - round(k)) < 1e-12 and abs(x - round(x)) > 1e-9:
        k = round(k)
        return '\\pi' if k == 1 else f'{k}\\pi'
    return _numero(x)


def _suma(terminos):
    """Suma KaTeX de términos (coeficiente, factor); el coeficiente 1 se omite delante de un factor."""
    mayor = max((abs(c) for c, _ in terminos), default=0.0)
    texto = ''
    for coeficiente, factor in terminos:
        if abs(coeficiente) <= 1e-10 * mayor or coeficiente == 0:
            continue
        modulo = _numero(abs(coeficiente))
        cuerpo = modulo if not factor else ('' if modulo == '1' else modulo) + factor
        if not texto:
            texto = f'-{cuerpo}' if coeficiente < 0 else cuerpo
        else:
            texto += f' {"-" if coeficiente < 0 else "+"} {cuerpo}'
    return texto or '0'


def _potencia(variable, k):
    """«s», «s^{2}», «(t-2)^{3}»; vacío si k = 0."""
    if k == 0:
        return ''
    return variable if k == 1 else f'{variable}^{{{k}}}'


def poli_tex(coeficientes, variable='s'):
    """Texto de un polinomio de coeficientes en potencias decrecientes: [1, 4, 13] → «s^{2} + 4s + 13»."""
    grado = len(coeficientes) - 1
    return _suma([(float(c), _potencia(variable, grado - k)) for k, c in enumerate(coeficientes)])


def _monomio(coeficientes):
    """Si el polinomio tiene un solo término no nulo."""
    return sum(1 for c in coeficientes if c != 0) <= 1


def _factor_tex(coeficientes, potencia):
    """Texto de un factor del denominador: «s», «s^{2}», «(s + 1)^{2}», «(s^{2} + 4)»."""
    base = poli_tex(coeficientes)
    if _monomio(coeficientes) and base in ('s', '1'):
        return _potencia(base, potencia) if base == 's' else ''
    return f'({base})' if potencia == 1 else f'({base})^{{{potencia}}}'


def _retardo_tex(t0, variable='s'):
    r"""Texto de e^(−T·s): «e^{-2s}», «e^{-\pi s}», «e^{s}»."""
    if t0 == 0:
        return ''
    modulo = _con_pi(abs(t0))
    modulo = '' if modulo == '1' else modulo + (' ' if modulo.endswith('pi') else '')
    return f'e^{{{"-" if t0 > 0 else ""}{modulo}{variable}}}'


def poli_mul(*polinomios):
    """Producto de polinomios (coeficientes en potencias decrecientes)."""
    resultado = np.array([1.0])
    for p in polinomios:
        resultado = np.polymul(resultado, np.asarray(p, dtype=float))
    return resultado


# --- Transformadas: sumas de términos racionales con retardo ---


class Termino:
    """Un término K·N(s)/D(s)·e^(−T·s), con D = Π factor^potencia.

    num: coeficientes de N en potencias decrecientes de s; den: factores, cada uno una lista de coeficientes
    (potencia 1) o un par (coeficientes, potencia); retardo: T, en segundos (negativo = adelanto).
    """

    def __init__(self, num, *den, retardo=0.0):
        """Guarda el numerador, los factores del denominador y el retardo."""
        self.num = [float(c) for c in num]
        self.den = []
        for factor in den:
            coeficientes, potencia = factor if isinstance(factor, tuple) else (factor, 1)
            coeficientes = [float(c) for c in coeficientes]
            for k, (otro, q) in enumerate(self.den):
                if otro == coeficientes:
                    self.den[k] = (otro, q + int(potencia))
                    break
            else:
                self.den.append((coeficientes, int(potencia)))
        self.retardo = float(retardo)

    def denominador(self):
        """El polinomio D(s) desarrollado."""
        return poli_mul(*[np.polynomial.polynomial.polypow(c[::-1], p)[::-1] for c, p in self.den])

    def __call__(self, s):
        """Valor del término en s (complejo)."""
        valor = np.polyval(self.num, s) / np.polyval(self.denominador(), s)
        return complex(valor * cmath.exp(-self.retardo * s))

    def tex(self):
        r"""Texto KaTeX del término: «\frac{N}{D}e^{-Ts}»."""
        retardo = _retardo_tex(self.retardo)
        denominador = ''.join(_factor_tex(c, p) for c, p in self.den)
        if len(self.den) == 1 and self.den[0][1] == 1:
            denominador = poli_tex(self.den[0][0])
        if not self.den or not denominador:
            escala = np.prod([c[0] ** p for c, p in self.den]) if self.den else 1.0
            num = [c / escala for c in self.num]
            if _monomio(num):
                return _suma([(sum(num), _potencia('s', len(num) - 1 - _primer_no_nulo(num)) + retardo)])
            return f'({poli_tex(num)}){retardo}' if retardo else poli_tex(num)
        if _monomio(self.num):
            k = _primer_no_nulo(self.num)
            c = self.num[k]
            arriba = _suma([(abs(c), _potencia('s', len(self.num) - 1 - k))])
            return f'{"-" if c < 0 else ""}\\frac{{{arriba}}}{{{denominador}}}{retardo}'
        return f'\\frac{{{poli_tex(self.num)}}}{{{denominador}}}{retardo}'


def _primer_no_nulo(coeficientes):
    """Índice del primer coeficiente no nulo (el término de mayor grado)."""
    return next((k for k, c in enumerate(coeficientes) if c != 0), len(coeficientes) - 1)


class Transformada:
    """Suma de bloques; cada bloque es una suma de Termino, dividida por (1 − e^(−P·s)) si tiene periodo P."""

    def __init__(self, *terminos, periodo=None, texto=None):
        """Un bloque con los términos dados; texto reemplaza la escritura automática (una forma más compacta)."""
        self.bloques = [(list(terminos), periodo)]
        self.texto = texto

    def __add__(self, otra):
        """Suma de dos transformadas (concatena los bloques)."""
        suma = Transformada()
        suma.bloques = [b for b in self.bloques + otra.bloques if b[0]]
        return suma

    def __call__(self, s):
        """Valor en s (complejo)."""
        total = 0j
        for terminos, periodo in self.bloques:
            parcial = sum(t(s) for t in terminos)
            total += parcial / (1 - cmath.exp(-periodo * s)) if periodo else parcial
        return total

    def terminos(self):
        """Todos los términos, si no hay bloques periódicos (para invertir)."""
        if any(periodo for _, periodo in self.bloques):
            raise ValueError('una transformada periódica no se invierte con fracciones parciales')
        return [t for terminos, _ in self.bloques for t in terminos]

    def tex(self):
        """Texto KaTeX, entre signos de dólar."""
        if self.texto:
            return f'${self.texto}$'
        partes = []
        for terminos, periodo in self.bloques:
            suma = _unir([t.tex() for t in terminos])
            if periodo:
                cociente = f'\\frac{{1}}{{1 - {_retardo_tex(periodo)}}}'
                suma = f'{cociente}\\left({suma}\\right)' if len(terminos) > 1 else f'{cociente}{suma}'
            partes.append(suma)
        return f'${_unir(partes)}$'


def _unir(textos):
    """Une sumandos de texto, convirtiendo «+ -x» en «- x»."""
    resultado = ''
    for texto in textos:
        if not resultado:
            resultado = texto
        elif texto.startswith('-'):
            resultado += f' - {texto[1:]}'
        else:
            resultado += f' + {texto}'
    return resultado


def producto(f, g):
    """Producto de dos transformadas no periódicas (la de una convolución): término por término."""
    terminos = []
    for a in f.terminos():
        for b in g.terminos():
            den = [(c, p) for c, p in a.den] + [(c, p) for c, p in b.den]
            terminos.append(Termino(poli_mul(a.num, b.num), *den, retardo=a.retardo + b.retardo))
    return Transformada(*terminos)


# --- Polos y residuos ---


def raices(coeficientes):
    """Raíces de un polinomio de grado 1 o 2 en forma cerrada; de grado mayor, con numpy.roots."""
    c = [float(x) for x in coeficientes]
    while c and c[0] == 0:
        c.pop(0)
    if len(c) == 2:
        return [complex(-c[1] / c[0])]
    if len(c) == 3:
        a, b, d = c
        disc = cmath.sqrt(b * b - 4 * a * d)
        return [(-b + disc) / (2 * a), (-b - disc) / (2 * a)]
    return [complex(r) for r in np.roots(c)]


def polos(termino):
    """[(polo, multiplicidad)] del denominador de un término; los polos que coinciden se juntan."""
    lista = []
    for coeficientes, potencia in termino.den:
        for r in raices(coeficientes):
            if abs(r.imag) < 1e-12 * max(1.0, abs(r)):
                r = complex(r.real, 0.0)
            for k, (q, m) in enumerate(lista):
                if abs(q - r) <= TOL * max(1.0, abs(r)):
                    lista[k] = (q, m + potencia)
                    break
            else:
                lista.append((r, potencia))
    return lista


def _taylor_poli(coeficientes, p, orden):
    """Coeficientes de Taylor de un polinomio alrededor de p, hasta el orden dado (inclusive)."""
    serie = []
    poli = np.asarray(coeficientes, dtype=float)
    for k in range(orden + 1):
        serie.append(complex(np.polyval(poli, p)) / math.factorial(k))
        poli = np.polyder(poli) if len(poli) > 1 else np.array([0.0])
    return serie


def _serie_mul(a, b, orden):
    """Producto de dos series truncado al orden dado."""
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(orden + 1)]


def residuos(termino):
    """Parte entera (coeficientes) y [(polo, [c1, …, cm])] de N/D, con F = Q(s) + Σ c_j/(s − p)^j."""
    lista = polos(termino)
    principal = 1.0
    for coeficientes, potencia in termino.den:
        principal *= coeficientes[_primer_no_nulo(coeficientes)] ** potencia
    den = termino.denominador()
    cociente, resto = np.polydiv(np.asarray(termino.num, dtype=float), den)
    if len(termino.num) < len(den):
        cociente, resto = np.array([0.0]), np.asarray(termino.num, dtype=float)
    resultado = []
    for p, m in lista:
        orden = m - 1
        serie = [c / principal for c in _taylor_poli(resto, p, orden)]
        for q, mq in lista:
            if q == p:
                continue
            d = p - q
            # (d + h)^(−mq) = d^(−mq)·Σ C(−mq, k)(h/d)^k
            factor = [math.comb(mq + k - 1, k) * (-1) ** k * d ** (-mq - k) for k in range(orden + 1)]
            serie = _serie_mul(serie, factor, orden)
        resultado.append((p, [serie[m - j] for j in range(1, m + 1)]))
    return [float(c) for c in np.atleast_1d(cociente)], resultado


# --- Funciones del tiempo ---


class Senal:
    """Función del tiempo: grupos {retardo T: componentes}, cada grupo multiplicado por u(t − T).

    Componentes: ('d', n, A) → A·δ^(n)(t); ('e', p, k, A) → A·t^k·e^(pt); ('o', σ, ω, k, A, B) →
    t^k·e^(σt)(A cos ωt + B sen ωt), todos con t → t − T.
    """

    def __init__(self, grupos=None, fase=False):
        """grupos: {T: [componentes]}; fase escribe los pares complejos como amplitud y fase."""
        self.grupos = {}
        self.fase = fase
        for t0, componentes in (grupos or {}).items():
            for c in componentes:
                self.agregar(t0, c)

    def agregar(self, t0, componente):
        """Suma un componente al grupo de retardo t0, juntándolo con uno igual si lo hay."""
        grupo = self.grupos.setdefault(round(float(t0), 12), [])
        clave = componente[:-1] if componente[0] in 'de' else componente[:-2]
        for k, c in enumerate(grupo):
            igual = c[0] == clave[0] and len(c) == len(componente)
            if igual and all(
                abs(x - y) <= TOL * max(1.0, abs(x)) for x, y in zip(c[1 : len(clave)], clave[1:], strict=True)
            ):
                if componente[0] == 'o':
                    grupo[k] = (*c[:-2], c[-2] + componente[-2], c[-1] + componente[-1])
                else:
                    grupo[k] = (*c[:-1], c[-1] + componente[-1])
                return
        grupo.append(componente)

    def __add__(self, otra):
        """Suma de dos señales."""
        suma = Senal(fase=self.fase)
        for senal in (self, otra):
            for t0, componentes in senal.grupos.items():
                for c in componentes:
                    suma.agregar(t0, c)
        return suma

    def limpia(self):
        """Componentes sin los términos que el redondeo dejó en cero (relativo al mayor coeficiente)."""
        mayor = max((abs(x) for g in self.grupos.values() for c in g for x in _coeficientes(c)), default=0.0)
        grupos = {}
        for t0, componentes in sorted(self.grupos.items()):
            utiles = []
            for c in componentes:
                if max(abs(x) for x in _coeficientes(c)) > 1e-9 * mayor:
                    utiles.append(_redondear(c, 1e-9 * mayor))
            if utiles:
                grupos[t0] = utiles
        return grupos

    def __call__(self, t):
        """Valor de la parte regular (sin impulsos) en t (escalar o arreglo); u(0) = 1."""
        t = np.asarray(t, dtype=float)
        total = np.zeros_like(t)
        for t0, componentes in self.limpia().items():
            x = t - t0
            parcial = np.zeros_like(t)
            for c in componentes:
                if c[0] == 'e':
                    _, p, k, a = c
                    parcial = parcial + a * x**k * np.exp(p * np.minimum(x, 700 / max(abs(p), 1e-300)))
                elif c[0] == 'o':
                    _, sigma, omega, k, a, b = c
                    parcial = parcial + x**k * np.exp(sigma * x) * (a * np.cos(omega * x) + b * np.sin(omega * x))
            total = total + np.where(x >= 0, parcial, 0.0)
        return total if total.ndim else float(total)

    def impulsos(self):
        """[(A, n, T)]: los impulsos A·δ^(n)(t − T)."""
        return [(c[2], c[1], t0) for t0, g in self.limpia().items() for c in g if c[0] == 'd']

    def tex(self):
        """Texto KaTeX, entre signos de dólar."""
        grupos = self.limpia()
        if not grupos:
            return '$0$'
        if list(grupos) == [0.0]:
            return f'${_grupo_tex(grupos[0.0], "t", self.fase)}$'
        partes = []
        for t0, componentes in grupos.items():
            variable = 't' if t0 == 0 else f'(t {"-" if t0 > 0 else "+"} {_con_pi(abs(t0))})'
            texto = _grupo_tex(componentes, variable, self.fase)
            escalon = f'u({variable[1:-1] if variable != "t" else "t"})'
            if _un_termino(componentes, self.fase):
                partes.append(f'{texto}\\,{escalon}')
            else:
                partes.append(f'[{texto}]\\,{escalon}')
        return f'${_unir(partes)}$'


def _coeficientes(c):
    """Los coeficientes de un componente."""
    return c[-1:] if c[0] in 'de' else c[-2:]


def _redondear(c, cero):
    """El componente con los coeficientes menores que cero (en módulo) puestos en 0."""
    if c[0] == 'o':
        a, b = (x if abs(x) > cero else 0.0 for x in c[-2:])
        return (*c[:-2], a, b)
    return c


def _un_termino(componentes, fase):
    """Si el grupo se escribe como un solo término (sin corchetes)."""
    if len(componentes) != 1:
        return False
    c = componentes[0]
    return c[0] != 'o' or fase or c[-1] == 0 or c[-2] == 0


def _por(coeficiente, variable):
    """El producto «2t», «-t», «3.5(t-2)»."""
    modulo = _numero(abs(coeficiente))
    return f'{"-" if coeficiente < 0 else ""}{"" if modulo == "1" else modulo}{variable}'


def _exponencial(p, variable):
    """«e^{-2t}», «e^{-(t-1)}»; vacío si p = 0."""
    if p == 0:
        return ''
    return f'e^{{{_por(p, variable)}}}'


def _grupo_tex(componentes, variable, fase):
    """Texto de los componentes de un grupo, en el orden: impulsos, polinomio, exponenciales, oscilaciones."""
    orden = {'d': 0, 'e': 1, 'o': 2}

    def clave(c):
        if c[0] == 'd':
            return (0, c[1])
        if c[0] == 'e':
            return (1 if c[1] == 0 else 2, -c[1], c[2])
        return (3, -c[1], c[2])

    terminos = []
    for c in sorted(componentes, key=lambda c: (orden[c[0]], clave(c))):
        if c[0] == 'd':
            _, n, a = c
            marca = {0: '', 1: "'", 2: "''"}.get(n, f'^{{({n})}}')
            terminos.append((a, f'\\delta{marca}({variable[1:-1] if variable != "t" else "t"})'))
        elif c[0] == 'e':
            _, p, k, a = c
            terminos.append((a, _potencia(variable, k) + _exponencial(p, variable)))
        else:
            terminos.extend(_oscilacion(c, variable, fase))
    return _suma(terminos)


def _oscilacion(c, variable, fase):
    """[(coeficiente, factor)] de t^k·e^(σt)(A cos ωt + B sen ωt): uno o, sin factor previo, dos términos."""
    _, sigma, omega, k, a, b = c
    previo = _potencia(variable, k) + _exponencial(sigma, variable)
    argumento = _por(omega, variable)
    if argumento.startswith('(') and argumento.endswith(')'):
        argumento = argumento[1:-1]
    if fase:
        amplitud = math.hypot(a, b)
        angulo = -math.degrees(math.atan2(b, a))
        signo = '+' if angulo >= 0 else '-'
        return [(amplitud, f'{previo}\\cos({argumento} {signo} {_numero(abs(angulo))}^\\circ)')]
    if b == 0 or a == 0 or not previo:
        return [(a, f'{previo}\\cos({argumento})'), (b, f'{previo}\\sin({argumento})')]
    signo = -1.0 if a < 0 else 1.0
    interior = _suma([(signo * a, f'\\cos({argumento})'), (signo * b, f'\\sin({argumento})')])
    return [(signo, f'{previo}({interior})')]


def inversa(transformada, fase=False):
    """Transformada inversa por fracciones parciales de una Transformada no periódica; devuelve una Senal."""
    senal = Senal(fase=fase)
    for termino in transformada.terminos():
        cociente, lista = residuos(termino)
        grado = len(cociente) - 1
        for k, q in enumerate(cociente):
            if q != 0:
                senal.agregar(termino.retardo, ('d', grado - k, q))
        for p, coeficientes in lista:
            for j, c in enumerate(coeficientes, start=1):
                escala = 1.0 / math.factorial(j - 1)
                if p.imag == 0:
                    senal.agregar(termino.retardo, ('e', p.real, j - 1, c.real * escala))
                elif p.imag > 0:
                    a, b = 2 * c.real * escala, -2 * c.imag * escala
                    senal.agregar(termino.retardo, ('o', p.real, p.imag, j - 1, a, b))
    return senal


def valores(senal, instantes):
    """Valores de la parte regular de una señal en varios instantes (floats de Python)."""
    return [float(senal(t)) for t in instantes]


# --- Ayudas para armar las transformadas ---


def fr(num, *den, retardo=0.0):
    """Transformada de un solo término (abreviatura)."""
    return Transformada(Termino(num, *den, retardo=retardo))


def escalon(a=1.0, retardo=0.0):
    """a·u(t − T) ⇔ a·e^(−Ts)/s."""
    return fr([a], [1, 0], retardo=retardo)


def exponencial(a, alfa):
    """a·e^(−αt)u(t) ⇔ a/(s + α)."""
    return fr([a], [1, alfa])


def impulso(a=1.0):
    """a·δ(t) ⇔ a."""
    return Transformada(Termino([a]))


def coseno(a, w):
    """a·cos(ωt)u(t) ⇔ a·s/(s² + ω²)."""
    return fr([a, 0], [1, 0, w * w])


# --- Polinomios: raíces agrupadas, factores reales y cancelación ---


def recortar(p):
    """El polinomio sin los coeficientes nulos (o de redondeo) de mayor grado."""
    p = np.atleast_1d(np.asarray(p, dtype=complex if np.iscomplexobj(p) else float))
    mayor = float(np.max(np.abs(p))) if p.size else 0.0
    if mayor == 0.0:
        return np.array([0.0])
    utiles = np.flatnonzero(np.abs(p) > 1e-12 * mayor)
    return p[utiles[0] :]


def raices_agrupadas(p):
    """[(raíz, multiplicidad)] del polinomio; las raíces que numpy.roots separa por redondeo se juntan y promedian."""
    p = recortar(p)
    if len(p) < 2:
        return []
    grupos = []
    for r in sorted(np.roots(p), key=lambda z: (round(z.real, 6), z.imag)):
        for g in grupos:
            if abs(r - np.mean(g)) <= 1e-4 * max(1.0, abs(r)):
                g.append(r)
                break
        else:
            grupos.append([r])
    resultado = []
    for g in grupos:
        m = complex(np.mean(g))
        if abs(m.imag) <= 1e-9 * max(1.0, abs(m)):
            m = complex(m.real, 0.0)
        if abs(m.real) <= 1e-12 * max(1.0, abs(m)):
            m = complex(0.0, m.imag)
        resultado.append((m, len(g)))
    return resultado


def _factor_real(r):
    """El factor real del polo r: s − r, o s² − 2Re(r)s + ∣r∣² si r es complejo."""
    if r.imag == 0:
        return [1.0, -r.real]
    return [1.0, -2 * r.real, abs(r) ** 2]


def _es_raiz(num, r):
    """Si r anula el polinomio num (relativo al tamaño de sus coeficientes)."""
    escala = sum(abs(c) * max(1.0, abs(r)) ** k for k, c in enumerate(num[::-1]))
    return abs(np.polyval(num, r)) <= 1e-8 * max(escala, 1e-300)


def _iguales(p, q):
    """Si dos raíces son la misma (relativo)."""
    return abs(p - q) <= 1e-6 * max(1.0, abs(p))


def _poli_raices(raices):
    """El polinomio mónico real Π factor(r)^m de [(r, m)] (r con Im ≥ 0)."""
    return poli_mul(*[np.polynomial.polynomial.polypow(_factor_real(r)[::-1], m)[::-1] for r, m in raices])


def _reducir(num, den):
    """(N/principal de D, [(polo, multiplicidad)]) con los factores comunes de N y D cancelados (polos con Im ≥ 0)."""
    num, den = recortar(num).real, recortar(den).real
    num = num / den[0]
    raices = []
    for r, m in raices_agrupadas(den):
        if r.imag < 0:
            continue
        while m > 0 and len(num) > 1 and _es_raiz(num, r):
            num = recortar(np.polydiv(num, _factor_real(r))[0])
            m -= 1
        if m:
            raices.append((r, m))
    return num, raices


def _orden_factor(par):
    """Orden de los factores en el texto: s primero, luego los reales por ∣polo∣ y al final los cuadráticos."""
    r, _ = par
    return (r.imag != 0, abs(r) > 0, abs(r))


def _termino_de_raices(num, raices, retardo=0.0):
    """El Termino N(s)/Π factor^m·e^(−Ts), o None si N es nulo."""
    num = recortar(num).real
    if not np.any(num):
        return None
    factores = [(_factor_real(r), m) for r, m in sorted(raices, key=_orden_factor)]
    return Termino(list(num), *factores, retardo=retardo)


def termino(num, den, retardo=0.0):
    """El Termino N(s)/D(s)·e^(−Ts) con los factores comunes cancelados y D factorizado en factores reales."""
    return _termino_de_raices(*_reducir(num, den), retardo=retardo)


def sumar_fracciones(fracciones):
    """Suma de [(N, D)]: (N, [(polo, m)]) sobre el mínimo común múltiplo de los denominadores, ya reducida."""
    reducidas = [_reducir(n, d) for n, d in fracciones if np.any(recortar(n))]
    comun = []
    for _, raices in reducidas:
        for r, m in raices:
            for k, (q, mq) in enumerate(comun):
                if _iguales(q, r):
                    comun[k] = (q, max(m, mq))
                    break
            else:
                comun.append((r, m))
    num = np.array([0.0])
    for n, raices in reducidas:
        faltan = []
        for q, mq in comun:
            m = next((m for r, m in raices if _iguales(q, r)), 0)
            if mq > m:
                faltan.append((q, mq - m))
        num = np.polyadd(num, np.polymul(n, _poli_raices(faltan)))
    num = recortar(num)
    resultado = []
    for r, m in comun:
        while m > 0 and len(num) > 1 and _es_raiz(num, r):
            num = recortar(np.polydiv(num, _factor_real(r))[0])
            m -= 1
        if m:
            resultado.append((r, m))
    return num, resultado


def transformada(fracciones_por_retardo):
    """Transformada de {T: [(N, D)]}: un término por retardo, con las fracciones de cada retardo sumadas."""
    terminos = []
    for t0, fracciones in sorted(fracciones_por_retardo.items()):
        t = _termino_de_raices(*sumar_fracciones(fracciones), retardo=t0)
        if t is not None:
            terminos.append(t)
    return Transformada(*terminos) if terminos else Transformada(Termino([0.0]))


def racional(num, den):
    """Transformada de una sola fracción N/D, simplificada y factorizada."""
    return transformada({0.0: [(num, den)]})


def coeficientes(t):
    """(N, D) desarrollados de una Transformada de un solo término, con D mónico."""
    (termino_,) = t.terminos()
    return recortar(termino_.num), termino_.denominador()


# --- Determinantes de matrices de polinomios ---


def det_poli(matriz):
    """Determinante de una matriz cuadrada de polinomios (desarrollo por cofactores de la primera columna)."""
    n = len(matriz)
    if n == 0:
        return np.array([1.0])

    memoria = {}

    def desarrollo(filas, columna):
        if filas in memoria:
            return memoria[filas]
        if columna == n:
            return np.array([1.0])
        total = np.array([0.0])
        for k, fila in enumerate(filas):
            entrada = matriz[fila][columna]
            if not np.any(entrada):
                continue
            menor = desarrollo(filas[:k] + filas[k + 1 :], columna + 1)
            termino_ = np.polymul(entrada, menor)
            total = np.polyadd(total, termino_ if k % 2 == 0 else -termino_)
        memoria[filas] = total
        return total

    return recortar(desarrollo(tuple(range(n)), 0))


# --- Circuito transformado: análisis nodal modificado en s ---


class Circuito:
    """Un circuito en el dominio s. Los nodos son nombres; '0' es la referencia.

    Las corrientes de rama (fuentes de tensión, inductores, fuentes controladas por tensión con salida de tensión,
    amplificadores operacionales, transformadores) son incógnitas con el nombre del elemento. La convención de
    signos es la de SPICE: la corriente de un elemento entra por su primer nodo y sale por el segundo.
    """

    def __init__(self):
        """Circuito vacío."""
        self.nodos = []
        self.ramas = []
        self.estampas = []  # (fila, columna, polinomio), con filas y columnas por nombre
        self.fuentes = []  # (Transformada, {fila: coeficiente})
        self.inductores = {}

    def _nodo(self, n):
        if n != '0' and ('n', n) not in self.nodos:
            self.nodos.append(('n', n))
        return None if n == '0' else ('n', n)

    def _rama(self, nombre):
        clave = ('i', nombre)
        if clave in self.ramas:
            raise ValueError(f'rama repetida: {nombre}')
        self.ramas.append(clave)
        return clave

    def _sumar(self, fila, columna, poli):
        if fila is not None and columna is not None:
            self.estampas.append((fila, columna, np.atleast_1d(np.asarray(poli, dtype=float))))

    def _admitancia(self, a, b, poli):
        a, b = self._nodo(a), self._nodo(b)
        for f, c, signo in ((a, a, 1), (b, b, 1), (a, b, -1), (b, a, -1)):
            self._sumar(f, c, signo * np.asarray(poli, dtype=float))

    def _fuente(self, transformada_, filas):
        self.fuentes.append((transformada_, {f: c for f, c in filas.items() if f is not None}))

    def _corriente_de_rama(self, clave, a, b):
        """La corriente de rama sale del nodo a (KCL: suma en su fila) y entra en b."""
        self._sumar(self._nodo(a), clave, [1.0])
        self._sumar(self._nodo(b), clave, [-1.0])

    def resistor(self, a, b, r):
        """Resistor de r ohms."""
        self._admitancia(a, b, [1.0 / r])

    def capacitor(self, a, b, c, v0=0.0):
        """Capacitor; v0 = v(a) − v(b) en 0⁻ (fuente de corriente C·v0 en paralelo, de b hacia a)."""
        self._admitancia(a, b, [c, 0.0])
        if v0:
            self._fuente(impulso(1.0), {self._nodo(a): c * v0, self._nodo(b): -c * v0})

    def inductor(self, nombre, a, b, inductancia, i0=0.0):
        """Inductor con corriente de rama de a hacia b; i0 en 0⁻. El punto (acoplamiento) está en a."""
        k = self._rama(nombre)
        self._corriente_de_rama(k, a, b)
        self._sumar(k, self._nodo(a), [1.0])
        self._sumar(k, self._nodo(b), [-1.0])
        self._sumar(k, k, [-inductancia, 0.0])
        self.inductores[nombre] = (inductancia, i0)
        if i0:
            self._fuente(impulso(1.0), {k: -inductancia * i0})

    def mutua(self, l1, l2, m):
        """Inductancia mutua entre dos inductores ya definidos (puntos en sus primeros nodos)."""
        for x, y in ((l1, l2), (l2, l1)):
            self._sumar(('i', x), ('i', y), [-m, 0.0])
            i0 = self.inductores[y][1]
            if i0:
                self._fuente(impulso(1.0), {('i', x): -m * i0})

    def tension(self, nombre, a, b, fuente):
        """Fuente de tensión independiente, v(a) − v(b) = fuente (una Transformada, o un número para 0 V)."""
        k = self._rama(nombre)
        self._corriente_de_rama(k, a, b)
        self._sumar(k, self._nodo(a), [1.0])
        self._sumar(k, self._nodo(b), [-1.0])
        if isinstance(fuente, Transformada):
            self._fuente(fuente, {k: 1.0})

    def corriente(self, a, b, fuente):
        """Fuente de corriente independiente que lleva la corriente de a hacia b por dentro (la inyecta en b)."""
        self._fuente(fuente, {self._nodo(a): -1.0, self._nodo(b): 1.0})

    def vcvs(self, nombre, a, b, c, d, g):
        """Fuente de tensión controlada por tensión: v(a) − v(b) = g·(v(c) − v(d))."""
        k = self._rama(nombre)
        self._corriente_de_rama(k, a, b)
        self._sumar(k, self._nodo(a), [1.0])
        self._sumar(k, self._nodo(b), [-1.0])
        self._sumar(k, self._nodo(c), [-g])
        self._sumar(k, self._nodo(d), [g])

    def ccvs(self, nombre, a, b, control, r):
        """Fuente de tensión controlada por corriente: v(a) − v(b) = r·i(control)."""
        k = self._rama(nombre)
        self._corriente_de_rama(k, a, b)
        self._sumar(k, self._nodo(a), [1.0])
        self._sumar(k, self._nodo(b), [-1.0])
        self._sumar(k, ('i', control), [-r])

    def cccs(self, a, b, control, g):
        """Fuente de corriente controlada por corriente: lleva g·i(control) de a hacia b por dentro."""
        self._sumar(self._nodo(a), ('i', control), [g])
        self._sumar(self._nodo(b), ('i', control), [-g])

    def vccs(self, a, b, c, d, g):
        """Fuente de corriente controlada por tensión: lleva g·(v(c) − v(d)) de a hacia b por dentro."""
        a, b, c, d = (self._nodo(x) for x in (a, b, c, d))
        for f, signo_f in ((a, 1), (b, -1)):
            self._sumar(f, c, [signo_f * g])
            self._sumar(f, d, [-signo_f * g])

    def ao(self, nombre, mas, menos, salida):
        """Amplificador operacional ideal: v(+) = v(−), sin corriente de entrada; la salida entrega la corriente."""
        k = self._rama(nombre)
        self._corriente_de_rama(k, salida, '0')
        self._sumar(k, self._nodo(mas), [1.0])
        self._sumar(k, self._nodo(menos), [-1.0])

    def transformador(self, nombre, a, b, c, d, n):
        """Transformador ideal 1:n, puntos en a y c: v(c) − v(d) = n·(v(a) − v(b)) e i1 + n·i2 = 0."""
        k1, k2 = self._rama(nombre + '1'), self._rama(nombre + '2')
        self._corriente_de_rama(k1, a, b)
        self._corriente_de_rama(k2, c, d)
        for x, signo in ((c, 1.0), (d, -1.0), (a, -n), (b, n)):
            self._sumar(k1, self._nodo(x), [signo])
        self._sumar(k2, k1, [1.0])
        self._sumar(k2, k2, [n])

    # --- Solución ---

    def _incognitas(self):
        return self.nodos + self.ramas

    def _matriz(self):
        orden = {x: k for k, x in enumerate(self._incognitas())}
        n = len(orden)
        matriz = [[np.array([0.0]) for _ in range(n)] for _ in range(n)]
        for fila, columna, poli in self.estampas:
            f, c = orden[fila], orden[columna]
            matriz[f][c] = np.polyadd(matriz[f][c], poli)
        return matriz, orden

    def _salida(self, salida):
        """{incógnita: peso} de la salida: un nodo 'a', una diferencia ('v', 'a', 'b') o una corriente ('i', L1)."""
        if isinstance(salida, str):
            return {('n', salida): 1.0}
        if salida[0] == 'v':
            pesos = {}
            if salida[1] != '0':
                pesos[('n', salida[1])] = 1.0
            if salida[2] != '0':
                pesos[('n', salida[2])] = -1.0
            return pesos
        return {('i', salida[1]): 1.0}

    def _numerador(self, matriz, orden, pesos, filas):
        """Σ peso·det(matriz con la columna de la incógnita reemplazada por el vector de la fuente)."""
        columna = [np.array([0.0])] * len(orden)
        for f, c in filas.items():
            columna[orden[f]] = np.array([float(c)])
        total = np.array([0.0])
        for incognita, peso in pesos.items():
            k = orden[incognita]
            reemplazada = [fila[:k] + [columna[j]] + fila[k + 1 :] for j, fila in enumerate(matriz)]
            total = np.polyadd(total, peso * det_poli(reemplazada))
        return total

    def respuesta(self, salida):
        """La transformada de la salida, con todas las fuentes y condiciones iniciales."""
        matriz, orden = self._matriz()
        delta = det_poli(matriz)
        fracciones = {}
        for fuente, filas in self.fuentes:
            p = self._numerador(matriz, orden, self._salida(salida), filas)
            for t in fuente.terminos():
                fracciones.setdefault(t.retardo, []).append((np.polymul(p, t.num), np.polymul(delta, t.denominador())))
        return transformada(fracciones)

    def transferencia(self, salida, fuente):
        """H(s) = salida/fuente, con la fuente (un elemento V o I, por su posición en la lista) y lo demás en cero."""
        matriz, orden = self._matriz()
        _, filas = self.fuentes[fuente]
        return racional(self._numerador(matriz, orden, self._salida(salida), filas), det_poli(matriz))

    def valor(self, salida, s):
        """Valor numérico de la salida en un s complejo (para las pruebas): resuelve el sistema evaluado en s."""
        matriz, orden = self._matriz()
        a = np.array([[np.polyval(x, s) for x in fila] for fila in matriz], dtype=complex)
        b = np.zeros(len(orden), dtype=complex)
        for fuente, filas in self.fuentes:
            for f, c in filas.items():
                b[orden[f]] += c * fuente(s)
        x = np.linalg.solve(a, b)
        return complex(sum(peso * x[orden[k]] for k, peso in self._salida(salida).items()))


# --- Variables de estado ---


def polinomio_y_adjunta(a):
    """Faddeev–LeVerrier: det(sI − A) = Σ c_k s^(n−k) y adj(sI − A) = Σ N_k s^(n−1−k)."""
    a = np.asarray(a, dtype=float)
    n = len(a)
    c = [1.0]
    matrices = []
    m = np.eye(n)
    for k in range(1, n + 1):
        matrices.append(m)
        am = a @ m
        ck = -np.trace(am) / k
        c.append(ck)
        m = am + ck * np.eye(n)
    return np.array(c), matrices


def transferencias(a, b, c, d):
    """{(salida, entrada): Transformada} de H(s) = C(sI − A)⁻¹B + D."""
    a, b, c, d = (np.atleast_2d(np.asarray(x, dtype=float)) for x in (a, b, c, d))
    car, matrices = polinomio_y_adjunta(a)
    resultado = {}
    for i in range(c.shape[0]):
        for j in range(b.shape[1]):
            num = np.array([c[i] @ m @ b[:, j] for m in matrices])
            num = np.polyadd(num, d[i, j] * car)
            resultado[(i, j)] = racional(num, car)
    return resultado


def matriz_tex(m):
    r"""Texto KaTeX de una matriz: «\begin{bmatrix}…\end{bmatrix}»."""
    m = np.atleast_2d(np.asarray(m, dtype=float))
    filas = [' & '.join(_numero(float(x)) for x in fila) for fila in m]
    return '$\\begin{bmatrix}' + ' \\\\ '.join(filas) + '\\end{bmatrix}$'


def autovalores(a):
    """Autovalores de A, ordenados (parte real, luego imaginaria), como complejos de Python."""
    valores_ = np.linalg.eigvals(np.asarray(a, dtype=float))
    return [complex(round(v.real, 12), round(v.imag, 12)) for v in sorted(valores_, key=lambda z: (z.real, z.imag))]


# --- Ayudas para las respuestas ---


def tex(t):
    """Texto de una Transformada o de una Senal."""
    return t.tex()


def en(senal, *instantes):
    """Valores de la parte regular de una señal en los instantes dados."""
    return [float(senal(t)) for t in instantes]


def tiempo(nombre, unidad, senal, instantes=(1.0,)):
    """{'v(t) [V]': texto, 'v(1 s) [V]': valor, …} de una Senal."""
    sufijo = f' [{unidad}]' if unidad else ''
    resultado = {f'{nombre}(t){sufijo}': senal.tex()}
    for t in instantes:
        resultado[f'{nombre}({_numero(t)} s){sufijo}'] = float(senal(t))
    return resultado


def polo_texto(p):
    """Texto de un polo complejo: «−2», «−1 ± j2»."""
    if abs(p.imag) < 1e-12:
        return _numero(p.real)
    return f'{_numero(p.real)} ± j{_numero(abs(p.imag))}'


# --- Secciones 16.2 y 16.3: modelos en s y análisis de circuitos ---

METODO_NODAL = 'Circuito transformado (condiciones iniciales como fuentes), nodos en s y fracciones parciales.'


def circuito_16_1():
    """Lazo serie: escalón unitario de tensión, 1 Ω, 1 F y 1 H; i(t) es la corriente del lazo."""
    c = Circuito()
    c.tension('V1', '1', '0', escalon(1))
    c.resistor('1', '2', 1)
    c.capacitor('2', '3', 1)
    c.inductor('L1', '3', '0', 1)
    return c


def senales_16_1():
    """i(t)."""
    return {'i': inversa(circuito_16_1().respuesta(('i', 'L1')))}


def problema_16_1():
    """Corriente de un RLC serie excitado por un escalón, sin energía inicial."""
    i = circuito_16_1().respuesta(('i', 'L1'))
    return {
        'I(s) [A·s]': tex(i),
        **tiempo('i', 'A', senales_16_1()['i'], (1.0, 2.0)),
        'metodo': 'I = (1/s)/(1 + s + 1/s); polos complejos −0.5 ± j0.866.',
        'nota': 'Se supone el circuito sin energía inicial (el capacitor descargado y el inductor sin corriente).',
    }


def circuito_16_2():
    """Fuente vs = 4u(t) en serie con 1 H hasta el nodo x; 2 Ω de x a tierra; 1/8 F de x a b; 4 Ω de b a tierra."""
    c = Circuito()
    c.tension('V1', '1', '0', escalon(4))
    c.inductor('L1', '1', 'x', 1)
    c.resistor('x', '0', 2)
    c.capacitor('x', 'b', 1 / 8)
    c.resistor('b', '0', 4)
    return c


def senales_16_2():
    """vx(t)."""
    return {'vx': inversa(circuito_16_2().respuesta('x'))}


def problema_16_2():
    """Tensión en el resistor de 2 Ω de una red RLC con escalón de 4 V."""
    return {
        'Vx(s) [V·s]': tex(circuito_16_2().respuesta('x')),
        **tiempo('vx', 'V', senales_16_2()['vx'], (0.5, 2.0)),
        'metodo': METODO_NODAL,
        'nota': 'Sin energía inicial, porque la fuente es nula para t < 0.',
    }


def circuito_16_3():
    """Fuente is = 4u(t) + 2δ(t) mA en paralelo con 2 Ω; 1 Ω en serie con 0.2 H, por el que circula i (en mA)."""
    c = Circuito()
    c.corriente('0', 'a', escalon(4) + impulso(2))
    c.resistor('a', '0', 2)
    c.resistor('a', 'b', 1)
    c.inductor('L1', 'b', '0', 0.2)
    return c


def senales_16_3():
    """i(t) en mA."""
    return {'i': inversa(circuito_16_3().respuesta(('i', 'L1')))}


def problema_16_3():
    """Corriente de un inductor alimentado por un escalón más un impulso de corriente."""
    return {
        'I(s) [mA·s]': tex(circuito_16_3().respuesta(('i', 'L1'))),
        **tiempo('i', 'mA', senales_16_3()['i'], (0.05, 0.2)),
        'metodo': 'Divisor de corriente en s, I = 10·Is/(s + 15), con Is = 4/s + 2 (mA); equivale a superponer la '
        'respuesta al escalón y al impulso.',
    }


def circuito_16_4():
    """5δ(t) V, 2 Ω (corriente i) al nodo o; 1 F de o a tierra; fuente 4i del nodo r hacia o; 1 Ω de r a tierra."""
    c = Circuito()
    c.tension('V1', '1', '0', impulso(5))
    c.resistor('1', 'o', 2)
    c.capacitor('o', '0', 1)
    c.cccs('r', 'o', 'V1', -4)  # i = −i(V1): la corriente que sale del borne + de la fuente
    c.resistor('r', '0', 1)
    return c


def senales_16_4():
    """vo(t)."""
    return {'vo': inversa(circuito_16_4().respuesta('o'))}


def problema_16_4():
    """Capacitor alimentado por un impulso de tensión, con una fuente de corriente controlada."""
    return {
        'Vo(s) [V·s]': tex(circuito_16_4().respuesta('o')),
        **tiempo('vo', 'V', senales_16_4()['vo'], (0.2, 1.0)),
        'metodo': 'Nodo o: i + 4i = s·Vo con i = (5 − Vo)/2; Vo = 12.5/(s + 2.5). El impulso deja el capacitor en '
        '12.5 V en t = 0+.',
    }


def circuito_16_5():
    """Fuente is = e^(−2t) A en paralelo con 1 H, 2 Ω y 0.5 F; io es la corriente del capacitor (amperímetro A1)."""
    c = Circuito()
    c.corriente('0', 'a', exponencial(1, 2))
    c.inductor('L1', 'a', '0', 1)
    c.resistor('a', '0', 2)
    c.tension('A1', 'a', 'c', 0)
    c.capacitor('c', '0', 0.5)
    return c


def senales_16_5():
    """io(t)."""
    return {'io': inversa(circuito_16_5().respuesta(('i', 'A1')))}


def problema_16_5():
    """Corriente del capacitor de un RLC paralelo excitado por una exponencial."""
    return {
        'Io(s) [A·s]': tex(circuito_16_5().respuesta(('i', 'A1'))),
        **tiempo('io', 'A', senales_16_5()['io'], (0.5, 2.0)),
        'metodo': 'Divisor de corriente: Io = (s/2)/(1/s + 1/2 + s/2)·Is.',
        'nota': 'Se supone el circuito sin energía inicial.',
    }


def circuito_16_6():
    """El capacitor de 100 mF, cargado a 20 V por la fuente, pasa en t = 0 a descargarse sobre 10 Ω."""
    c = Circuito()
    c.capacitor('1', '0', 0.1, v0=20)
    c.resistor('1', '0', 10)
    return c


def senales_16_6():
    """v(t)."""
    return {'v': inversa(circuito_16_6().respuesta('1'))}


def problema_16_6():
    """Descarga de un capacitor cargado por la fuente antes de la conmutación."""
    return {
        'V(s) [V·s]': tex(circuito_16_6().respuesta('1')),
        **tiempo('v', 'V', senales_16_6()['v'], (0.5, 2.0)),
        'metodo': 'v(0) = vs = 20 V; modelo del capacitor con la fuente v(0)/s en serie; τ = RC = 1 s.',
    }


def circuito_16_7():
    """2u(t) V y 1 Ω al nodo a; 1 H de a a tierra; 1 Ω de a a o; 0.5 F de o a tierra; u(t) A hacia o."""
    c = Circuito()
    c.tension('V1', '1', '0', escalon(2))
    c.resistor('1', 'a', 1)
    c.inductor('L1', 'a', '0', 1)
    c.resistor('a', 'o', 1)
    c.capacitor('o', '0', 0.5)
    c.corriente('0', 'o', escalon(1))
    return c


def senales_16_7():
    """vo(t)."""
    return {'vo': inversa(circuito_16_7().respuesta('o'))}


def problema_16_7():
    """Red con una fuente de tensión y una de corriente, ambas escalones."""
    return {
        'Vo(s) [V·s]': tex(circuito_16_7().respuesta('o')),
        **tiempo('vo', 'V', senales_16_7()['vo'], (0.5, 2.0)),
        'metodo': METODO_NODAL,
        'nota': 'Sin energía inicial: las dos fuentes son nulas para t < 0.',
    }


def circuito_16_8():
    """3u(t) V y 1 Ω al nodo o; 0.5 F de o a tierra con vo(0) = −1 V; 1 Ω de o a una fuente 4u(t) V."""
    c = Circuito()
    c.tension('V1', '1', '0', escalon(3))
    c.resistor('1', 'o', 1)
    c.capacitor('o', '0', 0.5, v0=-1)
    c.resistor('o', '2', 1)
    c.tension('V2', '2', '0', escalon(4))
    return c


def senales_16_8():
    """vo(t)."""
    return {'vo': inversa(circuito_16_8().respuesta('o'))}


def problema_16_8():
    """Capacitor con tensión inicial alimentado por dos fuentes escalón a través de resistores."""
    return {
        'Vo(s) [V·s]': tex(circuito_16_8().respuesta('o')),
        **tiempo('vo', 'V', senales_16_8()['vo'], (0.1, 0.5)),
        'metodo': 'Nodo o: (3/s − Vo) + (4/s − Vo) = 0.5·s·Vo + 0.5 (la fuente C·v(0) = −0.5 en paralelo).',
    }


def circuito_16_9(inciso):
    """Inyecta una corriente 1 (un impulso unitario) en el borne a: V(s) = Zent(s)."""
    c = Circuito()
    c.corriente('0', 'a', impulso(1))
    if inciso == 'a':
        c.inductor('L1', 'a', 'm', 1)
        c.capacitor('m', '0', 1)
        c.resistor('a', '0', 2)
    else:
        c.inductor('L1', 'a', '0', 1)
        c.resistor('a', 'c', 1)
        c.resistor('c', '0', 2)
        c.capacitor('c', 'd', 0.5)
        c.resistor('d', '0', 1)
    return c


def problema_16_9():
    """Impedancias de entrada en s de dos redes."""
    return {
        'a) Zent(s) [Ω]': tex(circuito_16_9('a').respuesta('a')),
        'b) Zent(s) [Ω]': tex(circuito_16_9('b').respuesta('a')),
        'metodo': 'a) (s + 1/s) ∥ 2; b) s ∥ [1 + 2 ∥ (2/s + 1)]; se reducen a un cociente de polinomios.',
        'nota': 'En b) los bornes son los extremos del inductor; el resistor de 2 Ω es la diagonal que va del '
        'extremo inferior del inductor al nodo entre el resistor de 1 Ω superior y el capacitor.',
    }


def circuito_16_10():
    """10e^(−2t) V, 1 Ω al nodo o; 0.25 F de o a tierra; 1 H y 2 Ω en serie de o a tierra."""
    c = Circuito()
    c.tension('V1', '1', '0', exponencial(10, 2))
    c.resistor('1', 'o', 1)
    c.capacitor('o', '0', 0.25)
    c.inductor('L1', 'o', 'n', 1)
    c.resistor('n', '0', 2)
    return c


def senales_16_10():
    """vo(t)."""
    return {'vo': inversa(circuito_16_10().respuesta('o'))}


def problema_16_10():
    """Tensión del capacitor con el equivalente de Thevenin de la fuente, el resistor y el capacitor."""
    return {
        'Vth(s) [V·s]': tex(racional([40], poli_mul([1, 4], [1, 2]))),
        'Zth(s) [Ω]': tex(racional([4], [1, 4])),
        'Vo(s) [V·s]': tex(circuito_16_10().respuesta('o')),
        **tiempo('vo', 'V', senales_16_10()['vo'], (0.5, 1.0)),
        'metodo': 'Thevenin visto por la rama 1 H + 2 Ω: Vth = 4Vs/(s + 4), Zth = 4/(s + 4); '
        'Vo = Vth·(s + 2)/(s + 2 + Zth) = 40/(s² + 6s + 12).',
        'nota': 'Se supone el circuito sin energía inicial.',
    }


def circuito_16_11():
    """10u(t) V; malla 1: 1 Ω y 1/4 H compartido; malla 2: 4 Ω y 1 H. A1 mide I1."""
    c = Circuito()
    c.tension('V1', '1', '0', escalon(10))
    c.tension('A1', '1', '2', 0)
    c.resistor('2', 'a', 1)
    c.inductor('L1', 'a', '0', 0.25)
    c.resistor('a', 'b', 4)
    c.inductor('L2', 'b', '0', 1)
    return c


def senales_16_11():
    """i1(t) e i2(t)."""
    c = circuito_16_11()
    return {'i1': inversa(c.respuesta(('i', 'A1'))), 'i2': inversa(c.respuesta(('i', 'L2')))}


def problema_16_11():
    """Corrientes de malla de una red RL de dos mallas con escalón."""
    c = circuito_16_11()
    s = senales_16_11()
    return {
        'I1(s) [A·s]': tex(c.respuesta(('i', 'A1'))),
        'I2(s) [A·s]': tex(c.respuesta(('i', 'L2'))),
        **tiempo('i1', 'A', s['i1'], (0.5,)),
        **tiempo('i2', 'A', s['i2'], (0.5,)),
        'metodo': 'Mallas en s: (1 + s/4)I1 − (s/4)I2 = 10/s y −(s/4)I1 + (4 + 5s/4)I2 = 0.',
        'nota': 'Ambas corrientes en sentido horario; sin energía inicial.',
    }


def circuito_16_12():
    """10e^(−t) V en serie con 1 H hasta el nodo o; 2 F, 4 Ω y una fuente 3u(t) A hacia o, a tierra."""
    c = Circuito()
    c.tension('V1', '1', '0', exponencial(10, 1))
    c.inductor('L1', '1', 'o', 1)
    c.capacitor('o', '0', 2)
    c.resistor('o', '0', 4)
    c.corriente('0', 'o', escalon(3))
    return c


def senales_16_12():
    """vo(t)."""
    return {'vo': inversa(circuito_16_12().respuesta('o'))}


def problema_16_12():
    """Nodo con capacitor, resistor y fuente de corriente, alimentado por un inductor."""
    return {
        'Vo(s) [V·s]': tex(circuito_16_12().respuesta('o')),
        **tiempo('vo', 'V', senales_16_12()['vo'], (1.0, 3.0)),
        'metodo': 'Nodo o: (Vs − Vo)/s + 3/s = 2s·Vo + Vo/4.',
        'nota': 'Sin energía inicial.',
    }


def circuito_16_13():
    """e^(−2t) A hacia el nodo m; 1 F y 2 Ω en serie de m a tierra; 2 H y 1 Ω (io) en serie de m a tierra."""
    c = Circuito()
    c.corriente('0', 'm', exponencial(1, 2))
    c.capacitor('m', 'l', 1)
    c.resistor('l', '0', 2)
    c.inductor('L1', 'm', 'r', 2)
    c.resistor('r', '0', 1)
    return c


def senales_16_13():
    """io(t)."""
    return {'io': inversa(circuito_16_13().respuesta(('i', 'L1')))}


def problema_16_13():
    """Divisor de corriente entre una rama RC y una rama RL."""
    return {
        'Io(s) [A·s]': tex(circuito_16_13().respuesta(('i', 'L1'))),
        **tiempo('io', 'A', senales_16_13()['io'], (0.5, 1.0)),
        'metodo': 'Io = Is·(2 + 1/s)/(2 + 1/s + 2s + 1) = Is/(s + 1): el factor 2s + 1 se cancela.',
        'nota': 'Sin energía inicial.',
    }


def circuito_16_14():
    """Para t > 0: 15 V, 1 Ω al nodo a; 2 H (io, io(0) = 5 A) de a a tierra; 4 Ω y 1/4 F (descargado) en serie."""
    c = Circuito()
    c.tension('V1', '1', '0', escalon(15))
    c.resistor('1', 'a', 1)
    c.inductor('L1', 'a', '0', 2, i0=5)
    c.resistor('a', 'c', 4)
    c.capacitor('c', '0', 0.25)
    return c


def senales_16_14():
    """io(t)."""
    return {'io': inversa(circuito_16_14().respuesta(('i', 'L1')))}


def problema_16_14():
    """Fuente de 5 V que sube a 15 V en t = 0, con un inductor y una rama RC."""
    return {
        'Io(s) [A·s]': tex(circuito_16_14().respuesta(('i', 'L1'))),
        **tiempo('io', 'A', senales_16_14()['io'], (0.5, 2.0)),
        'metodo': 'Para t < 0 (cd con 5 V): el inductor es un cortocircuito, io(0) = 5 A y vC(0) = 0; para t > 0 la '
        'fuente vale 15 V. Nodo a en s con la fuente L·io(0) del inductor.',
    }


def circuito_16_15():
    """3Vx (+ arriba) y 0.25 H al nodo a; 0.2 F de a a tierra; 10 Ω de a a b (Vx = Va − Vb); 5e^(−2t) V en b."""
    c = Circuito()
    c.vcvs('E1', '1', '0', 'a', 'b', 3)
    c.inductor('L1', '1', 'a', 0.25)
    c.capacitor('a', '0', 0.2)
    c.resistor('a', 'b', 10)
    c.tension('V2', 'b', '0', exponencial(5, 2))
    return c


def senales_16_15():
    """vx(t)."""
    return {'vx': inversa(circuito_16_15().respuesta(('v', 'a', 'b')))}


def problema_16_15():
    """Tensión de un resistor en una red con una fuente de tensión controlada por esa misma tensión."""
    return {
        'Vx(s) [V·s]': tex(circuito_16_15().respuesta(('v', 'a', 'b'))),
        **tiempo('vx', 'V', senales_16_15()['vx'], (0.2, 0.5)),
        'metodo': 'Nodo a con Va = Vx + Vb: Vx = −Vb·(s² + 20)/(s² + 0.5s − 40), Vb = 5/(s + 2).',
        'nota': 'La red es inestable: tiene un polo en s = +6.079, y vx crece sin límite. Sin energía inicial.',
    }


def circuito_16_16():
    """Red de 16.16 para t > 0, con la fuente 3u(−t) apagada.

    5e^(−2t) V, 2 Ω al nodo a; 1 F de a a m (vC(0) = 2.5 V); 0.5vo en m; 1 Ω de a a b; b unido a c por la fuente
    apagada; 1 H de c a tierra (io de c a tierra, io(0) = −1 A).
    """
    c = Circuito()
    c.tension('V1', '1', '0', exponencial(5, 2))
    c.resistor('1', 'a', 2)
    c.capacitor('a', 'm', 1, v0=2.5)
    c.vcvs('E1', 'm', '0', 'a', 'b', 0.5)
    c.resistor('a', 'b', 1)
    c.tension('V2', 'b', 'c', 0)
    c.inductor('L1', 'c', '0', 1, i0=-1)
    return c


def senales_16_16():
    """io(t)."""
    return {'io': inversa(circuito_16_16().respuesta(('i', 'L1')))}


def problema_16_16():
    """Red con una fuente que se apaga en t = 0 y otra que se enciende, y una fuente controlada."""
    return {
        'Io(s) [A·s]': tex(circuito_16_16().respuesta(('i', 'L1'))),
        **tiempo('io', 'A', senales_16_16()['io'], (0.5, 2.0)),
        'metodo': 'Para t < 0 (cd con 3 V): inductor en cortocircuito y capacitor abierto, Va = 2 V, Vb = 3 V, '
        'vo = −1 V, vm = −0.5 V; vC(0) = 2.5 V e io(0) = −1 A. Para t > 0, nodos en s con esas condiciones.',
        'nota': 'io es la corriente del inductor en el sentido de la flecha, del borne − de la fuente 3u(−t) hacia el '
        'nodo inferior común.',
    }


def circuito_16_17():
    """2e^(−t) V entre p (+) y q; 1 Ω de p y de q a tierra; 1 F de p a m; 4u(t) A hacia m; 1 H (io) de m a q."""
    c = Circuito()
    c.tension('V1', 'p', 'q', exponencial(2, 1))
    c.resistor('p', '0', 1)
    c.resistor('q', '0', 1)
    c.capacitor('p', 'm', 1)
    c.corriente('0', 'm', escalon(4))
    c.inductor('L1', 'm', 'q', 1)
    return c


def senales_16_17():
    """io(t)."""
    return {'io': inversa(circuito_16_17().respuesta(('i', 'L1')))}


def problema_16_17():
    """Puente con una fuente de tensión flotante y una de corriente."""
    return {
        'Io(s) [A·s]': tex(circuito_16_17().respuesta(('i', 'L1'))),
        **tiempo('io', 'A', senales_16_17()['io'], (0.5, 2.0)),
        'metodo': 'Supernodo p–q (Vp − Vq = 2/(s + 1)) y nodo m, en s.',
        'nota': 'Sin energía inicial.',
    }


def fuente_16_18():
    """Pulso de 3 V entre 0 y 1 s: 3(1 − e^(−s))/s."""
    return escalon(3) + escalon(-3, retardo=1)


def circuito_16_18():
    """El pulso en serie con 1 H hasta el nodo o; 1 F y 2 Ω de o a tierra."""
    c = Circuito()
    c.tension('V1', '1', '0', fuente_16_18())
    c.inductor('L1', '1', 'o', 1)
    c.capacitor('o', '0', 1)
    c.resistor('o', '0', 2)
    return c


def senales_16_18():
    """vo(t)."""
    return {'vo': inversa(circuito_16_18().respuesta('o'))}


def problema_16_18():
    """Pulso rectangular aplicado a un filtro LC con carga."""
    return {
        'a) Vs(s) [V·s]': tex(fuente_16_18()),
        'b) Vo(s) [V·s]': tex(circuito_16_18().respuesta('o')),
        **tiempo('b) vo', 'V', senales_16_18()['vo'], (0.5, 2.0)),
        'metodo': 'vs = 3u(t) − 3u(t − 1); H = 1/(s² + 0.5s + 1), y el término con e^(−s) se invierte retardado 1 s.',
        'nota': 'La figura rotula «1 Ω» el elemento en serie, pero lo dibuja como un inductor; se toma 1 H. Con un '
        'resistor de 1 Ω la red sería de primer orden.',
    }


def circuito_16_19():
    """4e^(−2t) V y 2 Ω al nodo a; 1 H (i, i(0) = 1 A) de a a tierra; fuente 2i de a (−) a b (+); 1 F en b."""
    c = Circuito()
    c.tension('V1', '1', '0', exponencial(4, 2))
    c.resistor('1', 'a', 2)
    c.inductor('L1', 'a', '0', 1, i0=1)
    c.ccvs('H1', 'b', 'a', 'L1', 2)
    c.capacitor('b', '0', 1, v0=2)
    return c


def senales_16_19():
    """vo(t)."""
    return {'vo': inversa(circuito_16_19().respuesta('b'))}


def problema_16_19():
    """Red con una fuente de tensión controlada por la corriente del inductor y dos condiciones iniciales."""
    return {
        'Vo(s) [V·s]': tex(circuito_16_19().respuesta('b')),
        **tiempo('vo', 'V', senales_16_19()['vo'], (0.5, 2.0)),
        'metodo': METODO_NODAL,
    }


def circuito_16_20():
    """e^(−t) A hacia a; 1 Ω de a a tierra; 1 F de a a b (vx(0) = 2 V); 1 Ω y 1 H (i(0) = 1 A) de b a tierra."""
    c = Circuito()
    c.corriente('0', 'a', exponencial(1, 1))
    c.resistor('a', '0', 1)
    c.capacitor('a', 'b', 1, v0=2)
    c.resistor('b', '0', 1)
    c.inductor('L1', 'b', '0', 1, i0=1)
    return c


def senales_16_20():
    """vo(t)."""
    return {'vo': inversa(circuito_16_20().respuesta('b'))}


def problema_16_20():
    """Red RLC con fuente de corriente exponencial y condiciones iniciales."""
    return {
        'Vo(s) [V·s]': tex(circuito_16_20().respuesta('b')),
        **tiempo('vo', 'V', senales_16_20()['vo'], (0.5, 2.0)),
        'metodo': METODO_NODAL,
    }


def circuito_16_21():
    """10u(t) A (con 1 Ω en serie) hacia a; 0.5 F de a a tierra; 1 H de a a b; 2 Ω y 1 F de b a tierra."""
    c = Circuito()
    c.corriente('0', 'x', escalon(10))
    c.resistor('x', 'a', 1)
    c.capacitor('a', '0', 0.5)
    c.inductor('L1', 'a', 'b', 1)
    c.resistor('b', '0', 2)
    c.capacitor('b', '0', 1)
    return c


def senales_16_21():
    """vo(t)."""
    return {'vo': inversa(circuito_16_21().respuesta('b'))}


def problema_16_21():
    """Filtro en pi alimentado por un escalón de corriente."""
    return {
        'Vo(s) [V·s]': tex(circuito_16_21().respuesta('b')),
        **tiempo('vo', 'V', senales_16_21()['vo'], (1.0, 5.0)),
        'metodo': METODO_NODAL + ' El resistor en serie con la fuente de corriente no influye en vo.',
        'nota': 'Sin energía inicial; el valor final es 10 A · 2 Ω = 20 V.',
    }


def circuito_16_22():
    """Fuente is = 12e^(−t) A hacia v1; 1 Ω de v1 a tierra; 4 H de v1 a v2; 2 Ω y 1/3 F de v2 a tierra."""
    c = Circuito()
    c.corriente('0', '1', exponencial(12, 1))
    c.resistor('1', '0', 1)
    c.inductor('L1', '1', '2', 4)
    c.resistor('2', '0', 2)
    c.capacitor('2', '0', 1 / 3)
    return c


def senales_16_22():
    """v1(t) y v2(t)."""
    c = circuito_16_22()
    return {'v1': inversa(c.respuesta('1')), 'v2': inversa(c.respuesta('2'))}


def problema_16_22():
    """Tensiones de nodo de una red RLC con fuente de corriente exponencial."""
    c = circuito_16_22()
    s = senales_16_22()
    return {
        'V1(s) [V·s]': tex(c.respuesta('1')),
        'V2(s) [V·s]': tex(c.respuesta('2')),
        **tiempo('v1', 'V', s['v1'], (1.0,)),
        **tiempo('v2', 'V', s['v2'], (1.0,)),
        'metodo': 'Dos nodos en s: Is = V1 + (V1 − V2)/(4s) y (V1 − V2)/(4s) = V2/2 + s·V2/3.',
    }


def circuito_16_23():
    """RLC paralelo: 4u(t) A, 10 Ω, 4 H (i(0) = −2 A) y 1/80 F (v(0) = 5 V)."""
    c = Circuito()
    c.corriente('0', 'a', escalon(4))
    c.resistor('a', '0', 10)
    c.inductor('L1', 'a', '0', 4, i0=-2)
    c.capacitor('a', '0', 1 / 80, v0=5)
    return c


def senales_16_23():
    """v(t) e i(t)."""
    c = circuito_16_23()
    return {'v': inversa(c.respuesta('a')), 'i': inversa(c.respuesta(('i', 'L1')))}


def problema_16_23():
    """RLC paralelo con escalón de corriente y las dos condiciones iniciales."""
    c = circuito_16_23()
    s = senales_16_23()
    return {
        'V(s) [V·s]': tex(c.respuesta('a')),
        'I(s) [A·s]': tex(c.respuesta(('i', 'L1'))),
        **tiempo('v', 'V', s['v'], (0.1,)),
        **tiempo('i', 'A', s['i'], (0.1,)),
        'metodo': 'Nodo en s: 4/s = V/10 + (V/(4s) − 2/s) + (s·V/80 − 5/80); polos −4 ± j2.',
    }


def circuito_16_24():
    """10 mF cargado a 12 V conectado en t = 0 a un inductor de 0.25 H sin corriente."""
    c = Circuito()
    c.capacitor('a', '0', 0.01, v0=12)
    c.inductor('L1', 'a', '0', 0.25)
    return c


def senales_16_24():
    """v(t)."""
    return {'v': inversa(circuito_16_24().respuesta('a'))}


def problema_16_24():
    """Capacitor cargado que pasa de la fuente a un inductor."""
    return {
        'V(s) [V·s]': tex(circuito_16_24().respuesta('a')),
        **tiempo('v', 'V', senales_16_24()['v'], (0.05, 0.1)),
        'metodo': 'v(0) = 12 V (el capacitor estaba conectado a la fuente); LC sin pérdidas: V = 12s/(s² + 400).',
        'nota': 'Se supone que el inductor no lleva corriente antes de la conmutación (estaba desconectado).',
    }


def circuito_16_25():
    """2cos 4t V conectado en t = 0 a 6 Ω, 1 H y 1/9 F en serie (v(0) = 2 V)."""
    c = Circuito()
    c.tension('V1', '1', '0', coseno(2, 4))
    c.resistor('1', '2', 6)
    c.inductor('L1', '2', '3', 1)
    c.capacitor('3', '0', 1 / 9, v0=2)
    return c


def senales_16_25():
    """v(t)."""
    return {'v': inversa(circuito_16_25().respuesta('3'))}


def problema_16_25():
    """RLC serie con fuente coseno y tensión inicial en el capacitor."""
    return {
        'V(s) [V·s]': tex(circuito_16_25().respuesta('3')),
        **tiempo('v', 'V', senales_16_25()['v'], (0.5, 2.0)),
        'metodo': 'Lazo: I = (Vs − 2/s)/(6 + s + 9/s), V = 9I/s + 2/s; polo doble en −3 y par ±j4.',
        'nota': 'Se supone el inductor sin corriente en t = 0 (la llave estaba abierta).',
    }


def circuito_16_26():
    """Inversor: vs = 3e^(−5t) V, 20 kΩ a la entrada −; 10 kΩ ∥ 50 µF de − a la salida; + a tierra."""
    c = Circuito()
    c.tension('V1', 's', '0', exponencial(3, 5))
    c.resistor('s', 'n', 20e3)
    c.resistor('n', 'o', 10e3)
    c.capacitor('n', 'o', 50e-6)
    c.ao('A1', '0', 'n', 'o')
    return c


def senales_16_26():
    """vo(t)."""
    return {'vo': inversa(circuito_16_26().respuesta('o'))}


def problema_16_26():
    """Integrador con pérdidas excitado por una exponencial."""
    return {
        'Vo(s) [V·s]': tex(circuito_16_26().respuesta('o')),
        **tiempo('vo', 'V', senales_16_26()['vo'], (0.2, 1.0)),
        'metodo': 'Vo/Vs = −Zf/R1 = −1/(s + 2), con Zf = 10 kΩ ∥ 1/(50 µF·s).',
        'nota': 'Amplificador operacional ideal y capacitor descargado.',
    }


def circuito_16_27():
    """Escalera con bobinas acopladas: 10e^(−3t) V, L1, 1 Ω, L2, 1 Ω.

    L1 = 2 H de 1 a n (punto en 1); 1 Ω de n a tierra; L2 = 2 H de n a q (punto en n); 1 Ω de q a tierra; M = 1 H.
    """
    c = Circuito()
    c.tension('V1', '1', '0', exponencial(10, 3))
    c.inductor('L1', '1', 'n', 2)
    c.resistor('n', '0', 1)
    c.inductor('L2', 'n', 'q', 2)
    c.resistor('q', '0', 1)
    c.mutua('L1', 'L2', 1)
    return c


def senales_16_27():
    """i1(t) e i2(t)."""
    c = circuito_16_27()
    return {'i1': inversa(c.respuesta(('i', 'L1'))), 'i2': inversa(c.respuesta(('i', 'L2')))}


def problema_16_27():
    """Corrientes de dos bobinas acopladas en una red en escalera."""
    c = circuito_16_27()
    s = senales_16_27()
    return {
        'I1(s) [A·s]': tex(c.respuesta(('i', 'L1'))),
        'I2(s) [A·s]': tex(c.respuesta(('i', 'L2'))),
        **tiempo('i1', 'A', s['i1'], (0.5,)),
        **tiempo('i2', 'A', s['i2'], (0.5,)),
        'metodo': 'Mallas en s con i1 e i2 entrando por los puntos: Vs = 2sI1 + sI2 + (I1 − I2) y '
        '0 = −(I1 − I2) + 2sI2 + sI1 + I2.',
        'nota': 'Sin energía inicial.',
    }


def circuito_16_28():
    """Transformador lineal: 6u(t) V y 1 Ω al primario, 2 Ω en el secundario.

    L1 = 2 H de p a tierra (punto en el extremo de tierra); L2 = 1 H de q a tierra (punto en q); M = 1 H.
    """
    c = Circuito()
    c.tension('V1', '1', '0', escalon(6))
    c.resistor('1', 'p', 1)
    c.inductor('L1', '0', 'p', 2)
    c.inductor('L2', 'q', '0', 1)
    c.mutua('L1', 'L2', 1)
    c.resistor('q', '0', 2)
    return c


def senales_16_28():
    """vo(t)."""
    return {'vo': inversa(circuito_16_28().respuesta('q'))}


def problema_16_28():
    """Transformador lineal con carga resistiva y escalón en el primario."""
    return {
        'Vo(s) [V·s]': tex(circuito_16_28().respuesta('q')),
        **tiempo('vo', 'V', senales_16_28()['vo'], (0.5, 2.0)),
        'metodo': 'Mallas en s con la inductancia mutua (los puntos en extremos opuestos de las bobinas, abajo en el '
        'primario y arriba en el secundario).',
        'nota': 'Sin energía inicial.',
    }


def circuito_16_29():
    """10e^(−t) V, 1 Ω (io) al primario de un transformador ideal 1:2 (puntos arriba); 0.25 F ∥ 8 Ω al secundario."""
    c = Circuito()
    c.tension('V1', '1', '0', exponencial(10, 1))
    c.resistor('1', 'p', 1)
    c.transformador('T1', 'p', '0', 'q', '0', 2)
    c.capacitor('q', '0', 0.25)
    c.resistor('q', '0', 8)
    return c


def senales_16_29():
    """io(t)."""
    return {'io': inversa(circuito_16_29().respuesta(('i', 'T11')))}


def problema_16_29():
    """Transformador ideal con carga RC."""
    return {
        'Io(s) [A·s]': tex(circuito_16_29().respuesta(('i', 'T11'))),
        **tiempo('io', 'A', senales_16_29()['io'], (0.5, 1.0)),
        'metodo': 'La carga reflejada al primario es (8 ∥ 4/s)/n² = 2/(2s + 1); Io = Vs/(1 + 2/(2s + 1)).',
        'nota': 'Capacitor descargado en t = 0.',
    }


# --- Sección 16.4: funciones de transferencia ---


def cociente(a, b):
    """La Transformada a/b de dos transformadas de un solo término."""
    na, da = coeficientes(a)
    nb, db = coeficientes(b)
    return racional(np.polymul(na, db), np.polymul(da, nb))


def salida_16_30():
    """Y(s) = H(s)·X(s), con H = s²/(3s + 1) y X = 4/(s + 1/3)."""
    return racional([4, 0, 0], np.polymul([3, 1], [1, 1 / 3]))


def problema_16_30():
    """Salida de un sistema impropio (grado del numerador mayor) ante una exponencial."""
    y = salida_16_30()
    return {
        'Y(s)': tex(y),
        **tiempo('y', '', inversa(y), (1.0, 3.0)),
        'metodo': 'Y = H·X = (4/3)s²/(s + 1/3)²; la división deja una constante, que es un impulso, y el resto se '
        'invierte con el polo doble.',
        'nota': 'La salida lleva el impulso 1.333δ(t) en el origen; los valores numéricos son de la parte regular.',
    }


def transferencia_16_31():
    """H(s) = s·Y(s) con Y la transformada de 10cos 2t."""
    return racional([10, 0, 0], [1, 0, 4])


def problema_16_31():
    """Función de transferencia a partir de la respuesta al escalón."""
    return {
        'H(s)': tex(transferencia_16_31()),
        'metodo': 'La entrada es 1/s, así que H = Y/X = s·10s/(s² + 4).',
    }


def salidas_16_32():
    """Y(s) para la entrada escalón y para 6te^(−2t), con H = (s + 3)/(s² + 4s + 5)."""
    return {
        'a': racional([1, 3], poli_mul([1, 0], [1, 4, 5])),
        'b': racional([6, 18], poli_mul([1, 4, 4], [1, 4, 5])),
    }


def problema_16_32():
    """Respuesta de un sistema de segundo orden a un escalón y a una rampa amortiguada."""
    y = salidas_16_32()
    return {
        'a) Y(s)': tex(y['a']),
        **tiempo('a) y', '', inversa(y['a']), (1.0,)),
        'b) Y(s)': tex(y['b']),
        **tiempo('b) y', '', inversa(y['b']), (1.0,)),
        'metodo': 'Y = H·X con X = 1/s y X = 6/(s + 2)²; fracciones parciales con el par −2 ± j y el polo doble −2.',
    }


def transferencia_16_33():
    """H(s) = s·Y(s), con Y la transformada de la respuesta al escalón dada."""
    num, raices = sumar_fracciones([([4], [1, 0]), ([0.5], [1, 3]), ([-2, -16], [1, 4, 20])])
    return racional(np.polymul(num, [1, 0]), _poli_raices(raices))


def respuesta_al_escalon_16_33(t):
    """La respuesta al escalón del enunciado (para las pruebas)."""
    t = np.asarray(t, dtype=float)
    return 4 + 0.5 * np.exp(-3 * t) - np.exp(-2 * t) * (2 * np.cos(4 * t) + 3 * np.sin(4 * t))


def problema_16_33():
    """Función de transferencia a partir de la respuesta al escalón."""
    return {
        'H(s)': tex(transferencia_16_33()),
        'metodo': 'Y(s) = 4/s + 0.5/(s + 3) − (2s + 16)/(s² + 4s + 20) (el seno se escribe con s + 2 desplazado); '
        'H = s·Y.',
        'nota': 'H(∞) = y(0+) = 2.5 y H(0) = y(∞) = 4, como pide la respuesta dada.',
    }


def circuito_16_34():
    """Fuente vs (impulso unitario, para obtener H) con 2 Ω y 1 H en serie hasta o; 4 Ω y 0.1 F de o a tierra."""
    c = Circuito()
    c.tension('V1', '1', '0', impulso(1))
    c.resistor('1', 'a', 2)
    c.inductor('L1', 'a', 'o', 1)
    c.resistor('o', '0', 4)
    c.capacitor('o', '0', 0.1)
    return c


def problema_16_34():
    """Función de transferencia de tensión de un filtro RLC."""
    return {
        'H(s)': tex(circuito_16_34().respuesta('o')),
        'metodo': 'Divisor de tensión: H = Zp/(2 + s + Zp), Zp = 4 ∥ 10/s = 4/(1 + 0.4s).',
    }


def circuito_16_35():
    """Fuente vs (impulso) y 0.5 F (corriente i, medida con A1) hasta m; 2i hacia m; 1 H y 3 Ω (vo) a tierra."""
    c = Circuito()
    c.tension('V1', '1', '0', impulso(1))
    c.tension('A1', '1', 'x', 0)
    c.capacitor('x', 'm', 0.5)
    c.cccs('0', 'm', 'A1', 2)
    c.inductor('L1', 'm', 'n', 1)
    c.resistor('n', '0', 3)
    return c


def problema_16_35():
    """Función de transferencia con una fuente de corriente controlada por corriente."""
    return {
        'H(s)': tex(circuito_16_35().respuesta('n')),
        'metodo': 'Nodo m: i + 2i = Vm/(s + 3), con i = 0.5s(Vs − Vm); Vo = 3Vm/(s + 3).',
    }


def transferencia_16_36():
    """H(s) dada como suma de fracciones simples."""
    return Transformada(Termino([5], [1, 1]), Termino([-3], [1, 2]), Termino([6], [1, 4]))


def problema_16_36():
    """Respuesta al impulso de una función de transferencia en fracciones simples."""
    h = inversa(transferencia_16_36())
    return {
        **tiempo('h', '', h, (0.5, 1.0)),
        'metodo': 'h(t) = L⁻¹{H(s)}, término por término: 1/(s + a) ⇔ e^(−at).',
    }


def circuito_16_37():
    """Fuente vs (impulso) y 3 Ω (i1, medida con A1) hasta x; 0.5 F de x a tierra; 2 H (i2) de x a y; 4vx en y."""
    c = Circuito()
    c.tension('V1', '1', '0', impulso(1))
    c.tension('A1', '1', '2', 0)
    c.resistor('2', 'x', 3)
    c.capacitor('x', '0', 0.5)
    c.inductor('L1', 'x', 'y', 2)
    c.vcvs('E1', 'y', '0', 'x', '0', 4)
    return c


def transferencias_16_37():
    """I1/Vs e I2/Vx."""
    c = circuito_16_37()
    return {'a': c.respuesta(('i', 'A1')), 'b': cociente(c.respuesta(('i', 'L1')), c.respuesta('x'))}


def problema_16_37():
    """Admitancia de entrada y de transferencia de una red con una fuente de tensión controlada."""
    h = transferencias_16_37()
    return {
        'a) I1/Vs [S]': tex(h['a']),
        'b) I2/Vx [S]': tex(h['b']),
        'metodo': 'I2 = (Vx − 4Vx)/(2s) da b) directamente; el nodo x con esa I2 da Vx y luego I1 = (Vs − Vx)/3.',
        'nota': 'La red es inestable: I1/Vs tiene un polo en s = +1.43.',
    }


def circuito_16_38():
    """Fuente vs (impulso), 1 Ω (is, por A1) hasta a; 1 F de a a tierra; 1 H de a a b; 1 F y 1 Ω (io, vo) en b."""
    c = Circuito()
    c.tension('V1', '1', '0', impulso(1))
    c.tension('A1', '1', '2', 0)
    c.resistor('2', 'a', 1)
    c.capacitor('a', '0', 1)
    c.inductor('L1', 'a', 'b', 1)
    c.capacitor('b', '0', 1)
    c.tension('A2', 'b', 'c', 0)
    c.resistor('c', '0', 1)
    return c


def transferencias_16_38():
    """H1 = Vo/Vs, H2 = Vo/Is, H3 = Io/Is y H4 = Io/Vs."""
    c = circuito_16_38()
    vo, io, i_s = c.respuesta('b'), c.respuesta(('i', 'A2')), c.respuesta(('i', 'A1'))
    return {'a': vo, 'b': cociente(vo, i_s), 'c': cociente(io, i_s), 'd': io}


def problema_16_38():
    """Cuatro funciones de transferencia de una escalera RLC."""
    h = transferencias_16_38()
    return {
        'a) H1(s)': tex(h['a']),
        'b) H2(s) [Ω]': tex(h['b']),
        'c) H3(s)': tex(h['c']),
        'd) H4(s) [S]': tex(h['d']),
        'metodo': 'Reducción de la escalera: Va/Vs = (s² + s + 1)/(s³ + 2s² + 3s + 2) y Vo/Va = 1/(s² + s + 1); '
        'Is = Vs·Ya/(1 + Ya). Como Io = Vo/1 Ω, H3 = H2 y H4 = H1 en valor.',
    }


def problema_16_39():
    """Amplificador no inversor con un capacitor a tierra en la red de realimentación."""
    return {
        'H(s)': '$1 + sRC$',
        'metodo': 'Ganancia no inversora 1 + Zf/Zg con Zf = R (de la salida a la entrada −) y Zg = 1/(sC).',
    }


def circuito_16_39(r=1e3, c=1e-6):
    """El amplificador con valores de muestra, para las pruebas."""
    k = Circuito()
    k.tension('V1', 's', '0', impulso(1))
    k.ao('A1', 's', 'n', 'o')
    k.resistor('o', 'n', r)
    k.capacitor('n', '0', c)
    return k


def problema_16_40():
    """Respuestas al impulso y al escalón de un circuito RL con la salida en el resistor."""
    return {
        'H(s)': r'$\frac{R}{R + sL}$',
        'a) h(t) [1/s]': r'$\frac{R}{L}e^{-Rt/L}$',
        'b) y(t)': r'$1 - e^{-Rt/L}$',
        'metodo': 'Divisor de tensión H = R/(R + sL) = (R/L)/(s + R/L); la respuesta al escalón es la inversa de H/s.',
    }


def circuito_16_40(r=2.0, inductancia=0.5):
    """El circuito RL con valores de muestra y entrada impulso, para las pruebas."""
    c = Circuito()
    c.tension('V1', 's', '0', impulso(1))
    c.inductor('L1', 's', 'o', inductancia)
    c.resistor('o', '0', r)
    return c


def circuito_16_41():
    """RL paralelo: is = 2e^(−t) A, 4 Ω y 1 H con iL(0) = −2 A."""
    c = Circuito()
    c.corriente('0', 'a', exponencial(2, 1))
    c.resistor('a', '0', 4)
    c.inductor('L1', 'a', '0', 1, i0=-2)
    return c


def senales_16_41():
    """iL(t)."""
    return {'iL': inversa(circuito_16_41().respuesta(('i', 'L1')))}


def problema_16_41():
    """Corriente del inductor de un RL paralelo con corriente inicial."""
    return {
        'IL(s) [A·s]': tex(circuito_16_41().respuesta(('i', 'L1'))),
        **tiempo('iL', 'A', senales_16_41()['iL'], (0.5, 1.0)),
        'metodo': 'Is = V/4 + IL con V = s·IL − L·iL(0) = s·IL + 2: IL = (6 − 2s)/((s + 1)(s + 4)).',
    }


def transferencia_16_42():
    """H(s) = (s + 4)/((s + 1)(s + 2)²)."""
    return racional([1, 4], poli_mul([1, 1], [1, 4, 4]))


def problema_16_42():
    """Respuesta al impulso con un polo doble."""
    return {
        **tiempo('h', '', inversa(transferencia_16_42()), (0.5, 1.0)),
        'metodo': 'Fracciones parciales: 3/(s + 1) − 3/(s + 2) − 2/(s + 2)²; 1/(s + a)² ⇔ te^(−at).',
    }


# --- Sección 16.5: variables de estado ---


def estado(a, b, c, d, autov=True):
    """Las matrices como texto y los autovalores, para una respuesta."""
    resultado = {'A': matriz_tex(a), 'B': matriz_tex(b), 'C': matriz_tex(c), 'D': matriz_tex(d)}
    if autov:
        resultado['autovalores'] = ', '.join(polo_texto(p) for p in autovalores(a) if p.imag >= 0).replace('-', '−')
    return resultado


def salida_de_estado(a, b, c, d, entrada):
    """Y(s) de cada salida para una sola entrada X(s) (una Transformada de un término), con estado inicial nulo."""
    n_x, d_x = coeficientes(entrada)
    resultado = []
    for (i, _), h in sorted(transferencias(a, b, c, d).items()):
        n_h, d_h = coeficientes(h)
        resultado.append((i, racional(np.polymul(n_h, n_x), np.polymul(d_h, d_x))))
    return [y for _, y in resultado]


def modelo_16_43():
    """Estado x = [vC, i] del RLC serie de 16.1; entrada vs, salida i."""
    return [[0, 1], [-1, -1]], [[0], [1]], [[0, 1]], [[0]]


def problema_16_43():
    """Ecuaciones de estado del RLC serie de 16.1."""
    a, b, c, d = modelo_16_43()
    (y,) = salida_de_estado(a, b, c, d, escalon(1))
    return {
        **estado(a, b, c, d),
        **tiempo('i', 'A', inversa(y), (1.0,)),
        'metodo': 'x1 = vC, x2 = i: dvC/dt = i/C y di/dt = (vs − Ri − vC)/L, con R = 1 Ω, L = 1 H, C = 1 F; y = i.',
    }


def modelo_16_44():
    """Estado x = [iL, vC] de la red de 16.2; entrada vs, salida vx."""
    return [[-4 / 3, -1 / 3], [8 / 3, -4 / 3]], [[1], [0]], [[4 / 3, 1 / 3]], [[0]]


def problema_16_44():
    """Ecuaciones de estado de la red de 16.2."""
    a, b, c, d = modelo_16_44()
    (y,) = salida_de_estado(a, b, c, d, escalon(4))
    return {
        **estado(a, b, c, d),
        **tiempo('vx', 'V', inversa(y), (0.5,)),
        'metodo': 'x1 = iL, x2 = vC (+ del lado de x). Nodo x: iL = vx/2 + (vx − vC)/4, así vx = (4iL + vC)/3; '
        'diL/dt = vs − vx y dvC/dt = 8·(vx − vC)/4.',
        'nota': 'vx(t) es la respuesta a vs = 4u(t), la misma de 16.2.',
    }


def modelo_16_45():
    """Estado x = [vC, iL] de la red de 16.45/16.47; entradas v1, v2; salida vo."""
    return [[-2, 4], [-1, 0]], [[2, 0], [1, -1]], [[-1, 0]], [[1, 0]]


def problema_16_45():
    """Ecuaciones de estado de una red RLC con dos fuentes de tensión."""
    a, b, c, d = modelo_16_45()
    h = transferencias(a, b, c, d)
    return {
        **estado(a, b, c, d),
        'Vo/V1': tex(h[(0, 0)]),
        'Vo/V2': tex(h[(0, 1)]),
        'metodo': 'x1 = vC (+ del lado de v1), x2 = iL (del nodo o hacia v2); vo = v1 − vC; nodo o: '
        'C·dvC/dt = vo/2 + iL; L·diL/dt = vo − v2; entradas z = [v1, v2].',
    }


def modelo_16_46():
    """Estado x = [iL, vo] de la red de 16.46; entradas vs, is; salida vo."""
    return [[0, -1], [0.5, -0.125]], [[1, 0], [0, 0.5]], [[0, 1]], [[0, 0]]


def problema_16_46():
    """Ecuaciones de estado de una red con fuente de tensión y fuente de corriente."""
    a, b, c, d = modelo_16_46()
    h = transferencias(a, b, c, d)
    return {
        **estado(a, b, c, d),
        'Vo/Vs': tex(h[(0, 0)]),
        'Vo/Is [Ω]': tex(h[(0, 1)]),
        'metodo': 'x1 = iL, x2 = vo: diL/dt = vs − vo; 2·dvo/dt = iL − vo/4 + is; entradas z = [vs, is].',
    }


def modelo_16_47():
    """La red de 16.45 con salidas i1 (corriente del capacitor) e i2 (del inductor)."""
    a, b, _, _ = modelo_16_45()
    return a, b, [[-0.5, 1], [0, 1]], [[0.5, 0], [0, 0]]


def problema_16_47():
    """Ecuaciones de estado de la red de 16.45 con las corrientes como salidas."""
    a, b, c, d = modelo_16_47()
    return {
        **estado(a, b, c, d),
        'metodo': 'El mismo estado de 16.45 (x1 = vC, x2 = iL = i2); i1 = vo/2 + iL = (v1 − vC)/2 + iL; '
        'salidas y = [i1, i2] y entradas z = [v1, v2].',
        'nota': 'La figura no dice qué salidas se piden; se toman las corrientes i1 e i2 que rotula.',
    }


def modelo_16_48():
    """La ecuación y'' + 4y' + 3y = z en forma de estado."""
    return [[0, 1], [-3, -4]], [[0], [1]], [[1, 0]], [[0]]


def problema_16_48():
    """Ecuaciones de estado de una ecuación diferencial de segundo orden."""
    a, b, c, d = modelo_16_48()
    return {
        **estado(a, b, c, d),
        'metodo': 'x1 = y, x2 = dy/dt: dx1/dt = x2, dx2/dt = −3x1 − 4x2 + z; y = x1.',
    }


def modelo_16_49():
    """La ecuación y'' + 5y' + 6y = z' + z en forma canónica controlable."""
    return [[0, 1], [-6, -5]], [[0], [1]], [[1, 1]], [[0]]


def problema_16_49():
    """Ecuaciones de estado con la derivada de la entrada en el segundo miembro."""
    a, b, c, d = modelo_16_49()
    return {
        **estado(a, b, c, d),
        'H(s)': tex(transferencias(a, b, c, d)[(0, 0)]),
        'metodo': 'H = (s + 1)/(s² + 5s + 6); con x1″ + 5x1′ + 6x1 = z y x2 = x1′, la salida es y = x1 + x2 '
        '(forma canónica controlable).',
        'nota': 'Hay otras elecciones de estado válidas; todas dan la misma H(s).',
    }


def modelo_16_50():
    """La ecuación y''' + 6y'' + 11y' + 6y = z en forma de estado."""
    return [[0, 1, 0], [0, 0, 1], [-6, -11, -6]], [[0], [0], [1]], [[1, 0, 0]], [[0]]


def problema_16_50():
    """Ecuaciones de estado de una ecuación diferencial de tercer orden."""
    a, b, c, d = modelo_16_50()
    return {
        **estado(a, b, c, d),
        'metodo': 'x1 = y, x2 = y′, x3 = y″: dx3/dt = −6x1 − 11x2 − 6x3 + z; y = x1.',
    }


def modelo_16_51():
    """El modelo de estado dado."""
    return [[-4, 4], [-2, 0]], [[0], [2]], [[1, 0]], [[0]]


def senales_16_51():
    """y(t) con entrada escalón y estado inicial nulo."""
    a, b, c, d = modelo_16_51()
    (y,) = salida_de_estado(a, b, c, d, escalon(1))
    return {'y': inversa(y)}


def problema_16_51():
    """Respuesta al escalón de un modelo de estado de segundo orden."""
    a, b, c, d = modelo_16_51()
    return {
        'H(s)': tex(transferencias(a, b, c, d)[(0, 0)]),
        'autovalores': estado(a, b, c, d)['autovalores'],
        **tiempo('y', '', senales_16_51()['y'], (0.5, 1.0)),
        'metodo': 'H = C(sI − A)⁻¹B = 8/(s² + 4s + 8); Y = H/s y fracciones parciales.',
        'nota': 'Estado inicial nulo.',
    }


def modelo_16_52():
    """El modelo de estado dado, con entradas [u, 2u] y dos salidas."""
    return [[-2, -1], [2, -4]], [[1, 1], [4, 0]], [[-2, -2], [1, 0]], [[2, 0], [0, -1]]


def senales_16_52():
    """y1(t) e y2(t) con las entradas escalón y estado inicial nulo."""
    a, b, c, d = modelo_16_52()
    b1 = np.asarray(b, dtype=float) @ [1, 2]
    d1 = np.asarray(d, dtype=float) @ [1, 2]
    y1, y2 = salida_de_estado(a, b1.reshape(2, 1), c, d1.reshape(2, 1), escalon(1))
    return {'y1': inversa(y1), 'y2': inversa(y2)}


def problema_16_52():
    """Respuesta de un modelo de estado con dos entradas escalón y dos salidas."""
    a, _, _, _ = modelo_16_52()
    s = senales_16_52()
    return {
        'autovalores': estado(a, [[0]], [[0]], [[0]])['autovalores'],
        **tiempo('y1', '', s['y1'], (0.5,)),
        **tiempo('y2', '', s['y2'], (0.5,)),
        'metodo': 'Las entradas son z = [1, 2]u(t): B·z = [3, 4]u(t) y D·z = [2, −2]u(t); Y = [C(sI − A)⁻¹B + D]Z.',
        'nota': 'La matriz C impresa trae un «−0», que es 0. Estado inicial nulo; tanto y1 como y2 tienen un salto '
        'en t = 0 por el término D.',
    }


# --- Sección 16.6: estabilidad y síntesis de redes ---


def routh(coeficientes_):
    """Primera columna del arreglo de Routh de un polinomio (coeficientes en potencias decrecientes)."""
    c = [float(x) for x in coeficientes_]
    n = len(c)
    filas = [c[0::2], c[1::2]]
    ancho = (n + 1) // 2
    filas = [f + [0.0] * (ancho - len(f)) for f in filas]
    while len(filas) < n:
        a, b = filas[-2], filas[-1]
        if b[0] == 0:
            b = [1e-12] + b[1:]
        nueva = [(b[0] * a[k + 1] - a[0] * b[k + 1]) / b[0] for k in range(ancho - 1)] + [0.0]
        filas.append(nueva)
    return [f[0] for f in filas]


def modelo_16_53(r, inductancia=1.0, c=1.0):
    """RLC paralelo con estado [v, io] y salida io: C·dv/dt = is − v/R − io, L·dio/dt = v."""
    return [[-1 / (r * c), -1 / c], [1 / inductancia, 0]], [[1 / c], [0]], [[0, 1]], [[0]]


def problema_16_53():
    """Estabilidad de un RLC paralelo con la corriente del inductor como salida."""
    return {
        'H(s)': r'$\frac{1/(LC)}{s^{2} + s/(RC) + 1/(LC)}$',
        'polos': r'$-\frac{1}{2RC} \pm \sqrt{\frac{1}{4R^{2}C^{2}} - \frac{1}{LC}}$',
        'condición': 'estable para R > 0 (con L > 0 y C > 0)',
        'metodo': 'Divisor de corriente: Io/Is = (1/(sL))/(1/R + sC + 1/(sL)). Routh–Hurwitz de s² + s/(RC) + 1/(LC): '
        'la primera columna es 1, 1/(RC), 1/(LC), toda positiva si R, L, C > 0, y la parte real de los polos, '
        '−1/(2RC), es negativa.',
        'nota': 'Con R → ∞ (sin pérdidas) los polos quedan sobre el eje jω, y con R < 0 pasan al semiplano derecho.',
    }


def transferencia_16_54():
    """H = H1·H2 = 3/((s + 1)(s + 4))."""
    return producto(fr([3], [1, 1]), fr([1], [1, 4]))


def problema_16_54():
    """Dos sistemas de primer orden en cascada."""
    h = inversa(transferencia_16_54())
    return {
        'H(s)': tex(transferencia_16_54()),
        **tiempo('a) h', '1/s', h, (0.5, 1.0)),
        'b) estable': 'sí: polos en −1 y −4, en el semiplano izquierdo',
        'metodo': 'En cascada, H = H1·H2 (h = h1 ∗ h2) con H1 = 3/(s + 1) y H2 = 1/(s + 4); fracciones parciales.',
    }


def circuito_16_55(r=1e3, c=1e-6):
    """Dos integradores inversores R–C en cascada, con valores de muestra y entrada impulso."""
    k = Circuito()
    k.tension('V1', 's', '0', impulso(1))
    k.resistor('s', 'n1', r)
    k.capacitor('n1', 'o1', c)
    k.ao('A1', '0', 'n1', 'o1')
    k.resistor('o1', 'n2', r)
    k.capacitor('n2', 'o', c)
    k.ao('A2', '0', 'n2', 'o')
    return k


def problema_16_55():
    """Estabilidad de dos integradores en cascada."""
    return {
        'H(s)': r'$\frac{1}{s^{2}R^{2}C^{2}}$',
        'estable': 'no: polo doble en s = 0; la respuesta al escalón crece como t²/(2R²C²)',
        'metodo': 'Cada integrador inversor da −1/(sRC); en cascada, H = 1/(sRC)².',
    }


def problema_16_56():
    """Síntesis de un pasabanda de segundo orden con R en serie y L ∥ C en derivación."""
    r = 1e3
    c = 1 / (2 * r)
    inductancia = 1 / (6 * c)
    return {
        'L [H]': inductancia,
        'C [µF]': c * 1e6,
        'metodo': 'V2/V1 = (s/(RC))/(s² + s/(RC) + 1/(LC)); se igualan 1/(RC) = 2 y 1/(LC) = 6 con R = 1 kΩ.',
    }


def problema_16_57():
    """Síntesis de un adelanto-atraso con un inversor de impedancias R ∥ C."""
    c1 = 10e-6
    r1 = 1 / (1000 * c1)
    c2 = 2 * c1
    r2 = 1 / (4000 * c2)
    return {
        'R1 [Ω]': r1,
        'R2 [Ω]': r2,
        'C2 [µF]': c2 * 1e6,
        'metodo': 'Vo/Vi = −Y1/Y2 = −(C1/C2)(s + 1/(R1C1))/(s + 1/(R2C2)); C1/C2 = 1/2, R1C1 = 1/1000 y '
        'R2C2 = 1/4000.',
        'nota': 'La figura rotula + la entrada del nodo de suma y − la de tierra; con el amplificador ideal la '
        'función de transferencia es la misma, pero el circuito funciona realimentado negativamente sólo con los '
        'rótulos al revés (− en el nodo de suma), como es lo habitual.',
    }


def problema_16_58():
    """Síntesis de un pasaaltos inversor con admitancias."""
    r1 = 1e3
    c1 = 1 / (10 * r1)
    return {
        'C1 [µF]': c1 * 1e6,
        'C2 [µF]': c1 * 1e6,
        'metodo': 'Vo/Vs = −Y3/(Y1 + Y2) = −sC2/(sC1 + 1/R1) = −(C2/C1)·s/(s + 1/(R1C1)); C2 = C1 y R1C1 = 0.1 s.',
    }


def problema_16_59():
    """Síntesis de un pasabajos de segundo orden con la topología de Sallen–Key de ganancia unitaria."""
    r1 = r2 = 1e3
    g = 1 / r1 + 1 / r2
    c2 = g / 100
    c1 = 1 / (r1 * r2 * 1e6 * c2)
    return {
        'R2 [Ω]': r2,
        'C1 [nF]': c1 * 1e9,
        'C2 [µF]': c2 * 1e6,
        'metodo': 'Vo/Vent = Y1Y2/(Y1Y2 + Y3(Y1 + Y2 + Y4)) = (1/(R1R2C1C2))/(s² + s(1/R1 + 1/R2)/C2 + '
        '1/(R1R2C1C2)); se igualan 100 y 10⁶.',
        'nota': 'Hay dos ecuaciones para tres incógnitas: se eligió R2 = R1 = 1 kΩ; otras elecciones son válidas.',
    }


# --- Problemas de mayor extensión ---


def circuito_16_60(c1=0.5e-6):
    """Fuente vi y C1 hasta a; 10 kΩ de a a vo; 10 kΩ de a a la entrada −; 1 µF de − a vo; + a tierra."""
    k = Circuito()
    k.tension('V1', 'i', '0', impulso(1))
    k.capacitor('i', 'a', c1)
    k.resistor('a', 'o', 10e3)
    k.resistor('a', 'n', 10e3)
    k.capacitor('n', 'o', 1e-6)
    k.ao('A1', '0', 'n', 'o')
    return k


def problema_16_60():
    """Pasabanda de realimentación múltiple con un amplificador operacional."""
    num, den = coeficientes(circuito_16_60().respuesta('o'))
    return {
        'a [1/s]': float(num[0] / den[0]),
        'b [1/s]': float(den[1] / den[0]),
        'c [1/s²]': float(den[2] / den[0]),
        'metodo': 'Tierra virtual en la entrada −: Va = −sR·C2·Vo; nodo a: sC1(Vi − Va) = (Va − Vo)/R + Va/R. '
        'Vo/Vi = −(s/(RC2))/(s² + 2s/(RC1) + 1/(R²C1C2)).',
        'nota': 'La figura rotula «0.5 ΩF» el capacitor de entrada; se toma 0.5 µF (la Ω reemplaza a la µ). El '
        'coeficiente a es negativo porque el circuito invierte.',
    }


def corriente_16_61():
    """I(s) = Y(s)·8/s con Y = 0.25(s + 1)/(s + 3)."""
    return racional([2, 2], [1, 3, 0])


def problema_16_61():
    """Admitancia de un polo y un cero, y la corriente al conectar una batería."""
    return {
        'a) Y(s) [S]': tex(racional([0.25, 0.25], [1, 3])),
        **tiempo('b) i', 'A', inversa(corriente_16_61()), (0.5,)),
        'metodo': 'Y = K(s + 1)/(s + 3) con K = Y(∞) = 0.25 S; I = Y·8/s y fracciones parciales.',
        'nota': 'i(0+) = 8 V·Y(∞) = 2 A e i(∞) = 8 V·Y(0) = 0.6667 A. Una red que la realiza: 4 Ω en serie con '
        '8 Ω ∥ 1/8 F, porque 1/Y = 4 + 8/(s + 1).',
    }


def circuito_16_62(r=1e3, c=1e-6):
    """Girador con valores de muestra: inversor R, R; integrador R, C; carga R a tierra con io; entrada impulso."""
    k = Circuito()
    k.tension('V1', 'i', '0', impulso(1))
    k.resistor('i', 'n1', r)
    k.resistor('n1', 'o1', r)
    k.ao('A1', '0', 'n1', 'o1')
    k.resistor('o1', 'n2', r)
    k.capacitor('n2', 'o', c)
    k.ao('A2', '0', 'n2', 'o')
    k.tension('A3', 'o', 'x', 0)
    k.resistor('x', '0', r)
    return k


def problema_16_62():
    """Girador con dos amplificadores operacionales."""
    return {
        'Vi/Io [Ω]': '$sCR^{2}$',
        'L [H]': '$CR^{2}$',
        'metodo': 'El primer amplificador invierte (−Vi); el integrador da Vo = Vi/(sRC); Io = Vo/R = Vi/(sR²C), '
        'así que Vi/Io = sCR², la impedancia de un inductor L = CR².',
    }

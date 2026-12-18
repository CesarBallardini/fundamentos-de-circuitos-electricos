"""Soluciones de los problemas de fin de capítulo del capítulo 15, «Introducción a la transformada de Laplace».

Cada función problema_15_N() resuelve un problema y devuelve un dict con las magnitudes pedidas, más 'metodo' y, si
corresponde, 'nota'. Las transformadas y las funciones del tiempo van como texto entre signos de dólar; como en el
libro, toda función del tiempo es nula para t < 0 y f(t) significa f(t)u(t), salvo cuando la respuesta tiene varios
tramos con retardo, que llevan su escalón u(t − T) escrito. Junto a cada función del tiempo va su valor en un
instante, para que se pueda comprobar sin reescribir la fórmula.

Los cálculos se hacen con tres piezas propias, sin álgebra simbólica:

- Transformada: una suma de términos K·N(s)/D(s)·e^(−Ts), con N y D polinomios de coeficientes numéricos (D como
  producto de factores con su potencia), más un factor 1/(1 − e^(−Ps)) para las funciones periódicas. Da el texto
  de la transformada y su valor en cualquier s complejo.
- inversa(): la transformada inversa por fracciones parciales. Cada polo p de multiplicidad m aporta los residuos
  c_j de c_j/(s − p)^j, que resultan de la serie de Taylor de (s − p)^m·F(s) alrededor de p; un término e^(−Ts)
  retarda su inversa T segundos (propiedad de desplazamiento en el tiempo) y la parte entera de una fracción
  impropia da impulsos y sus derivadas.
- Senal: la función del tiempo resultante, como suma de impulsos, términos A·t^k·e^(pt) (polos reales) y
  t^k·e^(σt)(A cos ωt + B sen ωt) (cada par de polos complejos σ ± jω), agrupados por retardo. Da el texto y el
  valor numérico.

Las transformadas directas de las secciones 15.2 y 15.3 se obtienen con las propiedades (linealidad, desplazamientos
en el tiempo y en la frecuencia, derivación en s, funciones periódicas), y se escriben ya reducidas en la estructura
Transformada; las pruebas las comparan con la integral de la definición calculada numéricamente.
"""

import cmath
import math

import numpy as np

TITULO = 'Introducción a la transformada de Laplace'
ARCHIVO = 'cap15-introduccion-a-la-transformada-de-laplace'
SECCIONES = {
    '15.2 y 15.3': range(1, 27),
    '15.4': range(27, 41),
    '15.5': range(41, 50),
    '15.6': range(50, 61),
}
PROBLEMAS = range(1, 61)

PI = math.pi
E = math.e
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


# --- Valores inicial y final ---


def valor_inicial(termino):
    """Límite de s·F(s) cuando s → ∞ de un término racional sin retardo (None si es infinito)."""
    num = np.trim_zeros(np.asarray(termino.num, dtype=float), 'f')
    den = termino.denominador()
    exceso = len(den) - len(num)  # grado de D − grado de N
    if exceso > 1:
        return 0.0
    if exceso == 1:
        return float(num[0] / den[0])
    return None


def valor_final(termino):
    """(valor, motivo): lim s·F(s) cuando s → 0 si todos los polos de s·F(s) están en el semiplano izquierdo."""
    lista = polos(termino)
    malos = [p for p, m in lista if p.real > 1e-12 or (abs(p.real) <= 1e-12 and (abs(p) > 1e-12 or m > 1))]
    if malos:
        texto = ', '.join(_polo_texto(p) for p in malos if p.imag >= 0)
        return None, f'no existe: polo(s) en {texto}'
    num = np.asarray(termino.num, dtype=float)
    den = termino.denominador()
    # s·F(s) = s·N/D; si D tiene un polo simple en 0, se cancela.
    if any(abs(p) <= 1e-12 for p, _ in lista):
        return float(num[-1] / den[-2]), ''
    return 0.0, ''


def _polo_texto(p):
    """Texto de un polo: «2», «0.16 ± j1.17»."""
    if p.imag == 0:
        return _numero(p.real).replace('-', '−')
    return f'{_numero(p.real)} ± j{_numero(abs(p.imag))}'.replace('-', '−')


# --- Ayudas para formar las respuestas ---


def fr(num, *den, retardo=0.0):
    """Transformada de un solo término (abreviatura)."""
    return Transformada(Termino(num, *den, retardo=retardo))


def respuesta_directa(pares):
    """{'F(s) a)': texto, …} de {inciso: (f, F)} (f es una función de t; F, una Transformada)."""
    return {f'{inciso}) F(s)': par.F.tex() for inciso, par in pares.items()}


def respuesta_inversa(transformadas, instante=1.0, nombre='f', fase=False):
    """{'a) f(t)': texto, 'a) f(1)': valor, …} de {inciso: Transformada}."""
    resultado = {}
    for inciso, transformada in transformadas.items():
        senal = inversa(transformada, fase=fase)
        prefijo = f'{inciso}) ' if inciso else ''
        resultado[f'{prefijo}{nombre}(t)'] = senal.tex()
        resultado[f'{prefijo}{nombre}({_numero(instante)})'] = float(senal(instante))
    return resultado


class Par:
    """Un par transformado para las pruebas: f(t) numérica (parte regular), F(s) e impulsos [(A, n, T)].

    sigma: abscisa de convergencia (F(s) vale para Re s > sigma); periodo: el de f, si es periódica.
    """

    def __init__(self, f, transformada, impulsos=(), sigma=0.0):
        """Guarda la función del tiempo, la transformada, los impulsos y la abscisa de convergencia."""
        self.f = f
        self.F = transformada
        self.impulsos = list(impulsos)
        self.sigma = sigma


def u(x):
    """Escalón unitario, que vale 1 en el origen."""
    return np.heaviside(np.asarray(x, dtype=float), 1.0)


def _tramos(t, tramos):
    """Función definida por tramos [(desde, hasta, función)], cero fuera de ellos."""
    t = np.asarray(t, dtype=float)
    total = np.zeros_like(t)
    for desde, hasta, g in tramos:
        total = total + np.where((t >= desde) & (t < hasta), g(t), 0.0)
    return total


def periodica(g, periodo):
    """La función periódica de t ≥ 0 cuyo primer periodo es g en [0, periodo)."""
    return lambda t: np.where(np.asarray(t) >= 0, g(np.mod(t, periodo)), 0.0)


# --- Secciones 15.2 y 15.3: definición y propiedades ---

A_MUESTRA, W_MUESTRA, TH_MUESTRA, TAU_MUESTRA, BETA_MUESTRA = 0.7, 3.0, 0.4, 1.5, 2.0


def pares_15_1():
    """Coseno y seno hiperbólicos, cosh at y senh at, con a = A_MUESTRA para las pruebas."""
    a = A_MUESTRA
    return {
        'a': Par(lambda t: np.cosh(a * t), fr([1, 0], [1, 0, -(a**2)]), sigma=a),
        'b': Par(lambda t: np.sinh(a * t), fr([a], [1, 0, -(a**2)]), sigma=a),
    }


def problema_15_1():
    """Coseno y seno hiperbólicos de at."""
    return {
        'a) F(s)': '$\\frac{s}{s^{2} - a^{2}}$',
        'b) F(s)': '$\\frac{a}{s^{2} - a^{2}}$',
        'metodo': 'cosh at = (e^(at) + e^(−at))/2 y senh at = (e^(at) − e^(−at))/2; linealidad con e^(±at) ⇔ '
        '1/(s ∓ a).',
        'nota': 'Valen para Re s > ∣a∣.',
    }


def pares_15_2():
    """cos(ωt + θ) y sen(ωt + θ), con ω = W_MUESTRA y θ = TH_MUESTRA para las pruebas."""
    w, th = W_MUESTRA, TH_MUESTRA
    return {
        'a': Par(lambda t: np.cos(w * t + th), fr([math.cos(th), -w * math.sin(th)], [1, 0, w**2])),
        'b': Par(lambda t: np.sin(w * t + th), fr([math.sin(th), w * math.cos(th)], [1, 0, w**2])),
    }


def problema_15_2():
    """Coseno y seno con fase."""
    return {
        'a) F(s)': '$\\frac{s\\cos\\theta - \\omega\\sin\\theta}{s^{2} + \\omega^{2}}$',
        'b) F(s)': '$\\frac{s\\sin\\theta + \\omega\\cos\\theta}{s^{2} + \\omega^{2}}$',
        'metodo': 'Se desarrolla el coseno o el seno de la suma y se usan cos ωt ⇔ s/(s² + ω²) y sen ωt ⇔ '
        'ω/(s² + ω²).',
    }


def pares_15_3():
    """Exponenciales por cosenos, senos y funciones hiperbólicas."""
    return {
        'a': Par(lambda t: np.exp(-2 * t) * np.cos(3 * t), fr([1, 2], [1, 4, 13])),
        'b': Par(lambda t: np.exp(-2 * t) * np.sin(4 * t), fr([4], [1, 4, 20])),
        'c': Par(lambda t: np.exp(-3 * t) * np.cosh(2 * t), fr([1, 3], [1, 1], [1, 5])),
        'd': Par(lambda t: np.exp(-4 * t) * np.sinh(t), fr([1], [1, 3], [1, 5])),
        'e': Par(lambda t: t * np.exp(-t) * np.sin(2 * t), fr([4, 4], ([1, 2, 5], 2))),
    }


def problema_15_3():
    """e^(−2t)cos 3t, e^(−2t)sen 4t, e^(−3t)cosh 2t, e^(−4t)senh t y t·e^(−t)sen 2t."""
    return {
        **respuesta_directa(pares_15_3()),
        'metodo': 'Desplazamiento en frecuencia, e^(−at)f(t) ⇔ F(s + a); en e), además, t·f(t) ⇔ −dF/ds.',
    }


def pares_15_4():
    """6cos(4t − 1) y 2u(t) + 5e^(−3(t−2))u(t − 2)."""
    return {
        'a': Par(lambda t: 6 * np.cos(4 * t - 1), fr([6 * math.cos(1), 24 * math.sin(1)], [1, 0, 16])),
        'b': Par(lambda t: 2 + 5 * np.exp(-3 * (t - 2)) * u(t - 2), fr([2], [1, 0]) + fr([5], [1, 3], retardo=2)),
    }


def problema_15_4():
    """Coseno con fase de −1 rad y escalón más exponencial retardada."""
    return {
        **respuesta_directa(pares_15_4()),
        'metodo': 'a) cos(4t − 1) = cos 4t·cos 1 + sen 4t·sen 1; b) desplazamiento en el tiempo, f(t − 2)u(t − 2) '
        '⇔ e^(−2s)F(s).',
        'nota': 'En a), el ángulo de 1 está en radianes: 6cos 1 = 3.242 y 24 sen 1 = 20.2.',
    }


def pares_15_5():
    """Los incisos a) a f); el g), δ^(n)(t) ⇔ s^n, se prueba aparte."""
    a, b = math.sqrt(3) / 2, 1.0  # cos(2t + 30°) ⇔ (a·s − b)/(s² + 4)
    return {
        'a': Par(
            lambda t: t**2 * np.cos(2 * t + PI / 6),
            fr([2 * a, -6 * b, -24 * a, 8 * b], ([1, 0, 4], 3)),
        ),
        'b': Par(lambda t: 3 * t**4 * np.exp(-2 * t), fr([72], ([1, 2], 5))),
        'c': Par(lambda t: 2 * t, fr([2], ([1, 0], 2)) + fr([-4, 0]), impulsos=[(-4.0, 1, 0.0)]),
        'd': Par(lambda t: 2 * np.exp(-(t - 1)), fr([2 * E], [1, 1])),
        'e': Par(lambda t: 5 + 0 * t, fr([5], [1, 0])),
        'f': Par(lambda t: 6 * np.exp(-t / 3), fr([18], [3, 1])),
    }


def problema_15_5():
    """t²cos(2t + 30°), 3t⁴e^(−2t), 2t − 4δ'(t), 2e^(−(t−1))u(t), 5u(t/2), 6e^(−t/3) y δ^(n)(t)."""
    return {
        **respuesta_directa(pares_15_5()),
        'g) F(s)': '$s^{n}$',
        'metodo': 'a) cos(2t + 30°) ⇔ (s cos 30° − 2 sen 30°)/(s² + 4) y t²f ⇔ d²F/ds²; b) tⁿ ⇔ n!/s^(n+1) con '
        'desplazamiento en frecuencia; c) y g) derivación en el tiempo de δ(t) ⇔ 1; d) 2e^(−(t−1)) = 2e·e^(−t); '
        'e) u(t/2) = u(t); f) e^(−t/3) ⇔ 1/(s + 1/3).',
        'nota': 'En a), √3 = 1.732; en d), 2e = 5.437. El inciso d) no está retardado: el escalón es u(t).',
    }


def pares_15_6():
    """2t en (0, 1), t en (1, 2) y cero después."""
    return {
        '': Par(
            lambda t: _tramos(t, [(0, 1, lambda x: 2 * x), (1, 2, lambda x: x)]),
            fr([2], ([1, 0], 2)) + fr([-1, -1], ([1, 0], 2), retardo=1) + fr([-2, -1], ([1, 0], 2), retardo=2),
        ),
    }


def problema_15_6():
    """Función por tramos: 2t, luego t, luego cero."""
    return {
        'F(s)': '$\\frac{2 - (s + 1)e^{-s} - (2s + 1)e^{-2s}}{s^{2}}$',
        'metodo': 'f = 2t·u(t) − t·u(t − 1) − t·u(t − 2), con t·u(t − a) = (t − a)u(t − a) + a·u(t − a) y '
        'desplazamiento en el tiempo.',
    }


def pares_15_7():
    """(2t + 4), (4 + 3e^(−2t)), 6sen 3t + 8cos 3t y e^(−2t)cosh 4t."""
    return {
        'a': Par(lambda t: 2 * t + 4, fr([4, 2], ([1, 0], 2))),
        'b': Par(lambda t: 4 + 3 * np.exp(-2 * t), fr([7, 8], [1, 0], [1, 2])),
        'c': Par(lambda t: 6 * np.sin(3 * t) + 8 * np.cos(3 * t), fr([8, 18], [1, 0, 9])),
        'd': Par(lambda t: np.exp(-2 * t) * np.cosh(4 * t), fr([1, 2], [1, -2], [1, 6]), sigma=2.0),
    }


def problema_15_7():
    """Rampa más escalón, escalón más exponencial, seno más coseno y exponencial por coseno hiperbólico."""
    return {
        **respuesta_directa(pares_15_7()),
        'metodo': 'Linealidad con t ⇔ 1/s², 1 ⇔ 1/s, e^(−at) ⇔ 1/(s + a), sen y cos; en d), cosh 4t ⇔ '
        's/(s² − 16) desplazada a s + 2.',
        'nota': 'En d), la transformada vale para Re s > 2 (polo en s = 2).',
    }


def pares_15_8():
    """2t·u(t − 4), 5cos t·δ(t − 2), e^(−t)u(t − τ) y sen 2t·u(t − τ), con τ = TAU_MUESTRA."""
    tau = TAU_MUESTRA
    return {
        'a': Par(lambda t: 2 * t * u(t - 4), fr([8, 2], ([1, 0], 2), retardo=4)),
        'b': Par(lambda t: 0 * t, fr([5 * math.cos(2)], retardo=2), impulsos=[(5 * math.cos(2), 0, 2.0)]),
        'c': Par(lambda t: np.exp(-t) * u(t - tau), fr([math.exp(-tau)], [1, 1], retardo=tau)),
        'd': Par(
            lambda t: np.sin(2 * t) * u(t - tau),
            fr([math.sin(2 * tau), 2 * math.cos(2 * tau)], [1, 0, 4], retardo=tau),
        ),
    }


def problema_15_8():
    """Funciones con escalones e impulsos retardados."""
    return {
        'a) F(s)': pares_15_8()['a'].F.tex(),
        'b) F(s)': '$5\\cos 2\\,e^{-2s} = -2.081e^{-2s}$',
        'c) F(s)': '$\\frac{e^{-\\tau}e^{-\\tau s}}{s + 1}$',
        'd) F(s)': '$\\frac{2\\cos 2\\tau + s\\sin 2\\tau}{s^{2} + 4}e^{-\\tau s}$',
        'metodo': 'Se escribe cada función como g(t − a)u(t − a) y se aplica el desplazamiento en el tiempo; en '
        'b), la propiedad de selección del impulso: cos t·δ(t − 2) = cos 2·δ(t − 2).',
        'nota': 'El inciso c) está impreso «e^(−t)u(t − t)», lo que daría u(0); se toma u(t − τ), como en d) '
        '(errata probable). En a), 2t·u(t − 4) = 2(t − 4)u(t − 4) + 8u(t − 4).',
    }


def pares_15_9():
    """(t − 4)u(t − 2), 2e^(−4t)u(t − 1), 5cos(2t − 1) y 6[u(t − 2) − u(t − 4)]."""
    return {
        'a': Par(lambda t: (t - 4) * u(t - 2), fr([-2, 1], ([1, 0], 2), retardo=2)),
        'b': Par(lambda t: 2 * np.exp(-4 * t) * u(t - 1), fr([2 * math.exp(-4)], [1, 4], retardo=1)),
        'c': Par(lambda t: 5 * np.cos(2 * t - 1), fr([5 * math.cos(1), 10 * math.sin(1)], [1, 0, 4])),
        'd': Par(lambda t: 6 * (u(t - 2) - u(t - 4)), fr([6], [1, 0], retardo=2) + fr([-6], [1, 0], retardo=4)),
    }


def problema_15_9():
    """Rampa y exponencial retardadas, coseno con fase y pulso."""
    return {
        **respuesta_directa(pares_15_9()),
        'metodo': 'Desplazamiento en el tiempo: (t − 4)u(t − 2) = (t − 2)u(t − 2) − 2u(t − 2) y 2e^(−4t)u(t − 1) = '
        '2e^(−4)·e^(−4(t−1))u(t − 1); en c), cos(2t − 1) = cos 2t·cos 1 + sen 2t·sen 1.',
        'nota': 'En b), 2e^(−4) = 0.03663; en c), el ángulo de 1 está en radianes.',
    }


def pares_15_10():
    """Derivada g = d/dt(t·e^(−t)cos t) = e^(−t)cos t − t·e^(−t)cos t − t·e^(−t)sen t."""
    return {
        '': Par(
            lambda t: np.exp(-t) * (np.cos(t) - t * np.cos(t) - t * np.sin(t)),
            fr([1, 2, 0, 0], ([1, 2, 2], 2)),
        ),
    }


def problema_15_10():
    """Derivada de t·e^(−t)cos t, por dos caminos."""
    return {
        'G(s)': pares_15_10()[''].F.tex(),
        'metodo': '1) L[t·e^(−t)cos t] = (s² + 2s)/(s² + 2s + 2)², que vale 0 en t = 0, y derivación: G = s·F; '
        '2) se deriva primero y se transforman los tres términos; los dos caminos dan el mismo resultado.',
    }


def pares_15_11():
    """6e^(−t)cosh 2t, 3t·e^(−2t)senh 4t y 8e^(−3t)cosh t·u(t − 2)."""
    return {
        'a': Par(lambda t: 6 * np.exp(-t) * np.cosh(2 * t), fr([6, 6], [1, -1], [1, 3]), sigma=1.0),
        'b': Par(
            lambda t: 3 * t * np.exp(-2 * t) * np.sinh(4 * t), fr([24, 48], ([1, -2], 2), ([1, 6], 2)), sigma=2.0
        ),
        'c': Par(
            lambda t: 8 * np.exp(-3 * t) * np.cosh(t) * u(t - 2),
            fr([4 * math.exp(-4)], [1, 2], retardo=2) + fr([4 * math.exp(-8)], [1, 4], retardo=2),
        ),
    }


def problema_15_11():
    """Exponenciales por funciones hiperbólicas, una de ellas retardada."""
    return {
        **respuesta_directa(pares_15_11()),
        'metodo': 'cosh y senh como suma de exponenciales, desplazamiento en frecuencia y t·f ⇔ −dF/ds; en c), '
        '8e^(−3t)cosh t = 4e^(−2t) + 4e^(−4t), escrita como función de t − 2.',
        'nota': 'En c), 4e^(−4) = 0.07326 y 4e^(−8) = 0.001342. Las de a) y b) valen para Re s > 1 y Re s > 2.',
    }


def pares_15_12():
    """e^(−2t)cos 4t."""
    return {'': Par(lambda t: np.exp(-2 * t) * np.cos(4 * t), fr([1, 2], [1, 4, 20]))}


def problema_15_12():
    """Coseno amortiguado."""
    return {
        'G(s)': pares_15_12()[''].F.tex(),
        'metodo': 'cos 4t ⇔ s/(s² + 16), desplazado a s + 2.',
    }


def pares_15_13():
    """t·cos t, e^(−t)t·sen t y sen βt/t (β = BETA_MUESTRA; F = arctan(β/s), fuera de la estructura racional)."""
    beta = BETA_MUESTRA

    class Arcotangente:
        def __call__(self, s):
            return complex(cmath.atan(beta / s))

    return {
        'a': Par(lambda t: t * np.cos(t), fr([1, 0, -1], ([1, 0, 1], 2))),
        'b': Par(lambda t: np.exp(-t) * t * np.sin(t), fr([2, 2], ([1, 2, 2], 2))),
        'c': Par(lambda t: np.sinc(beta * t / PI) * beta, Arcotangente()),
    }


def problema_15_13():
    """t·cos t, e^(−t)t·sen t y sen βt/t."""
    pares = pares_15_13()
    return {
        'a) F(s)': pares['a'].F.tex(),
        'b) F(s)': pares['b'].F.tex(),
        'c) F(s)': '$\\arctan\\frac{\\beta}{s} = \\frac{\\pi}{2} - \\arctan\\frac{s}{\\beta}$',
        'metodo': 'a) y b) t·f(t) ⇔ −dF/ds (y en b) desplazamiento en frecuencia); c) división por t: f(t)/t ⇔ '
        '∫ F(u) du de s a ∞, con sen βt ⇔ β/(u² + β²).',
    }


def pares_15_14():
    """Triángulo: sube de 0 a 10 entre 0 y 2, baja a 0 en 6."""
    return {
        '': Par(
            lambda t: _tramos(t, [(0, 2, lambda x: 5 * x), (2, 6, lambda x: 10 - 2.5 * (x - 2))]),
            fr([5], ([1, 0], 2)) + fr([-7.5], ([1, 0], 2), retardo=2) + fr([2.5], ([1, 0], 2), retardo=6),
        ),
    }


def problema_15_14():
    """Pulso triangular de altura 10."""
    return {
        'F(s)': '$\\frac{5 - 7.5e^{-2s} + 2.5e^{-6s}}{s^{2}}$',
        'metodo': 'Suma de rampas: f = 5t·u(t) − 7.5(t − 2)u(t − 2) + 2.5(t − 6)u(t − 6) (cambios de pendiente).',
    }


def pares_15_15():
    """Rampa 5t en (0, 1), cero en (1, 3), periódica de periodo 3."""
    primero = fr([5], ([1, 0], 2)).bloques[0][0] + [
        Termino([-5, -5], ([1, 0], 2), retardo=1),
    ]
    return {
        '': Par(
            periodica(lambda x: np.where(x < 1, 5 * x, 0.0), 3.0),
            Transformada(*primero, periodo=3.0, texto='\\frac{5 - 5(s + 1)e^{-s}}{s^{2}(1 - e^{-3s})}'),
        ),
    }


def problema_15_15():
    """Diente de sierra con pausa: rampas de 0 a 5 en (0, 1), cada 3 s."""
    return {
        'F(s)': pares_15_15()[''].F.tex(),
        'metodo': 'Primer periodo f1 = 5t·u(t) − 5(t − 1)u(t − 1) − 5u(t − 1), F1 = [5 − 5(s + 1)e^(−s)]/s², y '
        'función periódica: F = F1/(1 − e^(−3s)).',
        'nota': 'La figura dibuja tres pulsos sin puntos suspensivos; se toma que la señal sigue repitiéndose con '
        'periodo 3 s.',
    }


def pares_15_16():
    """5 en (0, 1), 2 en (1, 3), 5 en (3, 4)."""
    escalones = [(5, 0), (-3, 1), (3, 3), (-5, 4)]
    return {
        '': Par(
            lambda t: sum(a * u(t - t0) for a, t0 in escalones),
            Transformada(*[Termino([a], [1, 0], retardo=t0) for a, t0 in escalones]),
        ),
    }


def problema_15_16():
    """Pulso con una muesca."""
    return {
        'F(s)': '$\\frac{5 - 3e^{-s} + 3e^{-3s} - 5e^{-4s}}{s}$',
        'metodo': 'Suma de escalones: f = 5u(t) − 3u(t − 1) + 3u(t − 3) − 5u(t − 4).',
    }


def pares_15_17():
    """2 en (0, 1), 1 en (1, 2)."""
    escalones = [(2, 0), (-1, 1), (-1, 2)]
    return {
        '': Par(
            lambda t: sum(a * u(t - t0) for a, t0 in escalones),
            Transformada(*[Termino([a], [1, 0], retardo=t0) for a, t0 in escalones]),
        ),
    }


def problema_15_17():
    """Dos escalones descendentes."""
    return {
        'F(s)': '$\\frac{2 - e^{-s} - e^{-2s}}{s}$',
        'metodo': 'Suma de escalones: f = 2u(t) − u(t − 1) − u(t − 2).',
    }


def pares_15_18():
    """a) escalera 1, 2, 3 hasta t = 3; b) trapecio de altura 2 entre 0 y 4."""
    escalones = [(1, 0), (1, 1), (1, 2), (-3, 3)]
    rampas = [(2, 0), (-2, 1), (-2, 3), (2, 4)]
    return {
        'a': Par(
            lambda t: sum(a * u(t - t0) for a, t0 in escalones),
            Transformada(*[Termino([a], [1, 0], retardo=t0) for a, t0 in escalones]),
        ),
        'b': Par(
            lambda t: sum(a * (t - t0) * u(t - t0) for a, t0 in rampas),
            Transformada(*[Termino([a], ([1, 0], 2), retardo=t0) for a, t0 in rampas]),
        ),
    }


def problema_15_18():
    """Escalera y trapecio."""
    return {
        **{
            f'{k}) F(s)': v
            for k, v in (
                ('a', '$\\frac{1 + e^{-s} + e^{-2s} - 3e^{-3s}}{s}$'),
                ('b', '$\\frac{2(1 - e^{-s} - e^{-3s} + e^{-4s})}{s^{2}}$'),
            )
        },
        'metodo': 'a) suma de escalones u(t) + u(t − 1) + u(t − 2) − 3u(t − 3); b) suma de rampas: 2t·u(t) − '
        '2(t − 1)u(t − 1) − 2(t − 3)u(t − 3) + 2(t − 4)u(t − 4).',
    }


def pares_15_19():
    """Tren de impulsos unitarios en t = 0, 2, 4 y así sucesivamente."""
    return {
        '': Par(
            lambda t: 0 * np.asarray(t, dtype=float),
            Transformada(Termino([1]), periodo=2.0, texto='\\frac{1}{1 - e^{-2s}}'),
            impulsos=[(1.0, 0, 2.0 * k) for k in range(200)],
        ),
    }


def problema_15_19():
    """Tren de impulsos unitarios de periodo 2."""
    return {
        'F(s)': pares_15_19()[''].F.tex(),
        'metodo': 'Σ δ(t − 2n) ⇔ Σ e^(−2ns), serie geométrica de razón e^(−2s).',
        'nota': 'Se toma el tren infinito (la figura dibuja cinco impulsos); si fueran sólo los cinco, F(s) = '
        '1 + e^(−2s) + e^(−4s) + e^(−6s) + e^(−8s).',
    }


def pares_15_20():
    """Seno sen πt en (0, 1), cero en (1, 2), periódica de periodo 2."""
    primero = [Termino([PI], [1, 0, PI**2]), Termino([PI], [1, 0, PI**2], retardo=1)]
    return {
        '': Par(
            periodica(lambda x: np.where(x < 1, np.sin(PI * x), 0.0), 2.0),
            Transformada(*primero, periodo=2.0, texto='\\frac{\\pi}{(s^{2} + \\pi^{2})(1 - e^{-s})}'),
        ),
    }


def problema_15_20():
    """Seno rectificado en media onda."""
    return {
        'G(s)': pares_15_20()[''].F.tex(),
        'metodo': 'Primer periodo g1 = sen πt·u(t) + sen π(t − 1)u(t − 1), G1 = π(1 + e^(−s))/(s² + π²); '
        'G = G1/(1 − e^(−2s)) y 1 − e^(−2s) = (1 − e^(−s))(1 + e^(−s)).',
    }


def pares_15_21():
    """Diente de sierra 1 − t/(2π), periodo 2π."""
    periodo = 2 * PI
    return {
        '': Par(
            periodica(lambda x: 1 - x / periodo, periodo),
            Transformada(Termino([1], [1, 0]), periodo=periodo) + Transformada(Termino([-1 / periodo], ([1, 0], 2))),
        ),
    }


def problema_15_21():
    """Diente de sierra descendente de periodo 2π."""
    f = pares_15_21()[''].F
    f.texto = '\\frac{1}{s(1 - e^{-2\\pi s})} - \\frac{1}{2\\pi s^{2}}'
    return {
        'F(s)': f.tex(),
        'metodo': 'Primer periodo f1 = u(t) − t·u(t)/(2π) + (t − 2π)u(t − 2π)/(2π), F1 = 1/s − (1 − '
        'e^(−2πs))/(2πs²); al dividir por 1 − e^(−2πs) en el segundo término se cancela el factor.',
    }


def pares_15_22():
    """a) 2t en (0, 1), periodo 1; b) triangular entre 1 y 3, periodo 2."""
    triangulo = [Termino([2], ([1, 0], 2), retardo=r) for r in (0,)] + [
        Termino([-4], ([1, 0], 2), retardo=1),
        Termino([2], ([1, 0], 2), retardo=2),
    ]
    return {
        'a': Par(
            periodica(lambda x: 2 * x, 1.0),
            Transformada(Termino([2], ([1, 0], 2))) + Transformada(Termino([-2], [1, 0], retardo=1), periodo=1.0),
        ),
        'b': Par(
            periodica(lambda x: np.where(x < 1, 1 + 2 * x, 5 - 2 * x), 2.0),
            Transformada(Termino([1], [1, 0])) + Transformada(*triangulo, periodo=2.0),
        ),
    }


def problema_15_22():
    """Diente de sierra de periodo 1 y onda triangular de periodo 2."""
    pares = pares_15_22()
    pares['a'].F.texto = '\\frac{2}{s^{2}} - \\frac{2e^{-s}}{s(1 - e^{-s})}'
    pares['b'].F.texto = '\\frac{1}{s} + \\frac{2(1 - e^{-s})}{s^{2}(1 + e^{-s})}'
    return {
        **respuesta_directa(pares),
        'metodo': 'Primer periodo como suma de rampas y escalones, y F = F1/(1 − e^(−Ts)); a) G1 = [2 − 2(1 + '
        's)e^(−s)]/s²; b) h1 = (1 + 2t)u(t) − 4(t − 1)u(t − 1) + 2(t − 2)u(t − 2) − u(t − 2), H1 = (1 − e^(−2s))/s '
        '+ 2(1 − e^(−s))²/s².',
        'nota': 'La figura no dice que sean periódicas, pero las dibuja repitiéndose; se toman periódicas, de '
        'periodos 1 y 2.',
    }


def pares_15_23():
    """a) cuadrada ±1 de periodo 2; b) t² en (0, 2), periodo 2."""
    return {
        'a': Par(
            periodica(lambda x: np.where(x < 1, 1.0, -1.0), 2.0),
            Transformada(
                Termino([1], [1, 0]),
                Termino([-2], [1, 0], retardo=1),
                Termino([1], [1, 0], retardo=2),
                periodo=2.0,
                texto='\\frac{1 - e^{-s}}{s(1 + e^{-s})}',
            ),
        ),
        'b': Par(
            periodica(lambda x: x**2, 2.0),
            Transformada(
                Termino([2], ([1, 0], 3)),
                Termino([-4, -4, -2], ([1, 0], 3), retardo=2),
                periodo=2.0,
                texto='\\frac{2 - (4s^{2} + 4s + 2)e^{-2s}}{s^{3}(1 - e^{-2s})}',
            ),
        ),
    }


def problema_15_23():
    """Onda cuadrada y parábolas repetidas."""
    return {
        **respuesta_directa(pares_15_23()),
        'metodo': 'Función periódica: F = F1/(1 − e^(−2s)); a) f1 = u(t) − 2u(t − 1) + u(t − 2), F1 = (1 − '
        'e^(−s))²/s; b) t² = (t − 2)² + 4(t − 2) + 4 para el término que lo anula en t = 2.',
    }


def _inicial_final(termino):
    """{'f(0+)': …, 'f(∞)': …, 'polos': …} de un término racional."""
    inicial = valor_inicial(termino)
    final, motivo = valor_final(termino)
    lista = sorted(((p, m) for p, m in polos(termino) if p.imag >= 0), key=lambda x: (x[0].real, x[0].imag))
    multiplicidad = {1: '', 2: ' (doble)', 3: ' (triple)'}
    return {
        'f(0+)': inicial if inicial is not None else 'no existe (F impropia)',
        'f(∞)': final if final is not None else motivo,
        'polos': ', '.join(_polo_texto(p) + multiplicidad[m] for p, m in lista),
    }


def terminos_15_24():
    """F(s) = (s² + 10s + 6)/(s(s + 1)²(s + 2))."""
    return {'': Termino([1, 10, 6], [1, 0], ([1, 1], 2), [1, 2])}


def problema_15_24():
    """Valores inicial y final de una función con polos en 0, −1 (doble) y −2."""
    return {
        **_inicial_final(terminos_15_24()['']),
        'metodo': 'Teoremas del valor inicial, lim s·F(s) con s → ∞, y del valor final, lim s·F(s) con s → 0, '
        'después de comprobar que s·F(s) no tiene polos en el semiplano derecho ni en el eje jω.',
    }


def terminos_15_25():
    """F(s) = 5(s + 1)/((s + 2)(s + 3))."""
    return {'': Termino([5, 5], [1, 2], [1, 3])}


def problema_15_25():
    """Valores inicial y final, comprobados con fracciones parciales."""
    termino = terminos_15_25()['']
    senal = inversa(Transformada(termino))
    resultado = _inicial_final(termino)
    return {
        'a) f(0+)': resultado['f(0+)'],
        'a) f(∞)': resultado['f(∞)'],
        'b) f(t)': senal.tex(),
        'b) f(0+) y f(∞) de f(t)': [float(senal(0.0)), round(float(senal(60.0)), 12) + 0.0],
        'metodo': 'a) lim s·F(s) en ∞ y en 0 (polos en −2 y −3); b) residuos 5(s + 1)/(s + 3) en −2 y '
        '5(s + 1)/(s + 2) en −3.',
    }


def terminos_15_26():
    """a) (s² + 3)/(s³ + 4s² + 6); b) (s² − 2s + 1)/((s − 2)(s² + 2s + 4))."""
    return {
        'a': Termino([1, 0, 3], [1, 4, 0, 6]),
        'b': Termino([1, -2, 1], [1, -2], [1, 2, 4]),
    }


def problema_15_26():
    """Valores inicial y final con polos en el semiplano derecho."""
    resultado = {}
    for inciso, termino in terminos_15_26().items():
        for clave, valor in _inicial_final(termino).items():
            resultado[f'{inciso}) {clave}'] = valor
    return {
        **resultado,
        'metodo': 'Valor inicial: lim s·F(s) con s → ∞ (F estrictamente propia, existe). Valor final: antes de '
        'aplicar el teorema se buscan los polos; los de a) se obtienen con numpy.roots.',
        'nota': 'En los dos incisos f(t) crece sin límite (polos con parte real positiva), así que no hay valor '
        'final: el teorema daría 0 en los dos, un resultado sin validez.',
    }


# --- Sección 15.4: transformada inversa ---

FRACCIONES = 'Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos)'


def transformadas_15_27():
    """1/s + 2/(s + 1), (3s + 1)/(s + 4), 4/((s + 1)(s + 3)) y 12/((s + 2)²(s + 4))."""
    return {
        'a': fr([1], [1, 0]) + fr([2], [1, 1]),
        'b': fr([3, 1], [1, 4]),
        'c': fr([4], [1, 1], [1, 3]),
        'd': fr([12], ([1, 2], 2), [1, 4]),
    }


def problema_15_27():
    """Inversas con polos reales, una impropia y un polo doble."""
    return {
        **respuesta_inversa(transformadas_15_27()),
        'metodo': f'{FRACCIONES}; en b), la división da 3 − 11/(s + 4) y la constante es un impulso.',
    }


def transformadas_15_28():
    """20(s + 2)/(s(s² + 6s + 25)) y (6s² + 36s + 20)/((s + 1)(s + 2)(s + 3))."""
    return {
        'a': fr([20, 40], [1, 0], [1, 6, 25]),
        'b': fr([6, 36, 20], [1, 1], [1, 2], [1, 3]),
    }


def problema_15_28():
    """Un par de polos complejos y tres polos reales."""
    return {
        **respuesta_inversa(transformadas_15_28()),
        'metodo': f'{FRACCIONES}; en a), s² + 6s + 25 = (s + 3)² + 4² da e^(−3t)(A cos 4t + B sen 4t).',
    }


def transformadas_15_29():
    """(2s + 26)/(s(s² + 4s + 13))."""
    return {'': fr([2, 26], [1, 0], [1, 4, 13])}


def problema_15_29():
    """Polo en el origen y par complejo −2 ± j3."""
    return {
        **respuesta_inversa(transformadas_15_29(), nombre='v'),
        'metodo': f'{FRACCIONES}: V = 2/s − (2s + 2)/((s + 2)² + 9).',
    }


def transformadas_15_30():
    """(6s² + 8s + 3)/(s(s² + 2s + 5)), (s² + 5s + 6)/((s + 1)²(s + 4)) y 10/((s + 1)(s² + 4s + 8))."""
    return {
        'a': fr([6, 8, 3], [1, 0], [1, 2, 5]),
        'b': fr([1, 5, 6], ([1, 1], 2), [1, 4]),
        'c': fr([10], [1, 1], [1, 4, 8]),
    }


def problema_15_30():
    """Polos complejos, un polo doble y polos complejos con uno real."""
    return {
        **respuesta_inversa(transformadas_15_30()),
        'metodo': f'{FRACCIONES}; los pares complejos se escriben e^(−αt)(A cos βt + B sen βt).',
    }


def transformadas_15_31():
    """10s/((s + 1)(s + 2)(s + 3)), (2s² + 4s + 1)/((s + 1)(s + 2)³) y (s + 1)/((s + 2)(s² + 2s + 5))."""
    return {
        'a': fr([10, 0], [1, 1], [1, 2], [1, 3]),
        'b': fr([2, 4, 1], [1, 1], ([1, 2], 3)),
        'c': fr([1, 1], [1, 2], [1, 2, 5]),
    }


def problema_15_31():
    """Polos simples, un polo triple y un par complejo."""
    return {
        **respuesta_inversa(transformadas_15_31()),
        'metodo': f'{FRACCIONES}; en b), el polo triple en −2 da términos en e^(−2t), t·e^(−2t) y t²e^(−2t).',
    }


def transformadas_15_32():
    """8(s + 1)(s + 3)/(s(s + 2)(s + 4)), (s² − 2s + 4)/((s + 1)(s + 2)²) y (s² + 1)/((s + 3)(s² + 4s + 5))."""
    return {
        'a': fr([8, 32, 24], [1, 0], [1, 2], [1, 4]),
        'b': fr([1, -2, 4], [1, 1], ([1, 2], 2)),
        'c': fr([1, 0, 1], [1, 3], [1, 4, 5]),
    }


def problema_15_32():
    """Polos simples, un polo doble y un par complejo."""
    return {
        **respuesta_inversa(transformadas_15_32()),
        'metodo': FRACCIONES + '.',
    }


def transformadas_15_33():
    """6(s − 1)/(s⁴ − 1), s·e^(−πs)/(s² + 1) y 8/(s(s + 1)³)."""
    return {
        'a': fr([6, -6], [1, -1], [1, 1], [1, 0, 1]),
        'b': fr([1, 0], [1, 0, 1], retardo=PI),
        'c': fr([8], [1, 0], ([1, 1], 3)),
    }


def problema_15_33():
    """Un factor que se cancela, un retardo de π y un polo triple."""
    return {
        **respuesta_inversa(transformadas_15_33(), instante=4.0),
        'metodo': f'{FRACCIONES}; a) s⁴ − 1 = (s − 1)(s + 1)(s² + 1) y el factor s − 1 se cancela; b) s/(s² + 1) '
        '⇔ cos t, retardada π.',
        'nota': 'En b), cos(t − π) = −cos t: f(t) = −cos t·u(t − π).',
    }


def transformadas_15_34():
    """10 + (s² + 1)/(s² + 4), (e^(−s) + 4e^(−2s))/(s² + 6s + 8) y (s + 1)e^(−2s)/(s(s + 3)(s + 4))."""
    return {
        'a': fr([10]) + fr([1, 0, 1], [1, 0, 4]),
        'b': fr([1], [1, 6, 8], retardo=1) + fr([4], [1, 6, 8], retardo=2),
        'c': fr([1, 1], [1, 0], [1, 3], [1, 4], retardo=2),
    }


def problema_15_34():
    """Una transformada impropia y dos con retardos."""
    return {
        **respuesta_inversa(transformadas_15_34(), instante=3.0),
        'metodo': 'a) (s² + 1)/(s² + 4) = 1 − 3/(s² + 4): impulsos y un seno; b) y c) fracciones parciales de la '
        'parte racional y desplazamiento en el tiempo de cada término con e^(−as).',
    }


def transformadas_15_35():
    """(s + 3)e^(−6s)/((s + 1)(s + 2)), (4 − e^(−2s))/(s² + 5s + 4) y s·e^(−s)/((s + 3)(s² + 4))."""
    return {
        'a': fr([1, 3], [1, 1], [1, 2], retardo=6),
        'b': fr([4], [1, 5, 4]) + fr([-1], [1, 5, 4], retardo=2),
        'c': fr([1, 0], [1, 3], [1, 0, 4], retardo=1),
    }


def problema_15_35():
    """Inversas con retardos de 6, 2 y 1 s."""
    return {
        **respuesta_inversa(transformadas_15_35(), instante=7.0),
        'metodo': 'Fracciones parciales de la parte racional; cada e^(−as) retarda su término a segundos.',
    }


def transformadas_15_36():
    """1/(s²(s + 2)(s + 3)), 1/(s(s + 1)²) y 1/(s(s + 1)(s² + 6s + 10))."""
    return {
        'a': fr([1], ([1, 0], 2), [1, 2], [1, 3]),
        'b': fr([1], [1, 0], ([1, 1], 2)),
        'c': fr([1], [1, 0], [1, 1], [1, 6, 10]),
    }


def problema_15_36():
    """Polos dobles en el origen y en −1, y un par complejo."""
    resultado = {}
    for inciso, nombre in (('a', 'x'), ('b', 'y'), ('c', 'z')):
        resultado |= respuesta_inversa({inciso: transformadas_15_36()[inciso]}, nombre=nombre)
    return {**resultado, 'metodo': FRACCIONES + '.'}


def transformadas_15_37():
    """(s + 4)/(s(s + 2)), (s² + 4s + 5)/((s + 3)(s² + 2s + 2)), e^(−4s)/(s + 2) y 10s/((s² + 1)(s² + 4))."""
    return {
        'a': fr([1, 4], [1, 0], [1, 2]),
        'b': fr([1, 4, 5], [1, 3], [1, 2, 2]),
        'c': fr([1], [1, 2], retardo=4),
        'd': fr([10, 0], [1, 0, 1], [1, 0, 4]),
    }


def problema_15_37():
    """Cuatro inversas: polos reales, par complejo, retardo y dos pares sobre el eje jω."""
    resultado = {}
    for inciso, nombre in (('a', 'h'), ('b', 'g'), ('c', 'f'), ('d', 'd')):
        resultado |= respuesta_inversa({inciso: transformadas_15_37()[inciso]}, instante=5.0, nombre=nombre)
    return {
        **resultado,
        'metodo': f'{FRACCIONES}; en c), 1/(s + 2) ⇔ e^(−2t) retardada 4 s.',
    }


def transformadas_15_38():
    """(s² + 4s)/(s² + 10s + 26) y (5s² + 7s + 29)/(s(s² + 4s + 29))."""
    return {
        'a': fr([1, 4, 0], [1, 10, 26]),
        'b': fr([5, 7, 29], [1, 0], [1, 4, 29]),
    }


def problema_15_38():
    """Una impropia con par complejo y otra con polo en el origen."""
    return {
        **respuesta_inversa(transformadas_15_38()),
        'metodo': 'a) la división da 1 − (6s + 26)/((s + 5)² + 1): un impulso y e^(−5t)(A cos t + B sen t); b) '
        'fracciones parciales con (s + 2)² + 5².',
    }


def transformadas_15_39():
    """(2s³ + 4s² + 1)/((s² + 2s + 17)(s² + 4s + 20)) y (s² + 4)/((s² + 9)(s² + 6s + 3))."""
    return {
        'a': fr([2, 4, 0, 1], [1, 2, 17], [1, 4, 20]),
        'b': fr([1, 0, 4], [1, 0, 9], [1, 6, 3]),
    }


def problema_15_39():
    """Dos pares complejos; un par sobre el eje jω y dos polos reales irracionales."""
    return {
        **respuesta_inversa(transformadas_15_39()),
        'metodo': f'{FRACCIONES}; en b), s² + 6s + 3 tiene raíces reales −3 ± √6 = −0.5505 y −5.449.',
    }


def transformadas_15_40():
    """(4s² + 7s + 13)/((s + 2)(s² + 2s + 5))."""
    return {'': fr([4, 7, 13], [1, 2], [1, 2, 5])}


def problema_15_40():
    """Demostración de una inversa con un par complejo escrito como amplitud y fase."""
    senal = inversa(transformadas_15_40()[''])
    _, _, _, _, a, b = next(c for c in senal.limpia()[0.0] if c[0] == 'o')
    return {
        'f(t)': inversa(transformadas_15_40()[''], fase=True).tex(),
        'f(t) con seno y coseno': senal.tex(),
        'amplitud del par complejo': math.hypot(a, b),
        'fase del par complejo [°]': -math.degrees(math.atan2(b, a)),
        'f(1)': float(senal(1.0)),
        'metodo': 'Residuo en −2: 15/5 = 3; el resto es (s − 1)/((s + 1)² + 4) ⇔ e^(−t)(cos 2t − sen 2t) = '
        '√2·e^(−t)cos(2t + 45°), como se pedía demostrar.',
    }


# --- Sección 15.5: integral de convolución ---


class Factor:
    """Una de las dos funciones de una convolución: su parte regular f(t), sus impulsos [(A, T)] y su transformada."""

    def __init__(self, f, transformada, impulsos=()):
        """Guarda la parte regular, la transformada y los impulsos A·δ(t − T)."""
        self.f = f
        self.F = transformada
        self.impulsos = list(impulsos)


def pulso(altura, desde, hasta):
    """Factor de un pulso rectangular."""
    return Factor(
        lambda t: altura * (u(t - desde) - u(t - hasta)),
        fr([altura], [1, 0], retardo=desde) + fr([-altura], [1, 0], retardo=hasta),
    )


def convolucion(x, h):
    """La transformada de x * h: el producto X·H."""
    return producto(x.F, h.F)


def convoluciones_15_41():
    """Señales x = 2 en (0, 6); y = 4 en (0, 2), −4 en (2, 6) y 4 en (6, 8)."""
    x = pulso(2, 0, 6)
    escalones = [(4, 0), (-8, 2), (8, 6), (-4, 8)]
    y = Factor(
        lambda t: sum(a * u(t - t0) for a, t0 in escalones),
        Transformada(*[Termino([a], [1, 0], retardo=t0) for a, t0 in escalones]),
    )
    return {'': (x, y)}


def problema_15_41():
    """Convolución de un pulso con una señal de tres tramos."""
    x, y = convoluciones_15_41()['']
    z = inversa(convolucion(x, y))
    return {
        'z(t)': z.tex(),
        'z(t) en t = 2, 4, 6, 8, 10, 12, 14 s': valores(z, (2, 4, 6, 8, 10, 12, 14)),
        'metodo': 'Z = X·Y = 8(1 − e^(−6s))(1 − 2e^(−2s) + 2e^(−6s) − e^(−8s))/s²: suma de rampas retardadas.',
        'nota': 'z(t) es lineal por tramos entre 0, 2, 6, 8, 12 y 14 s, y nula desde t = 14 s.',
    }


def convoluciones_15_42():
    """Pulso f = u(t) − u(t − 2), consigo mismo."""
    return {'': (pulso(1, 0, 2), pulso(1, 0, 2))}


def problema_15_42():
    """Convolución de un pulso de ancho 2 consigo mismo."""
    x, h = convoluciones_15_42()['']
    y = inversa(convolucion(x, h))
    return {
        'f(t) ∗ f(t)': y.tex(),
        'f ∗ f en t = 1, 2, 3 s': valores(y, (1, 2, 3)),
        'metodo': 'Transformada: (1 − e^(−2s))²/s² = (1 − 2e^(−2s) + e^(−4s))/s², tres rampas.',
        'nota': 'Es un triángulo de base 0 a 4 y altura 2 en t = 2.',
    }


def convoluciones_15_43():
    """Las tres parejas x, h de la figura (en c), x empieza en t = −1)."""
    rampa = Factor(
        lambda t: t * u(t) - (t - 1) * u(t - 1),
        fr([1], ([1, 0], 2)) + fr([-1], ([1, 0], 2), retardo=1),
    )
    exponencial = Factor(lambda t: 2 * np.exp(-np.asarray(t, dtype=float)) * u(t), fr([2], [1, 1]))
    escalon = Factor(lambda t: u(t), fr([1], [1, 0]))
    triangulo = Factor(
        lambda t: t * u(t) - 2 * (t - 1) * u(t - 1) + (t - 2) * u(t - 2),
        fr([1], ([1, 0], 2)) + fr([-2], ([1, 0], 2), retardo=1) + fr([1], ([1, 0], 2), retardo=2),
    )
    return {
        'a': (pulso(1, 0, 1), rampa),
        'b': (escalon, exponencial),
        'c': (pulso(1, -1, 1), triangulo),
    }


def problema_15_43():
    """Tres convoluciones de la figura."""
    resultado = {}
    for inciso, (x, h) in convoluciones_15_43().items():
        y = inversa(convolucion(x, h))
        resultado[f'{inciso}) y(t)'] = y.tex()
        resultado[f'{inciso}) y en t = 0.5, 1.5, 2.5 s'] = valores(y, (0.5, 1.5, 2.5))
    return {
        **resultado,
        'metodo': 'Producto de transformadas y suma de términos retardados: a) (1 − e^(−s))²/s³; b) 2/(s(s + 1)); '
        'c) (e^(s) − e^(−s))(1 − e^(−s))²/s³.',
        'nota': 'En c), x(t) empieza en t = −1: su transformada (bilateral) lleva e^(s), un adelanto de 1 s, y '
        'y(t) va de −1 a 3. Las curvas son parábolas por tramos.',
    }


def convoluciones_15_44():
    """a) pulso (0, 1) y h = 1 en (0, 1), −1 en (1, 2); b) f1 = t en (0, 1) y f2 = 1 en (2, 5)."""
    h = Factor(
        lambda t: u(t) - 2 * u(t - 1) + u(t - 2),
        fr([1], [1, 0]) + fr([-2], [1, 0], retardo=1) + fr([1], [1, 0], retardo=2),
    )
    f1 = Factor(
        lambda t: t * (u(t) - u(t - 1)),
        fr([1], ([1, 0], 2)) + fr([-1, -1], ([1, 0], 2), retardo=1),
    )
    return {'a': (pulso(1, 0, 1), h), 'b': (f1, pulso(1, 2, 5))}


def problema_15_44():
    """Dos convoluciones de señales por tramos."""
    resultado = {}
    for inciso, (x, h) in convoluciones_15_44().items():
        y = inversa(convolucion(x, h))
        instantes = (0.5, 1.5, 2.5) if inciso == 'a' else (2.5, 4.0, 5.5)
        resultado[f'{inciso}) y(t)'] = y.tex()
        resultado[f'{inciso}) y en t = {", ".join(_numero(t) for t in instantes)} s'] = valores(y, instantes)
    return {
        **resultado,
        'metodo': 'Producto de transformadas: a) (1 − e^(−s))³/s²; b) [1 − (1 + s)e^(−s)]·(e^(−2s) − e^(−5s))/s³.',
        'nota': 'a) va de 0 a 3 s (triángulos de signo alterno); b) va de 2 a 6 s.',
    }


def convoluciones_15_45():
    """Señales h = 4e^(−2t) y x = δ(t) − 2e^(−2t)."""
    h = Factor(lambda t: 4 * np.exp(-2 * np.asarray(t, dtype=float)) * u(t), fr([4], [1, 2]))
    x = Factor(
        lambda t: -2 * np.exp(-2 * np.asarray(t, dtype=float)) * u(t), fr([1]) + fr([-2], [1, 2]), impulsos=[(1.0, 0)]
    )
    return {'': (x, h)}


def problema_15_45():
    """Convolución con un impulso y una exponencial."""
    x, h = convoluciones_15_45()['']
    y = inversa(convolucion(x, h))
    return {
        'y(t)': y.tex(),
        'y(1)': float(y(1.0)),
        'metodo': 'Y = (1 − 2/(s + 2))·4/(s + 2) = 4s/(s + 2)²; residuos del polo doble en −2.',
    }


def convoluciones_15_46():
    """Señales x = 2δ(t), y = 4u(t), z = e^(−2t)u(t): las cuatro parejas."""
    x = Factor(lambda t: 0 * np.asarray(t, dtype=float), fr([2]), impulsos=[(2.0, 0)])
    y = Factor(lambda t: 4 * u(t), fr([4], [1, 0]))
    z = Factor(lambda t: np.exp(-2 * np.asarray(t, dtype=float)) * u(t), fr([1], [1, 2]))
    suma = Factor(lambda t: y.f(t) + z.f(t), y.F + z.F)
    return {'a': (x, y), 'b': (x, z), 'c': (y, z), 'd': (y, suma)}


def problema_15_46():
    """Convoluciones con un impulso, un escalón y una exponencial."""
    resultado = {}
    nombres = {'a': 'x ∗ y', 'b': 'x ∗ z', 'c': 'y ∗ z', 'd': 'y ∗ (y + z)'}
    for inciso, (f, g) in convoluciones_15_46().items():
        senal = inversa(convolucion(f, g))
        resultado[f'{inciso}) {nombres[inciso]}'] = senal.tex()
        resultado[f'{inciso}) en t = 1 s'] = float(senal(1.0))
    return {
        **resultado,
        'metodo': 'Producto de transformadas: 2·4/s, 2/(s + 2), 4/(s(s + 2)) y (4/s)(4/s + 1/(s + 2)); la '
        'convolución con 2δ(t) sólo multiplica por 2.',
    }


def transformadas_15_47():
    """H(s) = s/((s + 1)(s + 2)) y la salida al escalón, H(s)/s."""
    return {
        'a': fr([1, 0], [1, 1], [1, 2]),
        'b': fr([1], [1, 1], [1, 2]),
    }


def problema_15_47():
    """Respuesta al impulso y al escalón."""
    resultado = {}
    for inciso, nombre in (('a', 'h'), ('b', 'y')):
        resultado |= respuesta_inversa({inciso: transformadas_15_47()[inciso]}, nombre=nombre)
    return {
        **resultado,
        'metodo': 'a) h(t) es la inversa de H(s); b) Y = H(s)·(1/s) = 1/((s + 1)(s + 2)), que equivale a h(t) ∗ u(t).',
    }


def convoluciones_15_48():
    """a) 4/(s² + 2s + 5)² = [2/((s + 1)² + 4)]²; b) 2s/((s + 1)(s² + 4)) = [1/(s + 1)]·[2s/(s² + 4)]."""
    seno = Factor(lambda t: np.exp(-np.asarray(t, dtype=float)) * np.sin(2 * np.asarray(t, dtype=float)) * u(t),
                  fr([2], [1, 2, 5]))  # fmt: skip
    exponencial = Factor(lambda t: np.exp(-np.asarray(t, dtype=float)) * u(t), fr([1], [1, 1]))
    coseno = Factor(lambda t: 2 * np.cos(2 * np.asarray(t, dtype=float)) * u(t), fr([2, 0], [1, 0, 4]))
    return {'a': (seno, seno), 'b': (exponencial, coseno)}


def problema_15_48():
    """Inversas obtenidas como convoluciones."""
    resultado = {}
    for inciso, (x, h) in convoluciones_15_48().items():
        resultado |= respuesta_inversa({inciso: convolucion(x, h)})
    return {
        **resultado,
        'metodo': 'a) f = (e^(−t)sen 2t) ∗ (e^(−t)sen 2t) = e^(−t)(sen 2t − 2t·cos 2t)/4; b) f = e^(−t) ∗ 2cos 2t; '
        'las integrales de convolución coinciden con la inversa por fracciones parciales.',
    }


def convoluciones_15_49():
    """a) t * e^(at), con a = −A_MUESTRA; b) cos t * cos t (ambas causales)."""
    a = -A_MUESTRA
    rampa = Factor(lambda t: np.asarray(t, dtype=float) * u(t), fr([1], ([1, 0], 2)))
    exponencial = Factor(lambda t: np.exp(a * np.asarray(t, dtype=float)) * u(t), fr([1], [1, -a]))
    coseno = Factor(lambda t: np.cos(np.asarray(t, dtype=float)) * u(t), fr([1, 0], [1, 0, 1]))
    return {'a': (rampa, exponencial), 'b': (coseno, coseno)}


def problema_15_49():
    """Convoluciones de una rampa con una exponencial y de dos cosenos."""
    x, h = convoluciones_15_49()['b']
    y = inversa(convolucion(x, h))
    return {
        'a) t ∗ e^(at)u(t)': '$\\frac{e^{at} - 1 - at}{a^{2}}$',
        'b) cos t ∗ cos t': y.tex(),
        'b) en t = 1 s': float(y(1.0)),
        'metodo': 'a) ∫ λ·e^(a(t−λ)) dλ de 0 a t, por partes (o 1/(s²(s − a))); b) ∫ cos λ·cos(t − λ) dλ = '
        '½∫[cos t + cos(2λ − t)] dλ = ½(t·cos t + sen t).',
        'nota': 'a) vale para a ≠ 0; con a = 0 da t²/2. b) se toman las dos funciones causales (con cos t para '
        'todo t la integral no converge).',
    }


# --- Sección 15.6: ecuaciones integrodiferenciales ---


def edo(coeficientes, iniciales, entrada, factores):
    """Transformada de la solución de Σ a_k·y^(k) = x(t) con condiciones iniciales en 0−.

    coeficientes: a_n, …, a_0 (A(s) en potencias decrecientes); iniciales: y(0), y'(0), …; entrada: un Termino
    X(s) sin retardo; factores: A(s) factorizado. L[y^(k)] = s^k·Y − Σ s^(k−1−j)·y^(j)(0), de modo que
    A(s)·Y = X(s) + P(s), con P el polinomio de las condiciones iniciales, e Y = (N_x + P·D_x)/(A·D_x).
    """
    if not np.allclose(poli_mul(*factores), coeficientes):
        raise ValueError('los factores no reproducen A(s)')
    n = len(coeficientes) - 1
    iniciales = list(iniciales) + [0.0] * n
    p = np.zeros(max(n, 1))
    for indice, a in enumerate(coeficientes):
        k = n - indice
        for j in range(k):
            p[len(p) - 1 - (k - 1 - j)] += a * iniciales[j]
    numerador = np.polyadd(entrada.num, np.polymul(p, entrada.denominador()))
    return Transformada(Termino(numerador, *factores, *entrada.den))


def integro(a1, a0, b, inicial, entrada, factores):
    """Transformada de la solución de a1·y' + a0·y + b·∫y dt = x(t) (integral desde 0), con y(0−) = inicial.

    a1(sY − y0) + a0·Y + b·Y/s = X(s); se multiplica por s: (a1·s² + a0·s + b)Y = s·X(s) + a1·y0·s.
    """
    entrada_por_s = Termino(np.polymul(entrada.num, [1, 0]), *entrada.den)
    condicion = Termino(np.polymul([a1 * inicial, 0], entrada.denominador()), *entrada.den)
    numerador = np.polyadd(entrada_por_s.num, condicion.num)
    if not np.allclose(poli_mul(*factores), [a1, a0, b]):
        raise ValueError('los factores no reproducen a1·s² + a0·s + b')
    return Transformada(Termino(numerador, *factores, *entrada.den))


def transformadas_15_50():
    """Ecuación v'' + 2v' + 10v = 3cos 2t, v(0) = 1, v'(0) = −2."""
    return {'': edo([1, 2, 10], [1, -2], Termino([3, 0], [1, 0, 4]), [[1, 2, 10]])}


def problema_15_50():
    """Ecuación de segundo orden con excitación senoidal."""
    return {
        **respuesta_inversa(transformadas_15_50(), nombre='v'),
        'metodo': '(s² + 2s + 10)V − s = 3s/(s² + 4), V = s(s² + 7)/((s² + 4)(s² + 2s + 10)); fracciones '
        'parciales con los pares ±j2 (régimen permanente) y −1 ± j3 (transitorio).',
    }


def transformadas_15_51():
    """Ecuación v'' + 5v' + 6v = 10e^(−t), v(0) = 2, v'(0) = 4."""
    return {'': edo([1, 5, 6], [2, 4], Termino([10], [1, 1]), [[1, 2], [1, 3]])}


def problema_15_51():
    """Ecuación de segundo orden con excitación exponencial."""
    return {
        **respuesta_inversa(transformadas_15_51(), nombre='v'),
        'metodo': '(s² + 5s + 6)V − 2s − 14 = 10/(s + 1); V = 2(s + 2)(s + 6)/((s + 1)(s + 2)(s + 3)), el factor '
        's + 2 se cancela.',
    }


def transformadas_15_52():
    """Ecuación i'' + 3i' + 2i = −δ(t), i(0) = 0, i'(0) = 3."""
    return {'': edo([1, 3, 2], [0, 3], Termino([-1]), [[1, 1], [1, 2]])}


def problema_15_52():
    """Ecuación de segundo orden con un impulso."""
    senal = inversa(transformadas_15_52()[''])
    return {
        'i(t)': senal.tex(),
        'i(1)': float(senal(1.0)),
        "i'(0+)": _derivada_inicial(senal),
        'metodo': '(s² + 3s + 2)I − 3 + 1 = 0, I = 2/((s + 1)(s + 2)).',
        'nota': 'Las condiciones iniciales se toman en 0−, como en la definición de la transformada: el impulso '
        "cambia la derivada de 3 a i'(0+) = 2, mientras i(0+) = 0.",
    }


def _derivada_inicial(senal):
    """Derivada en 0+ de una señal sin retardos ni impulsos (suma de exponenciales y oscilaciones)."""
    total = 0.0
    for c in senal.limpia()[0.0]:
        if c[0] == 'e':
            _, p, k, a = c
            total += a * (p if k == 0 else (1.0 if k == 1 else 0.0))
        elif c[0] == 'o':
            _, sigma, omega, k, a, b = c
            total += (sigma * a + omega * b) if k == 0 else (a if k == 1 else 0.0)
    return total


def transformadas_15_53():
    """x(t) = cos t + ∫ e^(λ−t)x(λ) dλ: X = s/(s² + 1) + X/(s + 1)."""
    return {'': fr([1, 1], [1, 0, 1])}


def problema_15_53():
    """Ecuación integral con núcleo de convolución."""
    senal = inversa(transformadas_15_53()[''])
    return {
        'x(t)': senal.tex(),
        'x(t) como amplitud y fase': inversa(transformadas_15_53()[''], fase=True).tex(),
        'x(1)': float(senal(1.0)),
        'metodo': 'La integral es x(t) ∗ e^(−t)u(t): X = s/(s² + 1) + X/(s + 1), de donde X·s/(s + 1) = '
        's/(s² + 1) y X = (s + 1)/(s² + 1).',
    }


def transformadas_15_54():
    """Ecuación i'' + 4i' + 5i = 2e^(−2t), i(0) = 0, i'(0) = 2."""
    return {'': edo([1, 4, 5], [0, 2], Termino([2], [1, 2]), [[1, 4, 5]])}


def problema_15_54():
    """Ecuación de segundo orden subamortiguada con excitación exponencial."""
    return {
        **respuesta_inversa(transformadas_15_54(), nombre='i'),
        'metodo': '(s² + 4s + 5)I − 2 = 2/(s + 2), I = (2s + 6)/((s + 2)(s² + 4s + 5)); residuo 2 en −2 y '
        '−2(s + 1)/((s + 2)² + 1) del par complejo.',
    }


def transformadas_15_55():
    """Ecuación y''' + 6y'' + 8y' = e^(−t)cos 2t, condiciones nulas."""
    return {'': edo([1, 6, 8, 0], [0, 0, 0], Termino([1, 1], [1, 2, 5]), [[1, 0], [1, 2], [1, 4]])}


def problema_15_55():
    """Ecuación de tercer orden con excitación coseno amortiguado."""
    return {
        **respuesta_inversa(transformadas_15_55(), nombre='y'),
        'metodo': 's(s² + 6s + 8)Y = (s + 1)/((s + 1)² + 4), Y = (s + 1)/(s(s + 2)(s + 4)(s² + 2s + 5)); '
        'fracciones parciales.',
    }


def transformadas_15_56():
    """4v' + 12∫v dt = 0 (integral desde −∞, nula hasta 0), v(0) = 2."""
    return {'': integro(4, 0, 12, 2, Termino([0.0]), [[4, 0, 12]])}


def problema_15_56():
    """Ecuación integrodiferencial sin excitación."""
    return {
        **respuesta_inversa(transformadas_15_56(), nombre='v'),
        'metodo': '4(sV − 2) + 12V/s = 0, V = 2s/(s² + 3): un coseno de pulsación √3 = 1.732 rad/s.',
        'nota': 'La integral va desde −∞; se supone que su valor en 0 (la «carga» inicial) es cero.',
    }


def transformadas_15_57():
    """Ecuación y' + 9∫y dτ = cos 2t, y(0) = 1."""
    return {'': integro(1, 0, 9, 1, Termino([1, 0], [1, 0, 4]), [[1, 0, 9]])}


def problema_15_57():
    """Ecuación integrodiferencial sin amortiguamiento."""
    return {
        **respuesta_inversa(transformadas_15_57(), nombre='y'),
        'metodo': 'sY − 1 + 9Y/s = s/(s² + 4), Y = (s³ + s² + 4s)/((s² + 4)(s² + 9)); pares en ±j2 y ±j3.',
    }


def transformadas_15_58():
    """Ecuación v' + 2v + 5∫v dλ = 4u(t), v(0) = −1."""
    return {'': integro(1, 2, 5, -1, Termino([4], [1, 0]), [[1, 2, 5]])}


def problema_15_58():
    """Ecuación integrodiferencial con escalón."""
    return {
        **respuesta_inversa(transformadas_15_58(), nombre='v'),
        'metodo': 'sV + 1 + 2V + 5V/s = 4/s, V = (4 − s)/((s + 1)² + 4).',
    }


def transformadas_15_59():
    """Ecuación y' + 4y + 3∫y dt = 6e^(−2t), y(0) = −1."""
    return {'': integro(1, 4, 3, -1, Termino([6], [1, 2]), [[1, 1], [1, 3]])}


def problema_15_59():
    """Ecuación integrodiferencial con excitación exponencial."""
    return {
        **respuesta_inversa(transformadas_15_59(), nombre='y'),
        'metodo': 'sY + 1 + 4Y + 3Y/s = 6/(s + 2), Y = (4s − s²)/((s + 1)(s + 2)(s + 3)).',
    }


def transformadas_15_60():
    """2x' + 5x + 3∫x dt + 4 = sen 4t, x(0) = 1: el 4 pasa al otro miembro como −4u(t)."""
    return {'': integro(2, 5, 3, 1, Termino([-4, 4, -64], [1, 0], [1, 0, 16]), [[2, 3], [1, 1]])}


def problema_15_60():
    """Ecuación integrodiferencial con seno y escalón."""
    return {
        **respuesta_inversa(transformadas_15_60(), nombre='x'),
        'metodo': '2(sX − 1) + 5X + 3X/s = 4/(s² + 16) − 4/s, X = (2s³ − 4s² + 36s − 64)/((s² + 16)(2s + 3)(s + 1)).',
        'nota': 'La constante 4 se toma como 4u(t), presente desde t = 0.',
    }

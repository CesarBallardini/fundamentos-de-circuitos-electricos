"""Soluciones de los problemas de fin de capítulo del capítulo 8, «Circuitos de segundo orden».

Cada función problema_8_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, «X(+a)» indica el terminal positivo de una fuente de tensión y «a→b» una fuente de corriente cuya flecha
va del nodo a al nodo b.

Las respuestas que son funciones del tiempo van como texto entre signos de dólar, con t en segundos. La función
numérica de cada una resulta de senales_8_N(), que devuelve {nombre: función de t}; las pruebas la comparan con una
simulación .tran de ngspice y con la integración numérica de las ecuaciones del circuito.

Toda respuesta transitoria de este capítulo tiene la forma x(t) = x(∞) + respuesta natural, donde la respuesta
natural depende de las raíces de s² + 2αs + ω0² = 0 (sección 8.3 del libro): dos exponenciales reales
(sobreamortiguado, α > ω0), (A + Bt)e^(−αt) (críticamente amortiguado, α = ω0) o e^(−αt)(A cos ωd·t + B sen ωd·t)
(subamortiguado, α < ω0). La clase SegundoOrden representa las tres formas a partir de los coeficientes de la
ecuación característica, el valor inicial x(0+), la derivada inicial dx/dt(0+) y el valor final x(∞).

Lectura de las figuras: la flecha de una llave indica hacia dónde gira la cuchilla (hacia el contacto, la llave se
cierra; alejándose, se abre), y un cruce recto de dos cables es una unión (el libro dibuja un puente donde no la hay).
"""

import math

import numpy as np

TITULO = 'Circuitos de segundo orden'
ARCHIVO = 'cap08-circuitos-de-segundo-orden'
SECCIONES = {
    '8.2': range(1, 7),
    '8.3': range(7, 22),
    '8.4': range(22, 26),
    '8.5': range(26, 45),
    '8.6': range(45, 53),
    '8.7': range(53, 63),
    '8.8': range(63, 68),
    '8.9': range(68, 74),
    '8.10': range(74, 78),
    '8.11': range(78, 80),
    'Mayor extensión': range(80, 84),
}
PROBLEMAS = range(1, 84)


# --- Herramientas ---


def _par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def _numero(x):
    """Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def _suma(terminos, tolerancia=1e-9):
    """Suma KaTeX de términos (coeficiente, factor); el coeficiente 1 se omite delante de un factor.

    Se omiten los términos menores que tolerancia·(el mayor); con tolerancia 0, sólo los nulos.
    """
    mayor = max((abs(c) for c, _ in terminos), default=0.0)
    texto = ''
    for coeficiente, factor in terminos:
        if abs(coeficiente) <= tolerancia * mayor or coeficiente == 0:
            continue
        modulo = _numero(abs(coeficiente))
        cuerpo = modulo if not factor else ('' if modulo == '1' else modulo) + factor
        if not texto:
            texto = f'-{cuerpo}' if coeficiente < 0 else cuerpo
        else:
            texto += f' {"-" if coeficiente < 0 else "+"} {cuerpo}'
    return texto or '0'


def _producto(s, variable='t'):
    """El producto s·t en KaTeX: «-2t», «-t», «10t», «-0.2639t»."""
    modulo = _numero(abs(s))
    return f'{"-" if s < 0 else ""}{"" if modulo == "1" else modulo}{variable}'


class SegundoOrden:
    """Respuesta x(t) = final + natural, con la natural de s² + a1·s + a0 = 0, para t > 0.

    Las constantes resultan de x(0+) = inicial y dx/dt(0+) = derivada. Si una raíz es nula (a0 = 0), el valor final
    que se pasa es el límite de x(t), y la constante de esa raíz queda en cero.
    """

    def __init__(self, a1, a0, inicial, derivada, final=0.0):
        """Coeficientes de la ecuación característica, x(0+), dx/dt(0+) y x(∞)."""
        self.a1, self.a0 = float(a1), float(a0)
        self.inicial, self.derivada0, self.final = float(inicial), float(derivada), float(final)
        self.alfa = self.a1 / 2.0
        self.omega0 = math.sqrt(self.a0) if self.a0 >= 0 else math.nan
        discriminante = self.alfa**2 - self.a0
        salto = self.inicial - self.final
        if abs(discriminante) <= 1e-9 * max(self.alfa**2, abs(self.a0)):
            self.forma = 'critica'
            self.raices = (-self.alfa, -self.alfa)
            self.coef = (salto, self.derivada0 + self.alfa * salto)
        elif discriminante > 0:
            self.forma = 'real'
            raiz = math.sqrt(discriminante)
            s1, s2 = -self.alfa + raiz, -self.alfa - raiz
            self.raices = (s1, s2)
            b = (self.derivada0 - s1 * salto) / (s2 - s1)
            self.coef = (salto - b, b)
        else:
            self.forma = 'compleja'
            self.omega_d = math.sqrt(-discriminante)
            self.raices = (complex(-self.alfa, self.omega_d), complex(-self.alfa, -self.omega_d))
            self.coef = (salto, (self.derivada0 + self.alfa * salto) / self.omega_d)

    @property
    def caso(self):
        """El tipo de respuesta, según α y ω0."""
        if self.a0 < 0:
            return 'inestable (raíces reales de signo opuesto)'
        if self.a0 == 0:
            return 'una raíz nula y otra real negativa'
        if self.forma == 'critica':
            return 'críticamente amortiguado'
        if self.forma == 'real':
            return 'sobreamortiguado'
        return 'no amortiguado' if self.alfa == 0 else 'subamortiguado'

    def __call__(self, t):
        """Valor de la respuesta en t (escalar o arreglo)."""
        t = np.asarray(t, dtype=float)
        a, b = self.coef
        if self.forma == 'real':
            natural = a * np.exp(self.raices[0] * t) + b * np.exp(self.raices[1] * t)
        elif self.forma == 'critica':
            natural = (a + b * t) * np.exp(-self.alfa * t)
        else:
            w = self.omega_d * t
            natural = np.exp(-self.alfa * t) * (a * np.cos(w) + b * np.sin(w))
        return self.final + natural

    def derivada(self):
        """dx/dt, otra respuesta con las mismas raíces: d²x/dt²(0+) = −a1·x'(0+) − a0·(x(0+) − x(∞))."""
        segunda = -self.a1 * self.derivada0 - self.a0 * (self.inicial - self.final)
        return SegundoOrden(self.a1, self.a0, self.derivada0, segunda, 0.0)

    def lineal(self, k, c=0.0):
        """k·x(t) + c."""
        return SegundoOrden(self.a1, self.a0, k * self.inicial + c, k * self.derivada0, k * self.final + c)

    def latex(self, escala=1.0):
        """La expresión en KaTeX, sin los signos de dólar; escala cambia la unidad (1e3 para mA)."""
        a, b = (c * escala for c in self.coef)
        constante = self.final * escala
        natural = []
        if self.forma == 'real':
            for c, s in zip((a, b), self.raices, strict=True):
                if abs(s) < 1e-12 * max(1.0, abs(self.alfa)):
                    constante += c
                else:
                    natural.append((c, f'e^{{{_producto(s)}}}'))
        elif self.forma == 'critica':
            exponencial = f'e^{{{_producto(-self.alfa)}}}'
            if abs(b) <= 1e-9 * abs(a):
                natural.append((a, exponencial))
            elif abs(a) <= 1e-9 * abs(b):
                natural.append((b, 't' + exponencial))
            else:
                signo = -1.0 if a < 0 and b < 0 else 1.0
                natural.append((signo, f'({_suma([(signo * a, ""), (signo * b, "t")])}){exponencial}'))
        else:
            exponencial = '' if self.alfa == 0 else f'e^{{{_producto(-self.alfa)}}}'
            argumento = _producto(self.omega_d)
            coseno, seno = f'\\cos({argumento})', f'\\sin({argumento})'
            if not exponencial:
                natural += [(a, coseno), (b, seno)]
            elif abs(b) <= 1e-9 * abs(a):
                natural.append((a, exponencial + coseno))
            elif abs(a) <= 1e-9 * abs(b):
                natural.append((b, exponencial + seno))
            else:
                signo = -1.0 if a < 0 and b < 0 else 1.0
                natural.append((signo, f'{exponencial}({_suma([(signo * a, coseno), (signo * b, seno)])})'))
        return _suma([(constante, ''), *natural])


def _estado(matriz, entrada, x0, salida, directa=0.0):
    """Respuesta y = salida·x + directa del sistema dx/dt = matriz·x + entrada (entrada constante), desde x0.

    La ecuación característica es s² − traza·s + det = 0; el valor final, el punto de equilibrio.
    """
    matriz = np.asarray(matriz, dtype=float)
    entrada = np.asarray(entrada, dtype=float)
    x0 = np.asarray(x0, dtype=float)
    salida = np.asarray(salida, dtype=float)
    final = -np.linalg.solve(matriz, entrada)
    return SegundoOrden(
        -np.trace(matriz),
        np.linalg.det(matriz),
        salida @ x0 + directa,
        salida @ (matriz @ x0 + entrada),
        salida @ final + directa,
    )


def _formula(f, escala=1.0):
    """La expresión KaTeX de una SegundoOrden, entre signos de dólar."""
    return f'${f.latex(escala)}$'


def _amortiguamiento(f):
    """α, ω0 (y ωd si es subamortiguado) y el tipo de respuesta."""
    if f.a0 < 0:
        return {'raíces [1/s]': list(f.raices), 'caso': f.caso}
    resultado = {'α [Np/s]': f.alfa, 'ω0 [rad/s]': f.omega0}
    if f.forma == 'compleja' and f.alfa != 0:
        resultado['ωd [rad/s]'] = f.omega_d
    resultado['caso'] = f.caso
    return resultado


def _transitorio(nombre, unidad, f, escala=1.0, derivada=True, final=True):
    """Claves estándar de una respuesta transitoria: valor inicial, derivada inicial, valor final y la expresión.

    final=False omite el valor final, que no existe cuando una raíz es positiva (la respuesta crece sin límite).
    """
    resultado = {f'{nombre}(0+) [{unidad}]': f.inicial * escala}
    if derivada:
        resultado[f'd{nombre}/dt(0+) [{unidad}/s]'] = f.derivada0 * escala
    if final:
        resultado[f'{nombre}(∞) [{unidad}]'] = f.final * escala
    resultado[f'{nombre}(t) [{unidad}]'] = _formula(f, escala)
    return resultado


def _edo(variable, a1, a0, derecha):
    """Ecuación diferencial d²x/dt² + a1·dx/dt + a0·x = derecha, en KaTeX y entre signos de dólar."""
    terminos = [(1.0, f'\\frac{{d^2{variable}}}{{dt^2}}'), (a1, f'\\frac{{d{variable}}}{{dt}}'), (a0, variable)]
    return f'${_suma(terminos, tolerancia=0.0)} = {derecha}$'


def _caracteristica(a1, a0, variable='s'):
    """Ecuación característica s² + a1·s + a0 = 0, en KaTeX y entre signos de dólar."""
    return f'${_suma([(1.0, f"{variable}^2"), (a1, variable), (a0, "")], tolerancia=0.0)} = 0$'


def _tipo(alfa, omega0):
    """Tipo de amortiguamiento a partir de α y ω0."""
    if math.isclose(alfa, omega0, rel_tol=1e-9):
        return 'críticamente amortiguado'
    return 'sobreamortiguado' if alfa > omega0 else 'subamortiguado'


# --- Sección 8.2: valores iniciales y finales ---


def senales_8_1():
    """Después de abrir la llave queda un lazo serie sin fuente: 6 + 4 Ω, 2 H y 0.4 F.

    Antes, con la llave cerrada y en cd, i = 12/6 = 2 A y v = 12 V (sin corriente en el 4 Ω). Después, la
    corriente i baja por el inductor y sube por el capacitor: C·dv/dt = −i y L·di/dt = v − 10i.
    """
    a1, a0 = 10.0 / 2.0, 1.0 / (2.0 * 0.4)
    i0, v0 = 12.0 / 6.0, 12.0
    return {'i': SegundoOrden(a1, a0, i0, (v0 - 10.0 * i0) / 2.0), 'v': SegundoOrden(a1, a0, v0, -i0 / 0.4)}


def problema_8_1():
    """12 V, llave que se abre en t = 0 y nodo a; de a a 0, 6 Ω en serie con 2 H (i) y 4 Ω en serie con 0.4 F (v)."""
    s = senales_8_1()
    return {
        **_amortiguamiento(s['i']),
        **_transitorio('i', 'A', s['i']),
        **_transitorio('v', 'V', s['v']),
        'metodo': 'Valores en cd antes de abrir; después, lazo RLC serie sin fuente: L·di/dt = v − 10i, C·dv/dt = −i.',
        'nota': 'La flecha de la llave se aleja del contacto: la llave se abre en t = 0.',
    }


def senales_8_2():
    """Después de cerrar la llave, con estados vC e iL (el nodo b se elimina con la LCK).

    Nodo b: (80 − vb)/25k = vb/60k + (vb − vC)/20k; C·dvC/dt = (vb − vC)/20k − iL; L·diL/dt = vC.
    Antes, con la llave abierta y en cd: vC = 0 (inductor en cortocircuito) e iL = 80/45k.
    """
    g = 1 / 25e3 + 1 / 60e3 + 1 / 20e3
    kb = 1 / 20e3 / g  # vb = 80/25k/g + kb·vC
    vb0 = 80 / 25e3 / g
    c, ind = 1e-6, 2e-3
    matriz = [[(kb - 1) / 20e3 / c, -1 / c], [1 / ind, 0.0]]
    entrada = [vb0 / 20e3 / c, 0.0]
    x0 = [0.0, 80 / 45e3]
    return {
        'iR': _estado(matriz, entrada, x0, [-kb / 25e3, 0.0], (80 - vb0) / 25e3),
        'iL': _estado(matriz, entrada, x0, [0.0, 1.0]),
        'iC': _estado(matriz, entrada, x0, [(kb - 1) / 20e3, -1.0], vb0 / 20e3),
    }


def problema_8_2():
    """80 V y 25 kΩ hasta el nodo b; de b, 60 kΩ en serie con una llave a 0 y 20 kΩ hasta c; 1 µF y 2 mH de c a 0."""
    s = senales_8_2()
    return {
        **_amortiguamiento(s['iL']),
        **_transitorio('iR', 'mA', s['iR'], 1e3),
        **_transitorio('iL', 'mA', s['iL'], 1e3),
        **_transitorio('iC', 'mA', s['iC'], 1e3),
        'metodo': 'Antes, cd con la llave abierta; en 0+, vC e iL continuos y LCK en b; al final, inductor en corto.',
        'nota': 'La flecha de la llave gira hacia el contacto: se toma que la llave se cierra en t = 0 y conecta el '
        '60 kΩ.',
    }


def senales_8_3():
    """Estados vC e iL para t > 0; la fuente de 2 A entra en t = 0.

    Nodo a (va = vC + 10): C·dvC/dt = 2 − va/10 − iL; L·diL/dt = va − 40·iL.
    Antes, en cd y sin la fuente de 2 A, va = 0: vC = −10 V e iL = 0.
    """
    c, ind = 0.25, 1.0 / 8.0
    matriz = [[-1 / 10 / c, -1 / c], [1 / ind, -40 / ind]]
    entrada = [(2 - 1) / c, 10 / ind]
    x0 = [-10.0, 0.0]
    return {
        'iL': _estado(matriz, entrada, x0, [0.0, 1.0]),
        'vC': _estado(matriz, entrada, x0, [1.0, 0.0]),
        'vR': _estado(matriz, entrada, x0, [1.0, 0.0], 10.0),
    }


def problema_8_3():
    """Nodo a con 10 Ω (vR), 2u(t) A, ¼ F en serie con 10 V(+ abajo del capacitor) y 40 Ω en serie con ⅛ H (iL)."""
    s = senales_8_3()
    return {
        **_amortiguamiento(s['iL']),
        **_transitorio('iL', 'A', s['iL']),
        **_transitorio('vC', 'V', s['vC']),
        **_transitorio('vR', 'V', s['vR']),
        'metodo': 'Antes, cd sin la fuente de 2 A (va = 0); en 0+, LCK en a con vC e iL continuos; al final, cd.',
    }


def senales_8_4():
    """Estados v e i para t > 0: la fuente de 40 V vale 0 y entra la de 4 A.

    C·dv/dt = i + 4 − v/5; L·di/dt = −3i − v. Antes, en cd: i = 40/8 = 5 A y v = 5·5 = 25 V.
    """
    matriz = [[-1 / 5 / 0.1, 1 / 0.1], [-1 / 0.25, -3 / 0.25]]
    entrada = [4 / 0.1, 0.0]
    x0 = [25.0, 5.0]
    return {'v': _estado(matriz, entrada, x0, [1.0, 0.0]), 'i': _estado(matriz, entrada, x0, [0.0, 1.0])}


def problema_8_4():
    """40u(−t) V, 3 Ω y 0.25 H (i) hasta el nodo a; 0.1 F (v), 5 Ω y 4u(t) A (que entra en a) de a a 0."""
    s = senales_8_4()
    return {
        **_amortiguamiento(s['v']),
        **_transitorio('v', 'V', s['v']),
        **_transitorio('i', 'A', s['i']),
        'metodo': 'Antes, cd con 40 V; después, la fuente de tensión es un corto y entra la de 4 A; LCK y LTK.',
    }


def senales_8_5():
    """Estados vC e iL desde cero: C·dvC/dt = 4 − vC/4 − iL; L·diL/dt = vC − 6·iL; i = vC/4 y v = 6·iL."""
    matriz = [[-1 / 4 / 0.25, -1 / 0.25], [1.0, -6.0]]
    entrada = [4 / 0.25, 0.0]
    return {
        'i': _estado(matriz, entrada, [0.0, 0.0], [1 / 4, 0.0]),
        'v': _estado(matriz, entrada, [0.0, 0.0], [0.0, 6.0]),
    }


def problema_8_5():
    """4u(t) A en el nodo a; 4 Ω (i) y ¼ F de a a 0; 1 H de a a b; 6 Ω (v) de b a 0."""
    s = senales_8_5()
    return {
        'i(0+) [A]': s['i'].inicial,
        'v(0+) [V]': s['v'].inicial,
        'di/dt(0+) [A/s]': s['i'].derivada0,
        'dv/dt(0+) [V/s]': s['v'].derivada0,
        'i(∞) [A]': s['i'].final,
        'v(∞) [V]': s['v'].final,
        'metodo': 'Todo descargado en 0+; dvC/dt = 4 A/C da di/dt; en cd, divisor de corriente 4 Ω y 6 Ω.',
    }


def senales_8_6(vs=10.0, rs=2.0, r=3.0, c=0.1, ind=0.5):
    """Para valores de ejemplo: C·dvC/dt = (Vs − vC)/Rs − iL, L·diL/dt = vC − R·iL; vR = R·iL, vL = vC − R·iL."""
    matriz = [[-1 / rs / c, -1 / c], [1 / ind, -r / ind]]
    entrada = [vs / rs / c, 0.0]
    return {
        'vR': _estado(matriz, entrada, [0.0, 0.0], [0.0, r]),
        'vL': _estado(matriz, entrada, [0.0, 0.0], [1.0, -r]),
    }


def problema_8_6():
    """Vs·u(t) y Rs hasta el nodo a; C de a a 0; R (vR) y L (vL) en serie de a a 0. Respuesta simbólica."""
    return {
        'a) vR(0+) [V]': 0.0,
        'a) vL(0+) [V]': 0.0,
        'b) dvR/dt(0+) [V/s]': 0.0,
        'b) dvL/dt(0+) [V/s]': '$V_s/(R_sC)$',
        'c) vR(∞) [V]': '$RV_s/(R_s + R)$',
        'c) vL(∞) [V]': 0.0,
        'metodo': 'En 0+ vC = 0 e iL = 0; la corriente Vs/Rs carga el capacitor; en cd, divisor Rs y R.',
        'nota': 'dvR/dt = R·vL/L = 0 y dvL/dt = dvC/dt − R·diL/dt = Vs/(Rs·C) en 0+.',
    }


# --- Sección 8.3: circuito RLC en serie sin fuente ---


def problema_8_7():
    """RLC serie con R = 10 kΩ, L = 0.1 mH y C = 10 µF."""
    alfa = 10e3 / (2 * 0.1e-3)
    omega0 = 1 / math.sqrt(0.1e-3 * 10e-6)
    return {
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'caso': _tipo(alfa, omega0),
        'metodo': 'α = R/2L y ω0 = 1/√(LC); se comparan.',
    }


def senales_8_8():
    """Ecuación i'' + 4i' + 10i = 0 con i(0) = 1 e i'(0) = 2."""
    return {'c) i': SegundoOrden(4.0, 10.0, 1.0, 2.0)}


def problema_8_8():
    """Corriente que cumple d²i/dt² + 4di/dt + 10i = 0, con i(0) = 1 A y di(0)/dt = 2 A/s."""
    f = senales_8_8()['c) i']
    return {
        'a) ecuación característica': _caracteristica(4.0, 10.0),
        'a) raíces [1/s]': f'${_numero(-f.alfa)} \\pm j{_numero(f.omega_d)}$',
        'b) caso': f.caso,
        'c) i(t) [A]': _formula(f),
        'metodo': 'Raíces de s² + 4s + 10 = 0; constantes con i(0) y di(0)/dt.',
    }


def senales_8_9():
    """Ecuación i'' + 10i' + 25i = 0 con i(0) = 10 e i'(0) = 0."""
    return {'i': SegundoOrden(10.0, 25.0, 10.0, 0.0)}


def problema_8_9():
    """Corriente que cumple d²i/dt² + 10di/dt + 25i = 0, con i(0) = 10 A y di(0)/dt = 0."""
    f = senales_8_9()['i']
    return {
        **_amortiguamiento(f),
        'i(t) [A]': _formula(f),
        'metodo': 'Raíz doble s = −5: i = (A + Bt)e^(−5t), con A = i(0) y B − 5A = di(0)/dt.',
    }


def senales_8_10():
    """Ecuación v'' + 5v' + 4v = 0 con v(0) = 0 y v'(0) = 10."""
    return {'v': SegundoOrden(5.0, 4.0, 0.0, 10.0)}


def problema_8_10():
    """Tensión que cumple d²v/dt² + 5dv/dt + 4v = 0, con v(0) = 0 y dv(0)/dt = 10 V/s."""
    f = senales_8_10()['v']
    return {
        **_amortiguamiento(f),
        'v(t) [V]': _formula(f),
        'metodo': 'Raíces −1 y −4; constantes con v(0) y dv(0)/dt.',
    }


def senales_8_11():
    """Ecuación v'' + 2v' + v = 0 con v(0) = 10 y v'(0) = 0."""
    return {'v': SegundoOrden(2.0, 1.0, 10.0, 0.0)}


def problema_8_11():
    """Tensión que cumple d²v/dt² + 2dv/dt + v = 0, con v(0) = 10 V y dv(0)/dt = 0."""
    f = senales_8_11()['v']
    return {
        **_amortiguamiento(f),
        'v(t) [V]': _formula(f),
        'metodo': 'Raíz doble s = −1: v = (A + Bt)e^(−t).',
    }


def problema_8_12():
    """RLC serie con R = 20 Ω y L = 0.6 H: C para cada tipo de respuesta.

    Planteo: α = R/2L es fijo; α = ω0 = 1/√(LC) da C = 4L/R². Una C mayor baja ω0 (sobreamortiguado).
    """
    c_critico = 4 * 0.6 / 20.0**2
    return {
        'C crítico [mF]': c_critico * 1e3,
        'a) sobreamortiguado': 'C > 6 mF',
        'b) críticamente amortiguado': 'C = 6 mF',
        'c) subamortiguado': 'C < 6 mF',
        'metodo': 'α = R/2L = 16.67 Np/s fijo; se compara con ω0 = 1/√(LC).',
    }


def problema_8_13():
    """Serie de (60 Ω ∥ R), 0.01 F y 4 H entre dos bornes: R para amortiguamiento crítico.

    Planteo: R/2L = 1/√(LC) da una resistencia serie Req = 2√(L/C) = 40 Ω, y 60R/(60 + R) = 40.
    """
    req = 2 * math.sqrt(4 / 0.01)
    resistencia = 60 * req / (60 - req)
    return {
        'Req [Ω]': req,
        'R [Ω]': resistencia,
        'metodo': 'Req = 2√(L/C) para α = ω0; luego el paralelo 60 Ω ∥ R = Req.',
        'nota': 'La respuesta natural del lazo serie supone los bornes unidos (por ejemplo, una fuente de tensión '
        'apagada); con los bornes abiertos no circularía corriente.',
    }


def senales_8_14():
    """Lazo serie 0.25 F, 4 H y 10 Ω después de la maniobra; i(0) = 20/40 A sale del capacitor, v(0) = 0."""
    i0 = 20.0 / 40.0
    return {'v': SegundoOrden(10.0 / 4.0, 1.0 / (4.0 * 0.25), 0.0, -i0 / 0.25)}


def problema_8_14():
    """20 V y 30 Ω hasta el contacto A; el polo común lleva a 4 H y 10 Ω a 0; el contacto B, a 0.25 F (v) a 0."""
    f = senales_8_14()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'iL(0) = 20/40 A por el lazo de la fuente; después, RLC serie con C·dv/dt = −i.',
        'nota': 'El capacitor estaba desconectado y se toma descargado, v(0) = 0. La conexión antes de la '
        'interrupción sólo garantiza que la corriente del inductor no se corte.',
    }


def problema_8_15():
    """Lazo RLC serie con vC e iL dados como sumas de dos exponenciales (e^(−20t) y e^(−10t)).

    Planteo: iL = C·dvC/dt da C; las raíces −10 y −20 cumplen s1 + s2 = −R/L y s1·s2 = 1/(LC).
    """
    capacitancia = 40e-3 / (10 * 20)
    inductancia = 1 / (200 * capacitancia)
    return {
        'R [Ω]': 30 * inductancia,
        'L [H]': inductancia,
        'C [µF]': capacitancia * 1e6,
        'metodo': 'C = iL/(dvC/dt) término a término; L = 1/(s1·s2·C) y R = −(s1 + s2)·L.',
    }


def senales_8_16():
    """Rama 60 Ω, 1 mF y 2.5 H con 40 Ω después de abrir: lazo de 100 Ω; vC(0) = 24 V, i(0) = 0."""
    return {'i': SegundoOrden(100 / 2.5, 1 / (2.5 * 1e-3), 0.0, -24.0 / 2.5)}


def problema_8_16():
    """30 V, 10 Ω y llave hasta el nodo a; 40 Ω de a a 0; 60 Ω, 1 mF y 2.5 H (i) en serie de a a 0."""
    f = senales_8_16()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'vC(0) = 30·40/50 V; después, RLC serie de 100 Ω; L·di/dt(0+) = −vC(0).',
        'nota': 'La flecha de la llave se aleja del contacto: la llave se abre en t = 0.',
    }


def senales_8_17():
    """Lazo 10 Ω, 0.25 H y 0.04 F después de pasar a B; v(0) = 15·4 = 60 V, i(0) = 0."""
    return {'v': SegundoOrden(10 / 0.25, 1 / (0.25 * 0.04), 60.0, 0.0)}


def problema_8_17():
    """15 A y 4 Ω en el contacto A; 10 Ω en el contacto B; el común lleva a 0.25 H y 0.04 F (v) a 0."""
    f = senales_8_17()['v']
    return {
        **_amortiguamiento(f),
        'v(t), t < 0 [V]': 60.0,
        **_transitorio('v', 'V', f),
        'metodo': 'Antes, el capacitor toma la tensión del 4 Ω; después, RLC serie con 10 Ω, i(0) = 0.',
    }


def senales_8_18():
    """RLC paralelo sin fuente: 1 Ω, 0.25 H y 1 F; iL(0) = 20/5 = 4 A, v(0) = 0."""
    return {'v': SegundoOrden(1 / (1 * 1), 1 / (0.25 * 1), 0.0, -4.0 / 1.0)}


def problema_8_18():
    """20 V, 5 Ω y llave hasta el nodo a; 1 Ω, 0.25 H y 1 F (v) de a a 0."""
    f = senales_8_18()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'En cd el inductor cortocircuita el nodo; después, RLC paralelo: C·dv/dt(0+) = −iL(0).',
        'nota': 'La flecha de la llave se aleja del contacto: la llave se abre en t = 0.',
    }


def senales_8_19():
    """Lazo LC sin resistencia: 4 H y 1 F; iL(0) = 120/10 = 12 A entra por el + del capacitor, v(0) = 0."""
    return {'v': SegundoOrden(0.0, 1 / (4 * 1), 0.0, 12.0 / 1.0)}


def problema_8_19():
    """120 V, 10 Ω y llave hasta el nodo m; 4 H de m a 0; 1 F entre m (−) y 0 (+), por el cable de la derecha."""
    f = senales_8_19()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'iL(0) = 12 A y v(0) = 0; después, lazo LC sin pérdidas: ω0 = 1/√(LC).',
        'nota': 'La llave se abre (la flecha se aleja del contacto). El terminal + del capacitor va por el cable de '
        'la derecha a la referencia, así que la corriente del inductor lo carga con v positiva.',
    }


def senales_8_20():
    """Lazo ½ H, 2 Ω y ¼ F después de abrir; vC(0) = 12 V, i(0) = 12/2 = 6 A, di/dt(0) = (12 − 12)/L."""
    return {'i': SegundoOrden(2 / 0.5, 1 / (0.5 * 0.25), 6.0, 0.0)}


def problema_8_20():
    """Tres ramas entre los nodos L y R: ½ H y 2 Ω (i), 12 V(+L) con la llave, y ¼ F."""
    f = senales_8_20()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'Antes, la fuente fija vC = 12 V e i = 12/2 A; después, RLC serie: L·di/dt = vC − 2i.',
    }


def senales_8_21():
    """Lazo 6 Ω, 3 H y 1/27 F cerrado por 60 Ω ∥ (15 + 25) Ω = 24 Ω; v(0) = 16 V, i(0) = 0."""
    return {'v': SegundoOrden((6 + _par(60, 40)) / 3, 1 / (3 / 27), 24 * _par(60, 40) / (12 + _par(60, 40)), 0.0)}


def problema_8_21():
    """24 V, 12 Ω y llave hasta el nodo a; 60 Ω de a a 0; 15 + 25 Ω de a a 0; 6 Ω, 3 H y 1/27 F (v) de a a 0."""
    f = senales_8_21()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'v(0) por divisor 12 Ω / (60 ∥ 40) Ω; después, RLC serie con 6 + 24 Ω.',
        'nota': 'El cruce del cable de la llave con la vertical de 15 Ω y 60 Ω es una unión (nodo a). La llave se '
        'abre en t = 0.',
    }


# --- Sección 8.4: circuito RLC en paralelo sin fuente ---


def problema_8_22():
    """RLC paralelo con R = 2 kΩ y ecuación característica s² + 100s + 10⁶ = 0.

    Planteo: en paralelo, s² + s/(RC) + 1/(LC) = 0; 1/(RC) = 100 da C y 1/(LC) = 10⁶ da L.
    """
    capacitancia = 1 / (100 * 2e3)
    return {
        'C [µF]': capacitancia * 1e6,
        'L [H]': 1 / (1e6 * capacitancia),
        'metodo': 'Se igualan los coeficientes con s² + s/(RC) + 1/(LC).',
        'nota': 'R, L y C van los tres en paralelo; α = 50 Np/s y ω0 = 1000 rad/s (subamortiguado).',
    }


def problema_8_23():
    """10 Ω, 0.5 H, C y 10 mF en paralelo: C para que α = 1 Np/s.

    Planteo: los dos capacitores en paralelo suman Ct; α = 1/(2R·Ct) = 1 da Ct = 50 mF.
    """
    total = 1 / (2 * 10 * 1.0)
    return {
        'C [mF]': (total - 10e-3) * 1e3,
        'ω0 [rad/s]': 1 / math.sqrt(0.5 * total),
        'metodo': 'α = 1/(2R·Ct) con Ct = C + 10 mF; se comprueba que ω0 > α (subamortiguado).',
    }


def senales_8_24():
    """RLC paralelo sin fuente: 10 Ω, 0.25 H y 10 mF; iL(0) = 4 A (toda la fuente por el inductor), v(0) = 0."""
    return {'i': SegundoOrden(1 / (10 * 10e-3), 1 / (0.25 * 10e-3), 4.0, 0.0)}


def problema_8_24():
    """4 A y 20 Ω en el contacto A; el polo común lleva a 10 Ω y 0.25 H (i); el contacto B, a 10 mF."""
    f = senales_8_24()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'En cd el inductor toma los 4 A; después, RLC paralelo con di/dt(0+) = v(0)/L = 0.',
        'nota': 'El capacitor estaba desconectado y se toma descargado, v(0) = 0.',
    }


def senales_8_25():
    """RLC paralelo 8 Ω, 1 H y ¼ F: iL(0) = 30/10 = 3 A y vo(0) = 24 V; io = C·dvo/dt."""
    vo = SegundoOrden(1 / (8 * 0.25), 1 / (1 * 0.25), 24.0, (3.0 - 24.0 / 8) / 0.25)
    return {'vo': vo, 'io': vo.derivada().lineal(0.25)}


def problema_8_25():
    """30 V y 2 Ω hasta un contacto; el otro contacto, a 0; el común, 1 H hasta o; 8 Ω y ¼ F (vo, io) de o a 0."""
    s = senales_8_25()
    return {
        **_amortiguamiento(s['vo']),
        **_transitorio('vo', 'V', s['vo']),
        **_transitorio('io', 'A', s['io']),
        'metodo': 'Antes, cd con 30 V; después, el inductor va a la referencia: RLC paralelo; io = C·dvo/dt.',
        'nota': 'La flecha va del contacto de la fuente al de la referencia: en t = 0 el inductor deja la fuente de '
        '30 V y pasa a 0.',
    }


# --- Sección 8.5: respuesta escalón de un circuito RLC en serie ---


def senales_8_26():
    """Ecuación i'' + 2i' + 5i = 10 con i(0) = 2 e i'(0) = 4: i(∞) = 2."""
    return {'i': SegundoOrden(2.0, 5.0, 2.0, 4.0, 10.0 / 5.0)}


def problema_8_26():
    """Corriente que cumple d²i/dt² + 2di/dt + 5i = 10, con i(0) = 2 A y di(0)/dt = 4 A/s."""
    f = senales_8_26()['i']
    return {
        **_amortiguamiento(f),
        'i(∞) [A]': f.final,
        'i(t) [A]': _formula(f),
        'metodo': 'Respuesta forzada 10/5; raíces −1 ± j2; constantes con i(0) y di(0)/dt.',
    }


def senales_8_27():
    """Ecuación v'' + 4v' + 8v = 24 con v(0) = 0 y v'(0) = 0: v(∞) = 3."""
    return {'v': SegundoOrden(4.0, 8.0, 0.0, 0.0, 24.0 / 8.0)}


def problema_8_27():
    """Tensión que cumple d²v/dt² + 4dv/dt + 8v = 24, con condiciones iniciales nulas."""
    f = senales_8_27()['v']
    return {
        **_amortiguamiento(f),
        'v(∞) [V]': f.final,
        'v(t) [V]': _formula(f),
        'metodo': 'Respuesta forzada 24/8; raíces −2 ± j2.',
    }


def senales_8_28():
    """0.5i'' + 4i' + 5i = 2 con i(0) = 1 e i'(0) = 0: i(∞) = 2·C = 0.4."""
    return {'i': SegundoOrden(4 / 0.5, 1 / (0.5 * 0.2), 1.0, 0.0, 2 * 0.2)}


def problema_8_28():
    """RLC serie descrito por L·d²i/dt² + R·di/dt + i/C = 2 con L = 0.5 H, R = 4 Ω y C = 0.2 F."""
    f = senales_8_28()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f, derivada=False),
        'metodo': 'Se divide por L: s² + 8s + 10 = 0, raíces −4 ± √6; forzada i = 2C.',
    }


def senales_8_29():
    """Las cuatro ecuaciones de a) a d) con sus condiciones iniciales."""
    return {
        'a) v': SegundoOrden(0.0, 4.0, 0.0, 2.0, 12.0 / 4.0),
        'b) i': SegundoOrden(5.0, 4.0, -1.0, 0.0, 8.0 / 4.0),
        'c) v': SegundoOrden(2.0, 1.0, 5.0, 1.0, 3.0),
        'd) i': SegundoOrden(2.0, 5.0, 4.0, -2.0, 10.0 / 5.0),
    }


def problema_8_29():
    """Cuatro ecuaciones de segundo orden con excitación constante y condiciones iniciales dadas."""
    s = senales_8_29()
    return {
        'a) v(t) [V]': _formula(s['a) v']),
        'a) caso': s['a) v'].caso,
        'b) i(t) [A]': _formula(s['b) i']),
        'b) caso': s['b) i'].caso,
        'c) v(t) [V]': _formula(s['c) v']),
        'c) caso': s['c) v'].caso,
        'd) i(t) [A]': _formula(s['d) i']),
        'd) caso': s['d) i'].caso,
        'metodo': 'Forzada = constante/a0; natural según las raíces; constantes con x(0) y dx(0)/dt.',
    }


def problema_8_30():
    """Respuesta escalón de un RLC serie: vC con e^(−2000t) y e^(−4000t), e iL con las mismas exponenciales.

    Planteo: en serie iL = C·dvC/dt; cada término da C. Dos raíces reales distintas: sobreamortiguado.
    """
    capacitancia = 3e-3 / (10 * 2000)
    return {
        'a) C [µF]': capacitancia * 1e6,
        'b) caso': 'sobreamortiguado',
        'metodo': 'iL = C·dvC/dt término a término; raíces reales distintas −2000 y −4000.',
    }


def senales_8_31():
    """Estados iL y vC para t > 0, con la fuente de 2 A encendida.

    Nodo a: 2 + (vC − va)/40 = iL, así va = vC + 80 − 40·iL; L·diL/dt = va; C·dvC/dt = (50 − vC)/10 − (iL − 2).
    Antes, en cd: iL = 50/50 = 1 A y vC = 50 − 10 = 40 V.
    """
    matriz = [[-40 / 0.5, 1 / 0.5], [-1 / 1.0, -1 / 10 / 1.0]]
    entrada = [80 / 0.5, (5 + 2) / 1.0]
    x0 = [1.0, 40.0]
    return {'vL': _estado(matriz, entrada, x0, [-40.0, 1.0], 80.0), 'vC': _estado(matriz, entrada, x0, [0.0, 1.0])}


def problema_8_31():
    """2u(t) A en el nodo a; 0.5 H (vL) de a a 0; 40 Ω de a a b; 1 F (vC) de b a 0; 10 Ω de b a 50 V."""
    s = senales_8_31()
    return {
        'vL(0+) [V]': s['vL'].inicial,
        'vC(0+) [V]': s['vC'].inicial,
        'metodo': 'Antes, cd sin la fuente de 2 A: iL = 1 A y vC = 40 V; en 0+, LCK en a con iL y vC continuos.',
    }


def senales_8_32():
    """Lazo serie 4 Ω, 1 H, 0.04 F, 2 Ω y 50 V: v(0) = −12 V (antes, 2 A por 4 Ω y 2 Ω), i(0) = 0, v(∞) = 50 V."""
    return {'v': SegundoOrden(6.0 / 1.0, 1 / (1 * 0.04), -12.0, 0.0, 50.0)}


def problema_8_32():
    """Nodos L y R: 2u(−t) A de L a R; 1 H y 0.04 F (v) en serie de L a R; 4 Ω de L, 50u(t) V y 2 Ω hasta R."""
    f = senales_8_32()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'Antes, la fuente de 2 A circula por 2 Ω y 4 Ω: v = −(8 + 4) V; después, RLC serie con 50 V.',
    }


def senales_8_33():
    """Lazo 4 F, 1 H y 5 Ω (con 4 A en paralelo con el 5 Ω): v(0) = 10 V, iL(0) = 2 A, v(∞) = 20 V."""
    return {'v': SegundoOrden(5.0 / 1.0, 1 / (1 * 4), 10.0, -2.0 / 4.0, 4.0 * 5.0)}


def problema_8_33():
    """3 A y 10 Ω en p; llave de p a a; 4 F (v) de a a 0; 1 H de a a b; 5 Ω y 4u(t) A en b."""
    f = senales_8_33()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'Antes, 3 A en 10 ∥ 5 Ω dan v = 10 V e iL = 2 A; después, RLC serie con Thevenin 20 V y 5 Ω.',
        'nota': 'La llave se abre en t = 0 (la flecha se aleja del contacto).',
    }


def senales_8_34():
    """Lazo LC: ¼ H y 1/16 F, con la fuente en cortocircuito; v(0) = 20 V, i(0) = 0, L·di/dt = −v."""
    return {'i': SegundoOrden(0.0, 1 / (0.25 / 16), 0.0, -20.0 / 0.25)}


def problema_8_34():
    """20u(−t) V en el nodo a; 5 Ω de a a 0; 1/16 F (v) de a a b; ¼ H (i) de b a 0."""
    f = senales_8_34()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'v(0) = 20 V, i(0) = 0; después, la fuente apagada es un corto que deja un lazo LC sin pérdidas.',
        'nota': 'La fuente apagada pone el nodo a en la referencia y cortocircuita el 5 Ω: la respuesta no se '
        'amortigua.',
    }


def senales_8_35():
    """Lazo serie 2 Ω, 1/5 F y 1 H: v(0) = 8 V, i(0) = 0, v(∞) = 12 V."""
    return {'v': SegundoOrden(2.0 / 1.0, 1 / (1 * 0.2), 8.0, 0.0, 12.0)}


def problema_8_35():
    """Llave de dos vías entre 8 V y 12 V; el común, 2 Ω, 1/5 F (v) y 1 H en serie hasta la referencia."""
    f = senales_8_35()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'RLC serie que pasa de 8 V a 12 V; dv/dt(0+) = i(0)/C = 0.',
        'nota': 'Según la flecha, la llave pasa del contacto de 8 V al de 12 V.',
    }


def senales_8_36():
    """Lazo serie: 5 Ω (con 3 A en paralelo), 5 H, 1 Ω, 0.2 F, 20 V y 2 Ω; v(0) = 20 V, v(∞) = 15 + 20 V."""
    v = SegundoOrden(8.0 / 5.0, 1 / (5 * 0.2), 20.0, 0.0, 35.0)
    return {'v': v, 'i': v.derivada().lineal(0.2)}


def problema_8_36():
    """3u(t) A y 5 Ω en el nodo a; 5 H (i) y 1 Ω hasta c; 0.2 F (v) de c a d; 20 V(+ lado de 2 Ω) y 2 Ω hasta 0."""
    s = senales_8_36()
    return {
        **_amortiguamiento(s['v']),
        **_transitorio('v', 'V', s['v']),
        **_transitorio('i', 'A', s['i']),
        'metodo': 'Antes, sólo la fuente de 20 V: v = 20 V; después, Thevenin 15 V y 5 Ω: RLC serie de 8 Ω.',
    }


def senales_8_37():
    """Lazo 1/8 F, 4 Ω (6 ∥ 12 Ω), ½ H y 10 V: i(0) = 5 A, vC(0) = 20 V, di/dt(0) = (20 − 20 − 10)/0.5."""
    r = _par(6.0, 12.0)
    return {'i': SegundoOrden(r / 0.5, 1 / (0.5 / 8), 5.0, (20.0 - r * 5.0 - 10.0) / 0.5)}


def problema_8_37():
    """Tres 6 Ω entre T, P y Q; llave de P a 30 V; ½ H (i) de Q a 10 V; 1/8 F de T a 0."""
    f = senales_8_37()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'Antes, cd: P = 30 V, Q = 10 V, T = 20 V; i = 20/6 + 10/6 A. Después, RLC serie con 6 ∥ 12 Ω.',
        'nota': 'La llave se abre en t = 0 (la flecha se aleja del contacto); sin ella, P queda en serie entre dos '
        '6 Ω.',
    }


def senales_8_38():
    """Lazo 1/3 F, ¾ H y 5 ∥ 20 Ω = 4 Ω: i(0) = 2 A, vC(0) = 4 V, L·di/dt(0) = vC − 4i."""
    return {'i': SegundoOrden(4 / 0.75, 1 / (0.75 / 3), 2.0, (4.0 - 4 * 2.0) / 0.75)}


def problema_8_38():
    """2u(−t) A de R a X; 1/3 F de X a B; ¾ H (i) de X a M; 10 Ω de M a R; 5 Ω de M a B; 10 Ω de B a R."""
    f = senales_8_38()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'Antes, 2 A por el inductor y 10 ∥ 15 Ω: vC = 5 Ω·0.8 A; después, RLC serie con 5 ∥ 20 Ω.',
    }


def senales_8_39():
    """Lazo serie con Thevenin 24 V y 12 Ω, 0.5 F, 0.25 H y 30 V: v(∞) = 24 − 30 V, condiciones nulas."""
    return {'v': SegundoOrden(12 / 0.25, 1 / (0.25 * 0.5), 0.0, 0.0, 60 * 20 / 50 - 30.0)}


def problema_8_39():
    """60u(t) V y 30 Ω hasta a; 20 Ω de a a 0; 0.5 F (v) de a a b; 0.25 H de b a 30u(t) V."""
    f = senales_8_39()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'Thevenin en a: 24 V y 12 Ω; RLC serie con 30 V en el otro extremo; condiciones iniciales nulas.',
    }


def senales_8_40():
    """Lazo 2 H, 0.02 F, 14 Ω, 12 V y el Thevenin 24 V con 6 Ω: i(0) = 3 A, vC(0) = 0; 2i' + 20i + vC = 12."""
    return {'i': SegundoOrden(20 / 2, 1 / (2 * 0.02), 3.0, (12 - 20 * 3.0 - 0.0) / 2)}


def problema_8_40():
    """4 A y 6 Ω entre Lw y Rw; 2 H (i) de Lw al común; a: 2 Ω a Rw; b: 0.02 F, 14 Ω y 12 V hasta Rw."""
    f = senales_8_40()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'Antes, divisor de corriente 6 Ω / 2 Ω: i = 3 A; después, RLC serie de 20 Ω con 24 − 12 V.',
        'nota': 'El capacitor estaba desconectado en b y se toma descargado, vC(0) = 0.',
    }


def senales_8_41():
    """Lazo 1 H y 1/25 F con el Thevenin 20 V y 4 Ω en r; vC(0) = 100·5/30 V, i(0) = 0."""
    vc0 = 100 * 5 / 30
    return {'i': SegundoOrden(4.0 / 1.0, 1 / (1 / 25), 0.0, (20.0 - vc0) / 1.0)}


def problema_8_41():
    """100 V y 20 Ω hasta p; 5 Ω y la llave en paralelo de p a r; 5 Ω de r a 0; 1 H (i) y 1/25 F de r a 0."""
    f = senales_8_41()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'Antes, divisor 25 Ω / 5 Ω: vC = 16.67 V; la llave pone en corto el 5 Ω de arriba: Thevenin 20 V, '
        '4 Ω.',
        'nota': 'El cable de la llave cruza en recto la vertical del 5 Ω de arriba y del 5 Ω de abajo: es una unión, '
        'así que la llave queda en paralelo con el 5 Ω de arriba. La flecha gira hacia el contacto: se cierra.',
    }


def senales_8_42():
    """Lazo 1 H y 1/25 F con el Thevenin −12 V y 6 Ω en b; v(0) = −8 V, i(0) = 0."""
    return {'v': SegundoOrden(6.0 / 1.0, 1 / (1 / 25), -8.0, 0.0, -2.0 * 6.0)}


def problema_8_42():
    """4 A y 1 Ω en a; 6 Ω de a a b; 2 A de b a a; llave de a a 0; 1 H de b a c; 1/25 F (v) de c a 0."""
    f = senales_8_42()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'Antes, cd: va = 4 V y vb = va − 12 V; después, a queda en la referencia y b ve −12 V con 6 Ω.',
        'nota': 'El cable vertical de la fuente de 2 A cruza en recto el cable de a: es una unión, así que la fuente '
        'va de b a a y la llave une a con la referencia. La flecha gira hacia el contacto: se cierra. Con la otra '
        'lectura la fuente de 2 A quedaría en serie con la llave abierta antes de t = 0, lo que no es posible.',
    }


def problema_8_43():
    """Rama R + C en paralelo con 0.5 H; 10 Ω y una llave que se abre la unen a 40 V.

    Planteo: después de abrir, R, C y L forman un lazo serie: α = R/2L y ωd² = 1/(LC) − α².
    """
    alfa, omega_d, ind = 8.0, 30.0, 0.5
    return {
        'R [Ω]': 2 * ind * alfa,
        'C [mF]': 1 / (ind * (omega_d**2 + alfa**2)) * 1e3,
        'metodo': 'R = 2Lα; ω0² = ωd² + α² = 1/(LC).',
    }


def problema_8_44():
    """RLC serie con R = 1 kΩ, L = 1 H y C = 10 nF."""
    alfa = 1e3 / (2 * 1.0)
    omega0 = 1 / math.sqrt(1.0 * 10e-9)
    return {
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'caso': _tipo(alfa, omega0),
        'metodo': 'α = R/2L frente a ω0 = 1/√(LC).',
    }


# --- Sección 8.6: respuesta escalón de un circuito RLC en paralelo ---


def senales_8_45():
    """RLC paralelo 2 Ω, 0.5 F y 1 H con 4 A: i(0) = 1 A, v(0) = 0, i(∞) = 4 A; v = L·di/dt."""
    i = SegundoOrden(1 / (2 * 0.5), 1 / (1 * 0.5), 1.0, 0.0, 4.0)
    return {'i': i, 'v': i.derivada()}


def problema_8_45():
    """4u(t) A, 2 Ω, 0.5 F (v) y 1 H (i) en paralelo, con v(0) = 0 e i(0) = 1 A."""
    s = senales_8_45()
    return {
        **_amortiguamiento(s['i']),
        **_transitorio('i', 'A', s['i']),
        **_transitorio('v', 'V', s['v']),
        'metodo': 'Forzada i = 4 A; RLC paralelo con di/dt(0+) = v(0)/L = 0; v = L·di/dt.',
    }


def senales_8_46():
    """Corriente iL del inductor de 8 mH: LC·iL'' + (L/R)·iL' + iL = 12/R, desde cero; iL(∞) = 12/2000 A."""
    return {'i': SegundoOrden(1 / (2e3 * 5e-6), 1 / (8e-3 * 5e-6), 0.0, 0.0, 12.0 / 2e3)}


def problema_8_46():
    """12u(t) V; 8 mH (i) en paralelo con 5 µF entre la fuente y el nodo b; 2 kΩ de b a 0."""
    f = senales_8_46()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'mA', f, 1e3),
        'metodo': 'La fuente con 2 kΩ es una Norton para el LC paralelo: s² + s/(RC) + 1/(LC) = 0; iL(∞) = 12 V/2 kΩ.',
    }


def senales_8_47():
    """RLC paralelo 3 A, 5 Ω, 1 H y 10 mF: vo(0) = 0, iL(0) = 3·5/15 A, C·dvo/dt(0+) = 3 − iL(0)."""
    il0 = 3.0 * 5 / 15
    return {'vo': SegundoOrden(1 / (5 * 10e-3), 1 / (1 * 10e-3), 0.0, (3.0 - il0) / 10e-3)}


def problema_8_47():
    """3 A y 5 Ω en a; 10 Ω y una llave en paralelo de a a b; 1 H y 10 mF (vo) de b a 0."""
    f = senales_8_47()['vo']
    return {
        **_amortiguamiento(f),
        **_transitorio('vo', 'V', f),
        'metodo': 'Antes, divisor 5 Ω / 10 Ω hacia el inductor (iL = 1 A, vo = 0); la llave une a y b: RLC paralelo.',
        'nota': 'Los extremos de la llave bajan en recto hasta los nodos del 10 Ω (los cruces son uniones), así que '
        'la llave lo pone en cortocircuito. La flecha gira hacia el contacto: se cierra.',
    }


def senales_8_48():
    """RLC paralelo sin fuente 1 Ω, 1 H y ¼ F: v(0) = 2 V, i(0) = −2 A; i = −(v/R + C·dv/dt)."""
    a1, a0 = 1 / (1 * 0.25), 1 / (1 * 0.25)
    v0, i0 = 2.0, -2.0
    return {'v': SegundoOrden(a1, a0, v0, -(v0 / 1 + i0) / 0.25), 'i': SegundoOrden(a1, a0, i0, v0 / 1.0)}


def problema_8_48():
    """Nodo T: 1 Ω y ¼ F (v) a 0; 1 H (i) de T a M; 2 Ω y 6 V de M a 0; llave de M a 0."""
    s = senales_8_48()
    return {
        **_amortiguamiento(s['v']),
        **_transitorio('i', 'A', s['i']),
        **_transitorio('v', 'V', s['v']),
        'metodo': 'Antes, 6 V por 2 + 1 Ω: 2 A suben por el inductor, v = 2 V; después, M a tierra: RLC paralelo.',
        'nota': 'La flecha gira hacia el contacto: la llave se cierra en t = 0 y deja la rama de 6 V y 2 Ω en '
        'cortocircuito, aparte del resto.',
    }


def senales_8_49():
    """RLC paralelo 5 Ω, 5 H y 1/20 F con 3 A: i(0) = 12/4 + 3 A, v(0) = 0, i(∞) = 3 A."""
    return {'i': SegundoOrden(1 / (5 * 0.05), 1 / (5 * 0.05), 6.0, 0.0, 3.0)}


def problema_8_49():
    """12 V, 4 Ω y llave hasta a; 5 H (i), 1/20 F, 5 Ω y 3 A de a a 0."""
    f = senales_8_49()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'En cd el inductor toma 3 A de la rama de 12 V y los 3 A de la fuente; después, RLC paralelo.',
        'nota': 'La llave se abre en t = 0 (la flecha se aleja del contacto).',
    }


def senales_8_50():
    """RLC paralelo con Norton 3 + 6 A y 10 ∥ 40 Ω, 10 mF y 4 H: i(0) = 3 A, v(0) = 0, i(∞) = 9 A."""
    return {'i': SegundoOrden(1 / (_par(10, 40) * 10e-3), 1 / (4 * 10e-3), 3.0, 0.0, 9.0)}


def problema_8_50():
    """30 V y 10 Ω hasta a; 6u(t) A, 10 mF, 40 Ω y 4 H (i) de a a 0."""
    f = senales_8_50()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'Antes, i = 30/10 A; después, Norton 9 A con 8 Ω: RLC paralelo, di/dt(0+) = 0.',
    }


def senales_8_51(io=1.0, resistencia=2.0, ind=0.5, c=0.125):
    """Para valores de ejemplo: lazo LC con iL(0) = io y v(0) = 0."""
    return {'v': SegundoOrden(0.0, 1 / (ind * c), 0.0, -io / c)}


def problema_8_51():
    """Fuente io y R en el nodo p; llave de p a q; L y C (v) de q a 0. Respuesta simbólica."""
    return {
        'ω0 [rad/s]': '$1/\\sqrt{LC}$',
        'v(t) [V]': '$-i_o\\sqrt{L/C}\\,\\sin(t/\\sqrt{LC})$',
        'metodo': 'Antes, el inductor lleva io y v = 0; después, LC sin pérdidas: C·dv/dt(0+) = −io.',
        'nota': 'La llave se abre en t = 0 (la flecha se aleja del contacto) y R queda sólo con la fuente.',
    }


def problema_8_52():
    """RLC paralelo cuya respuesta escalón es 10 + 20e^(−300t)(cos 400t − 2 sen 400t) V, con L = 50 mH.

    Planteo: α = 300 = 1/(2RC); ω0² = α² + ωd² = 1/(LC).
    """
    omega0 = math.hypot(300.0, 400.0)
    capacitancia = 1 / (omega0**2 * 50e-3)
    return {
        'ω0 [rad/s]': omega0,
        'R [Ω]': 1 / (2 * 300.0 * capacitancia),
        'C [µF]': capacitancia * 1e6,
        'metodo': 'ω0 = √(α² + ωd²) da C con L; α = 1/(2RC) da R.',
    }


# --- Sección 8.7: circuitos generales de segundo orden ---


def senales_8_53():
    """Nodo a: (120 − v)/80 = C·dv/dt + i, v = L·di/dt; v(0) = 120 V e i(0) = 0."""
    return {'i': SegundoOrden(1 / (80 * 10e-3), 1 / (0.25 * 10e-3), 0.0, 120.0 / 0.25, 120.0 / 80)}


def problema_8_53():
    """120 V y 80 Ω hasta a; 10 mF de a a 0; llave de a a b; 0.25 H (i) de b a 0."""
    f = senales_8_53()['i']
    return {
        'ecuación': _edo('i', f.a1, f.a0, _numero(f.a0 * f.final)),
        'i(0+) [A]': f.inicial,
        'di/dt(0+) [A/s]': f.derivada0,
        'i(t) [A]': _formula(f),
        'metodo': "LCK en a con v = L·di/dt: LC·i'' + (L/80)·i' + i = 1.5; se divide por LC.",
    }


def senales_8_54():
    """Estados v e i después de pasar a B: C·dv/dt = −v/20 − i; L·di/dt = v − 50i; v(0) = 200 V, i(0) = 4 A."""
    matriz = [[-1 / 20 / 10e-3, -1 / 10e-3], [1 / 20e-3, -50 / 20e-3]]
    x0 = [9 * _par(40, 50), 9 * _par(40, 50) / 50]
    return {
        'v': _estado(matriz, [0.0, 0.0], x0, [1.0, 0.0]),
        'i': _estado(matriz, [0.0, 0.0], x0, [0.0, 1.0]),
    }


def problema_8_54():
    """9 A y 40 Ω en el contacto A; 20 Ω en el B; el común c: 10 mF (v) a 0 y 50 Ω + 20 mH (i) a 0."""
    s = senales_8_54()
    return {
        **_amortiguamiento(s['v']),
        **_transitorio('i', 'A', s['i']),
        **_transitorio('v', 'V', s['v']),
        'metodo': 'Antes, 9 A en 40 ∥ 50 Ω: v = 200 V, i = 4 A; después, el capacitor y la rama RL con 20 Ω.',
    }


def senales_8_55():
    """Corriente i = 2e^(−7.25t) (di/dt = −7.25i) y v = 4 + 12.5·∫i, con una raíz nula."""
    return {'v': SegundoOrden(7.25, 0.0, 4.0, 12.5 * 2.0, 4.0 + 12.5 * 2.0 / 7.25)}


def problema_8_55():
    """0.1 F (v) de a a 0; fuente dependiente i/4 que entra en a; 2 Ω de a a b; 0.5 F de b a 0, con i hacia arriba."""
    f = senales_8_55()['v']
    return {
        'ecuación característica': _caracteristica(7.25, 0.0),
        'raíces [1/s]': list(f.raices),
        **_transitorio('v', 'V', f),
        'metodo': 'LCK: 0.1·dv/dt = i/4 + i e i = −0.5·d(v + 2i)/dt; resulta di/dt = −7.25i y dv/dt = 12.5i.',
        'nota': 'Una raíz es nula: la carga total de los capacitores, corregida por la fuente dependiente, se '
        'conserva y v tiende a un valor constante, no a cero.',
    }


def senales_8_56():
    """Estados iL (horaria) y vC (4 Ω ∥ 1/25 F): L·diL/dt = 20 − 6iL − vC; C·dvC/dt = iL − vC/4; i = −iL."""
    matriz = [[-6 / 0.25, -1 / 0.25], [1 / 0.04, -1 / 4 / 0.04]]
    return {'i': _estado(matriz, [20 / 0.25, 0.0], [0.0, 0.0], [-1.0, 0.0])}


def problema_8_56():
    """20 V, llave y 6 Ω; 4 Ω en paralelo con 1/25 F; ¼ H hasta la referencia; i sube por el cable derecho."""
    f = senales_8_56()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'metodo': 'LTK en el lazo y LCK en el paralelo RC: s² + 30.25s + 250 = 0; condiciones iniciales nulas.',
        'nota': 'La llave se cierra en t = 0 (la flecha gira hacia el contacto). La flecha de i apunta hacia arriba, '
        'contra la corriente que impone la fuente, por eso i(∞) = −2 A.',
    }


def senales_8_57():
    """Lazo 12 + 8 Ω, 1 H y 1/36 F: iL(0) = 2 A, vC(0) = 16 V, L·diL/dt(0) = vC − 20·iL; ix = −iL, vR = 8iL."""
    il = SegundoOrden(20 / 1.0, 1 / (1 / 36), 2.0, (16.0 - 20 * 2.0) / 1.0)
    return {'ix': il.lineal(-1.0), 'vR': il.lineal(8.0)}


def problema_8_57():
    """16 V y llave hasta a; 12 Ω y 1/36 F (ix) de a a 0; 8 Ω (vR) y 1 H de a a 0."""
    s = senales_8_57()
    return {
        'a) ecuación característica': _caracteristica(20.0, 36.0),
        **_amortiguamiento(s['ix']),
        **_transitorio('ix', 'A', s['ix']),
        **_transitorio('vR', 'V', s['vR']),
        'metodo': 'Antes, iL = 16/8 A y vC = 16 V; después, las dos ramas forman un RLC serie de 20 Ω.',
        'nota': 'La llave se abre en t = 0. ix baja por la rama del capacitor, así que es la corriente del lazo con '
        'signo cambiado.',
    }


def senales_8_58():
    """RLC paralelo 0.5 Ω, 0.25 H y 1 F: v(0) = 4 V, iL(0) = 0, C·dv/dt(0+) = −v/R."""
    return {'v': SegundoOrden(1 / (0.5 * 1), 1 / (0.25 * 1), 4.0, -4.0 / 0.5 / 1)}


def problema_8_58():
    """0.25 H, 0.5 Ω y 1 F (v) en paralelo; la llave pasa el capacitor de la rama de 4 V y 8 Ω al paralelo."""
    f = senales_8_58()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'Antes, v = 4 V (sin corriente en cd) e iL = 0; después, RLC paralelo sin fuente.',
    }


def senales_8_59():
    """Lazo 1/16 F, 4 H y 16 Ω: i(0) = 40/20 A sale del + del capacitor, v(0) = 0."""
    return {'v': SegundoOrden(16 / 4, 1 / (4 / 16), 0.0, -2.0 / (1 / 16))}


def problema_8_59():
    """40 V y 4 Ω hasta el contacto 1; el contacto 2, a 1/16 F (v); el común, 4 H y 16 Ω hasta la referencia."""
    f = senales_8_59()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'iL(0) = 40/20 A; después, RLC serie 16 Ω, 4 H y 1/16 F con C·dv/dt = −i.',
        'nota': 'El capacitor estaba desconectado y se toma descargado, v(0) = 0.',
    }


def senales_8_60():
    """Estados i1 e i2: di1/dt = va = 2(4 − i1 − i2); di2/dt = va − 3·i2; desde cero."""
    matriz = [[-2.0, -2.0], [-2.0, -5.0]]
    entrada = [8.0, 8.0]
    return {
        'i1': _estado(matriz, entrada, [0.0, 0.0], [1.0, 0.0]),
        'i2': _estado(matriz, entrada, [0.0, 0.0], [0.0, 1.0]),
    }


def problema_8_60():
    """4u(t) A, 2 Ω y 1 H (i1) en el nodo a; 3 Ω de a a b; 1 H (i2) de b a 0."""
    s = senales_8_60()
    return {
        **_amortiguamiento(s['i1']),
        **_transitorio('i1', 'A', s['i1']),
        **_transitorio('i2', 'A', s['i2']),
        'metodo': 'LCK en a y LTK en la malla de 3 Ω: s² + 7s + 6 = 0; al final, i1 toma los 4 A (corto directo).',
    }


def senales_8_61():
    """Las mismas respuestas del problema 8.5."""
    return senales_8_5()


def problema_8_61():
    """El circuito del problema 8.5: i en el 4 Ω y v en el 6 Ω para t > 0."""
    s = senales_8_61()
    return {
        **_amortiguamiento(s['i']),
        **_transitorio('i', 'A', s['i'], derivada=False),
        **_transitorio('v', 'V', s['v'], derivada=False),
        'metodo': 'C·dvC/dt = 4 − vC/4 − iL y L·diL/dt = vC − 6iL: s² + 7s + 10 = 0, raíces −2 y −5.',
    }


def senales_8_62():
    """RLC paralelo con Norton 10/3 A y 3 Ω, C = 1/18 F y L = 2 H, desde cero: vR = 10 − v."""
    v = SegundoOrden(1 / (3 / 18), 1 / (2 / 18), 0.0, 10 / 3 / (1 / 18))
    return {'vR': v.lineal(-1.0, 10.0)}


def problema_8_62():
    """10u(t) V y R = 3 Ω (vR) hasta el nodo a; C = 1/18 F y L = 2 H de a a 0."""
    f = senales_8_62()['vR']
    return {
        **_amortiguamiento(f),
        **_transitorio('vR', 'V', f),
        'metodo': 'RLC paralelo con la fuente y R como Norton; v(0+) = 0, C·dv/dt(0+) = 10/3 A; vR = 10 − v.',
    }


# --- Sección 8.8: circuitos de segundo orden con amplificadores operacionales ---


def problema_8_63():
    """Integrador inversor (R de vs a la entrada inversora, C de ahí a la salida) que alimenta a L (i) a tierra.

    Planteo: vo = −(1/RC)∫vs dt y vo = L·di/dt; se deriva una vez.
    """
    return {
        'ecuación': '$\\frac{d^2i}{dt^2} = -\\frac{v_s}{RLC}$',
        'metodo': 'Salida del integrador: dvo/dt = −vs/(RC); en el inductor, vo = L·di/dt.',
        'nota': 'Es una ecuación de segundo orden sin término en di/dt ni en i: la salida es la doble integral de vs.',
    }


def problema_8_64():
    """Filtro con seguidor: vs, 2 Ω hasta x; 1 Ω de x a y (entrada no inversora); 1 F de y a 0; 0.5 F de x a vo.

    Planteo: en y, (vx − vo)/1 = 1·dvo/dt; en x, (vs − vx)/2 = (vx − vo)/1 + 0.5·d(vx − vo)/dt.
    """
    return {
        'ecuación': _edo('v_o', 3.0, 1.0, 'v_s'),
        'metodo': 'LCK en x y en la entrada no inversora (vo = vy por el seguidor); se elimina vx.',
    }


def senales_8_65():
    """Ecuación vo'' = vo/(RC)² con vo(0+) = −v2(0+) = 0 y dvo/dt(0+) = v1(0+)/(RC)."""
    rc = 100e3 * 1e-6
    return {'vo': SegundoOrden(0.0, -1 / rc**2, 0.0, 2.0 / rc)}


def problema_8_65():
    """Dos integradores inversores en lazo: el primero integra vo (R y C, v1) y el segundo, su salida (R y C, v2)."""
    f = senales_8_65()['vo']
    return {
        'ecuación': '$\\frac{d^2v_o}{dt^2} - \\frac{v_o}{R^2C^2} = 0$',
        'ecuación numérica': _edo('v_o', 0.0, f.a0, '0'),
        **_amortiguamiento(f),
        **_transitorio('vo', 'V', f, final=False),
        'metodo': 'Cada integrador da dvsalida/dt = −ventrada/(RC); la salida 1 vale −v1 y vo = −v2.',
        'nota': 'Dos inversiones en el lazo dan realimentación positiva: la respuesta crece sin límite (en un '
        'amplificador real, hasta saturarse).',
    }


def problema_8_66():
    """Filtro con seguidor: vs, 60 kΩ hasta x; 60 kΩ de x a la entrada no inversora; 20 pF de ahí a 0; 10 pF de x a vo.

    Planteo: R²C1C2·vo'' + 2RC2·vo' + vo = vs, con C1 = 10 pF (a la salida) y C2 = 20 pF (a tierra).
    """
    r, c1, c2 = 60e3, 10e-12, 20e-12
    a1, a0 = 2 / (r * c1), 1 / (r**2 * c1 * c2)
    return {
        'ecuación': _edo('v_o', a1, a0, f'{_numero(a0)}v_s'),
        'α [Np/s]': a1 / 2,
        'ω0 [rad/s]': math.sqrt(a0),
        'caso': _tipo(a1 / 2, math.sqrt(a0)),
        'metodo': 'LCK en x y en la entrada no inversora, con vo igual a esa entrada; se elimina vx.',
    }


def senales_8_67():
    """Ecuación vo'' + 2vo' + vo = −dven/dt, capacitores descargados: vo(0+) = 0, dvo/dt(0+) = −1 V/s (RC = 1 s)."""
    return {'vo': SegundoOrden(2.0, 1.0, 0.0, -1.0)}


def problema_8_67():
    """Entrada ven por R1 al nodo a; C2 de a a la entrada inversora; R2 de ahí a vo; C1 de a a vo; + a tierra."""
    f = senales_8_67()['vo']
    return {
        'ecuación': '$\\frac{d^2v_o}{dt^2} + 2\\frac{dv_o}{dt} + v_o = -\\frac{dv_{en}}{dt}$',
        **_amortiguamiento(f),
        **_transitorio('vo', 'V', f),
        'metodo': "vo = −R2C2·dva/dt; LCK en a: va'' + 2va' + va = ven (RC = 1 s); para el escalón, vo = −dva/dt.",
        'nota': 'Se toman los capacitores descargados en t = 0. Con R1C1 = R1C2 = R2C2 = 1 s la respuesta es '
        'críticamente amortiguada.',
    }


# --- Sección 8.9: análisis de circuitos RLC con PSpice (aquí, ngspice) ---


def senales_8_68():
    """RLC serie 2 Ω, 1 H y 1 F con escalón de 1 V, desde cero."""
    return {'v': SegundoOrden(2 / 1, 1 / (1 * 1), 0.0, 0.0, 1.0)}


def problema_8_68():
    """Escalón unitario, 2 Ω, 1 H y 1 F (v) en serie."""
    f = senales_8_68()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'v(6 s) [V]': float(f(6.0)),
        'metodo': 'RLC serie desde cero; comprobado con ngspice (problema-8-68.cir).',
    }


def senales_8_69():
    """RLC paralelo sin fuente 1 Ω, 10 H y 2.5 F: i(0) = 2 A, L·di/dt(0) = v(0) = 30 V."""
    return {'i': SegundoOrden(1 / (1 * 2.5), 1 / (10 * 2.5), 2.0, 30.0 / 10)}


def problema_8_69():
    """1 Ω, 10 H (i) y 2.5 F (v) en paralelo, con v(0) = 30 V e i(0) = 2 A."""
    f = senales_8_69()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'A', f),
        'i(20 s) [A]': float(f(20.0)),
        'metodo': 'RLC paralelo sin fuente, di/dt(0) = v(0)/L; comprobado con ngspice (problema-8-69.cir).',
    }


def senales_8_70():
    """Estados i y v: L·di/dt = 24 − 6i − v; C·dv/dt = i − v/3; desde cero."""
    matriz = [[-6 / 2, -1 / 2], [1 / 0.4, -1 / 3 / 0.4]]
    return {'v': _estado(matriz, [24 / 2, 0.0], [0.0, 0.0], [0.0, 1.0])}


def problema_8_70():
    """24 V, 6 Ω y 2 H hasta a; 3 Ω y 0.4 F (v) de a a 0; todo descargado en t = 0."""
    f = senales_8_70()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'LTK en la rama RL y LCK en a: s² + 3.833s + 3.75 = 0; comprobado con ngspice (problema-8-70.cir).',
    }


def senales_8_71():
    """Estados vC (de a a b) e iL (de b a la fuente de 39 V), desde cero.

    Nodo a con vb: 13 = (vC + vb)/6 + vb/20 + iL, así vb = (60/13)(13 − vC/6 − iL); C·dvC/dt = vb/20 + iL;
    L·diL/dt = vb − 6iL − 39.
    """
    k = 60 / 13
    matriz = [[-k / 120 / 0.4, (1 - k / 20) / 0.4], [-k / 6, -(k + 6)]]
    entrada = [3 / 0.4, 60 - 39.0]
    return {'v': _estado(matriz, entrada, [0.0, 0.0], [-k / 6, -k], 60.0)}


def problema_8_71():
    """13u(t) A y 6 Ω en a; 0.4 F de a a b; 20 Ω (v) de b a 0; 1 H y 6 Ω de b a 39u(t) V."""
    f = senales_8_71()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'Estados vC e iL con vb eliminado por la LCK; v salta en 0+ porque las fuentes entran bruscamente; '
        'comprobado con ngspice (problema-8-71.cir).',
    }


def senales_8_72():
    """Estados v (capacitor) e iL: C·dv/dt = −v/2000 − iL; L·diL/dt = v − 1000·iL; v(0) = 10 V; i = v/2000."""
    matriz = [[-1 / 2e3 / 100e-6, -1 / 100e-6], [1 / 0.1, -1e3 / 0.1]]
    return {'i': _estado(matriz, [0.0, 0.0], [10.0, 0.0], [1 / 2e3, 0.0])}


def problema_8_72():
    """10 V y 4 kΩ en el contacto 1; el común es el capacitor de 100 µF; el 2 lleva a 2 kΩ (i) y 1 kΩ + 100 mH."""
    f = senales_8_72()['i']
    return {
        **_amortiguamiento(f),
        **_transitorio('i', 'mA', f, 1e3),
        'i(0.2 s) [mA]': float(f(0.2)) * 1e3,
        'metodo': 'Antes, el capacitor se carga a 10 V; después, alimenta 2 kΩ y la rama RL; comprobado con ngspice '
        '(problema-8-72.cir).',
    }


def senales_8_73():
    """La respuesta vo del problema 8.25."""
    return {'vo': senales_8_25()['vo']}


def problema_8_73():
    """El circuito del problema 8.25, simulado para 0 < t < 4 s."""
    f = senales_8_73()['vo']
    return {
        'vo(t) [V]': _formula(f),
        'vo en t = 1, 2, 3, 4 s [V]': [float(f(t)) for t in (1.0, 2.0, 3.0, 4.0)],
        'metodo': 'La misma respuesta del 8.25; ngspice la reproduce (problema-8-73.cir).',
    }


# --- Sección 8.10: dualidad ---

# Cada circuito original se describe por mallas, con el sentido horario: (tipo, valor, malla a, malla b), donde la
# malla '0' es el exterior. Una fuente de tensión ('V') va con la malla que la recorre de − a + en primer lugar;
# una fuente de corriente ('I'), con la malla cuyo sentido horario coincide con la flecha.

MALLAS_8_74 = [
    ('V', 9.0, '1', '0'),
    ('R', 2.0, '1', '0'),
    ('R', 6.0, '1', '2'),
    ('R', 4.0, '2', '0'),
    ('R', 1.0, '2', '3'),
    ('I', -3.0, '3', '0'),
]
MALLAS_8_75 = [
    ('V', 12.0, '1', '0'),
    ('R', 10.0, '1', '3'),
    ('C', 0.5, '1', '2'),
    ('R', 4.0, '2', '0'),
    ('L', 2.0, '2', '3'),
    ('V', 24.0, '0', '3'),
]
MALLAS_8_76 = [
    ('R', 10.0, '1', '0'),
    ('R', 20.0, '1', '2'),
    ('R', 30.0, '2', '0'),
    ('V', 60.0, '1', '3'),
    ('V', 120.0, '4', '2'),
    ('L', 4.0, '3', '0'),
    ('C', 1.0, '3', '4'),
    ('I', -2.0, '4', '0'),
]
MALLAS_8_77 = [
    ('C', 1.0, '1', '0'),
    ('L', 0.25, '1', '2'),
    ('R', 1.0, '2', '3'),
    ('R', 2.0, '3', '4'),
    ('R', 3.0, '3', '0'),
    ('V', 12.0, '0', '3'),
    ('I', 5.0, '4', '0'),
]
UNIDADES = {'R': 'Ω', 'L': 'H', 'C': 'F', 'V': 'V', 'I': 'A'}


def dual(mallas):
    """El circuito dual: un nodo por malla (el exterior es la referencia 0) y cada elemento por su dual.

    R → 1/R, L → C y C → L con el mismo número; una fuente de tensión que sube en la malla a pasa a ser una fuente
    de corriente que entra en el nodo a: ('I', valor, desde, hacia); una fuente de corriente en el sentido de la
    malla a pasa a ser una fuente de tensión con + en el nodo a: ('V', valor, mas, menos).
    """
    pares = {'R': 'R', 'L': 'C', 'C': 'L', 'V': 'I', 'I': 'V'}
    resultado = []
    for tipo, valor, a, b in mallas:
        if tipo == 'R':
            resultado.append(('R', 1.0 / valor, a, b))
        elif tipo == 'V':
            resultado.append(('I', valor, b, a))
        else:
            resultado.append((pares[tipo], valor, a, b))
    return resultado


def _describir(elementos):
    """Texto con los elementos de un circuito dado por nodos."""
    partes = []
    for tipo, valor, a, b in elementos:
        cantidad = f'{_numero(valor).replace("-", "−")} {UNIDADES[tipo]}'
        if tipo == 'I':
            partes.append(f'{cantidad} del nodo {a} al {b}')
        elif tipo == 'V':
            partes.append(f'{cantidad} con + en {a} y − en {b}')
        else:
            partes.append(f'{cantidad} entre {a} y {b}')
    return ', '.join(partes)


def problema_8_74():
    """Circuito resistivo de tres mallas (9 V, 2, 6, 4 y 1 Ω, 3 A) y su dual dibujado aparte.

    Planteo: un nodo del dual por malla; se comprueba que las ecuaciones de nodos del dual son las de mallas del
    original, y se resuelven.
    """
    elementos = dual(MALLAS_8_74)
    g = np.array([[2 + 6, -6], [-6, 6 + 4 + 1]])
    v1, v2 = np.linalg.solve(g, [9.0, -3.0])
    return {
        'dual': _describir(elementos),
        'v1 = i1 [V o A]': float(v1),
        'v2 = i2 [V o A]': float(v2),
        'v3 = i3 [V o A]': -3.0,
        'metodo': 'Nodos del dual = mallas del original; 8v1 − 6v2 = 9 y −6v1 + 11v2 − v3 = 0 con v3 = −3.',
        'nota': 'El enunciado no formula una pregunta: se comprueba que el circuito redibujado es el dual del '
        'original y se resuelve. La fuente de 3 A va contra el sentido horario de su malla, de ahí la fuente dual '
        'de 3 V con + en la referencia.',
    }


def problema_8_75():
    """Circuito de tres mallas: 12 V, 10 Ω y 0.5 F arriba a la izquierda; 4 Ω y 2 H abajo; 24 V a la derecha."""
    return {
        'dual': _describir(dual(MALLAS_8_75)),
        'metodo': 'Un nodo por malla (1 arriba a la izquierda, 2 abajo a la izquierda, 3 a la derecha) y uno de '
        'referencia por el exterior; cada elemento se reemplaza por su dual.',
        'nota': 'Las ecuaciones de nodos del dual coinciden con las de mallas del original (sentido horario).',
    }


def problema_8_76():
    """Cuatro mallas: 10, 20 y 30 Ω arriba; 60 V y 120 V en el travesaño; 4 H, 1 F y 2 A abajo."""
    return {
        'dual': _describir(dual(MALLAS_8_76)),
        'metodo': 'Un nodo por malla (1 y 2 arriba, 3 y 4 abajo, de izquierda a derecha) y la referencia por el '
        'exterior; cada elemento se reemplaza por su dual.',
        'nota': 'La fuente de 2 A va contra el sentido horario de la malla 4: la fuente dual de 2 V tiene el + en la '
        'referencia.',
    }


def problema_8_77():
    """1 F, 0.25 H y 1 Ω en paralelo; 5 A en paralelo con 2 Ω; 3 Ω y 12 V que cierran el circuito."""
    return {
        'dual': _describir(dual(MALLAS_8_77)),
        'metodo': 'Mallas: 1 entre 1 F y 0.25 H, 2 entre 0.25 H y 1 Ω, 3 la central (1, 2 y 3 Ω, 12 V) y 4 entre '
        '5 A y 2 Ω; la referencia es el exterior.',
        'nota': 'Los cruces rectos de la vertical del inductor con los cables del recuadro son uniones, así que 1 F, '
        '0.25 H y 1 Ω quedan en paralelo entre el nodo de la izquierda y la referencia.',
    }


# --- Sección 8.11: aplicaciones ---


def senales_8_78():
    """RLC paralelo: C = 1/30 F cargado a 12 V, L = 60 mH sin corriente, R = 3 Ω."""
    c, ind, r = 1 / 30, 60e-3, 3.0
    return {'v': SegundoOrden(1 / (r * c), 1 / (ind * c), 12.0, -12.0 / r / c)}


def problema_8_78():
    """12 V carga el capacitor C en A; en t = 0 la llave lo pasa a B, en paralelo con L y R (el disparador)."""
    f = senales_8_78()['v']
    derivada = f.derivada()
    p, q = derivada.coef[0], derivada.coef[1]
    t_pico = (math.atan2(-p, q) % math.pi) / f.omega_d
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        't primer pico [s]': t_pico,
        'v en el pico [V]': float(f(t_pico)),
        'metodo': 'RLC paralelo subamortiguado; el primer pico es el primer cero de dv/dt después de t = 0.',
        'nota': 'La tensión parte de su máximo (12 V) y el primer pico después de la maniobra es el negativo.',
    }


def problema_8_79():
    """Carga de 250 mH en paralelo con 12 Ω; se agrega un capacitor en paralelo para amortiguamiento crítico.

    Planteo: 1/(2RC) = 1/√(LC) da C = L/(4R²).
    """
    return {
        'C [µF]': 0.25 / (4 * 12.0**2) * 1e6,
        'metodo': 'α = ω0 en el RLC paralelo: C = L/(4R²).',
        'nota': 'La frecuencia de 60 Hz no interviene en la condición de amortiguamiento crítico.',
    }


# --- Problemas de mayor extensión ---


def problema_8_80():
    """RLC serie sobreamortiguado con constantes de tiempo de 0.1 ms y 0.5 ms y R = 50 kΩ.

    Planteo: las raíces son −1/τ; su suma es −R/L y su producto 1/(LC).
    """
    s1, s2 = -1 / 0.1e-3, -1 / 0.5e-3
    inductancia = 50e3 / -(s1 + s2)
    return {
        'L [H]': inductancia,
        'C [nF]': 1 / (s1 * s2 * inductancia) * 1e9,
        'metodo': 'R/L = −(s1 + s2) y 1/(LC) = s1·s2 con s = −1/τ.',
    }


def problema_8_81():
    """RLC paralelo subamortiguado con R = 200 Ω, fd = 4 kHz y envolvente con τ = 0.25 s.

    Planteo: α = 1/τ = 1/(2RC) da C; ω0² = ωd² + α² = 1/(LC) da L.
    """
    alfa, omega_d = 1 / 0.25, 2 * math.pi * 4e3
    capacitancia = 1 / (2 * 200.0 * alfa)
    return {
        'C [µF]': capacitancia * 1e6,
        'L [µH]': 1 / ((omega_d**2 + alfa**2) * capacitancia) * 1e6,
        'metodo': 'La envolvente e^(−αt) da α; ωd y α dan ω0.',
    }


def senales_8_82():
    """Estados v1 (C1) y v (C2): C1·dv1/dt = −(v1 − v)/R1; C2·dv/dt = (v1 − v)/R1 − v/R2; v1(0) = 60 V, v(0) = 0."""
    c1, c2, r1, r2 = 0.5e-6, 5e-6, 5e6, 2.5e6
    matriz = [[-1 / (r1 * c1), 1 / (r1 * c1)], [1 / (r1 * c2), -(1 / r1 + 1 / r2) / c2]]
    return {'v': _estado(matriz, [0.0, 0.0], [60.0, 0.0], [0.0, 1.0])}


def problema_8_82():
    """C1 cargado a v0 y una llave que lo une por R1 al nodo v, con R2 y C2 a la referencia."""
    f = senales_8_82()['v']
    return {
        **_amortiguamiento(f),
        **_transitorio('v', 'V', f),
        'metodo': 'Dos capacitores y dos resistores: s² + 0.52s + 0.032 = 0, sobreamortiguado; v sube y vuelve a 0.',
        'nota': 'v0 = 60u(t) V se interpreta como C1 cargado a 60 V cuando la llave se cierra en t = 0 (la flecha '
        'gira hacia el contacto); C2 parte descargado.',
    }


def problema_8_83():
    """vs, R y L (i) hasta el nodo v; C y el diodo túnel (iD = f(v)) del nodo a la referencia.

    Planteo: L·di/dt + R·i + v = vs e i = C·dv/dt + iD; se elimina i.
    """
    return {
        'ecuación': '$LC\\frac{d^2v}{dt^2} + RC\\frac{dv}{dt} + L\\frac{di_D}{dt} + Ri_D + v = v_s$',
        'con iD = f(v)': "$LC\\frac{d^2v}{dt^2} + \\left(RC + Lf'(v)\\right)\\frac{dv}{dt} + Rf(v) + v = v_s$",
        'metodo': 'LTK en el lazo de la fuente y LCK en el nodo v; di/dt = C·d²v/dt² + diD/dt.',
    }

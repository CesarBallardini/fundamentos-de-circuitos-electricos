"""Problema 8.65 (Alexander y Sadiku, 3.ª ed., sección 8.8): dos integradores en lazo.

Dos integradores inversores en lazo, con R = 100 kΩ y C = 1 µF: el primero integra vo (su salida es −v1, con v1 la
tensión de su capacitor) y el segundo integra la salida del primero (vo = −v2). En t = 0, v1 = 2 V y v2 = 0.

Cada integrador da dvsalida/dt = −ventrada/(RC); juntos, vo'' − vo/(RC)² = 0. Las dos inversiones dan
realimentación positiva: una raíz es positiva y la respuesta crece sin límite. vo(0+) = −v2(0+) = 0 y
dvo/dt(0+) = v1(0+)/(RC).
"""

import math
import sys


def numero(x):
    """Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def suma(terminos, tolerancia=1e-9):
    """Suma KaTeX de términos (coeficiente, factor); el coeficiente 1 se omite delante de un factor.

    Se omiten los términos menores que tolerancia·(el mayor); con tolerancia 0, sólo los nulos.
    """
    mayor = max((abs(c) for c, _ in terminos), default=0.0)
    texto = ''
    for coeficiente, factor in terminos:
        if abs(coeficiente) <= tolerancia * mayor or coeficiente == 0:
            continue
        modulo = numero(abs(coeficiente))
        cuerpo = modulo if not factor else ('' if modulo == '1' else modulo) + factor
        if not texto:
            texto = f'-{cuerpo}' if coeficiente < 0 else cuerpo
        else:
            texto += f' {"-" if coeficiente < 0 else "+"} {cuerpo}'
    return texto or '0'


def producto(s):
    """El producto s·t en KaTeX: «-2t», «-t», «10t», «-0.2639t»."""
    modulo = numero(abs(s))
    return f'{"-" if s < 0 else ""}{"" if modulo == "1" else modulo}t'


class SegundoOrden:
    """Respuesta x(t) = final + natural, con la natural de s² + a1·s + a0 = 0, para t > 0.

    Las constantes resultan de x(0+) = inicial y dx/dt(0+) = derivada. Tres formas, según α = a1/2 y ω0 = √a0:
    A·e^(s1·t) + B·e^(s2·t) (raíces reales), (A + Bt)e^(−αt) (raíz doble) y e^(−αt)(A cos ωd·t + B sen ωd·t).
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
                    natural.append((c, f'e^{{{producto(s)}}}'))
        elif self.forma == 'critica':
            exponencial = f'e^{{{producto(-self.alfa)}}}'
            if abs(b) <= 1e-9 * abs(a):
                natural.append((a, exponencial))
            elif abs(a) <= 1e-9 * abs(b):
                natural.append((b, 't' + exponencial))
            else:
                signo = -1.0 if a < 0 and b < 0 else 1.0
                natural.append((signo, f'({suma([(signo * a, ""), (signo * b, "t")])}){exponencial}'))
        else:
            exponencial = '' if self.alfa == 0 else f'e^{{{producto(-self.alfa)}}}'
            argumento = producto(self.omega_d)
            coseno, seno = f'\\cos({argumento})', f'\\sin({argumento})'
            if not exponencial:
                natural += [(a, coseno), (b, seno)]
            elif abs(b) <= 1e-9 * abs(a):
                natural.append((a, exponencial + coseno))
            elif abs(a) <= 1e-9 * abs(b):
                natural.append((b, exponencial + seno))
            else:
                signo = -1.0 if a < 0 and b < 0 else 1.0
                natural.append((signo, f'{exponencial}({suma([(signo * a, coseno), (signo * b, seno)])})'))
        return suma([(constante, ''), *natural])


def formula(f, escala=1.0):
    """La expresión KaTeX de una respuesta, entre signos de dólar."""
    return f'${f.latex(escala)}$'


def amortiguamiento(f):
    """α, ω0 (y ωd si es subamortiguado) y el tipo de respuesta; con a0 < 0, las raíces."""
    if f.a0 < 0:
        return {'raíces [1/s]': list(f.raices), 'caso': f.caso}
    resultado = {'α [Np/s]': f.alfa, 'ω0 [rad/s]': f.omega0}
    if f.forma == 'compleja' and f.alfa != 0:
        resultado['ωd [rad/s]'] = f.omega_d
    resultado['caso'] = f.caso
    return resultado


def transitorio(nombre, unidad, f, escala=1.0, derivada=True):
    """Valor inicial, derivada inicial y la expresión de una respuesta, con la unidad en la clave.

    No hay valor final: una raíz es positiva y la respuesta crece sin límite.
    """
    resultado = {f'{nombre}(0+) [{unidad}]': f.inicial * escala}
    if derivada:
        resultado[f'd{nombre}/dt(0+) [{unidad}/s]'] = f.derivada0 * escala
    resultado[f'{nombre}(t) [{unidad}]'] = formula(f, escala)
    return resultado


def edo(variable, a1, a0, derecha):
    """Ecuación diferencial d²x/dt² + a1·dx/dt + a0·x = derecha, en KaTeX y entre signos de dólar."""
    terminos = [(1.0, f'\\frac{{d^2{variable}}}{{dt^2}}'), (a1, f'\\frac{{d{variable}}}{{dt}}'), (a0, variable)]
    return f'${suma(terminos, tolerancia=0.0)} = {derecha}$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C = 100e3, 1e-6  # Ω, F
    rc = R * C  # s
    v1_0 = 2.0  # V
    vo = SegundoOrden(0.0, -1 / rc**2, 0.0, v1_0 / rc)
    return {
        'ecuación': '$\\frac{d^2v_o}{dt^2} - \\frac{v_o}{R^2C^2} = 0$',
        'ecuación numérica': edo('v_o', 0.0, vo.a0, '0'),
        **amortiguamiento(vo),
        **transitorio('vo', 'V', vo),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con sus valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        elif isinstance(valor, list):
            texto = ', '.join(f'{x:.6g}' for x in valor)
        else:
            texto = f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

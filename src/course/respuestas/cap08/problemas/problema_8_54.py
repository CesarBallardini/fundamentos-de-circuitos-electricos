"""Problema 8.54 (Alexander y Sadiku, 3.ª ed., sección 8.7): llave de dos vías entre dos resistores.

9 A y 40 Ω en el contacto A; 20 Ω en el contacto B; el polo común c lleva a 10 mF (tensión v) a la referencia y a
50 Ω + 20 mH (corriente i, hacia abajo) a la referencia. En t = 0 la llave pasa de A a B.

Antes, en cd, los 9 A se reparten entre 40 Ω y 50 Ω: v = 9·(40 ∥ 50) = 200 V e i = 200/50 = 4 A. Después, sin
fuente: C·dv/dt = −v/20 − i y L·di/dt = v − 50i.
"""

import math
import sys

import numpy as np


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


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
    """Valor inicial, derivada inicial, valor final y la expresión de una respuesta, con la unidad en la clave."""
    resultado = {f'{nombre}(0+) [{unidad}]': f.inicial * escala}
    if derivada:
        resultado[f'd{nombre}/dt(0+) [{unidad}/s]'] = f.derivada0 * escala
    resultado[f'{nombre}(∞) [{unidad}]'] = f.final * escala
    resultado[f'{nombre}(t) [{unidad}]'] = formula(f, escala)
    return resultado


def estado(matriz, entrada, x0, salida, directa=0.0):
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


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C, L = 10e-3, 20e-3  # F, H
    v0 = 9 * par(40.0, 50.0)  # V
    x0 = [v0, v0 / 50]  # V, A
    # Estados x = (v, i).
    matriz = [[-1 / 20 / C, -1 / C], [1 / L, -50 / L]]
    v = estado(matriz, [0.0, 0.0], x0, [1.0, 0.0])
    i = estado(matriz, [0.0, 0.0], x0, [0.0, 1.0])
    return {**amortiguamiento(v), **transitorio('i', 'A', i), **transitorio('v', 'V', v)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

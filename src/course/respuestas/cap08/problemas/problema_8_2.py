"""Problema 8.2 (Alexander y Sadiku, 3.ª ed., sección 8.2): tres corrientes con una llave que conecta 60 kΩ.

80 V y 25 kΩ llegan al nodo b; de b a la referencia, 60 kΩ en serie con una llave que se cierra en t = 0; de b, 20 kΩ
hasta el nodo c, y de c a la referencia, 1 µF y 2 mH en paralelo. iR es la corriente del 25 kΩ, iL la del inductor
e iC la del capacitor, las dos hacia abajo.

Antes, con la llave abierta y en cd, el inductor pone c en la referencia: vC = 0 e iL = 80/(25k + 20k). Después,
con estados vC e iL, el nodo b se elimina con la LCK: (80 − vb)/25k = vb/60k + (vb − vC)/20k da vb = vb0 + kb·vC;
entonces C·dvC/dt = (vb − vC)/20k − iL y L·diL/dt = vC. Cada corriente es una combinación lineal de los estados.
"""

import math
import sys

import numpy as np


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
    C, L = 1e-6, 2e-3  # F, H
    g = 1 / 25e3 + 1 / 60e3 + 1 / 20e3  # S: suma de las conductancias del nodo b
    kb = 1 / 20e3 / g  # vb = vb0 + kb·vC
    vb0 = 80 / 25e3 / g
    # Estados x = (vC, iL): dx/dt = matriz·x + entrada.
    matriz = [[(kb - 1) / 20e3 / C, -1 / C], [1 / L, 0.0]]
    entrada = [vb0 / 20e3 / C, 0.0]
    x0 = [0.0, 80 / 45e3]  # V, A: antes de cerrar, el inductor es un corto
    iR = estado(matriz, entrada, x0, [-kb / 25e3, 0.0], (80 - vb0) / 25e3)  # (80 − vb)/25k
    iL = estado(matriz, entrada, x0, [0.0, 1.0])
    iC = estado(matriz, entrada, x0, [(kb - 1) / 20e3, -1.0], vb0 / 20e3)  # (vb − vC)/20k − iL
    return {
        **amortiguamiento(iL),
        **transitorio('iR', 'mA', iR, 1e3),
        **transitorio('iL', 'mA', iL, 1e3),
        **transitorio('iC', 'mA', iC, 1e3),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

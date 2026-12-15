"""Problema 14.57 (Alexander y Sadiku, 3.ª ed., sección 14.7): dos escaleras que son el mismo pasabanda.

a) Escalera RC: 1 Ω en serie, 1 F a tierra (nodo a), 1 F en serie y 1 Ω de salida (nodo b). En b,
s(Va − Vb) = Vb; en a, Vi − Va = sVa + s(Va − Vb).
b) Escalera RL: 1 H en serie, 1 Ω a tierra (nodo a), 1 Ω en serie y 1 H de salida (nodo b). En b,
Va − Vb = Vb/s; en a, (Vi − Va)/s = Va + (Va − Vb).
Multiplicando por s la primera y la segunda ecuación de b), las dos dan Va = Vb(s + 1)/s y
Vi = Va(2s + 1) − sVb, así que H = s/((s + 1)(2s + 1) − s²) = s/(s² + 3s + 1), un pasabanda de segundo orden:
con H = ks/(s² + as + b), ω0 = √b, B = a y el máximo, en ω0, es k/a.
"""

import math
import sys

import numpy as np


def numero(x):
    r"""Número con 4 cifras significativas, en KaTeX (1.5e+08 se escribe 1.5\times 10^{8})."""
    if abs(x) < 1e-12:
        return '0'
    mantisa, _, exponente = f'{x:.4g}'.partition('e')
    return rf'{mantisa}\times 10^{{{int(exponente)}}}' if exponente else mantisa


def polinomio(c):
    """El polinomio en s de coeficientes c (del de mayor grado al independiente), en KaTeX."""
    partes = []
    for i, x in enumerate(c):
        k = len(c) - 1 - i  # grado del término
        if x == 0:
            continue
        potencia = '' if k == 0 else 's' if k == 1 else f's^{{{k}}}'
        modulo = '' if abs(x) == 1 and k > 0 else numero(abs(x))
        separador = ' ' if modulo.endswith('}') and potencia else ''
        signo = ('-' if x < 0 else '') if not partes else ('- ' if x < 0 else '+ ')
        partes.append(f'{signo}{modulo}{separador}{potencia}')
    return ' '.join(partes) if partes else '0'


def fraccion(num, den):
    """num/den en KaTeX, con el denominador mónico y los coeficientes redondeados a 12 cifras."""
    num, den = ([float(f'{x / den[0]:.12g}') for x in p] for p in (num, den))
    signo = '-' if all(x <= 0 for x in num) else ''
    if signo:
        num = [-x for x in num]
    return rf'${signo}\frac{{{polinomio(num)}}}{{{polinomio(den)}}}$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Las dos escaleras: Vi = Vb·[(s + 1)(2s + 1) − s²]/s
    num = np.array([1.0, 0.0])
    den = np.polysub(np.polymul([1.0, 1.0], [2.0, 1.0]), [1.0, 0.0, 0.0])
    omega0, B = math.sqrt(den[2] / den[0]), den[1] / den[0]
    resultado = {}
    for parte in 'ab':
        resultado |= {f'{parte}) H(s)': fraccion(num, den), f'{parte}) ω0 [rad/s]': omega0, f'{parte}) B [rad/s]': B}
    resultado['H máximo'] = num[0] / den[1]
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 14.3 (Alexander y Sadiku, 3.ª ed., sección 14.2): escalera RC de dos nodos.

La fuente Vi alimenta 2 Ω hasta el nodo a; de a salen 0.1 F a tierra y 0.2 F hasta el nodo b; de b, 5 Ω a tierra
(la salida). Nodal en s: en b, 0.2s(Vb − Va) + Vb/5 = 0, así que Va = Vb(s + 1)/s; en a,
(Va − Vi)/2 + 0.1sVa + 0.2s(Va − Vb) = 0. Reemplazando, Vb[(s + 1)(0.3s + 0.5) − 0.2s²] = 0.5sVi, y
H = 0.5s/(0.1s² + 0.8s + 0.5) = 5s/(s² + 8s + 5).
"""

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
    # Vb·[(s + 1)(0.3s + 0.5) − 0.2s²] = 0.5s·Vi (coeficientes del de mayor grado al independiente)
    num = np.array([0.5, 0.0])
    den = np.polysub(np.polymul([1.0, 1.0], [0.3, 0.5]), [0.2, 0.0, 0.0])

    return {
        'H(s)': fraccion(num, den),
        'H(0)': num[-1] / den[-1],
        'H(∞)': num[0] / den[0] if len(num) == len(den) else 0.0,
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

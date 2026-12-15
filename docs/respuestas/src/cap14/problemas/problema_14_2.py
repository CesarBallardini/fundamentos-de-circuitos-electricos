"""Problema 14.2 (Alexander y Sadiku, 3.ª ed., sección 14.2): divisor RC con la salida en una resistencia.

La fuente Vi alimenta en serie 10 Ω, 2 Ω y un capacitor de 1/8 F, que cierra a tierra; la salida es la tensión
del resistor de 2 Ω solo, como marcan sus signos (la figura rotula la fuente Vo: se toma como la entrada). Con
I = Vi/(12 + 8/s), Vo = 2I y H = 2/(12 + 8/s) = 2s/(12s + 8). Los coeficientes van del de mayor grado al
independiente; H se escribe con el denominador mónico.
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
    R1, R2, C = 10.0, 2.0, 1 / 8
    # H = R2/(R1 + R2 + 1/sC); multiplicando por sC: R2·sC/((R1 + R2)·sC + 1)
    num = np.array([R2 * C, 0.0])
    den = np.array([(R1 + R2) * C, 1.0])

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

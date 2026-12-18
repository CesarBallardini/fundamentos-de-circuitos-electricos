"""Problema 16.34 (Alexander y Sadiku, 3.ª ed., sección 16.4): función de transferencia de un filtro RLC.

La fuente llega al nodo o por 2 Ω y 1 H en serie; de o bajan 4 Ω y 0.1 F. Divisor de tensión con
Zp = 4 ∥ 10/s = 4/(1 + 0.4s):

    H = Zp/(2 + s + Zp) = 4/[(2 + s)(1 + 0.4s) + 4] = 10/(s² + 4.5s + 15)
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(s)': r'$\frac{10}{s^{2} + 4.5s + 15}$',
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

"""Problema 16.38 (Alexander y Sadiku, 3.ª ed., sección 16.4): cuatro funciones de transferencia de una escalera RLC.

La fuente vs llega por 1 Ω (corriente is) al nodo a, con 1 F a tierra; un inductor de 1 H lleva al nodo b, del que
bajan 1 F y 1 Ω (corriente io, tensión vo). Reduciendo la escalera desde la salida:

    Vo/Va = 1/(s² + s + 1),   Ya = s + (s + 1)/(s² + s + 1),   Va = Vs/(1 + Ya),   Is = Ya·Va

    H1 = Vo/Vs = 1/(s³ + 2s² + 3s + 2)          H2 = Vo/Is = 1/(s³ + s² + 2s + 1)

Como io = vo/1 Ω, H3 = Io/Is es H2 en valor (adimensional) y H4 = Io/Vs es H1 (en siemens).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) H1(s)': r'$\frac{1}{(s + 1)(s^{2} + s + 2)}$',
        'b) H2(s) [Ω]': r'$\frac{1}{(s + 0.5698)(s^{2} + 0.4302s + 1.755)}$',
        'c) H3(s)': r'$\frac{1}{(s + 0.5698)(s^{2} + 0.4302s + 1.755)}$',
        'd) H4(s) [S]': r'$\frac{1}{(s + 1)(s^{2} + s + 2)}$',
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

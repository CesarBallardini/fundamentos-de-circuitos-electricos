"""Problema 18.12 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): senoides amortiguadas.

a) e^(−3t) sen 10t u(t); b) e^(−4t) cos 10t u(t).

Planteo: Corrimiento en frecuencia: sen ω0t u(t) y cos ω0t u(t) amortiguadas por e^(−at) se transforman en ω0/((a +
jω)² + ω0²) y (a + jω)/((a + jω)² + ω0²).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F1(ω)': r'$\dfrac{10}{(3 + j\omega)^{2} + 100}$',
        'b) F2(ω)': r'$\dfrac{4 + j\omega}{(4 + j\omega)^{2} + 100}$',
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

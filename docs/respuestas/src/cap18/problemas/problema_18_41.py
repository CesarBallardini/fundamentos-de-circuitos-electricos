"""Problema 18.41 (Alexander y Sadiku, 3.ª ed., sección 18.4): tensión de nodo con un impulso de corriente.

Fuente e^(−2t)u(t) V con 2 Ω en serie hacia un nodo con 1 F, 0.5 H y una fuente 2δ(t) A a tierra.

Planteo: Nodo: (V − Vs)/2 + jωV + V/(j0.5ω) = 2, con Vs = 1/(2 + jω) y la fuente de impulso, 2.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'V(ω)': r'$\dfrac{j\omega(9 + j4\omega)}{(2 + j\omega)(4 - 2\omega^{2} + j\omega)}$',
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

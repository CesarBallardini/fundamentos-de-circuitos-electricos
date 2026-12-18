"""Problema 18.46 (Alexander y Sadiku, 3.ª ed., sección 18.4): corriente de un inductor con dos fuentes.

e^(−t)u(t) V con 2 Ω en serie hacia un nodo; de él a tierra, 1/4 F en serie con una fuente 3δ(t) V, y 2 H.

Planteo: Nodo: (V − 1/(1 + jω))/2 + (jω/4)(V − 3) + V/(j2ω) = 0; Io = V/(j2ω).

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Io(ω)': r'$\dfrac{1 - 1.5\omega^{2} + j1.5\omega}{(1 + j\omega)(2 - \omega^{2} + j2\omega)}$',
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

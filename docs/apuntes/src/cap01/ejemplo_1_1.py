"""Ejemplo 1.1 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 8): la carga de 4600 electrones.

Cada electrón lleva una carga de −1.602×10⁻¹⁹ C (el valor redondeado que usa el libro), así que n electrones
suman q = n·e.

Respuesta del libro: q = −7.369×10⁻¹⁶ C.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    e = -1.602e-19  # carga del electrón, C (redondeada como en el libro)
    n = 4600  # electrones
    return {'q [C]': n * e}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

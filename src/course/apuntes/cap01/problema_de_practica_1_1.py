"""Problema de práctica 1.1 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 8): la carga de dos millones de protones.

Cada protón lleva la carga elemental positiva, +1.602×10⁻¹⁹ C, así que n protones suman q = n·|e|.

Respuesta del libro: q = +3.204×10⁻¹³ C.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    carga_proton = 1.602e-19  # C (redondeada como en el libro)
    n = 2e6  # protones
    return {'q [C]': n * carga_proton}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 1.1 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga de un número dado de electrones.

Cuatro cantidades de electrones: 6.482×10¹⁷, 1.24×10¹⁸, 2.46×10¹⁹ y 1.628×10²⁰. Cada electrón lleva −e, con
e = 1.602176634×10⁻¹⁹ C (valor exacto del SI), así que q = −n·e.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    e = 1.602176634e-19  # carga elemental, C (la del electrón es −e)
    electrones = {'a': 6.482e17, 'b': 1.24e18, 'c': 2.46e19, 'd': 1.628e20}
    return {f'{inciso}) q [C]': -n * e for inciso, n in electrones.items()}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

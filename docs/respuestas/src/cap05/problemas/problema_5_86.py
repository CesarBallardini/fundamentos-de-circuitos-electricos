"""Problema 5.86 (Alexander y Sadiku, 3.ª ed., sección 5.10): amplificador de instrumentación de ganancia 200.

Un amplificador de instrumentación de ganancia 200 da vo = 200(v2 − v1): a) v1 = 0.402 V y v2 = 0.386 V;
b) v1 = 1.002 V y v2 = 1.011 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    A = 200
    return {'a) vo [V]': A * (0.386 - 0.402), 'b) vo [V]': A * (1.011 - 1.002)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

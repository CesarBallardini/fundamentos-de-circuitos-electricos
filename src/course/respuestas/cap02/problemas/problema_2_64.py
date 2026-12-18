"""Problema 2.64 (Alexander y Sadiku, 3.ª ed., sección 2.8): un potenciómetro que regula la corriente.

Figura 2.126: una fuente de 110 V, un resistor fijo R y un potenciómetro Rx en serie; ix debe ir de 1 A a
10 A. Con Rx = 0 circula la corriente máxima; con Rx al máximo, la mínima.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 110.0 / 10.0  # corriente máxima con Rx = 0
    return {'R [Ω]': R, 'Rx [Ω]': 110.0 / 1.0 - R}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

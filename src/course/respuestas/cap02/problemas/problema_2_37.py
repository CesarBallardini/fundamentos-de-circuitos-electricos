"""Problema 2.37 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): el resistor que toma 10 V.

Figura 2.101: en serie, una fuente de 20 V, el resistor R (con 10 V), un resistor de 10 Ω y una fuente de 30 V
con el + abajo. La LTK da la corriente, 20 − 10 − 10i + 30 = 0, y R = 10 V/i.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = (20.0 - 10.0 + 30.0) / 10.0  # LTK
    return {'R [Ω]': 10.0 / i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 13.37 (Alexander y Sadiku, 3.ª ed., sección 13.5): transformador elevador con carga resistiva.

Transformador de 480/2400 V (eficaces) que entrega 50 kW a una carga resistiva. n = V2/V1; sin pérdidas y
con carga resistiva, I1 = P/V1 e I2 = P/V2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V1, V2, P = 480.0, 2400.0, 50e3
    return {'n': V2 / V1, 'I1 [A]': P / V1, 'I2 [A]': P / V2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

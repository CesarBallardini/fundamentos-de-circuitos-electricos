"""Problema 19.48 (Alexander y Sadiku, 3.ª ed., sección 19.5): impedancia de entrada desde los parámetros T.

A = 4, B = 30 Ω, C = 0.1 S, D = 1.5. a) Salida en corto (V2 = 0): V1 = −B·I2 e I1 = −D·I2, Zent = B/D. b) Salida
abierta (I2 = 0): V1 = A·V2 e I1 = C·V2, Zent = A/C.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    A, B, C, D = 4.0, 30.0, 0.1, 1.5
    return {
        'a) Zent [Ω]': B / D,
        'b) Zent [Ω]': A / C,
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

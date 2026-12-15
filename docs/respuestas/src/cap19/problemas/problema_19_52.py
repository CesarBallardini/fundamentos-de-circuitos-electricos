"""Problema 19.52 (Alexander y Sadiku, 3.ª ed., sección 19.6): parámetros h y de transmisión de una T de resistores.

Figura 19.106: T de R1 (entrada), R2 (rama común) y R3 (salida). a) Salida en corto: R1 + R2 ∥ R3 y el divisor de
corriente I2 = −R2·I1/(R2 + R3); entrada abierta: V1 es la tensión de R2, V1 = R2·V2/(R2 + R3), y la salida ve R2 + R3.
b) Salida abierta: A = (R1 + R2)/R2 y C = 1/R2; en corto, B = R1 + R3 + R1·R3/R2 y D = (R2 + R3)/R2. Las respuestas son
las fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) h11 [Ω]': '$R_1 + \\frac{R_2 R_3}{R_2 + R_3}$',
        'a) h12, h21': '$\\pm\\frac{R_2}{R_2 + R_3}$',
        'a) h22 [S]': '$\\frac{1}{R_2 + R_3}$',
        'b) A, B, C, D': (
            '$1 + \\frac{R_1}{R_2},\\ R_3 + \\frac{R_1}{R_2}(R_2 + R_3),\\ \\frac{1}{R_2},\\ 1 + \\frac{R_3}{R_2}$'
        ),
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

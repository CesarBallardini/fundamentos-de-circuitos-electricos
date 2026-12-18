"""Problema 19.39 (Alexander y Sadiku, 3.ª ed., sección 19.4): parámetros g de una T de resistores.

Figura 19.96: T de R1 (entrada), R2 (rama común) y R3 (salida). Con la salida abierta, I1 = V1/(R1 + R2) y V2 =
R2·V1/(R1 + R2): g11 = 1/(R1 + R2) y g21 = R2/(R1 + R2). Con la entrada en corto, I1 = −R2·I2/(R1 + R2) y V2 = (R3 + R1
∥ R2)·I2: g12 = −R2/(R1 + R2) y g22 = R3 + R1·R2/(R1 + R2). Las respuestas son las fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'g11 [S]': '$\\frac{1}{R_1 + R_2}$',
        'g12': '$-\\frac{R_2}{R_1 + R_2}$',
        'g21': '$\\frac{R_2}{R_1 + R_2}$',
        'g22 [Ω]': '$R_3 + \\frac{R_1 R_2}{R_1 + R_2}$',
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

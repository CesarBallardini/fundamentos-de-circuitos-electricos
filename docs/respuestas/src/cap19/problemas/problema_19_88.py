"""Problema 19.88 (Alexander y Sadiku, 3.ª ed., sección 19.9): amplificador descrito con parámetros y.

Amplificador descrito con parámetros y, fuente con Rs (Ys = 1/Rs) y carga RL (YL = 1/RL). Con I2 = −YL·V2, la segunda
ecuación y da Av = V2/V1 = −y21/(y22 + YL); en la primera, I1 = (y11 − y12·y21/(y22 + YL))·V1, de donde Zent = V1/I1 y
Ai = I2/I1. Para Zsal se anula la fuente (I1 = −Ys·V1) y se despeja V2/I2. Las respuestas son las fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Zent': '$\\frac{\\mathbf{y}_{22} + Y_L}{\\Delta_y + \\mathbf{y}_{11}Y_L}$',
        'Zsal': '$\\frac{\\mathbf{y}_{11} + Y_s}{\\Delta_y + \\mathbf{y}_{22}Y_s}$',
        'Ai = I2/I1': '$\\frac{\\mathbf{y}_{21}Y_L}{\\Delta_y + \\mathbf{y}_{11}Y_L}$',
        'Av = V2/V1': '$-\\frac{\\mathbf{y}_{21}}{\\mathbf{y}_{22} + Y_L}$',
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

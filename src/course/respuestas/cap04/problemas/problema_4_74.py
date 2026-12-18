"""Problema 4.74 (Alexander y Sadiku, 3.ª ed., sección 4.8): puente con valores literales.

Figura 4.140: vs entre los vértices T y B; R1 de T a L, R2 de L a B, R3 de T a N, R4 de N a B; la carga RL va
de L a N. El equivalente entre L y N es la diferencia de dos divisores de tensión, y con vs en corto quedan R1 ∥ R2
en serie con R3 ∥ R4; la carga de máxima potencia es RL = RTh. El enunciado no da valores: las respuestas son
fórmulas, en LaTeX como en la página de respuestas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'RL': '$\\dfrac{R_1R_2}{R_1+R_2}+\\dfrac{R_3R_4}{R_3+R_4}$',
        'VTh': '$v_s\\left(\\dfrac{R_2}{R_1+R_2}-\\dfrac{R_4}{R_3+R_4}\\right)$',
        'p máx': '$\\dfrac{V_{Th}^2}{4R_L}$',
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

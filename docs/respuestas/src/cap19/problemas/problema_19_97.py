"""Problema 19.97 (Alexander y Sadiku, 3.ª ed., sección 19.9): un pasaaltas con una escalera CLC.

Figura 19.133: C1 en serie, L2 en derivación, C3 en serie y la carga de 1 Ω. Con la matriz de transmisión de los tres
bloques, H = 1/(A + B) = s³/[s³ + (1/C1 + 1/C3)s² + s/(C1·L2) + 1/(C1·L2·C3)]. Igualando con s³ + 6s² + 12s + 24: 1/C3
= 24/12 = 2, 1/C1 = 6 − 2 = 4 y L2 = 1/(12·C1).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C3 = 12 / 24  # 1/C3 = [1/(C1·L2·C3)]/[1/(C1·L2)]
    C1 = 1 / (6 - 1 / C3)
    L2 = 1 / (12 * C1)
    return {
        'C1 [F]': C1,
        'L2 [H]': L2,
        'C3 [F]': C3,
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

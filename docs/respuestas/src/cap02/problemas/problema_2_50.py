"""Problema 2.50 (Alexander y Sadiku, 3.ª ed., sección 2.7): un puente equilibrado de resistores iguales.

Figura 2.114: la fuente de 30 mA alimenta un puente de cinco resistores iguales R, y entrega 800 mW. El puente
está equilibrado: el R central no conduce y quedan dos ramas de 2R en paralelo, Req = R. Entonces p = I²R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Req_sobre_R = 1.0 / (1.0 / 2.0 + 1.0 / 2.0)  # 2R ∥ 2R, en unidades de R
    return {'R [Ω]': 0.8 / (0.03**2 * Req_sobre_R)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

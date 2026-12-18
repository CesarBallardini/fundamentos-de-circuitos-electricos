"""Problema 2.74 (Alexander y Sadiku, 3.ª ed., sección 2.8): un selector de tres velocidades.

Figura 2.134: una fuente de 6 V, un fusible de 0.01 Ω y un motor de 20 mΩ, más R1, R2 y R3 que el selector
intercala para que circulen 5 A (alta: sólo R3), 3 A (media: R2 + R3) y 1 A (baja: R1 + R2 + R3). En cada caso la
resistencia total es 6 V/I, y se le restan el fusible, el motor y los resistores ya hallados.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r_fijo = 0.01 + 0.02  # fusible y motor, Ω
    R3 = 6.0 / 5.0 - r_fijo
    R2 = 6.0 / 3.0 - r_fijo - R3
    R1 = 6.0 / 1.0 - r_fijo - R3 - R2
    return {'R1 [Ω]': R1, 'R2 [Ω]': R2, 'R3 [Ω]': R3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

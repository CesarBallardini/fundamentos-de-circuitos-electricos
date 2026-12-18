"""Problema 14.69 (Alexander y Sadiku, 3.ª ed., sección 14.8): diseño de un pasaaltas activo con esquina en 2 kHz.

Inversor con R y C en serie a la entrada y Rf: H = −(Rf/R)·sRC/(1 + sRC). a) 3 dB menos en 2 kHz que en 10 MHz:
la esquina es 2 kHz, RC = 1/(2π·2000). b) En 100 MHz, muy por encima de la esquina, H ≈ −Rf/R, y una salida
10 sen(…+180°) para una entrada 4 sen(…) requiere Rf/R = 10/4. Se elige R = 10 kΩ (hay otros diseños válidos).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 10e3  # elegida
    return {'R [Ω]': R, 'C [F]': 1 / (2 * math.pi * 2e3 * R), 'Rf [Ω]': 10 / 4 * R}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

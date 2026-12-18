"""Problema 14.68 (Alexander y Sadiku, 3.ª ed., sección 14.8): diseño de un pasaaltas activo de 200 Hz y ganancia 5.

Inversor con Ri y Ci en serie a la entrada y Rf en la realimentación: H = −(Rf/Ri)·sRiCi/(1 + sRiCi). Se elige
Ci = 0.1 µF (hay otras elecciones válidas); ωc = 1/RiCi da Ri, y la ganancia de alta frecuencia Rf/Ri = 5 da Rf.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Ci = 0.1e-6  # elegida
    Ri = 1 / (2 * math.pi * 200 * Ci)
    return {'Ci [F]': Ci, 'Ri [Ω]': Ri, 'Rf [Ω]': 5 * Ri}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

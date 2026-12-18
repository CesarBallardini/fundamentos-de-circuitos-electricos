"""Problema 14.67 (Alexander y Sadiku, 3.ª ed., sección 14.8): diseño de un pasabajas activo de 500 Hz y ganancia 0.25.

Inversor con Ri a la entrada y Rf en paralelo con Cf en la realimentación: H = −(Rf/Ri)/(1 + sRfCf). Se elige
Cf = 0.1 µF (hay otras elecciones válidas); ωc = 1/RfCf da Rf, y la ganancia de cd Rf/Ri = 0.25 da Ri.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Cf = 0.1e-6  # elegida
    Rf = 1 / (2 * math.pi * 500 * Cf)
    return {'Cf [F]': Cf, 'Rf [Ω]': Rf, 'Ri [Ω]': Rf / 0.25}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

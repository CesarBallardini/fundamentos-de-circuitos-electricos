"""Ejemplo 14.16 (Alexander y Sadiku, 3.ª ed., sección 14.10, pp. 654–655): un resonante en serie barrido por década.

Figura 14.55: una fuente de 10 V de ca alimenta R1 = 2 Ω, L1 = 10 mH y C1 = 4 µF en serie; la salida es la
tensión del capacitor. La resonancia está en ω0 = 1/√(LC), es decir f0 = ω0/2π; allí la tensión del capacitor
está atrasada 90° respecto de la fuente.

Respuesta del libro: ω0 = 5 krad/s y f0 = 795.8 Hz.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L, C = 10e-3, 4e-6
    omega0 = 1 / math.sqrt(L * C)
    return {'ω0 [krad/s]': omega0 / 1e3, 'f0 [Hz]': omega0 / (2 * math.pi)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema de práctica 7.14 (Alexander y Sadiku, 3.ª ed., sección 7.7, p. 286): capacitor en la retroalimentación.

Figura 7.56: R1 = 10 kΩ va de la entrada inversora a tierra; Rf = 50 kΩ y C = 10 µF, en paralelo, van de esa entrada
a la salida vo; la entrada no inversora está a tierra; v(0) = 4 V, con el más del lado de la entrada inversora.

Planteo: la entrada inversora está a 0 V, de modo que R1 no lleva corriente y el capacitor se descarga sobre Rf:
τ = Rf C y vo = 0 − v.

Respuesta del libro: vo = −4e^(−2t) V, t > 0.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Rf, C, v0 = 50e3, 10e-6, 4.0
    tau = Rf * C
    return {'τ [s]': tau, 'vo(0+) [V]': -v0, 'vo(0.5 s) [V]': -v0 * math.exp(-0.5 / tau)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

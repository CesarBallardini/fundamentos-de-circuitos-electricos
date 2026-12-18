"""Problema 5.1 (Alexander y Sadiku, 3.ª ed., sección 5.2): parámetros de un modelo de amplificador.

Figura 5.43: el modelo de circuito de un amplificador, con 1.5 MΩ entre las entradas, 60 Ω en serie con la
salida y una fuente controlada de ganancia A = 8×10⁴. Ri y Ro se leen del modelo; la ganancia de lazo abierto
en decibeles es 20·log10(A).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Ri, Ro, A = 1.5e6, 60.0, 8e4  # leídos del modelo de la figura 5.43
    return {'a) Ri [MΩ]': Ri * 1e-6, 'b) Ro [Ω]': Ro, 'c) A [dB]': math.log10(A) * 20}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

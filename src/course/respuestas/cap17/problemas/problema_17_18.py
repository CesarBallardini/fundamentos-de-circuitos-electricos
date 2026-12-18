"""Problema 17.18 (Alexander y Sadiku, 3.ª ed., sección 17.3): frecuencia fundamental y simetría de tres ondas.

f1: cuadrada de ±2 con T = 2 s; f2: 1 con pulsos de 2 en 1 < t < 2, T = 3 s; f3: tramos rectos de pendiente
±1 con T = 4 s, par y de media onda. ω0 = 2π/T; la simetría se deduce de comparar f(−t) con ±f(t) y f(t + T/2) con
−f(t). f1 sólo tiene bn de n impar, 8/(nπ); f2 sólo an (y cd 4/3); f3 sólo an de n impar, sin cd.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'f1: ω0 [rad/s]': 2 * math.pi / 2,
        'f1: simetría': 'impar y de media onda (cuarto de onda impar)',
        'f2: ω0 [rad/s]': 2 * math.pi / 3,
        'f2: simetría': 'par (el pulso de 1 < t < 2 se repite en −2 < t < −1)',
        'f3: ω0 [rad/s]': 2 * math.pi / 4,
        'f3: simetría': 'par y de media onda (cuarto de onda par)',
    }


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

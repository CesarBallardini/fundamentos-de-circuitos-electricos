"""Ejemplo 17.14 (Alexander y Sadiku, 3.ª ed., sección 17.8, p. 795): el diente de sierra en un pasabajas ideal.

Figura 17.45: el diente de sierra de la figura 17.9 (f = t en 0 < t < 1, T = 1 s, ω0 = 2π) tiene cd 1/2 y
bn = −1/(nπ). El pasabajas ideal deja pasar, sin cambiarlas, las componentes de ω < 10 rad/s y anula las demás:
pasan la cd y la fundamental (2π = 6.28 rad/s), y la segunda armónica (4π = 12.57 rad/s) ya no.

Respuesta del libro: y(t) = 1/2 − (1/π) sen 2πt.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w0, corte = 2 * math.pi, 10.0
    pasan = [n for n in range(1, 10) if n * w0 < corte]
    return {
        'armónica más alta que pasa': max(pasan),
        'cd de la salida': 0.5,
        'b1 de la salida': -1 / math.pi,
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

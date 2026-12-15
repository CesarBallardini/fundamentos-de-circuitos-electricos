"""Problema 17.44 (Alexander y Sadiku, 3.ª ed., sección 17.5): potencia de un elemento con armónicas 1, 2 y 3.

v = 30 cos(t + 25°) + 10 cos(2t + 35°) + 4 cos(3t − 10°) V e i = 2 cos t + cos(2t − 10°) A. P = Σ (1/2)Vn·In·
cos(θn − φn) por armónica: 25° − 0° en la fundamental y 35° − (−10°) en la segunda; la tercera no tiene corriente.
El espectro de potencia es la lista de Pn en ω = 1, 2 y 3 rad/s.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tension = [(30, 25), (10, 35), (4, -10)]  # amplitud [V] y fase [°] en ω = 1, 2 y 3 rad/s
    corriente = [(2, 0), (1, -10), (0, 0)]  # la corriente no tiene tercera armónica
    p = [0.5 * v * i * math.cos(math.radians(tv - ti)) for (v, tv), (i, ti) in zip(tension, corriente, strict=True)]
    return {'a) P [W]': sum(p), 'b) P1, P2, P3 [W]': p}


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

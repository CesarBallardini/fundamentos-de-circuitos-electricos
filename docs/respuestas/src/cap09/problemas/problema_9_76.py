"""Problema 9.76 (Alexander y Sadiku, 3.ª ed., sección 9.8): adelanto o atraso en tres pares de senoides.

a) v1 = 10 cos(5t − 20°) y v2 = 8 sen 5t; b) v1 = 19 cos(2t + 90°) y v2 = 6 sen 2t; c) v1 = −4 cos 10t y
v2 = 15 sen 10t. Todo en coseno con amplitud positiva; el ángulo de V1/V2, en (−180°, 180°], es el adelanto de v1.
En b) la diferencia es exactamente 180°: están en oposición.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def adelanto(x1, x2):
    """Relación entre v1 y v2 (fasores x1 y x2) y el desfase en grados: el ángulo de x1/x2, en (−180°, 180°]."""
    angulo = math.degrees(cmath.phase(x1 / x2))
    if abs(angulo) < 1e-9:
        return 'v1 y v2 en fase', 0.0
    if abs(abs(angulo) - 180.0) < 1e-9:
        return 'v1 y v2 en oposición', 180.0
    if angulo > 0:
        return 'v1 se adelanta a v2', angulo
    return 'v1 se atrasa de v2', -angulo


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    resultado = {}
    pares = {
        'a': (fasor(10, -20), fasor(8, -90)),  # sen x = cos(x − 90°)
        'b': (fasor(19, 90), fasor(6, -90)),
        'c': (fasor(-4, 0), fasor(15, -90)),
    }
    for parte, (v1, v2) in pares.items():
        relacion, desfase = adelanto(v1, v2)
        resultado[f'{parte}) relación'] = relacion
        resultado[f'{parte}) desfase [°]'] = desfase
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 17.46 (Alexander y Sadiku, 3.ª ed., sección 17.5): dos sumas de senoides de igual frecuencia.

Suma fasorial con referencia coseno. a) 5 cos 3t − 2 cos(3t − π/3): 5 − 2∠−60°. b) 8 sen(πt + π/4) +
10 cos(πt − π/8): como sen x = cos(x − 90°), 8 sen(πt + 45°) es 8∠−45°, y se suma 10∠−22.5°. Las respuestas son
expresiones: el programa las escribe como texto, con la amplitud y el ángulo redondeados.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    a = 5 - cmath.rect(2, math.radians(-60))
    b = cmath.rect(8, math.radians(45 - 90)) + cmath.rect(10, math.radians(-22.5))
    return {
        'a) 5 cos 3t − 2 cos(3t − π/3)': f'{abs(a):.4g} cos(3t + {math.degrees(cmath.phase(a)):.2f}°)',
        'b) 8 sen(πt + π/4) + 10 cos(πt − π/8)': f'{abs(b):.4g} cos(πt − {-math.degrees(cmath.phase(b)):.2f}°)',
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

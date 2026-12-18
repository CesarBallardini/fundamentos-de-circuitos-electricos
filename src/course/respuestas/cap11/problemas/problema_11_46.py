"""Problema 11.46 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencias de cuatro pares de fasores.

Fasores eficaces V, I: a) 220∠30°, 0.5∠60°; b) 250∠−10°, 6.2∠−25°; c) 120∠0°, 2.4∠−15°; d) 160∠45°,
8.5∠90°. S = Vrms·Irms*; fp = P/|S|, atrasado si la corriente atrasa (Q > 0).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    pares = {
        'a': ((220, 30), (0.5, 60)),
        'b': ((250, -10), (6.2, -25)),
        'c': ((120, 0), (2.4, -15)),
        'd': ((160, 45), (8.5, 90)),
    }
    resultado = {}
    for parte, ((v, tv), (i, ti)) in pares.items():
        S = cmath.rect(v, math.radians(tv)) * cmath.rect(i, math.radians(ti)).conjugate()
        tipo = 'adelantado' if S.imag < 0 else 'atrasado'
        resultado[f'{parte}) S [VA]'] = S
        resultado[f'{parte}) |S| [VA]'] = abs(S)
        resultado[f'{parte}) P [W]'] = S.real
        resultado[f'{parte}) Q [VAR]'] = S.imag
        resultado[f'{parte}) fp'] = f'{S.real / abs(S):.4f}, {tipo}'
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

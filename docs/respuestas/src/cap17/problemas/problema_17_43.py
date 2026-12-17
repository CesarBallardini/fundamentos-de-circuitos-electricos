"""Problema 17.43 (Alexander y Sadiku, 3.ª ed., sección 17.5): valores eficaces y potencia con armónicas de 60π y 120π.

v = 30 + 20 cos(60πt + 45°) + 10 cos(60πt − 45°) V e i = 6 + 4 cos(60πt + 10°) − 2 cos(120πt − 60°) A.
Los dos cosenos de v tienen la misma frecuencia y se suman como fasores: V1 = 20∠45° + 10∠−45°. Vrms² = V0² +
∣V1∣²/2; Irms² = I0² + Σ In²/2; P = V0·I0 + (1/2)Re(V1·I1∗): la armónica de 120π rad/s de i no tiene tensión de su
frecuencia y no aporta potencia.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v1 = cmath.rect(20, math.radians(45)) + cmath.rect(10, math.radians(-45))  # fasor de 60π rad/s
    i1 = cmath.rect(4, math.radians(10))
    return {
        'V1 (60π rad/s) [V]': v1,
        'a) Vrms [V]': math.sqrt(30**2 + abs(v1) ** 2 / 2),
        'b) Irms [A]': math.sqrt(6**2 + (4**2 + 2**2) / 2),
        'c) P [W]': 30 * 6 + 0.5 * (v1 * i1.conjugate()).real,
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

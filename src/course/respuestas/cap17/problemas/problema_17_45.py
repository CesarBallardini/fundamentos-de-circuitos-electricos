"""Problema 17.45 (Alexander y Sadiku, 3.ª ed., sección 17.5): RLC serie con tres armónicas: corrientes, Ief y P.

v = 100 cos 1000t + 50 cos 2000t + 25 cos 3000t V se aplica a 10 Ω, 2 mH y 40 µF en serie. Superposición de las
tres armónicas: In = Vn/[R + j(ωL − 1/(ωC))]; Ief = sqrt(Σ ∣In∣²/2) y P = R·Ief² (sólo la resistencia absorbe
potencia).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 10.0, 2e-3, 40e-6
    fuentes = [(100, 1000), (50, 2000), (25, 3000)]  # amplitud [V] y ω [rad/s]
    corrientes = [v / (R + 1j * w * L + 1 / (1j * w * C)) for v, w in fuentes]
    ief = math.sqrt(sum(abs(i) ** 2 for i in corrientes) / 2)
    return {'I1, I2, I3 [A]': corrientes, 'Ief [A]': ief, 'P [W]': R * ief**2}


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

"""Problema 11.51 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencias que entrega una fuente.

La fuente 16∠45° V alimenta, por 2 Ω, dos ramas en paralelo: 10 − j5 Ω y 8 + j6 Ω. Z = 2 + (10 − j5) ∥
(8 + j6); I = Vs/Z. El enunciado no indica si el fasor es de pico o eficaz: con fasor eficaz, S = Vs I*; con
fasor de pico, S = ½Vs I*, la mitad.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(16, math.radians(45))  # V
    Z1, Z2 = 10 - 5j, 8 + 6j  # Ω
    Z = 2 + Z1 * Z2 / (Z1 + Z2)
    S = Vs * (Vs / Z).conjugate()  # fasor eficaz
    pico = 0.5 * S  # fasor de pico
    return {
        'a) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
        'b) P [W]': S.real,
        'c) Q [VAR]': S.imag,
        'd) |S| [VA]': abs(S),
        'e) S [VA]': S,
        'con fasor de pico: b) P [W]': pico.real,
        'con fasor de pico: c) Q [VAR]': pico.imag,
        'con fasor de pico: d) |S| [VA]': abs(pico),
        'con fasor de pico: e) S [VA]': pico,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

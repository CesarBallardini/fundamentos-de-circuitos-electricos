"""Problema 17.48 (Alexander y Sadiku, 3.ª ed., sección 17.5): corriente con armónicas en 100 µF ∥ 2 kΩ: v(t) y P.

i = 20 + 16 cos(10t + 45°) + 12 cos(20t − 60°) mA en 100 µF ∥ 2 kΩ. Z = R/(1 + jωRC) por armónica, con
RC = 0.2 s: en cd sólo la resistencia. P = Vrms²/R con Vrms² = V0² + Σ ∣Vn∣²/2. La primera respuesta es una
expresión: el programa la escribe como texto, con amplitudes y ángulos redondeados.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C = 2e3, 100e-6
    corrientes = [(20e-3, 0, 0), (16e-3, 10, 45), (12e-3, 20, -60)]  # amplitud [A], ω [rad/s], fase [°]
    v = [a * R / (1 + 1j * w * R * C) * cmath.exp(1j * math.radians(th)) for a, w, th in corrientes]
    fase1, fase2 = (-math.degrees(cmath.phase(x)) for x in v[1:])
    return {
        'a) v(t) [V]': f'{v[0].real:.4g} + {abs(v[1]):.4g} cos(10t − {fase1:.2f}°) + '
        f'{abs(v[2]):.4g} cos(20t − {fase2:.2f}°)',
        'V0, V1, V2 [V]': [v[0].real, v[1], v[2]],
        'b) P [W]': (v[0].real ** 2 + (abs(v[1]) ** 2 + abs(v[2]) ** 2) / 2) / R,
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

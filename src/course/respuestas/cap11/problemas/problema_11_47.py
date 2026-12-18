"""Problema 11.47 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia compleja de cuatro cargas.

a) v = 112 cos(ωt + 10°), i = 4 cos(ωt − 50°); b) v = 160 cos 377t, i = 4 cos(377t + 45°): amplitudes de
pico, S = ½V I*. c) V = 80∠60° V rms sobre Z = 50∠30° Ω: S = Vrms²/Z*. d) I = 10∠60° A rms por Z = 100∠45° Ω:
S = Irms²Z.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    casos = {
        'a': 0.5 * cmath.rect(112, math.radians(10)) * cmath.rect(4, math.radians(-50)).conjugate(),
        'b': 0.5 * 160 * cmath.rect(4, math.radians(45)).conjugate(),
        'c': 80**2 / cmath.rect(50, math.radians(30)).conjugate(),
        'd': 10**2 * cmath.rect(100, math.radians(45)),
    }
    resultado = {}
    for parte, S in casos.items():
        resultado |= {f'{parte}) S [VA]': S, f'{parte}) P [W]': S.real, f'{parte}) Q [VAR]': S.imag}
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

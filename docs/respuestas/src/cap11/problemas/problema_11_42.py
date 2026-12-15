"""Problema 11.42 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia, corriente e impedancia de una carga.

Una carga de 120 VA con fp 0.707 atrasado, a 110 V rms y 60 Hz. S = |S|∠cos⁻¹0.707; Irms = |S|/Vrms;
Z = Vrms²/S*, y si Z = R + jωL, L = X/ω.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S_modulo, fp, Vrms, omega = 120.0, 0.707, 110.0, 2 * math.pi * 60
    S = cmath.rect(S_modulo, math.acos(fp))  # atrasado: Q > 0
    Z = Vrms**2 / S.conjugate()
    return {
        'a) S [VA]': S,
        'b) Irms [A]': abs(S) / Vrms,
        'c) Z [Ω]': Z,
        'd) R [Ω]': Z.real,
        'd) L [H]': Z.imag / omega,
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

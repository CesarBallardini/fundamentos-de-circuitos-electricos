"""Problema 9.90 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): una bobina medida con tres voltímetros.

80 Ω en serie con una bobina (R + L); a 60 Hz, |Vs| = 145 V, |V1| = 50 V sobre el de 80 Ω y |Vo| = 110 V
sobre la bobina. I = 50/80 A; el módulo de 80 + R + jX es 145/I y el de R + jX es 110/I; restando los cuadrados resulta
R, y luego X.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I_mod = 50 / 80
    Z_total, Z_bobina = 145 / I_mod, 110 / I_mod
    R = (Z_total**2 - Z_bobina**2 - 80**2) / (2 * 80)
    X = math.sqrt(Z_bobina**2 - R**2)
    return {'R [Ω]': R, 'L [mH]': X / (2 * math.pi * 60) * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

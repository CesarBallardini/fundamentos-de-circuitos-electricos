"""Problema 11.54 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia compleja de cada elemento.

La fuente 8∠−20° V (eficaz, como hace el libro desde la sección 11.4) alimenta dos ramas en paralelo: −j3 Ω
en serie con 4 Ω, y j5 Ω. S = V I* de cada elemento con la convención pasiva (la fuente, negativa porque
entrega); la suma es cero.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(8, math.radians(-20))  # V rms
    ZC, ZL = complex(0, -3), 5j  # Ω
    I1 = Vs / (ZC + 4)  # rama del capacitor y el resistor
    I2 = Vs / ZL  # rama del inductor
    return {
        'S fuente [VA]': -Vs * (I1 + I2).conjugate(),
        'S −j3 Ω [VA]': abs(I1) ** 2 * ZC,
        'S 4 Ω [VA]': complex(abs(I1) ** 2 * 4),
        'S j5 Ω [VA]': abs(I2) ** 2 * ZL,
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

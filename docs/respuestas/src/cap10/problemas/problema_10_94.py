"""Problema 10.94 (Alexander y Sadiku, 3.ª ed., sección 10.9): diseño de un oscilador de Colpitts de 50 kHz.

con el circuito del problema 10.93: se eligen C1 = C2 = 20 nF (CT = 10 nF) y
L = 1/[(2π·50 kHz)²·CT]; Ri = 100 kΩ, mucho mayor que la reactancia de C2 (159 Ω), y Rf = 120 kΩ, para que
Rf/Ri = 1.2 supere C2/C1 = 1 y la oscilación arranque. Es un diseño posible entre muchos; el programa
comprueba la frecuencia con los valores elegidos.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C1 = C2 = 20e-9
    CT = C1 * C2 / (C1 + C2)
    L = 1 / ((2 * math.pi * 50e3) ** 2 * CT)
    Ri, Rf = 100, 120  # kΩ
    f0_kHz = 1 / (2 * math.pi * math.sqrt(L * CT)) / 1e3
    return {
        'C1 [nF]': C1 * 1e9,
        'C2 [nF]': C2 * 1e9,
        'L [mH]': L * 1e3,
        'Ri [kΩ]': Ri,
        'Rf [kΩ]': Rf,
        'f0 [kHz]': f0_kHz,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

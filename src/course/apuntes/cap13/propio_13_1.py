"""Ejemplo propio 13.1 (apuntes del capítulo 13, sección 13.5): la carga de un alimentador vista desde 132 kV.

Datos supuestos, por fase: barra de 132 kV (76.21∠0° kV de fase), transformador Y-Y ideal de 132/13.2 kV (n = 0.1),
alimentador Za = 0.4 + j0.8 Ω y una carga de impedancia constante que a 13.2 kV absorbería 15 MVA con fp 0.9
atrasado, Zc = V²/S* (capítulo 11). Vistas desde 132 kV las impedancias se dividen por n². Comprobación: el balance
trifásico, S = 3VI*, y la misma corriente resolviendo del lado de 13.2 kV con la fuente reflejada nV1.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    VL1, VL2, Sc, fp = 132e3, 13.2e3, 15e6, 0.9  # V, V, VA, —
    n = VL2 / VL1
    Za = 0.4 + 0.8j  # Ω
    Zc = cmath.rect(VL2**2 / Sc, math.acos(fp))
    V1 = VL1 / math.sqrt(3)
    Zc1, Za1 = Zc / n**2, Za / n**2
    Zent = Zc1 + Za1
    I1 = V1 / Zent
    I2 = I1 / n
    Vc = Zc * I2
    Sbarra = 3 * V1 * I1.conjugate()
    Scarga = 3 * abs(I2) ** 2 * Zc
    Salim = 3 * abs(I2) ** 2 * Za
    return {
        'Zc [Ω]': Zc,
        "Zc' [Ω]": Zc1,
        "Za' [Ω]": Za1,
        'Zent [Ω]': Zent,
        'I1 [A]': I1,
        'I2 [A]': I2,
        'Vc [V]': Vc,
        '|Vc| [V]': abs(Vc),
        '∠Vc [°]': math.degrees(cmath.phase(Vc)),
        'Vc entre fases [kV]': math.sqrt(3) * abs(Vc) / 1000,
        'caída [%]': 100 * (1 - math.sqrt(3) * abs(Vc) / VL2),
        'S barra [MVA]': Sbarra / 1e6,
        'S carga [MVA]': Scarga / 1e6,
        'S alimentador [MVA]': Salim / 1e6,
        '|S carga| [MVA]': abs(Scarga) / 1e6,
        'I2 desde 13.2 kV [A]': n * V1 / (Za + Zc),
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

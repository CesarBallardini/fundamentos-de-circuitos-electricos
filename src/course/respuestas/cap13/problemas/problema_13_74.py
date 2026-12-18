"""Problema 13.74 (Alexander y Sadiku, 3.ª ed., sección 13.7): banco Δ-Δ 4:1 con una carga de 120 kW.

Banco Δ-Δ 4:1 con 2.4 kV de línea en el primario y una carga de 120 kW con fp 0.8. S = 120/0.8 = 150 kVA;
VLs = 2400/4 = 600 V; IL = S/(√3·VL) en cada lado; en delta, Ifase = IL/√3; cada unidad lleva S/3.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    VLp = 2400.0
    VLs = VLp / 4
    S = 120e3 / 0.8
    ILS, ILP = S / (math.sqrt(3) * VLs), S / (math.sqrt(3) * VLp)
    return {
        'conexión': 'Δ-Δ',
        'ILS [A]': ILS,
        'IPS [A]': ILS / math.sqrt(3),
        'ILP [A]': ILP,
        'IPP [A]': ILP / math.sqrt(3),
        'S por fase [kVA]': S / 3 / 1e3,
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

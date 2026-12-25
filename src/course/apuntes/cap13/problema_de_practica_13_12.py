"""Problema de práctica 13.12 (Alexander y Sadiku, 3.ª ed., sección 13.7, p. 586): un banco Δ-Δ para una planta.

Un transformador Δ-Δ baja 625 kV de línea a 12.5 kV para una planta de 40 MW con fp 0.85 atrasado. Con (13.69),
ILs = P/(√3 VLs fp); en Δ-Δ, VLs = n VLp e ILp = n ILs (13.70); cada una de las tres unidades lleva un tercio de la
potencia aparente. Comprobación: √3 VLp ILp es la potencia aparente de la planta.

Respuesta del libro: a) 2.1736 kA, b) n = 0.02, c) 43.47 A, d) 15.69 MVA.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    VLp, VLs, P, fp = 625e3, 12.5e3, 40e6, 0.85  # V, V, W, —
    S = P / fp
    ILs = S / (math.sqrt(3) * VLs)
    n = VLs / VLp
    ILp = n * ILs
    return {
        'ILs [kA]': ILs / 1000,
        'n': n,
        'ILp [A]': ILp,
        'S por transformador [MVA]': S / 3 / 1e6,
        'S de la planta [MVA]': S / 1e6,
        '√3 VLp ILp [MVA]': math.sqrt(3) * VLp * ILp / 1e6,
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

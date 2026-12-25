"""Ejemplo propio 13.3 (apuntes del capítulo 13, sección 13.6): un autotransformador entre 132 y 66 kV.

Datos supuestos: banco trifásico de autotransformadores ideales en estrella con neutro a tierra, 150 MVA pasantes.
Corrientes de línea S/(√3 V); el devanado serie lleva IH y el común IL − IH; cada devanado maneja S (1 − VL/VH).
Comprobación: la potencia de cada devanado con su tensión y su corriente, y la fracción para 132/13.2 kV.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    S, VH, VL = 150e6, 132e3, 66e3  # VA, V, V
    IH = S / (math.sqrt(3) * VH)
    IL = S / (math.sqrt(3) * VL)
    Vserie = (VH - VL) / math.sqrt(3)
    Vcomun = VL / math.sqrt(3)
    return {
        'IH [A]': IH,
        'IL [A]': IL,
        'I devanado común [A]': IL - IH,
        'V devanado serie [kV]': Vserie / 1000,
        'V devanado común [kV]': Vcomun / 1000,
        'S devanado serie [MVA]': 3 * Vserie * IH / 1e6,
        'S devanado común [MVA]': 3 * Vcomun * (IL - IH) / 1e6,
        'S (1 − VL/VH) [MVA]': S * (1 - VL / VH) / 1e6,
        'fracción 132/66 kV': 1 - VL / VH,
        'fracción 132/13.2 kV': 1 - 13.2 / 132,
        'R de la carga por fase [Ω]': VL**2 / S,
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

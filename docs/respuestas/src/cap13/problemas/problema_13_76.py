"""Problema 13.76 (Alexander y Sadiku, 3.ª ed., sección 13.7): banco Y-Δ con un alimentador.

Banco Y-Δ con 2640 V de línea en el primario; un alimentador de 0.05 + j0.1 Ω por fase lleva la energía a
una carga de 60 kVA con fp 0.85 en adelanto y 240 V (en la carga). Equivalente por fase en estrella:
Vs = 240/√3 + IL∠31.79°·(0.05 + j0.1); VLs = √3|Vs|; el ideal conserva S: ILp = |3VsIL∗|/(√3·2640).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    IL = 60e3 / (math.sqrt(3) * 240)
    I_linea = cmath.rect(IL, math.acos(0.85))  # en adelanto respecto de la tensión de fase de la carga
    Vs = 240 / math.sqrt(3) + I_linea * (0.05 + 0.1j)  # tensión de fase en el secundario
    S = 3 * Vs * I_linea.conjugate()
    return {
        'IL carga [A]': IL,
        'VL secundario [V]': math.sqrt(3) * abs(Vs),
        'IL primario [A]': abs(S) / (math.sqrt(3) * 2640),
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

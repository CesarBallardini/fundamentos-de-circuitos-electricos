"""Problema 11.70 (Alexander y Sadiku, 3.ª ed., sección 11.8): capacitor para fp unitario.

Una carga de 880 VA con fp 0.8 atrasado, a 220 V rms y 50 Hz. Q = |S| sen θ; para fp unitario, el capacitor
aporta Qc = Q y C = Q/(ωVrms²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Q = 880 * math.sin(math.acos(0.8))
    return {'Qc [VAR]': Q, 'C [F]': Q / (2 * math.pi * 50 * 220**2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

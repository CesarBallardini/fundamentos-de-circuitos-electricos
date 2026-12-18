"""Problema 11.91 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): fp de un motor y su corrección.

Placa de un motor: 220 V rms, 15 A rms, 60 Hz, 2700 W. fp = P/(Vrms Irms); Q = √(S² − P²); el capacitor
que lleva el fp a 1 aporta Qc = Q: C = Q/(ωVrms²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S_modulo = 220 * 15.0  # VA
    Q = math.sqrt(S_modulo**2 - 2700**2)
    return {'fp': 2700 / S_modulo, 'C [F]': Q / (2 * math.pi * 60 * 220**2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

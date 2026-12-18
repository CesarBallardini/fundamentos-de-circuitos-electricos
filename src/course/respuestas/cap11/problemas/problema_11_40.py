"""Problema 11.40 (Alexander y Sadiku, 3.ª ed., sección 11.5): capacitor para corregir el factor de potencia.

Una carga de 80 kW con fp 0.72 atrasado, a 220 V rms y 60 Hz, se lleva a fp 0.92 (atrasado: el capacitor
mínimo). P no cambia: Qc = P(tan θ1 − tan θ2) y C = Qc/(ωVrms²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    P, fp1, fp2 = 80e3, 0.72, 0.92  # W, atrasados
    Vrms, omega = 220.0, 2 * math.pi * 60  # V, rad/s
    Qc = P * (math.tan(math.acos(fp1)) - math.tan(math.acos(fp2)))
    return {'Qc [VAR]': Qc, 'C [F]': Qc / (omega * Vrms**2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

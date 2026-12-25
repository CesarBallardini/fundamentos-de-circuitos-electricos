"""Problema de práctica 11.15 (Alexander y Sadiku, 3.ª ed., sección 11.8, p. 483): corrección a fp unitario.

Una carga de 140 kVAR con fp 0.85 atrasado, en una línea de 110 V rms y 60 Hz. Para fp 1 el capacitor en paralelo
aporta toda la potencia reactiva, QC = 140 kVAR, y C = QC/(ωVrms²) por (11.60). Comprobación: con P = Q/tan θ1, la
fórmula general P(tan θ1 − tan θ2) con θ2 = 0 da la misma QC, y la corriente del capacitor, ωCV, es la componente
en cuadratura de la corriente de la carga.

Respuesta del libro: C = 30.69 mF.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Q1, fp1, Vrms, f = 140e3, 0.85, 110.0, 60.0  # VAR, atrasado, V, Hz
    w = 2 * math.pi * f
    theta1 = math.acos(fp1)
    P = Q1 / math.tan(theta1)
    Qc = P * (math.tan(theta1) - math.tan(0.0))
    C = Qc / (w * Vrms**2)
    IL = P / fp1 / Vrms
    return {
        'P [kW]': P / 1e3,
        'Qc [kVAR]': Qc / 1e3,
        'C [mF]': C * 1e3,
        'Ic [A]': w * C * Vrms,
        'IL en cuadratura [A]': IL * math.sin(theta1),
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

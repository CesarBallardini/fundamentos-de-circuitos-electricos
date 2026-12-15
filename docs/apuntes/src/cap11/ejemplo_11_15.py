"""Ejemplo 11.15 (Alexander y Sadiku, 3.ª ed., sección 11.8, p. 482): el capacitor que corrige el factor de potencia.

Una carga de P = 4 kW con fp 0.8 atrasado, a 120 V rms y 60 Hz, se lleva a fp 0.95 con un capacitor en
paralelo. La potencia activa no cambia: Q1 = P tan θ1, Q2 = P tan θ2, el capacitor aporta Qc = Q1 − Q2 y
C = Qc/(ωVrms²) (ecuación 11.59).

Respuesta del libro: Q1 = 3000 VAR, Q2 = 1314.4 VAR, Qc = 1685.6 VAR, C = 310.5 µF (con los ángulos redondeados a
36.87° y 18.19°).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    P, fp1, fp2 = 4e3, 0.8, 0.95  # W, atrasados
    Vrms, omega = 120.0, 2 * math.pi * 60  # V, rad/s
    Q1 = P * math.tan(math.acos(fp1))
    Q2 = P * math.tan(math.acos(fp2))
    Qc = Q1 - Q2
    return {
        'Q1 [VAR]': Q1,
        'Q2 [VAR]': Q2,
        'Qc [VAR]': Qc,
        'C [µF]': Qc / (omega * Vrms**2) * 1e6,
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

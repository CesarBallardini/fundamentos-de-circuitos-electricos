"""Ejemplo 11.12 (Alexander y Sadiku, 3.ª ed., sección 11.6, p. 476): potencias, corriente e impedancia de una carga.

Una carga de |S| = 12 kVA con fp 0.856 atrasado, alimentada con 120 V rms. θ = cos⁻¹0.856; P = |S| fp,
Q = |S| sen θ (positiva: atrasado). Con la tensión como referencia, Irms = (S/Vrms)*, cuyo pico es √2 veces el
módulo, y Z = Vrms/Irms.

Respuesta del libro: P = 10.27 kW, Q = 6.204 kVAR, pico de la corriente 141.4 A, Z = 1.2∠31.13° Ω.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    S_modulo, fp, Vrms = 12e3, 0.856, 120.0  # VA, atrasado, V
    theta = math.acos(fp)
    S = cmath.rect(S_modulo, theta)  # Q > 0: carga inductiva
    Irms = (S / Vrms).conjugate()
    return {
        'P [kW]': S.real / 1e3,
        'Q [kVAR]': S.imag / 1e3,
        'I pico [A]': abs(Irms) * math.sqrt(2),
        'Z [Ω]': Vrms / Irms,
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

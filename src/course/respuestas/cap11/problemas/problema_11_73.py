"""Problema 11.73 (Alexander y Sadiku, 3.ª ed., sección 11.8): tres cargas y la corrección del factor de potencia.

240 V rms y 60 Hz sobre 10 kW resistivos, 15 kVAR capacitivos y 22 kVAR inductivos: S = 10 + j7 kVA,
I = |S|/Vrms. Para fp 0.96 atrasado, Qc = Q − P tan(cos⁻¹0.96), C = Qc/(ωVrms²), y la corriente queda en
P/(0.96 Vrms).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vrms, omega = 240.0, 2 * math.pi * 60
    S = complex(10e3, 22e3 - 15e3)
    Qc = S.real * (math.tan(math.acos(S.real / abs(S))) - math.tan(math.acos(0.96)))
    return {
        'a) |S| [VA]': abs(S),
        'b) I rms [A]': abs(S) / Vrms,
        'c) Qc [VAR]': Qc,
        'c) C [F]': Qc / (omega * Vrms**2),
        'd) I rms [A]': S.real / 0.96 / Vrms,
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

"""Problema 11.82 (Alexander y Sadiku, 3.ª ed., sección 11.9): calefactor, motor y corrección del factor de potencia.

240 V rms y 60 Hz: un calefactor de 5 kW en paralelo con un motor de 30 kVA con fp 0.82 (atrasado, motor de
inducción). S = 5 kW + 30 kVA∠cos⁻¹0.82. Para fp 0.9 atrasado: Qc = Q − P tan(cos⁻¹0.9) y C = Qc/(ωVrms²).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vrms, omega = 240.0, 2 * math.pi * 60
    S = 5e3 + cmath.rect(30e3, math.acos(0.82))
    Qc = S.real * (math.tan(math.acos(S.real / abs(S))) - math.tan(math.acos(0.9)))
    return {
        'a) |S| [VA]': abs(S),
        'b) Q [VAR]': S.imag,
        'c) Qc [VAR]': Qc,
        'd) C [F]': Qc / (omega * Vrms**2),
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

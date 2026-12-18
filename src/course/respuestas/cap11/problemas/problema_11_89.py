"""Problema 11.89 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia e impedancia de un calefactor.

Placa de un calefactor: 210 V, 60 Hz, 12 kVA, fp 0.78 atrasado. S = 12 kVA∠cos⁻¹0.78; Z = Vrms²/S*.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S = cmath.rect(12e3, math.acos(0.78))  # atrasado: Q > 0
    return {'a) |S| [VA]': abs(S), 'a) S [VA]': S, 'b) Z [Ω]': 210**2 / S.conjugate()}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

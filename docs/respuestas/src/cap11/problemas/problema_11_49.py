"""Problema 11.49 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia compleja de cuatro cargas más.

a) P = 4 kW con fp 0.86 atrasado: Q = P tan θ; b) |S| = 2 kVA y P = 1.6 kW, capacitiva: Q = −√(S² − P²);
c) 208∠20° V rms y 6.5∠−50° A rms: S = Vrms Irms*; d) 120∠30° V rms sobre 40 + j60 Ω: S = Vrms²/Z*.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) S [VA]': complex(4000, 4000 * math.tan(math.acos(0.86))),
        'b) S [VA]': complex(1600, -math.sqrt(2000**2 - 1600**2)),
        'c) S [VA]': cmath.rect(208, math.radians(20)) * cmath.rect(6.5, math.radians(-50)).conjugate(),
        'd) S [VA]': 120**2 / (40 + 60j).conjugate(),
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

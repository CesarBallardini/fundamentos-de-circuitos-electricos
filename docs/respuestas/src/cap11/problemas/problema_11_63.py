"""Problema 11.63 (Alexander y Sadiku, 3.ª ed., sección 11.7): corriente de una fuente con tres cargas.

220∠0° V sobre tres cargas: 12 kW con fp 0.866 adelantado, 16 kW con fp 0.85 atrasado y 20 kVAR con fp 0.6
atrasado (P = Q/tan θ = 15 kW). S = Σ Sk; Io = (S/V)*. Sin saber si el fasor es de pico o eficaz: con fasor de
pico, Io = (2S/V)*.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S = (
        complex(12e3, -12e3 * math.tan(math.acos(0.866)))
        + complex(16e3, 16e3 * math.tan(math.acos(0.85)))
        + complex(20e3 / math.tan(math.acos(0.6)), 20e3)
    )
    return {'Io rms [A]': (S / 220).conjugate(), 'con fasor de pico: Io [A]': (2 * S / 220).conjugate()}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

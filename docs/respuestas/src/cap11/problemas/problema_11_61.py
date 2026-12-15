"""Problema 11.61 (Alexander y Sadiku, 3.ª ed., sección 11.7): corriente de una fuente con tres cargas.

La fuente de 100∠90° V alimenta 2 kVA con fp 0.707 adelantado, en paralelo con la serie de (1.2 kW, 0.8 kVAR
capacitivos) y (4 kW, fp 0.9 atrasado). La potencia compleja se conserva sea cual sea la conexión: S = Σ Sk e
Io = (S/V)*. Sin saber si el fasor es de pico o eficaz: con fasor de pico, como las cargas fijan las mismas
potencias, Io = (2S/V)*, el doble.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S = complex(1200, -800) + cmath.rect(2000, -math.acos(0.707)) + complex(4000, 4000 * math.tan(math.acos(0.9)))
    V = 100j  # 100∠90° V
    return {
        'Io rms [A]': (S / V).conjugate(),
        'con fasor de pico: Io [A]': (2 * S / V).conjugate(),
        'S total [VA]': S,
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

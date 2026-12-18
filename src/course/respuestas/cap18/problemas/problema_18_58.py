"""Problema 18.58 (Alexander y Sadiku, 3.ª ed., sección 18.7): frecuencias de una señal de AM.

Señal de AM 10(1 + 4 cos 200πt) cos(π×10⁴ t).

Planteo: ωc = π×10⁴ rad/s (fc = 5 kHz) y ωm = 200π rad/s (fm = 100 Hz); las laterales están en fc ∓ fm. Nota: En
rad/s: 31 416, 30 788 y 32 044. El índice de modulación es 4 (sobremodulación), pero eso no cambia las frecuencias.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    fc = math.pi * 1e4 / (2 * math.pi)  # Hz, de ωc = π×10⁴ rad/s
    fm = 200 * math.pi / (2 * math.pi)  # Hz, de ωm = 200π rad/s
    return {'portadora [Hz]': fc, 'banda lateral inferior [Hz]': fc - fm, 'banda lateral superior [Hz]': fc + fm}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

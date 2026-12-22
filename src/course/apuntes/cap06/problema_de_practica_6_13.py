"""Problema de práctica 6.13 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 235): integrador con entrada constante.

Integrador de la figura 6.35b) con R = 25 kΩ y C = 10 µF; en t = 0 se aplican 10 mV de cd, con vo(0) = 0. De
(6.35), vo = −(1/RC)·∫₀ᵗ vi dτ = −vi·t/(RC).

Respuesta del libro: −40t mV.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, C, vi = 25e3, 10e-6, 10e-3  # Ω, F, V
    RC = R * C  # s
    pendiente = -vi / RC  # V/s
    return {
        'RC [s]': RC,
        'vo(t) [mV]': f'${pendiente * 1e3:g}t$',
        'pendiente [mV/s]': pendiente * 1e3,
        'vo(1 s) [mV]': pendiente * 1.0 * 1e3,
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

"""Problema de práctica 14.16 (Alexander y Sadiku, 3.ª ed., sección 14.10, p. 655): Bode de un RLC en paralelo.

Figura 14.57: una fuente de 1∠0° A alimenta en paralelo 0.4 mH, 1 µF y 1 kΩ; Vo = I/Y con
Y = 1/R + jωC + 1/(jωL). Resuena en ω0 = 1/√(LC), donde Vo = R·1 A (60 dB); Q = R√(C/L) y B = 1/RC. Fuera de la
resonancia domina la bobina (abajo, fase +90°) o el capacitor (arriba, fase −90°).

Respuesta del libro: los diagramas de la figura 14.58 (pico de 60 dB cerca de 8 kHz; fase de 90° a −90°).
"""

import cmath
import math
import sys


def vo(f):
    """Vo (V) en la frecuencia f (Hz), con 1 A de la fuente."""
    omega = 2 * math.pi * f
    return 1 / (1 / 1e3 + 1j * omega * 1e-6 + 1 / (1j * omega * 0.4e-3))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C = 1e3, 0.4e-3, 1e-6
    omega0 = 1 / math.sqrt(L * C)
    return {
        'f0 [kHz]': omega0 / (2 * math.pi) / 1e3,
        'Vo en f0 [dB]': 20 * math.log10(R * 1.0),
        'Q': R * math.sqrt(C / L),
        'B [Hz]': 1 / (R * C) / (2 * math.pi),
        'Vo en 1 kHz [dB]': 20 * math.log10(abs(vo(1e3))),
        'fase en 1 kHz [°]': math.degrees(cmath.phase(vo(1e3))),
        'Vo en 100 kHz [dB]': 20 * math.log10(abs(vo(100e3))),
        'fase en 100 kHz [°]': math.degrees(cmath.phase(vo(100e3))),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()

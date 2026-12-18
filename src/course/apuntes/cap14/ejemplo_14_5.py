"""Ejemplo 14.5 (Alexander y Sadiku, 3.ª ed., sección 14.4, pp. 626–628): un polo cuadrático con ζ mayor que 1.

H(s) = (s + 1)/(s² + 60s + 100) = 0.01(1 + jω)/(1 + j0.6ω + (jω/10)²): K = 1/100, ωn = √100 = 10 rad/s y
2ζωn = 60, es decir ζ = 3. El libro evalúa la magnitud con la aproximación ζ = 0 del polo cuadrático,
|H| ≈ 0.01|1 + jω|/|1 − (ω/10)²|, en ω = 0, 1 y 100 rad/s; con ζ = 3 los valores exactos son otros (los apuntes
los comparan).

Respuesta del libro (corregida, véanse las erratas en los apuntes): K = 0.01, ωn = 10 rad/s, ζ = 3 (el libro dice
6); con ζ = 0, HdB = −40 dB en ω = 0, −36.9 dB en ω = 1 y −39.91 dB en ω = 100 (el libro imprime 39.91 dB).
"""

import math
import sys


def h_db_aprox(omega, k, omega_n):
    """|H| en dB con el polo cuadrático tomado con ζ = 0, como lo evalúa el libro."""
    return 20 * math.log10(k * abs(1 + 1j * omega) / abs(1 - (omega / omega_n) ** 2))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    b, c = 60.0, 100.0  # s² + bs + c
    omega_n = math.sqrt(c)
    K = 1 / c
    return {
        'K': K,
        'ωn [rad/s]': omega_n,
        'ζ': b / (2 * omega_n),
        'HdB en ω = 0 [dB]': h_db_aprox(0.0, K, omega_n),
        'HdB en ω = 1 con ζ = 0 [dB]': h_db_aprox(1.0, K, omega_n),
        'HdB en ω = 100 con ζ = 0 [dB]': h_db_aprox(100.0, K, omega_n),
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

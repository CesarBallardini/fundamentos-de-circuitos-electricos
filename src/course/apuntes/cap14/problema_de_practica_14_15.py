"""Problema de práctica 14.15 (Alexander y Sadiku, 3.ª ed., sección 14.10, p. 653): un adelanto de fase en barrido.

Figura 14.53: entre la entrada vs y la salida vo hay, en serie, 1 µF en paralelo con 6 kΩ; la salida se toma
sobre 2 kΩ. Con Z1 = 6000/(1 + jω·6 × 10⁻³), H = 2000/(2000 + Z1) = 0.25(1 + jω/ωz)/(1 + jω/ωp), con
ωz = 1/(6 kΩ · 1 µF) y ωp = (6 + 2) kΩ/(6 kΩ · 2 kΩ · 1 µF) = 4ωz. H(0) = 2/8 y H(∞) = 1. La fase es máxima en
√(ωzωp) = 2ωz, donde vale tan⁻¹ 2 − tan⁻¹ 0.5, y allí |H| = √(H(0)H(∞)) = 0.5.

Respuesta del libro: los diagramas de la figura 14.54 (de 0.25 a 1 V, fase máxima cercana a 37°).
"""

import cmath
import math
import sys


def h(f):
    """Vo/Vs en la frecuencia f (Hz)."""
    z1 = 6e3 / (1 + 1j * 2 * math.pi * f * 6e3 * 1e-6)
    return 2e3 / (2e3 + z1)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    wz = 1 / (6e3 * 1e-6)
    wp = (6e3 + 2e3) / (6e3 * 2e3 * 1e-6)
    f_max = math.sqrt(wz * wp) / (2 * math.pi)
    return {
        'H(0)': 2e3 / 8e3,
        'H(∞)': 1.0,
        'fz [Hz]': wz / (2 * math.pi),
        'fp [Hz]': wp / (2 * math.pi),
        'f de la fase máxima [Hz]': f_max,
        'fase máxima [°]': math.degrees(cmath.phase(h(f_max))),
        '|H| en 1 Hz': abs(h(1.0)),
        '|H| en 1 kHz': abs(h(1e3)),
        'fase en 1 kHz [°]': math.degrees(cmath.phase(h(1e3))),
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

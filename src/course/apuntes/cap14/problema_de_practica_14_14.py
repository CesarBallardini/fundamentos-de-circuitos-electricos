"""Problema de práctica 14.14 (Alexander y Sadiku, 3.ª ed., sección 14.9, p. 651): un Butterworth de tercer orden.

Figura 14.49: pasabajas normalizado (ωc = 1 rad/s) con 1 Ω en serie, 1 F a tierra, 2 H en serie, 1 F a tierra y
1 Ω de carga. Para llevarlo a 10 kHz con capacitores de 15 nF: Kf = 2π·10⁴ y C' = C/(KmKf) da
Km = C/(KfC') = 1/(2π·10⁴·15 × 10⁻⁹); R' = KmR y L' = (Km/Kf)L. Comprobación: el módulo de H = Vo/Vs del circuito
escalado en 10 y 20 kHz, que debe ser el del prototipo en 1 y 2 rad/s, 0.5/√(1 + ω⁶).

Respuesta del libro: R1' = R2' = 1 061 kΩ (errata: 1.061 kΩ), C1' = C2' = 15 nF, L' = 33.77 mH.
"""

import math
import sys


def h_escalera(omega, r, c1, ind, c2):
    """Vo/Vs de la escalera: r en serie, c1 a tierra, ind en serie, c2 a tierra y la carga r."""
    s = 1j * omega
    zc2 = 1 / (c2 * s + 1 / r)  # c2 con la carga
    z1 = ind * s + zc2
    zc1 = 1 / (c1 * s + 1 / z1)
    return zc1 / (r + zc1) * (zc2 / z1)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Kf = 2 * math.pi * 1e4
    Km = 1 / (Kf * 15e-9)  # C = 1 F pasa a 15 nF
    escalados = (Km, 15e-9, Km / Kf * 2, 15e-9)
    return {
        'Km': Km,
        'Kf': Kf,
        "R' [kΩ]": Km / 1e3,
        "L' [mH]": Km / Kf * 2 * 1e3,
        '|H| en 10 kHz': abs(h_escalera(2 * math.pi * 10e3, *escalados)),
        '|H| en 20 kHz': abs(h_escalera(2 * math.pi * 20e3, *escalados)),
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

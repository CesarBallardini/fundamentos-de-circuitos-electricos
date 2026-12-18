"""Problema 14.77 (Alexander y Sadiku, 3.ª ed., sección 14.9): un RLC en serie escalado de tres maneras.

RLC en serie con R = 10 Ω, ω0 = 40 rad/s y B = 5 rad/s: L = R/B y C = 1/(ω0²L). Después se escala con
a) Km = 600 y Kf = 1; b) Km = 1 y Kf = 1000; c) Km = 40 y Kf = 10⁵, con L' = (Km/Kf)L y C' = C/(KmKf).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 10 / 5
    C = 1 / (40**2 * L)
    resultado = {'L [H]': L, 'C [F]': C}
    for parte, (Km, Kf) in {'a': (600, 1), 'b': (1, 1000), 'c': (40, 1e5)}.items():
        resultado[f"{parte}) L' [H]"] = L * Km / Kf
        resultado[f"{parte}) C' [F]"] = C / (Km * Kf)
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

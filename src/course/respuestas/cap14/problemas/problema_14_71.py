"""Problema 14.71 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar el circuito tanque a L = 1 H y C = 1 F.

El enunciado remite a la figura 14.76, que es un diagrama de Bode; se supone la figura 14.79, el tanque de 40 mH
en serie con 50 Ω, en paralelo con 1 µF (problema 14.39). (Km/Kf)·0.04 = 1 y 10⁻⁶/(KmKf) = 1 dan Km/Kf = 25 y
KmKf = 10⁻⁶, así que Km² = 25 × 10⁻⁶. R' = KmR, L' = (Km/Kf)L y C' = C/(KmKf).
La resonancia escalada es ω0' = Kf·ω0, con ω0² = 1/(LC) − (R/L)² (problema 14.39).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 50.0, 0.04, 1e-6
    # L' = (Km/Kf)L = 1 H y C' = C/(KmKf) = 1 F: Km/Kf = 1/L y KmKf = C, así que Km² = C/L.
    Km = math.sqrt(C / L)
    Kf = Km * L
    return {
        'Km': Km,
        'Kf': Kf,
        "R' [Ω]": R * Km,
        "L' [H]": L * Km / Kf,
        "C' [F]": C / (Km * Kf),
        "ω0' [rad/s]": math.sqrt(1 / (L * C) - (R / L) ** 2) * Kf,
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

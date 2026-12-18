"""Problema 14.54 (Alexander y Sadiku, 3.ª ed., sección 14.7): diseño de un rechazabanda con ω0 = 10 rad/s y Q = 20.

RLC en serie con la salida en la rama LC: H = (s² + ω0²)/(s² + sR/L + ω0²), con B = R/L = ω0/Q. Se elige
R = 10 Ω (cualquier R sirve con L = 2R H): L = R/B y C = 1/(ω0²L).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega0, Q = 10.0, 20.0
    R = 10  # elegida
    L = R / (omega0 / Q)
    return {'R [Ω]': R, 'L [H]': L, 'C [F]': 1 / (omega0**2 * L)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

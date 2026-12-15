"""Problema 14.27 (Alexander y Sadiku, 3.ª ed., sección 14.5): diseño de un RLC en serie con ω0 = 40 y B = 10 rad/s.

Se elige R = 10 Ω (cualquier R sirve: hay otros diseños válidos). B = R/L da L = R/B, y ω0 = 1/√(LC) da
C = 1/(ω0²L); el factor de calidad es Q = ω0/B.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega0, B = 40.0, 10.0
    R = 10  # elegida
    L = R / B
    return {'R [Ω]': R, 'L [H]': L, 'C [F]': 1 / (omega0**2 * L), 'Q': omega0 / B}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

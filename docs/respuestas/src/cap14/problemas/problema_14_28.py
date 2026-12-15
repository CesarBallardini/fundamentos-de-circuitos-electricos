"""Problema 14.28 (Alexander y Sadiku, 3.ª ed., sección 14.5): RLC en serie con B = 20 rad/s y ω0 = 1000 rad/s.

Con R = 10 Ω: B = R/L da L = R/B, ω0 = 1/√(LC) da C = 1/(ω0²L) y Q = ω0/B.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, B, omega0 = 10.0, 20.0, 1000.0
    L = R / B
    return {'L [H]': L, 'C [F]': 1 / (omega0**2 * L), 'Q': omega0 / B}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

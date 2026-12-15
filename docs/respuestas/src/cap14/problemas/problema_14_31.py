"""Problema 14.31 (Alexander y Sadiku, 3.ª ed., sección 14.6): diseño de un RLC en paralelo con ω0 = 10 rad/s y Q = 20.

Con R = 10 Ω: Q = ω0RC da C = Q/(ω0R); ω0 = 1/√(LC) da L = 1/(ω0²C), y B = ω0/Q.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega0, Q, R = 10.0, 20.0, 10.0
    C = Q / (omega0 * R)
    return {'C [F]': C, 'L [H]': 1 / (omega0**2 * C), 'B [rad/s]': omega0 / Q}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 9.78 (Alexander y Sadiku, 3.ª ed., sección 9.8): una bobina compensada con un capacitor y un resistor.

Bobina de 8 + j6 Ω en serie con −jX, todo en paralelo con R; la equivalente es 5∠0° Ω. Yeq = 1/R +
1/(8 + j(6 − X)) = 0.2 S debe ser real: la rama serie tiene que quedar resistiva, X = 6 Ω, y 1/R = 0.2 − 1/8 S.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    X = 6.0  # anula la parte imaginaria de la rama serie: 8 + j(6 − X) = 8 Ω
    R = 1 / (1 / 5 - 1 / (8 + 1j * (6 - X))).real
    return {'R [Ω]': R, 'X [Ω]': X}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

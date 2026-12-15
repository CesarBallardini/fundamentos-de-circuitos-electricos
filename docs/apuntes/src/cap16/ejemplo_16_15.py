"""Ejemplo 16.15 (Alexander y Sadiku, 3.ª ed., sección 16.6, p. 741): síntesis de un filtro LC con carga.

Con L en serie desde la fuente y C y R en paralelo a la salida, Vo/Vi = [1/(LC)]/[s² + s/(RC) + 1/(LC)]. Para
igualarla a 10/(s² + 3s + 10) hace falta RC = 1/3 y LC = 0.1; con R elegido, C = 1/(3R) y L = 0.1/C.

Respuesta del libro: con R = 5 Ω, C = 66.67 mF y L = 1.5 H; con R = 1 Ω, C = 333.3 mF y L = 0.3 H.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C5, C1 = 1.0 / (3.0 * 5.0), 1.0 / (3.0 * 1.0)  # RC = 1/3, con R = 5 Ω y R = 1 Ω
    L5, L1 = 0.1 / C5, 0.1 / C1  # LC = 0.1
    return {
        'C con R de 5 Ω [mF]': C5 * 1e3,
        'L con R de 5 Ω [H]': L5,
        'C con R de 1 Ω [mF]': C1 * 1e3,
        'L con R de 1 Ω [H]': L1,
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

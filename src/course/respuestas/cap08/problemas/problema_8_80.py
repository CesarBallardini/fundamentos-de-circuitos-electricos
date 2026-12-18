"""Problema 8.80 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): L y C de un RLC serie sobreamortiguado.

RLC serie sobreamortiguado con constantes de tiempo de 0.1 ms y 0.5 ms y R = 50 kΩ. Las raíces son −1/τ; su suma
es −R/L y su producto 1/(LC).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 50e3  # Ω
    s1, s2 = -1 / 0.1e-3, -1 / 0.5e-3  # 1/s
    L = R / -(s1 + s2)  # H
    C = 1 / (s1 * s2 * L)  # F
    return {'L [H]': L, 'C [nF]': C * 1e9}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

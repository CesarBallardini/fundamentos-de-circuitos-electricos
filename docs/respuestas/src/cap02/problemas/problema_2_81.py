"""Problema 2.81 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): diseño de un divisor con carga.

Figura 2.140: Vs, R1 en serie y R2 en paralelo con 5 kΩ, sobre los que está Vo. Se pide Vo/Vs = 0.05 y una
resistencia de 40 kΩ vista por la fuente. El paralelo Rp = R2 ∥ 5 kΩ vale 0.05·40 kΩ = 2 kΩ; R1 = 40 kΩ − Rp.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Rp = 0.05 * 40e3  # Vo/Vs = Rp/Req
    R1 = 40e3 - Rp
    R2 = 1.0 / (1.0 / Rp - 1.0 / 5e3)
    return {'R1 [kΩ]': R1 / 1e3, 'R2 [kΩ]': R2 / 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

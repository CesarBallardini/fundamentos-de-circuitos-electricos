"""Problema 3.57 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un resistor desconocido.

Figura 3.102: 100 V alimentan R ∥ 3 kΩ (V1) en serie con 4 kΩ (V2); la corriente de la serie es io = 18 mA. Un solo
lazo: V2 = 4k·io, V1 = 100 − V2 y R ∥ 3k = V1/io, de donde se obtiene R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    io = 18e-3  # A
    V2 = 4e3 * io
    V1 = 100 - V2
    r_par = V1 / io  # R en paralelo con 3 kΩ
    return {
        'R [kΩ]': 1 / (1 / r_par - 1 / 3e3) / 1e3,
        'V1 [V]': V1,
        'V2 [V]': V2,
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

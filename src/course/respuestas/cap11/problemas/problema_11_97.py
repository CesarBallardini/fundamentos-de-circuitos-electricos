"""Problema 11.97 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): carga con dos conductores.

240∠0° V rms alimentan una carga de 100 + j20 Ω por dos conductores (ida y vuelta) de 0.1 + j1 Ω cada uno.
I = 240/(100.2 + j22); P = Irms²·100.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Z_conductor, Z_carga = 0.1 + 1j, 100 + 20j  # Ω
    I_linea = 240 / (2 * Z_conductor + Z_carga)
    return {'P carga [W]': abs(I_linea) ** 2 * Z_carga.real}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

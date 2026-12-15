"""Ejemplo 11.13 (Alexander y Sadiku, 3.ª ed., sección 11.7, p. 478): potencia compleja de fuente, línea y carga.

Figura 11.24: la fuente de 220∠0° V rms alimenta, por una línea de 4 + j2 Ω, una carga de 15 − j10 Ω. Con
I = 220/(19 − j8), la línea absorbe |I|²(4 + j2), la carga |I|²(15 − j10) y la fuente entrega 220·I*: la suma de
lo que absorben la línea y la carga.

Respuesta del libro: I = 10.67∠22.83° A rms, S línea = 455.4 + j227.7 VA, S carga = 1708 − j1139 VA, S fuente =
2163.5 − j910.8 VA.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs = 220.0  # V rms
    Z_linea, Z_carga = 4 + 2j, 15 - 10j  # Ω
    I_linea = Vs / (Z_linea + Z_carga)
    return {
        '|I| [A]': abs(I_linea),
        'S línea [VA]': abs(I_linea) ** 2 * Z_linea,
        'S carga [VA]': abs(I_linea) ** 2 * Z_carga,
        'S fuente [VA]': Vs * I_linea.conjugate(),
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

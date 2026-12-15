"""Problema 19.41 (Alexander y Sadiku, 3.ª ed., sección 19.4): ganancias de una red g con fuente y carga.

Figura 19.75: red g alimentada por Vs con Zs y cargada con ZL. Las ecuaciones son I1 = g11·V1 + g12·I2 y V2 = g21·V1 +
g22·I2 = −ZL·I2. De la segunda, V1 = −(ZL + g22)·I2/g21; en la primera, I1 = −(g11·ZL + Δg)·I2/g21, de donde I2/I1. Con
Vs = V1 + Zs·I1 = (1 + g11·Zs)·V1 + g12·Zs·I2 se llega a V2/Vs. Las respuestas son las fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'I2/I1': '$\\frac{-\\mathbf{g}_{21}}{\\mathbf{g}_{11}\\mathbf{Z}_L + \\Delta_g}$',
        'V2/Vs': (
            '$\\frac{\\mathbf{g}_{21}\\mathbf{Z}_L}{(1 + \\mathbf{g}_{11}\\mathbf{Z}_s)(\\mathbf{g}_{22} + '
            '\\mathbf{Z}_L) - \\mathbf{g}_{21}\\mathbf{g}_{12}\\mathbf{Z}_s}$'
        ),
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

"""Problema 19.55 (Alexander y Sadiku, 3.ª ed., sección 19.6): parámetros g desde los z.

De V1 = z11·I1 + z12·I2 sale I1 = V1/z11 − (z12/z11)·I2, y en la segunda ecuación z, V2 = (z21/z11)·V1 + (Δz/z11)·I2.
Las respuestas son las fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'g11 [S]': '$\\frac{1}{\\mathbf{z}_{11}}$',
        'g12': '$-\\frac{\\mathbf{z}_{12}}{\\mathbf{z}_{11}}$',
        'g21': '$\\frac{\\mathbf{z}_{21}}{\\mathbf{z}_{11}}$',
        'g22 [Ω]': '$\\frac{\\Delta_z}{\\mathbf{z}_{11}}$',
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

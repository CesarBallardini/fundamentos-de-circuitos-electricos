"""Problema 19.14 (Alexander y Sadiku, 3.ª ed., sección 19.2): equivalente de Thevenin en la salida de una red z.

Figura 19.75: una red z alimentada por Vs con Zs en el puerto 1. Con I2 = 0, V1 = z11·I1 y Vs = (Zs + z11)·I1, así que
VTh = z21·I1 = z21·Vs/(z11 + Zs). Con Vs = 0, V1 = −Zs·I1; la primera ecuación da I1 = −z12·I2/(z11 + Zs), y la
segunda, V2/I2 = z22 − z12·z21/(z11 + Zs). Las respuestas son las fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'ZTh': ('$\\mathbf{z}_{22} - \\frac{\\mathbf{z}_{12}\\mathbf{z}_{21}}{\\mathbf{z}_{11} + \\mathbf{Z}_s}$'),
        'VTh': '$\\frac{\\mathbf{z}_{21}}{\\mathbf{z}_{11} + \\mathbf{Z}_s}\\mathbf{V}_s$',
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

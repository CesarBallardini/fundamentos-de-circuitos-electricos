"""Problema 17.49 (Alexander y Sadiku, 3.ª ed., sección 17.5): valor eficaz de la onda del problema 17.5.

z vale 1 en medio período y −2 en el otro. a) Integración directa: z² vale 1 y 4 durante medio período cada
uno. b) Parseval con la cd y las cinco primeras armónicas no nulas (n = 1, 3, 5, 7, 9): Zrms² = a0² + Σ bn²/2, con
a0 = −1/2 y bn = 6/(nπ).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    exacto = np.sqrt((1 + 4) / 2)
    n = np.arange(1, 10, 2)
    bn = 6 / (n * np.pi)
    estimado = np.sqrt((-0.5) ** 2 + np.sum(bn**2) / 2)
    return {
        'a) Zrms': float(exacto),
        'b) Zrms con cd y n = 1, 3, 5, 7, 9': float(estimado),
        'c) error [%]': float(100 * (estimado / exacto - 1)),
    }


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

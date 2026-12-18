"""Problema 13.31 (Alexander y Sadiku, 3.ª ed., sección 13.4): redes T y Π equivalentes.

L1 = 15 H y L2 = 20 H con los puntos arriba y M = 5 H. T: La = L1 − M, Lb = L2 − M (ramas serie) y Lc = M
(común). Π: LA = (L1L2 − M²)/(L2 − M) y LB = (L1L2 − M²)/(L1 − M) en paralelo con cada puerto, y LC = (L1L2 − M²)/M
en serie. Los puntos del mismo lado dan M positiva.
"""

import sys


def texto(valor):
    """Cómo se imprime un valor: un complejo como a+bj, sin residuos de redondeo; una lista, separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(x) for x in valor)
    if isinstance(valor, complex):
        tope = 1e-9 * abs(valor)
        valor = complex(*(0.0 if abs(x) <= tope else x for x in (valor.real, valor.imag)))
    return f'{valor:.6g}'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L1, L2, M = 15.0, 20.0, 5.0
    d = L1 * L2 - M**2
    return {'T: La, Lb, Lc [H]': [L1 - M, L2 - M, M], 'Π: LA, LB, LC [H]': [d / (L2 - M), d / (L1 - M), d / M]}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

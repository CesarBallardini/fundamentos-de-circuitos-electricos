"""Problema de práctica 6.7 (Alexander y Sadiku, 3.ª ed., sección 6.3, p. 225): tensiones en una red serie-paralelo.

Figura 6.20: fuente de 60 V, 40 µF en serie (v1) hasta el nodo a; de a bajan 20 µF (v2) y sale 60 µF (v3) hasta el
nodo b, del que bajan 30 µF (v4). Todos descargados al principio: los capacitores en serie llevan la misma carga.

Respuesta del libro: v1 = 30 V, v2 = 30 V, v3 = 10 V, v4 = 20 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""

    def serie(a, b):
        return a * b / (a + b)

    Cs = serie(60e-6, 30e-6)  # F, rama de 60 y 30 µF
    Cp = 20e-6 + Cs  # F, paralelo con 20 µF
    Ceq = serie(40e-6, Cp)  # F
    q = Ceq * 60.0  # C, carga del capacitor de 40 µF
    v1 = q / 40e-6
    v2 = 60.0 - v1  # tensión del paralelo
    q34 = Cs * v2  # C, carga de la rama de 60 y 30 µF
    return {
        'Ceq [µF]': Ceq * 1e6,
        'q [µC]': q * 1e6,
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': q34 / 60e-6,
        'v4 [V]': q34 / 30e-6,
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

"""Problema de práctica 4.12 (Alexander y Sadiku, 3.ª ed., sección 4.6, p. 148): Norton con una fuente controlada.

Circuito de la figura 4.45: en el nodo n, 6 Ω a tierra y una fuente de 10 A que inyecta; una fuente controlada 2vx
con el + en n y el − en el terminal a; 2 Ω de a a b (la referencia), con la tensión vx.

Planteo: vx = va, así que vn = 3va. LCK en el supernodo {n, a} con una corriente de prueba ip en a; IN con a en
corto (vx = 0 anula la fuente controlada y vn = 0).

Respuesta del libro: RN = 1 Ω, IN = 10 A.
"""

import sys

import numpy as np


def resolver():
    """VTh, IN y RN entre a y b, con la unidad en la clave."""
    # fmt: off
    #              vn     va
    G = np.array([[1/6,   1/2],   # supernodo {n, a}: vn/6 + va/2 = 10 + ip
                  [1,    -3]])    # fuente controlada: vn − va = 2va
    # fmt: on
    v_th = np.linalg.solve(G, np.array([10.0, 0.0]))[1]
    r_th = np.linalg.solve(G, np.array([11.0, 0.0]))[1] - v_th
    vn_cc = 3 * 0.0  # con a en corto, va = 0 y vn = 3va = 0
    return {
        'VTh [V]': v_th,
        'IN [A]': 10 - vn_cc / 6,
        'RN [Ω]': r_th,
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

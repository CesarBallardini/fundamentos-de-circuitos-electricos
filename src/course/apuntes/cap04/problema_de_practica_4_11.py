"""Problema de práctica 4.11 (Alexander y Sadiku, 3.ª ed., sección 4.6, p. 147): equivalente de Norton.

Circuito de la figura 4.42: fuente de 15 V y 3 Ω hasta el nodo m; en m, una fuente de 4 A que inyecta; 3 Ω de m al
terminal a; 6 Ω de a a b (la referencia).

Planteo: RN con las fuentes apagadas, (3 + 3) ∥ 6; IN con a y b en corto, por la LCK en m; VTh con los terminales
abiertos, para comprobar VTh = IN·RN.

Respuesta del libro: RN = 4 Ω (errata: es 3 Ω), IN = 4.5 A.
"""

import sys

import numpy as np


def resolver():
    """RN, IN y VTh entre a y b, con la unidad en la clave."""
    r_n = 1 / (1 / (3 + 3) + 1 / 6)  # Ω
    vm_cc = (15 / 3 + 4) / (1 / 3 + 1 / 3)  # V, nodo m con a en corto: (vm − 15)/3 + vm/3 = 4
    # fmt: off
    #              vm           va
    G = np.array([[1/3 + 1/3,  -1/3],         # nodo m: (vm − 15)/3 + (vm − va)/3 = 4
                  [-1/3,        1/3 + 1/6]])  # nodo a: (va − vm)/3 + va/6 = 0
    # fmt: on
    _, v_th = np.linalg.solve(G, np.array([15 / 3 + 4, 0.0]))
    return {
        'RN [Ω]': r_n,
        'IN [A]': vm_cc / 3,
        'VTh [V]': v_th,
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

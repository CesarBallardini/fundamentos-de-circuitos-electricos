"""Problema de práctica 4.3 (Alexander y Sadiku, 3.ª ed., sección 4.3, p. 132): superposición con dos fuentes.

Circuito de la figura 4.8: a la izquierda, 2 Ω con la tensión vo (nodo o); 3 Ω del nodo o al nodo m; en m, una
fuente de 8 A que inyecta desde tierra; 5 Ω del nodo m al terminal + de la fuente de 20 V (nodo r).

Planteo: LCK en o y en m; la fuente de 20 V entra al lado derecho como 20/5 en el nodo m. El mismo sistema se
resuelve con cada fuente sola y con las dos.

Respuesta del libro: vo = 12 V.
"""

import sys

import numpy as np


def resolver():
    """Resuelve el sistema nodal con cada fuente sola y con las dos, y devuelve vo, con la unidad en la clave."""
    # fmt: off
    #              vo           vm
    G = np.array([[1/2 + 1/3,  -1/3],         # nodo o: vo/2 + (vo − vm)/3 = 0
                  [-1/3,        1/3 + 1/5]])  # nodo m: (vm − vo)/3 + (vm − E)/5 = I
    # fmt: on

    def vo(corriente, tension):
        return np.linalg.solve(G, np.array([0.0, corriente + tension / 5]))[0]

    return {
        'vo por 8 A [V]': vo(8.0, 0.0),
        'vo por 20 V [V]': vo(0.0, 20.0),
        'vo [V]': vo(8.0, 20.0),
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

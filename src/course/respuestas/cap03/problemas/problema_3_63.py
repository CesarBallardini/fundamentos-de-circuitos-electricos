"""Problema 3.63 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos fuentes controladas, por nodos.

Figura 3.107: 50 V (+ en S) y 10 Ω hasta T (ix, de S a T); del nodo N suben a T una fuente de 3 A y la controlada
vx/4; 2 Ω de N a tierra (vx = vN); 5 Ω de T a U y una fuente controlada 4ix (+ en U) a tierra. Por nodos es más
corto: LCK en N, vN/2 + 3 + vN/4 = 0, y LCK en T con vU = 4ix = 0.4(50 − vT):
(vT − 50)/10 − 3 − vN/4 + (vT − vU)/5 = 0.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vx = -3 / (1 / 2 + 1 / 4)  # LCK en N
    vT = (50 / 10 + 3 + vx / 4 + 0.4 * 50 / 5) / (1 / 10 + 1 / 5 + 0.4 / 5)  # LCK en T
    return {
        'vx [V]': vx,
        'ix [A]': (50 - vT) / 10,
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

"""Problema 2.8 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK en cuatro nodos.

Figura 2.72, con nombres propios: A arriba a la izquierda, N en el interior, P abajo a la izquierda y Q abajo a
la derecha. Corrientes, en mA: 8 de P a A, 12 de A a Q (por el contorno), 9 de Q a P, i1 de A a N, i2 de P a N e
i3 de N a Q. La LCK en A da i1, en Q da i3 y en N da i2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i1 = 8.0 - 12.0  # nodo A: entra 8, salen 12 e i1
    i3 = 9.0 - 12.0  # nodo Q: entran 12 e i3, sale 9
    i2 = i3 - i1  # nodo N: entran i1 e i2, sale i3
    return {'i1 [mA]': i1, 'i2 [mA]': i2, 'i3 [mA]': i3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

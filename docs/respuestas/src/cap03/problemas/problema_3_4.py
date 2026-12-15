"""Problema 3.4 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): dos nodos acoplados por una fuente de corriente.

Figura 3.53: nodo A con 4 A que entran, 5 Ω (I1) y 10 Ω (I2) a tierra; nodo B con 10 Ω (I3) y 5 Ω (I4) a tierra y
5 A que entran; una fuente de 2 A lleva corriente de B hacia A. Los dos nodos sólo se acoplan por esa fuente: la
LCK de cada uno se resuelve por separado.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    va = (4 + 2) / (1 / 5 + 1 / 10)  # LCK en A: entran 4 A y 2 A
    vb = (5 - 2) / (1 / 10 + 1 / 5)  # LCK en B: entran 5 A y salen 2 A
    return {
        'I1 [A]': va / 5,
        'I2 [A]': va / 10,
        'I3 [A]': vb / 10,
        'I4 [A]': vb / 5,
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

"""Problema 2.9 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK en seis nodos.

Figura 2.73: esquinas superiores TL y TR, nodos A y B en el medio, esquinas inferiores BL y C. Corrientes, en A:
8 de TR a TL, 2 de A a TL, 10 de TL a BL (arco izquierdo), i1 de BL a A, 12 de A a B, i2 de B a TR, 14 de B a C,
4 de C a BL e i3 de C a TR (arco derecho). La LCK en A, B y TR da las tres incógnitas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i1 = 2.0 + 12.0  # nodo A: entra i1, salen 2 y 12
    i2 = 12.0 - 14.0  # nodo B: entra 12, salen i2 y 14
    i3 = 8.0 - i2  # nodo TR: entran i2 e i3, sale 8
    return {'i1 [A]': i1, 'i2 [A]': i2, 'i3 [A]': i3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

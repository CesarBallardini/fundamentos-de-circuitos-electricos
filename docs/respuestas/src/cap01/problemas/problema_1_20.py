"""Problema 1.20 (Alexander y Sadiku, 3.ª ed., sección 1.6): tensión Vo.

Figura 1.31, nodos 0, A, B y C. Fuente de 30 V entre A y 0 (+ en A); elemento de 12 V de A a B (+ en A); elemento
Vo entre B y 0 (+ en B, 3 A hacia abajo); dos elementos de 28 V en paralelo de B a C (+ en B), con Io = 2 A y 1 A;
fuente de tensión dependiente 5Io entre C y 0, con el − en C. LTK en la malla de la izquierda: 30 = 12 + Vo; la
tensión del nodo C se obtiene de la fuente dependiente.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Io = 2.0  # A
    return {'Vo [V]': 30.0 - 12.0, 'V(C) [V]': -5 * Io}  # el − de la fuente 5Io está en C


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 6.13 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensiones de dos capacitores en cd.

Figura 6.49: del nodo 1 bajan 30 Ω y C1 (v1); de 1 a 2, 10 Ω; de 2 a la fuente de 60 V (+ arriba), 20 Ω; de 2
sale 50 Ω hasta el nodo 3, del que baja C2 (v2). En cd los capacitores se abren: el resistor de 50 Ω no lleva
corriente y la malla 60 V–20 Ω–10 Ω–30 Ω lleva i = 60/60 A; v1 = 30i y v2 = v(2) = 60 − 20i.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = 60.0 / (20 + 10 + 30)  # A, capacitores abiertos
    return {'v1 [V]': 30 * i, 'v2 [V]': 60 - 20 * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 2.61 (Alexander y Sadiku, 3.ª ed., sección 2.8): el par de lámparas más barato.

Una fuente que entrega 70 W alimenta dos lámparas en paralelo, elegidas entre tres tipos: 80 Ω (0.60 USD), 90 Ω
(0.90 USD) y 100 Ω (0.75 USD). La corriente debe quedar en 1.2 A ± 5 % al menor costo. Con la potencia fija,
I = √(70/R) para el paralelo R de las dos lámparas. Se prueban los seis pares posibles.
"""

import itertools
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tipos = {'R1': (80.0, 0.60), 'R2': (90.0, 0.90), 'R3': (100.0, 0.75)}  # resistencia [Ω], costo [USD]
    mejor = None
    for x, y in itertools.combinations_with_replacement(tipos, 2):
        R = 1.0 / (1.0 / tipos[x][0] + 1.0 / tipos[y][0])
        i = math.sqrt(70.0 / R)
        costo = tipos[x][1] + tipos[y][1]
        if abs(i - 1.2) <= 0.05 * 1.2 and (mejor is None or costo < mejor[2]):
            mejor = (f'{x} y {y}', i, costo)
    return {'lámparas': mejor[0], 'I [A]': mejor[1], 'costo [USD]': mejor[2]}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

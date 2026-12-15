"""Problema 2.14 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK con potenciales de nodo.

Figura 2.78: nodo T arriba, ML, MC y MR en la fila del medio y 0 abajo. Elementos: 3 V (+ en T, − en ML),
4 V (− en ML, + en 0), V3 (+ en ML, − en MC), V1 (+ en T, − en MC), V4 (+ en MC, − en 0), 2 V (+ en MC, − en MR),
V2 (− en T, + en MR) y 5 V (+ en MR, − en 0). Las fuentes conocidas fijan los potenciales de nodo desde la
referencia, y cada incógnita es una diferencia de potenciales.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    MR = 5.0  # potenciales de nodo, V
    MC = MR + 2.0
    ML = -4.0
    T = ML + 3.0
    return {'V1 [V]': T - MC, 'V2 [V]': MR - T, 'V3 [V]': ML - MC, 'V4 [V]': MC}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

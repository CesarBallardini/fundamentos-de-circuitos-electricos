"""Problema 2.15 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK con una fuente controlada por corriente.

Figura 2.79: la fuente de 12 V (nodo a) y un resistor de 12 Ω con la tensión v llevan al nodo n, que está a
2 V por el elemento de 2 V, recorrido por ix. Del nodo n, el elemento de 8 V (+ en n, − en m) y la fuente
controlada 3ix (+ en m) cierran la malla derecha. LTK: v = 12 − 2 en la malla izquierda y 2 = 8 + 3ix en la
derecha.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    n = 2.0  # tensión del nodo n, V
    ix = (n - 8.0) / 3.0  # malla derecha: 2 = 8 + 3ix
    return {'v [V]': 12.0 - n, 'ix [A]': ix}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

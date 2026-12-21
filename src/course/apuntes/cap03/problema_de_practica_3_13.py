"""Problema de práctica 3.13 (Alexander y Sadiku, 3.ª ed., sección 3.9, p. 112): una carga en el colector.

Circuito de la figura 3.45: fuente de 1 V y 120 kΩ hasta la base; emisor a la referencia; el colector es el nodo de
salida, con 20 kΩ a una fuente de 10 V y 20 kΩ de carga a la referencia (corriente Io hacia abajo, tensión vo).
Transistor en modo activo, β = 80 y VBE = 0.7 V.

Planteo: LTK en el lazo de entrada, −1 + 120k·IB + VBE = 0; IC = βIB; LCK en el colector,
(10 − vo)/20k = IC + vo/20k; Io = vo/20k.

Respuesta del libro: vo = 3 V, Io = 150 μA.
"""

import sys


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    beta = 80
    IB = (1 - 0.7) / 120e3  # lazo de entrada, A
    IC = beta * IB
    vo = (10 - 20e3 * IC) / 2  # LCK en el colector
    Io = vo / 20e3
    return {
        'IB [μA]': IB * 1e6,
        'IC [μA]': IC * 1e6,
        'vo [V]': vo,
        'Io [μA]': Io * 1e6,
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

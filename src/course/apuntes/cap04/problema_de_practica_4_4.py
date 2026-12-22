"""Problema de práctica 4.4 (Alexander y Sadiku, 3.ª ed., sección 4.3, p. 134): superposición con fuente controlada.

Circuito de la figura 4.11: fuente de 10 V con 20 Ω en serie hasta el nodo x (tensión vx); en x, una fuente de 2 A
y una fuente controlada de 0.1vx que inyectan desde tierra, y un resistor de 4 Ω a tierra.

Planteo: una sola LCK, (vx − E)/20 + vx/4 = I + 0.1vx; la fuente controlada queda en el coeficiente de vx y no se
apaga. Se resuelve con cada fuente independiente sola y con las dos.

Respuesta del libro: vx = 12.5 V.
"""

import sys


def resolver():
    """Resuelve la LCK del nodo x con cada fuente sola y con las dos, y devuelve vx, con la unidad en la clave."""
    g = 1 / 20 + 1 / 4 - 0.1  # S: la fuente controlada resta su ganancia de la conductancia del nodo

    def vx(tension, corriente):
        return (tension / 20 + corriente) / g

    return {
        'vx por 10 V [V]': vx(10.0, 0.0),
        'vx por 2 A [V]': vx(0.0, 2.0),
        'vx [V]': vx(10.0, 2.0),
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

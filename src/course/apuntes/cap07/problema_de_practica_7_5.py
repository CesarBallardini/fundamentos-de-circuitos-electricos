"""Problema de práctica 7.5 (Alexander y Sadiku, 3.ª ed., sección 7.3, p. 265): se abre la fuente de corriente.

Figura 7.22: la fuente de 6 A llega por un interruptor, que se abre en t = 0, al nodo a; de a bajan 4 Ω (io hacia
abajo); entre a y b están en paralelo un resistor de 3 Ω y el inductor de 1 H (i de a hacia b); de b baja el resistor
de 2 Ω, con vo (+ arriba).

Planteo: para t < 0 el inductor anula al resistor de 3 Ω y la fuente se divide entre 4 Ω y 2 Ω; para t > 0 el
inductor ve 3 ∥ (2 + 4) Ω, y la corriente que vuelve por la serie de 2 Ω y 4 Ω es la tercera parte de i.

Respuesta del libro: i = 4 A, io = 2 A, vo = 8 V para t < 0; i = 4e^(−2t) A, io = −(4/3)e^(−2t) A,
vo = (8/3)e^(−2t) V para t > 0.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 1.0
    i0 = 6.0 * 4.0 / (4.0 + 2.0)  # el inductor lleva la corriente de la rama de 2 Ω
    io_antes = 6.0 - i0
    vo_antes = 2.0 * i0
    R_Th = par(3.0, 2.0 + 4.0)
    tau = L / R_Th
    i_serie = i0 * 3.0 / (3.0 + 6.0)  # parte de i que vuelve por 2 Ω y 4 Ω
    return {
        'i(0−) [A]': i0,
        'io(0−) [A]': io_antes,
        'vo(0−) [V]': vo_antes,
        'τ [s]': tau,
        'io(0+) [A]': -i_serie,
        'vo(0+) [V]': 2.0 * i_serie,
        'i(1 s) [A]': i0 * math.exp(-1.0 / tau),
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

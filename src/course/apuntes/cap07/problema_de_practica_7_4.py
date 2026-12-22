"""Problema de práctica 7.4 (Alexander y Sadiku, 3.ª ed., sección 7.3, p. 264): la fuente de corriente se desconecta.

Figura 7.18: la fuente de 5 A llega por un interruptor, que se abre en t = 0, al nodo t; de t bajan 8 Ω a tierra y
12 Ω hasta el nodo m; de m bajan 5 Ω y el inductor de 2 H (i hacia abajo) a tierra.

Planteo: para t < 0 el inductor es un cortocircuito que anula el resistor de 5 Ω, y la corriente de la fuente se
divide entre 8 Ω y 12 Ω; para t > 0 el inductor ve 5 ∥ (12 + 8) Ω.

Respuesta del libro: i = 2e^(−2t) A, t > 0.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 2.0
    i0 = 5.0 * 8.0 / (8.0 + 12.0)  # divisor de corriente entre 8 Ω y 12 Ω
    R_Th = par(5.0, 12.0 + 8.0)
    tau = L / R_Th
    return {'i(0) [A]': i0, 'R_Th [Ω]': R_Th, 'τ [s]': tau, 'i(1 s) [A]': i0 * math.exp(-1.0 / tau)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

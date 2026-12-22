"""Problema de práctica 7.3 (Alexander y Sadiku, 3.ª ed., sección 7.3, p. 263): inductor con una fuente controlada.

Figura 7.15: el inductor de 1/6 H (i hacia abajo) va del nodo 1 a tierra; un resistor de 3 Ω (vx, + a la izquierda)
une el nodo 1 con el nodo a; de a bajan un resistor de 1 Ω en serie con la fuente controlada 2vx (+ arriba) y un
resistor de 5 Ω. i(0) = 5 A.

Planteo: se reemplaza el inductor por una fuente de prueba de 1 V entre el nodo 1 y tierra; la LCK en a da va, la
corriente por 3 Ω da i y R_eq = −v1/i (la corriente i baja por el inductor, contra la de la fuente de prueba).

Respuesta del libro: i = 5e^(−53t) A, vx = −15e^(−53t) V.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L, i0 = 1.0 / 6.0, 5.0
    v1 = 1.0  # fuente de prueba en lugar del inductor
    # LCK en a, con vx = v1 − va: (va − v1)/3 + (va − 2vx)/1 + va/5 = 0
    va = (v1 / 3.0 + 2.0 * v1) / (1.0 / 3.0 + 1.0 + 2.0 + 1.0 / 5.0)
    i = (va - v1) / 3.0  # corriente de a hacia el nodo 1, la que baja por el inductor
    R_eq = -v1 / i
    tau = L / R_eq
    return {
        'R_eq [Ω]': R_eq,
        'τ [s]': tau,
        'vx(0) [V]': -3.0 * i0,  # vx = v1 − va = −3i
        'i(10 ms) [A]': i0 * math.exp(-10e-3 / tau),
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

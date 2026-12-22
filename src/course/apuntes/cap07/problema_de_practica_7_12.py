"""Problema de práctica 7.12 (Alexander y Sadiku, 3.ª ed., sección 7.6, p. 282): se abre el cortocircuito de una rama.

Figura 7.52: la fuente de 3 A (hacia arriba) y un resistor de 10 Ω están entre el nodo r y tierra; el inductor de
1.5 H une r con el nodo l, con i de r hacia l; de l bajan un resistor de 5 Ω y un interruptor, cerrado hasta t = 0.

Planteo: para t < 0 el interruptor y el inductor dejan sin tensión al resistor de 10 Ω y toda la corriente de la
fuente pasa por el inductor; para t > 0 el inductor queda en serie con 5 Ω, y esa serie en paralelo con 10 Ω.

Respuesta del libro: i = (2 + e^(−10t)) A, t > 0.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 1.5
    i0 = 3.0
    i_inf = 3.0 * 10.0 / (10.0 + 5.0)  # divisor de corriente
    tau = L / (5.0 + 10.0)
    return {
        'i(0) [A]': i0,
        'i(∞) [A]': i_inf,
        'τ [s]': tau,
        'i(0.1 s) [A]': i_inf + (i0 - i_inf) * math.exp(-0.1 / tau),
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

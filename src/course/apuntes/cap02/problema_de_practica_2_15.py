"""Problema de práctica 2.15 (Alexander y Sadiku, 3.ª ed., sección 2.7, p. 58): un puente con una delta.

Figura 2.54: una fuente de 100 V entre a y b alimenta, por un resistor de 13 Ω, el nodo superior p de un puente; de p
bajan 24 Ω al nodo central m y 10 Ω al nodo q; entre m y q hay 20 Ω; de m y de q bajan 30 Ω y 50 Ω a b. La delta
p-m-q (24, 10, 20 Ω) se transforma en estrella (ecuaciones 2.49-2.51) y el resto se reduce por serie y paralelo.

Respuesta del libro: Rab = 40 Ω, i = 2.5 A.
"""

import sys


def paralelo(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1 / sum(1 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    r_pm, r_pq, r_mq = 24.0, 10.0, 20.0  # Ω, la delta
    suma = r_pm + r_pq + r_mq
    r_p = r_pm * r_pq / suma  # rama de la estrella hacia p
    r_m = r_pm * r_mq / suma  # hacia m
    r_q = r_pq * r_mq / suma  # hacia q
    rab = 13 + r_p + paralelo(r_m + 30, r_q + 50)
    return {'Rab [Ω]': rab, 'i [A]': 100 / rab}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

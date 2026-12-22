"""Problema de práctica 4.6 (Alexander y Sadiku, 3.ª ed., sección 4.4, p. 137): reducción por transformaciones.

Circuito de la figura 4.19: en el nodo 1, 6 Ω y 3 Ω a tierra y una fuente de 5 A que inyecta; una fuente de 5 V (+ a
la derecha) del nodo 1 al nodo 2; en el nodo 2, 7 Ω a tierra (con io hacia abajo) y una fuente de 3 A que inyecta;
1 Ω del nodo 2 al nodo 3 y 4 Ω del nodo 3 a tierra.

Planteo: 5 A con 6 Ω ∥ 3 Ω = 2 Ω pasa a 10 V en serie con 2 Ω; con los 5 V, 15 V en serie con 2 Ω, que vuelve a la
forma de corriente, 7.5 A con 2 Ω. En el nodo 2 quedan 7.5 A + 3 A sobre 2 Ω ∥ 7 Ω ∥ (1 + 4) Ω.

Respuesta del libro: io = 1.78 A.
"""

import sys


def resolver():
    """Aplica las transformaciones y devuelve la resistencia equivalente del nodo 2 e io, con la unidad en la clave."""
    r1 = 1 / (1 / 6 + 1 / 3)  # Ω, 6 ∥ 3
    e1 = 5 * r1 + 5  # V: la fuente de 5 A pasa a 10 V, más la fuente de 5 V
    i_total = e1 / r1 + 3  # A inyectados en el nodo 2
    r_eq = 1 / (1 / r1 + 1 / 7 + 1 / (1 + 4))  # Ω
    return {
        'Req [Ω]': r_eq,
        'io [A]': i_total * r_eq / 7,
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

"""Ejemplo 8.15 (Alexander y Sadiku, 3.ª ed., sección 8.10, pp. 351–352): dual de un circuito de tres mallas.

El original tiene tres mallas: la fuente de 10 V en la malla 1, el capacitor de 2 F entre las mallas 1 y 2, el
inductor de 5 H en la malla 2, el resistor de 20 Ω entre las mallas 2 y 3 y la fuente de 3 A en la malla 3. Cada
elemento pasa a su dual, con el mismo número: R ohms → 1/R ohms, L ↔ C, fuente de tensión ↔ fuente de corriente.

Respuesta del libro (figura 8.49b): fuente de 10 A, inductor de 2 H, capacitor de 5 F, resistor de 1/20 Ω y fuente
de 3 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V, C, L, R, i_s = 10.0, 2.0, 5.0, 20.0, 3.0  # V, F, H, Ω, A del original
    return {
        'fuente de corriente [A]': V,  # nodo 1
        'inductor [H]': C,  # entre los nodos 1 y 2
        'capacitor [F]': L,  # nodo 2
        'resistor [Ω]': 1 / R,  # entre los nodos 2 y 3
        'fuente de tensión [V]': i_s,  # nodo 3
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

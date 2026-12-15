"""Ejemplo 8.14 (Alexander y Sadiku, 3.ª ed., sección 8.10, p. 351): dual de un circuito de dos mallas.

El original tiene dos mallas: la fuente de 6 V, 2 Ω y un interruptor que se cierra en t = 0 sólo en la malla 1; el
inductor de 2 H compartido; el capacitor de 10 mF sólo en la malla 2. En el dual, cada malla es un nodo y cada
elemento, su dual: R ohms → 1/R ohms, L henrys → L faradios, C faradios → C henrys, fuente de tensión → fuente de
corriente (y el interruptor en serie que se cierra, uno en paralelo que se abre).

Respuesta del libro (figura 8.45b): fuente de 6 A, 0.5 Ω y un interruptor que se abre entre el nodo 1 y tierra;
2 F entre los nodos 1 y 2; 10 mH del nodo 2 a tierra.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V, R, L, C = 6.0, 2.0, 2.0, 10e-3  # V, Ω, H, F del original
    return {
        'fuente de corriente [A]': V,  # entre el nodo 1 y tierra
        'resistor [Ω]': 1 / R,  # entre el nodo 1 y tierra
        'capacitor [F]': L,  # entre los nodos 1 y 2: el inductor compartido
        'inductor [mH]': C * 1e3,  # del nodo 2 a tierra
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

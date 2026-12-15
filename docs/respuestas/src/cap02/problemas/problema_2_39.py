"""Problema 2.39 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): dos redes con conductores que unen nodos.

Figura 2.103. a) Entre los terminales T y B: 2 kΩ de T a M, 1 kΩ de M a T (por el conductor derecho), 2 kΩ
de M a B y 1 kΩ de T a B. b) 4 kΩ del terminal A a N, que el conductor une con el terminal inferior; 6 kΩ de A a C,
12 kΩ de N a C y 12 kΩ de C al terminal inferior. Identificados los nodos, se reduce serie-paralelo.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) Req [kΩ]': par(par(2.0, 1.0) + 2.0, 1.0),
        'b) Req [kΩ]': par(4.0, 6.0 + par(12.0, 12.0)),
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

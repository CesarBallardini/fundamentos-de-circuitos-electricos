"""Problema 2.44 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): un conductor que pone resistores en paralelo.

Figura 2.108: el terminal a está unido por arriba al nodo C; 20 Ω de a a M, 20 Ω de M a C, 10 Ω de M a b y 5 Ω
de C a b. Como a y C son el mismo nodo, los dos de 20 Ω quedan en paralelo: Rab = 5 ∥ (20 ∥ 20 + 10).
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Rab [Ω]': par(5.0, par(20.0, 20.0) + 10.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

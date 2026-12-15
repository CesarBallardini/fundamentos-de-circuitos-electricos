"""Problema 2.38 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): resistencia vista por la fuente.

Figura 2.102: la fuente de 40 V y un resistor de 5 Ω (io) llegan a A; de A a la referencia, 15 Ω, 60 Ω y la
rama 6 Ω ∥ 12 Ω en serie con 20 Ω ∥ 80 Ω.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Req = 5.0 + par(15.0, 60.0, par(6.0, 12.0) + par(20.0, 80.0))
    return {'Req [Ω]': Req, 'io [A]': 40.0 / Req}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

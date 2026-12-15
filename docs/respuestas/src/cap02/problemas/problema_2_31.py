"""Problema 2.31 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): corrientes de un paralelo de tres resistores.

Figura 2.95: la fuente de 40 V y un resistor de 3 Ω (i1) alimentan 4 Ω (i2), 1 Ω (i4) y 2 Ω (i5) en paralelo;
i3 = i4 + i5. Se reduce el paralelo, se halla i1 y la tensión común da cada corriente.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Rp = par(4.0, 1.0, 2.0)
    i1 = 40.0 / (3.0 + Rp)
    v = i1 * Rp  # tensión del paralelo
    return {'i1 [A]': i1, 'i2 [A]': v / 4.0, 'i3 [A]': v / 1.0 + v / 2.0, 'i4 [A]': v / 1.0, 'i5 [A]': v / 2.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

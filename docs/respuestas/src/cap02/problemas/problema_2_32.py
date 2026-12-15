"""Problema 2.32 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): divisor de corriente con cuatro resistores.

Figura 2.96: la fuente de 20 A alimenta 10 Ω (i4), 40 Ω (i3), 20 Ω (i2) y 30 Ω (i1); los cuatro van del nodo
central a la referencia, así que están en paralelo y la tensión común da cada corriente.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v = 20.0 * par(10.0, 40.0, 20.0, 30.0)  # tensión común, V
    return {'i1 [A]': v / 30.0, 'i2 [A]': v / 20.0, 'i3 [A]': v / 40.0, 'i4 [A]': v / 10.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

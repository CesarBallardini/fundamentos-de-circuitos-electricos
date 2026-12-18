"""Problema 7.74 (Alexander y Sadiku, 3.ª ed., sección 7.7): fuente de corriente en la entrada de un inversor.

La fuente is = 10u(t) µA atraviesa el paralelo 2 µF ∥ 50 kΩ hasta la entrada inversora; la realimentación es
10 kΩ. Toda la corriente is llega a la tierra virtual y sale por la realimentación: vo = −10 kΩ·is. El RC en serie
con la fuente sólo cambia la tensión del nodo de la fuente, no vo.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'vo(t), t > 0 [V]': -10e3 * 10e-6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

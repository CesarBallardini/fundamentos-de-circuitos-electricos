"""Problema 1.17 (Alexander y Sadiku, 3.ª ed., sección 1.6): potencia del elemento 3 en un circuito de cinco elementos.

Figura 1.28: se conocen las potencias absorbidas p1 = −250 W, p2 = 60 W, p4 = 45 W y p5 = 30 W. En un circuito
aislado la suma de las potencias absorbidas es cero, así que p3 = −(p1 + p2 + p4 + p5).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    conocidas = [-250.0, 60.0, 45.0, 30.0]  # p1, p2, p4, p5, W
    return {'p3 [W]': -sum(conocidas)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

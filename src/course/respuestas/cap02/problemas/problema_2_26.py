"""Problema 2.26 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): cuatro resistores en paralelo.

Figura 2.90: resistores de 2, 4, 8 y 16 Ω en paralelo; por el de 16 Ω circulan 2 A, así que la tensión común
es 32 V. ix es la corriente total, la suma de v/R, y la potencia total es v·ix.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v = 2.0 * 16.0  # tensión común, V
    ix = sum(v / R for R in (2.0, 4.0, 8.0, 16.0))
    return {'ix [A]': ix, 'p total [W]': v * ix}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

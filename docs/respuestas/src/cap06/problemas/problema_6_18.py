"""Problema 6.18 (Alexander y Sadiku, 3.ª ed., sección 6.3): red de capacitores iguales.

Figura 6.52, todos los capacitores de 4 µF. Dos nodos centrales, L y R, unidos por dos capacitores en paralelo; de
L al terminal a, un capacitor directo y otros dos en serie; lo mismo de R al terminal b. Cada lado vale
C ∥ (C serie C) = 6 µF y el centro C ∥ C = 8 µF; las tres partes van en serie.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    c = 4.0  # µF
    lado = c + serie(c, c)
    return {'Ceq [µF]': serie(lado, c + c, lado)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

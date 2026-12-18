"""Problema 2.35 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): un cable entre dos divisores.

Figura 2.99: la fuente de 50 V alimenta dos divisores, 70 Ω arriba y 20 Ω abajo, y 30 Ω arriba y 5 Ω abajo
(con Vo); un cable une sus puntos medios y lleva Io. Con el cable, 70 ∥ 30 queda en serie con 20 ∥ 5; la LCK en el
punto medio del primer divisor da Io.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vo = 50.0 * par(20.0, 5.0) / (par(70.0, 30.0) + par(20.0, 5.0))
    Io = (50.0 - Vo) / 70.0 - Vo / 20.0  # LCK en el punto medio del divisor de 70 Ω y 20 Ω
    return {'Vo [V]': Vo, 'Io [A]': Io}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

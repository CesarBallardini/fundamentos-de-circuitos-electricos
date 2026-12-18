"""Problema 4.6 (Alexander y Sadiku, 3.ª ed., sección 4.2): tabla de un circuito lineal.

Un circuito lineal sin fuentes internas da Vo = 4 V con Vs = 12 V: por linealidad Vo = k·Vs con k = 4/12, y
cada fila de la tabla se obtiene de esa recta. El encabezado de la tercera columna repite «Vs»; es la salida Vo.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    k = 4.0 / 12.0  # primer experimento: Vo/Vs
    return {
        'experimento 2: Vs [V]': 16.0 / k,
        'experimento 3: Vo [V]': 1.0 * k,
        'experimento 4: Vs [V]': -2.0 / k,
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

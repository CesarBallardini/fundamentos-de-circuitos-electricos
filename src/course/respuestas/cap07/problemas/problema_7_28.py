"""Problema 7.28 (Alexander y Sadiku, 3.ª ed., sección 7.4): gráfica de una suma de rampas y escalones.

i(t) = r(t) − r(t − 1) − u(t − 2) − r(t − 2) + r(t − 3) + u(t − 4). Se suman los términos en cada intervalo
entre instantes de cambio; la respuesta describe la gráfica tramo por tramo.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'i(t)': (
            '0 para t < 0, $t$ para 0 < t < 1, 1 para 1 < t < 2, $2-t$ para 2 < t < 3, −1 para 3 < t < 4, 0 para t > 4'
        ),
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

"""Problema 7.25 (Alexander y Sadiku, 3.ª ed., sección 7.4): gráficas de sumas de escalones y rampas.

a) i(t) = u(t − 2) + u(t + 2) y b) v(t) = r(t) − r(t − 3) + 4u(t − 5) − 8u(t − 8). Se suman los términos tramo
por tramo, en los instantes donde cambia alguno; la respuesta describe la gráfica con palabras.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) i(t)': '0 para t < −2, 1 para −2 < t < 2, 2 para t > 2 (dos saltos de 1)',
        'b) v(t)': 'rampa $t$ para 0 < t < 3, 3 para 3 < t < 5, 7 para 5 < t < 8, −1 para t > 8',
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

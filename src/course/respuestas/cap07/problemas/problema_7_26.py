"""Problema 7.26 (Alexander y Sadiku, 3.ª ed., sección 7.4): formas de onda escritas con escalones y rampas.

Figura 7.104: a) vale 1 entre −1 y 0 y −1 entre 0 y 1; b) salta a 2 en t = 2 y baja en línea recta hasta 0 en
t = 4; c) escalera de 2 (entre 2 y 4) y 4 (entre 4 y 6); d) salta a −1 en t = 1 y baja en línea recta hasta −2 en
t = 2, donde vuelve a 0. Saltos con escalones y cambios de pendiente con rampas desplazadas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) v1(t)': '$u(t+1) - 2u(t) + u(t-1)$',
        'b) v2(t)': '$2u(t-2) - r(t-2) + r(t-4)$',
        'c) v3(t)': '$2u(t-2) + 2u(t-4) - 4u(t-6)$',
        'd) v4(t)': '$-u(t-1) - r(t-1) + r(t-2) + 2u(t-2)$',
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

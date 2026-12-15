"""Problema 7.24 (Alexander y Sadiku, 3.ª ed., sección 7.4): señales por tramos con funciones singulares.

Cuatro señales: un escalón negativo de −5 en t = 0; dos pulsos de signo opuesto (−10 entre 1 y 3 y +10 entre 3 y
5); un trapecio que sube con pendiente 1 de t = 1 a 2, se mantiene en 1 hasta t = 3 y baja hasta 0 en t = 4; y una
señal que vale 2 antes de t = 0, −5 entre 0 y 1 y 0 después. Cada salto es un escalón con la altura del salto y
cada cambio de pendiente una rampa, desplazados al instante en que ocurren.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) v(t)': '$-5u(t)$',
        'b) i(t)': '$-10u(t-1) + 20u(t-3) - 10u(t-5)$',
        'c) x(t)': '$r(t-1) - r(t-2) - r(t-3) + r(t-4)$',
        'd) y(t)': '$2u(-t) - 5u(t) + 5u(t-1)$',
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

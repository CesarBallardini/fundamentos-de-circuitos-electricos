"""Problema de práctica 7.7 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 272): una forma de onda con rampas.

Figura 7.39: i(t) salta de 0 a 2 A en t = 0, baja con pendiente −2 A/s hasta −2 A en t = 2 s, sube con pendiente
2 A/s hasta 0 en t = 3 s y queda en cero.

Planteo: un escalón por el salto y una rampa por cada cambio de pendiente, de la altura del cambio:
i = 2u(t) − 2r(t) + 4r(t − 2) − 2r(t − 3).

Respuesta del libro: 2u(t) − 2r(t) + 4r(t − 2) − 2r(t − 3).
"""

import sys


def u(t):
    """Escalón unitario."""
    return 1.0 if t > 0 else 0.0


def r(t):
    """Rampa unitaria."""
    return t * u(t)


def i(t):
    """La forma de onda con funciones singulares."""
    return 2.0 * u(t) - 2.0 * r(t) + 4.0 * r(t - 2.0) - 2.0 * r(t - 3.0)


def resolver():
    """Valores de i en un punto de cada tramo, con la unidad en la clave."""
    return {f'i({t:g} s) [A]': i(t) for t in (-1.0, 0.5, 2.0, 2.5, 4.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

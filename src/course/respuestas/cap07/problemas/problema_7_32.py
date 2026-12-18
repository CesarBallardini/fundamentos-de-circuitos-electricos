"""Problema 7.32 (Alexander y Sadiku, 3.ª ed., sección 7.4): integrales de un escalón, una rampa y un impulso.

a) La integral de u(λ) entre 1 y t vale t − 1 para t > 0 y −1 para t < 0, es decir r(t) − 1 (respuesta en texto);
b) la de r(t − 1) entre 0 y 4 es el área del triángulo bajo la rampa entre 1 y 4, (4 − 1)²/2; c) la de
(t − 6)²δ(t − 2) entre 0 y 5 vale (2 − 6)², porque t = 2 está dentro del intervalo.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a)': '$t-1$ para t > 0 (y −1 para t < 0), es decir $r(t)-1$',
        'b)': (4.0 - 1.0) ** 2 / 2.0,
        'c)': (2.0 - 6.0) ** 2,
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

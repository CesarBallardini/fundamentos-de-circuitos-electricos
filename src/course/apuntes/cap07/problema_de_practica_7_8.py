"""Problema de práctica 7.8 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 273): una función por tramos.

h(t) vale 0 para t < 0, 4 entre 0 y 2, 6 − t entre 2 y 6, y 0 para t > 6.

Planteo: un escalón de 4 en t = 0, una rampa de pendiente −1 desde t = 2 y otra de pendiente +1 desde t = 6, que
anula la anterior: h = 4u(t) − r(t − 2) + r(t − 6). Se compara con la definición por tramos.

Respuesta del libro: 4u(t) − r(t − 2) + r(t − 6).
"""

import sys


def u(t):
    """Escalón unitario."""
    return 1.0 if t > 0 else 0.0


def r(t):
    """Rampa unitaria."""
    return t * u(t)


def h(t):
    """La función con funciones singulares."""
    return 4.0 * u(t) - r(t - 2.0) + r(t - 6.0)


def h_por_tramos(t):
    """La definición del enunciado."""
    if t < 0:
        return 0.0
    if t < 2:
        return 4.0
    if t < 6:
        return 6.0 - t
    return 0.0


def resolver():
    """Valores de h en un punto de cada tramo y la mayor diferencia con la definición por tramos."""
    resultado = {f'h({t:g})': h(t) for t in (-1.0, 1.0, 2.0, 4.0, 7.0)}
    puntos = [k / 100.0 for k in range(-100, 801) if k not in (0, 200, 600)]
    resultado['diferencia máxima'] = max(abs(h(t) - h_por_tramos(t)) for t in puntos)
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

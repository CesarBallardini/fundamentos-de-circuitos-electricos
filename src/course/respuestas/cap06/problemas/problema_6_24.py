"""Problema 6.24 (Alexander y Sadiku, 3.ª ed., sección 6.3): tensiones y energías de otra red de capacitores.

Figura 6.58: 90 V sobre 30 µF y, en paralelo, sobre 60 µF en serie con el nodo y; de y bajan 14 µF y la rama de
20 µF en serie con 80 µF (nodo z entre ellos). La rama 20–80 vale 16 µF; con 14 µF, 30 µF; en serie con 60 µF
quedan 20 µF, que llevan q = 20 µF·90 V. Tensiones con q/C y energías Cv²/2.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z = serie(20e-6, 80e-6)  # F
    y = 14e-6 + z
    q60 = serie(60e-6, y) * 90.0  # C
    vy = 90.0 - q60 / 60e-6
    q20 = z * vy
    v = {'30 µF': 90.0, '60 µF': q60 / 60e-6, '14 µF': vy, '20 µF': q20 / 20e-6, '80 µF': q20 / 80e-6}
    C = {'30 µF': 30e-6, '60 µF': 60e-6, '14 µF': 14e-6, '20 µF': 20e-6, '80 µF': 80e-6}
    resultado = {f'a) v {k} [V]': x for k, x in v.items()}
    resultado.update({f'b) w {k} [mJ]': 0.5 * C[k] * x**2 * 1e3 for k, x in v.items()})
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

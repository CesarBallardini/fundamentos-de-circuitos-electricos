"""Problema 6.23 (Alexander y Sadiku, 3.ª ed., sección 6.3): tensiones y energías de una red de capacitores.

Figura 6.57: 120 V sobre 4 µF en serie con el nodo x, del que bajan 2 µF y la rama de 6 µF en serie con 3 µF.
Ceq = 4 serie (2 + 2) = 2 µF y la carga total es 240 µC; la del 4 µF es esa, vx = 120 − v(4 µF) y la rama 6–3
lleva q = 2 µF·vx. Cada tensión es q/C y cada energía Cv²/2.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    rama = serie(6e-6, 3e-6)  # F
    q = serie(4e-6, 2e-6 + rama) * 120.0  # C, carga total
    v4 = q / 4e-6
    vx = 120.0 - v4  # sobre 2 µF y sobre la rama 6–3
    q63 = rama * vx
    v = {'4 µF': v4, '2 µF': vx, '6 µF': q63 / 6e-6, '3 µF': q63 / 3e-6}
    C = {'4 µF': 4e-6, '2 µF': 2e-6, '6 µF': 6e-6, '3 µF': 3e-6}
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

"""Problema 6.19 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitancia equivalente de una red de cinco nodos.

Figura 6.53 (en µF). Nodos a, P, Q, D y b: a–P 12; P–Q 80 y 40; P–b 12; Q–b 50; Q–D 30, 20 y 10; D–b 60. Desde la
derecha: Q–D vale 60, en serie con 60 da 30; con el 50 en paralelo, 80 entre Q y b; P–Q = 120 en serie con 80
da 48; más 12 da 60 entre P y b; en serie con el 12 de la entrada.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    qb = 50.0 + serie(30.0 + 20.0 + 10.0, 60.0)  # µF entre Q y b
    pb = 12.0 + serie(80.0 + 40.0, qb)  # µF entre P y b
    return {'Ceq [µF]': serie(12.0, pb)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

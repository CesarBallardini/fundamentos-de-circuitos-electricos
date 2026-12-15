"""Problema 4.58 (Alexander y Sadiku, 3.ª ed., secciones 4.5 y 4.6): resistencia vista por la carga.

Figura 4.124: vs (+ en p); R1 de p a m (ib); R2 de m a tierra; la fuente dependiente βib va del nodo de carga o
al nodo m; RL de o a tierra. La carga sólo se une a la red por la fuente βib. Con vs apagada y una tensión de prueba
en o, la LCK en m (con ib = −vm/R1) da vm·(1/R2 + (1 + β)/R1) = 0, cuya única solución es vm = 0: ib = 0, la
corriente de prueba βib es nula para cualquier tensión y RTh es infinita. El enunciado no da valores; el cálculo usa
unos cualesquiera, porque el resultado no depende de ellos.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r1, r2, beta = 1e3, 2e3, 100.0  # valores cualesquiera: el resultado no depende de ellos
    coeficiente = 1.0 / r2 + (1.0 + beta) / r1  # LCK en m: coeficiente · vm = 0
    vm = 0.0 / coeficiente  # única solución, porque el coeficiente no es nulo
    ib = -vm / r1
    i_prueba = beta * ib  # corriente que entra por el terminal de carga
    return {'RTh': '$\\infty$' if i_prueba == 0.0 else f'{1.0 / i_prueba:g}'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

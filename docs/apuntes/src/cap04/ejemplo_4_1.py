"""Ejemplo 4.1 (Alexander y Sadiku, 3.ª ed., sección 4.2, p. 129): linealidad con una fuente controlada.

Figura 4.2: dos mallas con corrientes horarias i1 e i2. La malla 1 tiene un resistor de 6 Ω a la izquierda, uno
de 2 Ω arriba (vx, + a la izquierda) y la rama central, un resistor de 4 Ω en serie con vs (+ arriba). La malla 2
tiene un resistor de 8 Ω arriba, la rama derecha (4 Ω y la fuente controlada 3vx, con el + abajo, por donde baja
Io = i2) y la rama central. LTK: 12i1 − 4i2 + vs = 0 y −4i1 + 16i2 − 3vx − vs = 0, con vx = 2i1, es decir
−10i1 + 16i2 = vs. Se resuelve con vs = 12 V y con vs = 24 V: Io se duplica, aunque haya una fuente controlada.

Respuesta del libro: Io = 24/76 A con 24 V; con 12 V imprime 12/16 A, errata de 12/76 A = 0.158 A.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    # fmt: off
    #               i1     i2
    A = np.array([[12.0,  -4.0],    # malla 1: 12i1 − 4i2 = −vs
                  [-10.0, 16.0]])   # malla 2, con vx = 2i1: −10i1 + 16i2 = vs
    # fmt: on
    resultado = {}
    for vs in (12.0, 24.0):
        _, i2 = np.linalg.solve(A, np.array([-vs, vs]))
        resultado[f'Io con {vs:g} V [A]'] = float(i2)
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

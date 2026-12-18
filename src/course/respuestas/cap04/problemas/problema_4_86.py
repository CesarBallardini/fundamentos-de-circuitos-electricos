"""Problema 4.86 (Alexander y Sadiku, 3.ª ed., sección 4.10): caja negra medida con carga variable.

La tabla da (R, V, i) = (2 Ω, 8 V, 1.5 A), (8 Ω, 8 V, 1 A) y (14 Ω, 10.5 V, 0.75 A). V = VTh − RTh·i con las
filas de 8 Ω y 14 Ω, que cumplen V = iR (la de 2 Ω no: 2·1.5 = 3 V, y su corriente concuerda con el equivalente
hallado, así que el dato erróneo es la tensión). Luego i = VTh/(RTh + 4) y p = VTh²/(4RTh).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # fmt: off
    A = np.array([[1.0, -1.0],    # VTh − RTh·i = V, con 8 Ω (1 A, 8 V)
                  [1.0, -0.75]])  # y con 14 Ω (0.75 A, 10.5 V)
    # fmt: on
    vth, rth = (float(x) for x in np.linalg.solve(A, np.array([8.0, 10.5])))
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'a) i con 4 Ω [A]': vth / (rth + 4.0),
        'b) p máx [W]': vth**2 / (4.0 * rth),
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

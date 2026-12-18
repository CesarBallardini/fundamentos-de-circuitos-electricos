"""Problema 10.60 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalentes de Thevenin en dos pares de terminales.

Figura 10.103: fuente de 20∠0° V con 10 Ω en serie hasta el nodo c; de c a tierra j5 Ω; de c al terminal d, −j4 Ω;
d está sobre el cable que lleva al terminal a; una fuente de 4∠0° A entra en a, y de a a b (la referencia) hay
4 Ω.

Tensiones a circuito abierto por análisis nodal en c y a: a) Vth = Va; b) Vth = Vcd = Vc − Va. Impedancias con
las fuentes anuladas: a) 4 ∥ (−j4 + 10 ∥ j5); b) −j4 ∥ (10 ∥ j5 + 4).
"""

import sys

import numpy as np


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # fmt: off
    #              Vc                                Va
    A = np.array([[1 / 10 + 1 / (5j) + 1 / (-4j),   -1 / (-4j)],        # nodo c
                  [-1 / (-4j),                      1 / (-4j) + 1 / 4]])  # nodo a
    # fmt: on
    Vc, Va = np.linalg.solve(A, np.array([20 / 10, 4]))
    Zth_a = par(4, -4j + par(10, 5j))
    Zth_b = par(-4j, par(10, 5j) + 4)
    return {
        'a) Zth [Ω]': Zth_a,
        'a) Vth [V]': Va,
        'b) Zth [Ω]': Zth_b,
        'b) Vth [V]': Vc - Va,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

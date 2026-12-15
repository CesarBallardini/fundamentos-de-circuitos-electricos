"""Problema 11.57 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia que entrega una fuente controlada.

La fuente 24∠0° V alimenta, por 4 Ω, el nodo b (1 Ω a tierra, Vo = Vb); de b, −j1 Ω lleva al nodo c (j2 Ω a
tierra) y de c, 2 Ω al nodo d, donde la fuente controlada 2Vo inyecta corriente. Nodal en b, c y d; la fuente
controlada entrega S = Vd·(2Vo)*. Sin saber si el fasor es de pico o eficaz: eficaz, S = Vd(2Vo)*; de pico, la
mitad.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ZC, ZL = 1 / 1j, 2j  # Ω: −j1 y j2
    # Incógnitas [Vb, Vc, Vd]; la fuente 2Vb entra a d (pasa a la izquierda con signo menos).
    # fmt: off
    Y = np.array([
        [1 / 4 + 1 + 1 / ZC, -1 / ZC,                  0],
        [-1 / ZC,             1 / ZC + 1 / ZL + 1 / 2, -1 / 2],
        [-2,                 -1 / 2,                    1 / 2],
    ])
    # fmt: on
    Vb, Vc, Vd = np.linalg.solve(Y, np.array([24 / 4, 0, 0]))
    S = complex(Vd * (2 * Vb).conjugate())  # fasor eficaz
    pico = 0.5 * S  # fasor de pico
    return {
        'P entregada [W]': S.real,
        'Q entregada [VAR]': S.imag,
        'S entregada [VA]': S,
        'con fasor de pico: P entregada [W]': pico.real,
        'con fasor de pico: Q entregada [VAR]': pico.imag,
        'con fasor de pico: S entregada [VA]': pico,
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

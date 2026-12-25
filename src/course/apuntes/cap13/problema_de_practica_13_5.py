"""Problema de práctica 13.5 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 572): la red Π de un transformador.

Figura 13.26a: L1 = 10 H y L2 = 4 H con los dos puntos arriba, M = 2 H, y las corrientes entrando por los puntos,
las referencias de (13.48). Comprobación: la inductancia vista desde cada lado, con el otro abierto o en
cortocircuito, es la misma en las bobinas acopladas y en la red Π.

Respuesta del libro: LA = 18 H, LB = 4.5 H, LC = 18 H.
"""

import sys


def paralelo(a, b):
    """Dos inductancias en paralelo."""
    return a * b / (a + b)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L1, L2, M = 10.0, 4.0, 2.0  # H
    D = L1 * L2 - M**2
    LA, LB, LC = D / (L2 - M), D / (L1 - M), D / M
    return {
        'L1 L2 − M² [H²]': D,
        'LA [H]': LA,
        'LB [H]': LB,
        'LC [H]': LC,
        'a-b con c-d abierto, bobinas [H]': L1,
        'a-b con c-d abierto, red Π [H]': paralelo(LA, LC + LB),
        'a-b con c-d en cortocircuito, bobinas [H]': L1 - M**2 / L2,
        'a-b con c-d en cortocircuito, red Π [H]': paralelo(LA, LC),
        'c-d con a-b en cortocircuito, bobinas [H]': L2 - M**2 / L1,
        'c-d con a-b en cortocircuito, red Π [H]': paralelo(LB, LC),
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

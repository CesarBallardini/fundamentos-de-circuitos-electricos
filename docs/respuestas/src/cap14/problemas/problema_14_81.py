"""Problema 14.81 (Alexander y Sadiku, 3.ª ed., sección 14.9): red RLCG con una impedancia dada.

C en paralelo con la rama de R en serie con L y con una conductancia G:
Z = (s + R/L)/(C[s² + s(R/L + G/C) + (1 + GR)/(LC)]). Comparando con
Z(s) = 1000(s + 1)/((s + 1 + j50)(s + 1 − j50)) = 1000(s + 1)/(s² + 2s + 2501): 1/C = 1000, R/L = 1, G/C = 1 y
(1 + GR)/(LC) = 2501, así que 1 + GL = 2501·LC (con R = L) y L = 1/(2501C − G).
b) Con Kf = 1000 (Km = 1), L' = L/1000 y C' = C/1000; R y G no cambian.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 1 / 1000
    G = 1 * C  # G/C = 1
    L = 1 / (2501 * C - G)  # (1 + GR)/(LC) = 2501 con R = L
    R = 1 * L  # R/L = 1
    Kf = 1000
    return {'a) R [Ω]': R, 'a) L [H]': L, 'a) C [F]': C, 'a) G [S]': G, "b) L' [H]": L / Kf, "b) C' [F]": C / Kf}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

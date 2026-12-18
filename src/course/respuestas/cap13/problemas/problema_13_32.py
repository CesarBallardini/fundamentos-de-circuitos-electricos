"""Problema 13.32 (Alexander y Sadiku, 3.ª ed., sección 13.4): dos transformadores lineales en cascada.

Dos transformadores en cascada: el primero con dos bobinas La acopladas por Ma, el segundo con dos Lb
acopladas por Mb; el lazo del medio tiene La y Lb, y el segundo se carga con R (puntos arriba). Se refleja dos
veces: Z del lazo medio = jωLa + jωLb + ω²Mb²/(R + jωLb) y Zent = jωLa + ω²Ma²/(Z del lazo medio); al simplificar
se obtiene la expresión. Los puntos no influyen: Ma y Mb aparecen al cuadrado.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Zent = (
        r'$\dfrac{\omega^2R(L_a^2 + L_aL_b - M_a^2) + j\omega^3(L_a^2L_b + L_aL_b^2 - L_aM_b^2 - '
        r'L_bM_a^2)}{\omega^2(L_aL_b + L_b^2 - M_b^2) - j\omega R(L_a + L_b)}$'
    )
    return {'Zent [Ω]': Zent}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

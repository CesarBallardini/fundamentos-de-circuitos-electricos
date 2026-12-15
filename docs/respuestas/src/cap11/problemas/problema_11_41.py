"""Problema 11.41 (Alexander y Sadiku, 3.ª ed., sección 11.5): factor de potencia de dos redes.

a) 4 Ω en serie con el paralelo de −j2 Ω y (j5 − j2) Ω; b) 1 Ω en paralelo con −j1 Ω + (j2 ∥ (4 + j1)) Ω.
Con la corriente que sea, S = |I|²Z tiene el ángulo de Z: fp = cos(∠Z), adelantado si la reactancia es
capacitiva.
"""

import sys


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Za = 4 + par(-2j, 5j - 2j)
    Zb = par(1, -1j + par(2j, 4 + 1j))
    resultado = {}
    for parte, Z in (('a', Za), ('b', Zb)):
        resultado[f'{parte}) Z [Ω]'] = Z
        resultado[f'{parte}) fp'] = Z.real / abs(Z)
        resultado[f'{parte}) fp es'] = 'adelantado' if Z.imag < 0 else 'atrasado'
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

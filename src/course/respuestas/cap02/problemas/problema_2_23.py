"""Problema 2.23 (Alexander y Sadiku, 3.ª ed., sección 2.4): reducción serie-paralelo y divisores.

Figura 2.87: la fuente de 6 A inyecta en A; de A a la referencia, 2 Ω; de A a B, 1 Ω con vx. De B a la
referencia hay dos ramas: 4 Ω en serie con 3 Ω ∥ 6 Ω, y 1.2 Ω (hasta C) en serie con 8 Ω ∥ 12 Ω. Se reduce la
red vista desde B, se halla vA con la resistencia total, y los divisores dan vx y la tensión de C.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r_B = par(4.0 + par(3.0, 6.0), 1.2 + par(8.0, 12.0))  # vista desde B
    v_A = 6.0 * par(2.0, 1.0 + r_B)
    i_1 = v_A / (1.0 + r_B)  # por el 1 Ω
    v_B = v_A - i_1
    v_C = v_B * par(8.0, 12.0) / (1.2 + par(8.0, 12.0))
    return {'vx [V]': i_1 * 1.0, 'p 12 Ω [W]': v_C**2 / 12.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

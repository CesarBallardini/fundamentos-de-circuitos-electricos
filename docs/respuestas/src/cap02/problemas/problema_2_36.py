"""Problema 2.36 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): reducción y divisores de tensión.

Figura 2.100: la fuente de 15 V y un resistor de 10 Ω (i) llegan a A; de A a la referencia, 25 Ω en serie con
60 Ω ∥ 20 Ω; de A, 24 Ω hasta B; de B a la referencia, 20 Ω, y 50 Ω en serie con 30 Ω, sobre el que está Vo.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R_B = par(20.0, 50.0 + 30.0)
    R_A = par(25.0 + par(60.0, 20.0), 24.0 + R_B)
    i = 15.0 / (10.0 + R_A)
    v_A = i * R_A
    v_B = v_A * R_B / (24.0 + R_B)
    return {'i [A]': i, 'Vo [V]': v_B * 30.0 / 80.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

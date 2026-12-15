"""Problema 2.56 (Alexander y Sadiku, 3.ª ed., sección 2.7): tensión de un nodo con una delta.

Figura 2.120: la fuente de 100 V y 16 Ω llegan a A, cuya tensión es V; 35 Ω (A a la referencia), 15 Ω (A–B),
30 Ω (A–C), 12 Ω (B a la referencia), 10 Ω (B–C) y 20 Ω (C a la referencia). La delta A–B–C pasa a estrella y un
divisor de tensión da V.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def delta_a_estrella(ra, rb, rc):
    """Estrella (R1, R2, R3) equivalente a la delta: R1 = RbRc/(Ra + Rb + Rc), etc. (Ra es el lado opuesto a 1)."""
    suma = ra + rb + rc
    return rb * rc / suma, rc * ra / suma, ra * rb / suma


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r_A, r_B, r_C = delta_a_estrella(10.0, 30.0, 15.0)  # Ra = B–C, Rb = C–A, Rc = A–B
    r = par(35.0, r_A + par(r_B + 12.0, r_C + 20.0))  # vista desde A hacia la referencia
    return {'V [V]': 100.0 * r / (16.0 + r)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

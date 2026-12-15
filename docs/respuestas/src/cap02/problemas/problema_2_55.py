"""Problema 2.55 (Alexander y Sadiku, 3.ª ed., sección 2.7): corriente de una fuente con una delta.

Figura 2.119: la fuente de 24 V (con Io) entre T y la referencia; 20 Ω (T–L), 60 Ω (T–R), 40 Ω (L–R), 10 Ω
(L a la referencia) y 50 Ω + 20 Ω (R a la referencia). La delta T–L–R pasa a estrella y el resto es serie-paralelo.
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
    r_T, r_L, r_R = delta_a_estrella(40.0, 60.0, 20.0)  # Ra = L–R, Rb = R–T, Rc = T–L
    Req = r_T + par(r_L + 10.0, r_R + 50.0 + 20.0)
    return {'Io [A]': 24.0 / Req}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

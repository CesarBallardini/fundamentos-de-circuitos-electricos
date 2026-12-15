"""Problema 2.51 (Alexander y Sadiku, 3.ª ed., sección 2.7): un puente equilibrado y una delta.

Figura 2.115. a) 30 Ω entre a y b, en paralelo con un puente: 10 Ω (a–M1), 20 Ω (a–M2), 10 Ω (M1–M2),
10 Ω (M1–b) y 20 Ω (M2–b); como 10/10 = 20/20, está equilibrado y el 10 Ω central no conduce. b) 25 Ω de a a A;
una delta A–M–C con 10 Ω (A–M), 20 Ω (M–C) y 30 Ω (A–C); 5 Ω de M a b y 15 Ω de C a b. La delta pasa a estrella.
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
    puente = par(10.0 + 10.0, 20.0 + 20.0)  # equilibrado: sin el 10 Ω central
    r_A, r_M, r_C = delta_a_estrella(20.0, 30.0, 10.0)  # Ra = M–C, Rb = C–A, Rc = A–M
    return {
        'a) Rab [Ω]': par(30.0, puente),
        'b) Rab [Ω]': 25.0 + r_A + par(r_M + 5.0, r_C + 15.0),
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

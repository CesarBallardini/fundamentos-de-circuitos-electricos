"""Problema 2.45 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): R_ab de dos redes.

Figura 2.109. a) 10 Ω, 40 Ω y 20 Ω ∥ 30 Ω en paralelo, en serie con 5 Ω y 50 Ω. b) 5 Ω y 15 Ω llevan de los
terminales a los nodos A y B; 25 Ω de A a B; 20 Ω de A a M; 30 Ω de A a C; 12 Ω y 60 Ω de M a C (C une el lado
derecho); 10 Ω de B a C.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r_AB = par(25.0, par(20.0 + par(12.0, 60.0), 30.0) + 10.0)
    return {
        'a) Rab [Ω]': par(10.0, 40.0, par(20.0, 30.0)) + 5.0 + 50.0,
        'b) Rab [Ω]': 5.0 + r_AB + 15.0,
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

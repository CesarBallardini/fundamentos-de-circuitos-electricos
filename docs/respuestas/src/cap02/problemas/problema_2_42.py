"""Problema 2.42 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): R_ab de dos redes.

Figura 2.106. a) 5 Ω entre a y b, en paralelo con 8 Ω en serie con 20 Ω ∥ 30 Ω. b) 2 Ω de a a P; entre P y Q,
4 Ω, 8 Ω y la rama 5 Ω + 3 Ω, en paralelo; entre Q y b, 5 Ω, 10 Ω y 4 Ω en paralelo. Los dos tramos verticales del
centro, apenas desplazados en el dibujo, se toman como un mismo nodo, Q.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) Rab [Ω]': par(5.0, 8.0 + par(20.0, 30.0)),
        'b) Rab [Ω]': 2.0 + par(4.0, 8.0, 5.0 + 3.0) + par(5.0, 10.0, 4.0),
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

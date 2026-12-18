"""Problema 2.43 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): R_ab de dos redes.

Figura 2.107. a) 5 Ω ∥ 20 Ω en serie con 10 Ω ∥ 40 Ω. b) 80 Ω en paralelo con 10 Ω en serie con
60 Ω ∥ 20 Ω ∥ 30 Ω.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) Rab [Ω]': par(5.0, 20.0) + par(10.0, 40.0),
        'b) Rab [Ω]': par(80.0, 10.0 + par(60.0, 20.0, 30.0)),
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

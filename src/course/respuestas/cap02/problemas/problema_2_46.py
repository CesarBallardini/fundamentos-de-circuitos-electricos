"""Problema 2.46 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): corriente de una fuente de 48 V.

Figura 2.110: la fuente de 48 V alimenta, en serie, 4 Ω, 20 Ω ∥ 5 Ω, tres resistores de 15 Ω en paralelo, 5 Ω
y 24 Ω ∥ 8 Ω: en total 24 Ω.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Req = 4.0 + par(20.0, 5.0) + par(15.0, 15.0, 15.0) + 5.0 + par(24.0, 8.0)
    return {'I [A]': 48.0 / Req}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

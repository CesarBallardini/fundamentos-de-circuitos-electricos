"""Problema 2.30 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): resistencia equivalente de una escalera.

Figura 2.94: 6 Ω en serie, 2 Ω en paralelo, 6 Ω en serie y 2 Ω al final: Req = 6 + 2 ∥ (6 + 2).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Req [Ω]': 6.0 + 1.0 / (1.0 / 2.0 + 1.0 / (6.0 + 2.0))}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

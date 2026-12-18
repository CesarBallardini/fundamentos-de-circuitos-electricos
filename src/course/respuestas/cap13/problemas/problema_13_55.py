"""Problema 13.55 (Alexander y Sadiku, 3.ª ed., sección 13.5): resistencia equivalente de dos transformadores.

Un ideal 1:4, 20 Ω en serie, un ideal 1:3 y 60 Ω. Reflejando: 60/3² = 6.667 Ω; + 20 Ω; ÷ 4² → Req.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'Req [Ω]': (20 + 60 / 3**2) / 4**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

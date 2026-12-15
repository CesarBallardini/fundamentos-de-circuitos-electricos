"""Problema 2.2 (Alexander y Sadiku, 3.ª ed., sección 2.2): resistencia de una lámpara en caliente.

Una lámpara de 60 W para 120 V. Con los valores nominales, p = v²/R, así que R = v²/p.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v = 120.0  # V
    p = 60.0  # W
    return {'R [Ω]': v**2 / p}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

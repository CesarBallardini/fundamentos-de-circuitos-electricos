"""Problema 1.5 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga transferida con una corriente en rampa.

La corriente es i(t) = t/2 A. Entre 0 y 10 s pasa q = ∫₀¹⁰ (t/2) dt = t²/4, evaluada en 10 s.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    t = 10.0  # s
    return {'q [C]': t**2 / 4}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

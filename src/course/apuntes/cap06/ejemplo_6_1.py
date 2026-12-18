"""Ejemplo 6.1 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 220): carga y energía de un capacitor.

Un capacitor de 3 pF tiene 20 V entre sus terminales. La carga resulta de q = Cv (6.1) y la energía almacenada,
de w = Cv²/2 (6.10).

Respuesta del libro: q = 60 pC y w = 600 pJ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 3e-12  # F
    v = 20.0  # V
    q = C * v
    w = 0.5 * C * v**2
    return {'q [pC]': q * 1e12, 'w [pJ]': w * 1e12}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 1.4 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga que pasa en 20 s con 3.2 A.

Con corriente constante, la carga es q = I·t.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I_cte = 3.2  # A
    t = 20.0  # s
    return {'q [C]': I_cte * t}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

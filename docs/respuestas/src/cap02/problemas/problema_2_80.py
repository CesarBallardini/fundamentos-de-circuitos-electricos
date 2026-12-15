"""Problema 2.80 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un altavoz de 4 Ω por uno de 10 Ω.

Un amplificador entrega 12 W a un altavoz de 10 Ω; se lo reemplaza por uno de 4 Ω. Con el amplificador como
fuente de tensión ideal, la tensión de salida no cambia: v² = 12·10 = 120 V², y p = v²/R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v2 = 12.0 * 10.0  # V²
    return {'p 4 Ω [W]': v2 / 4.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

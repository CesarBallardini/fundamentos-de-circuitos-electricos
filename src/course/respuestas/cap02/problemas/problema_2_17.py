"""Problema 2.17 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK por las fuentes.

Figura 2.81, con la referencia en el nodo inferior izquierdo: 24 V (+ en TL); v1 de TL (+) a TR; v2 de la
referencia (+) a TR; v3 de TR (+) a BR; 10 V (+ en TR, − en BR); 12 V (− en la referencia, + en BR). Las fuentes
fijan los potenciales de TL, BR y TR; las tres tensiones pedidas son diferencias.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    TL, BR = 24.0, 12.0  # potenciales fijados por las fuentes, V
    TR = BR + 10.0
    return {'v1 [V]': TL - TR, 'v2 [V]': -TR, 'v3 [V]': TR - BR}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

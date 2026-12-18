"""Problema 3.32 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres fuentes de tensión que fijan los nodos.

Figura 3.81: 4 mA que entran a v1; 5 kΩ de v1 a v3; 10 V (− en v1, + en v2); 20 V (+ en v2, − en v3); 12 V (+ en
v2) a tierra; 10 kΩ de v3 a tierra. Las tres fuentes de tensión fijan los nodos sin ninguna LCK: v2 = 12 V,
v1 = v2 − 10 y v3 = v2 − 20.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v2 = 12  # fuente de 12 V
    v1 = v2 - 10  # fuente de 10 V
    v3 = v2 - 20  # fuente de 20 V
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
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

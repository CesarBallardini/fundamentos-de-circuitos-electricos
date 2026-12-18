"""Problema 2.33 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): una red de conductancias.

Figura 2.97, con los valores en siemens: la fuente de 9 A alimenta 1 S (con la tensión v) y, por 4 S (con la
corriente i), un nodo con 2 S a la referencia y 6 S y 3 S en serie también a la referencia. En paralelo las
conductancias se suman; en serie se combinan como G1G2/(G1 + G2).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    G_b = 2.0 + 6.0 * 3.0 / (6.0 + 3.0)  # vista desde el nodo de 2 S
    G_rama = 4.0 * G_b / (4.0 + G_b)  # 4 S en serie con G_b
    v = 9.0 / (1.0 + G_rama)
    return {'v [V]': v, 'i [A]': v * G_rama}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

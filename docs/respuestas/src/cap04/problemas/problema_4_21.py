"""Problema 4.21 (Alexander y Sadiku, 3.ª ed., sección 4.4): una transformación y un divisor.

Figura 4.89: 12 V (+ en a); 6 Ω de a a b (io); 3 Ω de b a tierra (vo); la fuente de 2 A entra a b. La fuente
de 12 V con su 6 Ω pasa a 2 A ∥ 6 Ω; con la otra fuente, 4 A sobre 6 ∥ 3 Ω dan vo; io vuelve al circuito original.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i_total = 12.0 / 6.0 + 2.0  # 12 V con 6 Ω → 2 A ∥ 6 Ω, más la fuente de 2 A
    vo = i_total * 6.0 * 3.0 / (6.0 + 3.0)
    return {'vo [V]': vo, 'io [A]': (12.0 - vo) / 6.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

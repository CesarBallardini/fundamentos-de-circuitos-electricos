"""Problema 4.5 (Alexander y Sadiku, 3.ª ed., sección 4.2): linealidad suponiendo vo = 1 V.

Figura 4.73: 15 V (+ en a); 2 Ω de a a b; 6 Ω de b a tierra; 3 Ω de b a c; 6 Ω de c a tierra (vo); 2 Ω de c
a d y 4 Ω de d a tierra. Con vo = 1 V se calculan las corrientes desde la derecha hasta la fuente; la fuente que
daría vo = 1 V es vs, y la real da vo = 15/vs.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo = 1.0  # valor supuesto
    i_cd = vo / (2.0 + 4.0)
    i_bc = vo / 6.0 + i_cd
    vb = vo + 3.0 * i_bc
    i_ab = vb / 6.0 + i_bc
    vs = vb + 2.0 * i_ab  # la fuente que daría vo = 1 V
    return {'vo [V]': 15.0 / vs * vo}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

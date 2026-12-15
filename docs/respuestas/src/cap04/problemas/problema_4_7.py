"""Problema 4.7 (Alexander y Sadiku, 3.ª ed., sección 4.2): linealidad suponiendo Vo = 1 V.

Figura 4.75: 4 V (+ en a); 1 Ω de a a b; 3 Ω de b a tierra; 4 Ω de b a c y 2 Ω de c a tierra (Vo). Con Vo = 1 V
se recorre la escalera hacia la fuente; la fuente que daría Vo = 1 V es vs, y la real da Vo = 4/vs.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo = 1.0  # valor supuesto
    i_c = vo / 2.0
    vb = vo + 4.0 * i_c
    i_1 = vb / 3.0 + i_c
    vs = vb + 1.0 * i_1  # la fuente que daría Vo = 1 V
    return {'Vo [V]': 4.0 / vs * vo}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

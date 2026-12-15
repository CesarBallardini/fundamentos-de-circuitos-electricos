"""Problema 4.4 (Alexander y Sadiku, 3.ª ed., sección 4.2): linealidad suponiendo io = 1 A.

Figura 4.72: una fuente de 9 A entra al nodo b, del que bajan 4 Ω; 2 Ω de b a a, y de a bajan 6 Ω (io) y 3 Ω.
Se supone io = 1 A y se recorre la red hacia la fuente (va = 6io, la corriente del 2 Ω es io + va/3, vb = va + 2·i,
Is = i + vb/4); la fuente que daría io = 1 A es Is, y la real da io = 9/Is.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    io_supuesta = 1.0
    va = 6.0 * io_supuesta
    i_2 = io_supuesta + va / 3.0  # corriente por el 2 Ω, hacia a
    vb = va + 2.0 * i_2
    i_s = i_2 + vb / 4.0  # la fuente que daría io = 1 A
    return {'io [A]': 9.0 / i_s * io_supuesta}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

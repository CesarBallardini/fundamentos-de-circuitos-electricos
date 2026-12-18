"""Problema 11.55 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia compleja de cada elemento.

Fasores eficaces. La fuente de 40∠0° V alimenta, por −j20 Ω, el nodo b, con 20 Ω a tierra; de b, j10 Ω
lleva a la fuente de 50∠90° V. Nodal en b: (Vb − 40)/(−j20) + Vb/20 + (Vb − j50)/(j10) = 0. S absorbida = V I*
de cada elemento (convención pasiva: las fuentes, negativas si entregan).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Va, Vc = 40.0, 50j  # V rms, las dos fuentes
    ZC, ZL = complex(0, -20), 10j  # Ω
    Vb = (Va / ZC + Vc / ZL) / (1 / ZC + 1 / 20 + 1 / ZL)  # nodal en b
    I_c = (Va - Vb) / ZC  # de a hacia b
    I_l = (Vb - Vc) / ZL  # de b hacia c: entra a la fuente de 50 V por su +
    return {
        'S 40 V [VA]': -Va * I_c.conjugate(),
        'S −j20 Ω [VA]': abs(I_c) ** 2 * ZC,
        'S 20 Ω [VA]': complex(abs(Vb) ** 2 / 20),
        'S j10 Ω [VA]': abs(I_l) ** 2 * ZL,
        'S 50 V [VA]': Vc * I_l.conjugate(),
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

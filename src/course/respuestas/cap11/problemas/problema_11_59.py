"""Problema 11.59 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia reactiva del inductor y del capacitor.

La fuente de 240∠0° V alimenta, por 50 Ω, el nodo b, con −j20 Ω a tierra y una fuente de 4∠0° A que entra;
de b, j30 Ω y 40 Ω en serie bajan a tierra. Nodal en b; Q = |I|²X del inductor y −|V|²/|X| del capacitor. Sin
saber si los fasores son de pico o eficaces: eficaces, S = V I*; de pico, la mitad.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ZC, Z_rama = complex(0, -20), 40 + 30j  # Ω
    Vb = (240 / 50 + 4) / (1 / 50 + 1 / ZC + 1 / Z_rama)  # nodal en b
    QL = abs(Vb / Z_rama) ** 2 * 30
    QC = -(abs(Vb) ** 2) / 20
    return {
        'Q inductor [VAR]': QL,
        'Q capacitor [VAR]': QC,
        'con fasor de pico: Q inductor [VAR]': 0.5 * QL,
        'con fasor de pico: Q capacitor [VAR]': 0.5 * QC,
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

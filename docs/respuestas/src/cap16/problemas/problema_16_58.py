"""Problema 16.58 (Alexander y Sadiku, 3.ª ed., sección 16.6): síntesis de un pasaaltos inversor.

Con la topología de admitancias del problema, Vo/Vs = −Y3/(Y1 + Y2) = −sC2/(sC1 + 1/R1) =
−(C2/C1)·s/(s + 1/(R1C1)). La función pedida exige C2 = C1 y R1C1 = 0.1 s; con R1 = 1 kΩ (dato) se obtienen C1 y C2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1 = 1e3
    C1 = 0.1 / R1  # R1·C1 = 0.1 s
    C2 = C1  # C2/C1 = 1
    return {
        'C1 [µF]': C1 * 1e6,
        'C2 [µF]': C2 * 1e6,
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

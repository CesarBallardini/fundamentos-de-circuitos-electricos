"""Problema 16.57 (Alexander y Sadiku, 3.ª ed., sección 16.6): síntesis de un adelanto-atraso.

Un inversor con admitancias R1 ∥ C1 a la entrada y R2 ∥ C2 en la realimentación da

    Vo/Vi = −Y1/Y2 = −(C1/C2)·(s + 1/(R1C1))/(s + 1/(R2C2))

y la función pedida exige C1/C2 = 1/2, R1C1 = 1/1000 y R2C2 = 1/4000. Con C1 = 10 µF (elegido) se obtienen los demás.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C1 = 10e-6  # elegido
    R1 = 1.0 / (1000.0 * C1)  # R1·C1 = 1/1000
    C2 = 2.0 * C1  # C1/C2 = 1/2
    R2 = 1.0 / (4000.0 * C2)  # R2·C2 = 1/4000
    return {
        'R1 [Ω]': R1,
        'R2 [Ω]': R2,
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

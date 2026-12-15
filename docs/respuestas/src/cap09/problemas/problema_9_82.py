"""Problema 9.82 (Alexander y Sadiku, 3.ª ed., sección 9.8): un puente de capacitancia.

R1 = 100 Ω, R2 = 2 kΩ, Cs = 40 µF. El equilibrio R1/(jωCx) = R2/(jωCs) da Cx = (R1/R2)·Cs.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, R2, Cs_uF = 100.0, 2e3, 40.0
    return {'Cx [µF]': R1 / R2 * Cs_uF}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

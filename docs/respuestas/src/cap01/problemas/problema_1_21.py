"""Problema 1.21 (Alexander y Sadiku, 3.ª ed., sección 1.7): carga y electrones que pasan en un día por una lámpara.

Una lámpara de 60 W a 120 V toma I = P/V. En un día pasa q = I·t, que son n = q/e electrones, con
e = 1.602176634×10⁻¹⁹ C (valor exacto del SI).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    e = 1.602176634e-19  # carga elemental, C
    I_lampara = 60.0 / 120.0  # A, I = P/V
    q = I_lampara * 24 * 3600.0  # C, un día
    return {'I [A]': I_lampara, 'q [C]': q, 'electrones': q / e}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 6.16 (Alexander y Sadiku, 3.ª ed., sección 6.3): el capacitor que da una capacitancia equivalente.

Figura 6.50: entre a y b, 14 µF en paralelo con la rama de C en serie con 80 µF; se pide C para que Ceq = 30 µF.
La rama serie debe valer 30 − 14 = 16 µF, y de 1/16 = 1/C + 1/80 se despeja C.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    rama = 30.0 - 14.0  # µF
    return {'C [µF]': 1 / (1 / rama - 1 / 80.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 11.13 (Alexander y Sadiku, 3.ª ed., sección 11.3): carga adaptada a un equivalente de Thevenin dado.

ZTh = 120 + j60 Ω y VTh = 110 V de pico. La carga que recibe la máxima potencia es ZL = ZTh*, y la potencia,
Pmáx = |VTh|²/(8RTh).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ZTh, VTh = 120 + 60j, 110.0  # Ω, V (pico)
    return {'ZL [Ω]': ZTh.conjugate(), 'Pmáx [W]': VTh**2 / (8 * ZTh.real)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

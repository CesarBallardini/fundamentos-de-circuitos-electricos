"""Problema 18.65 (Alexander y Sadiku, 3.ª ed., sección 18.7): razón de Nyquist de una voz.

Voz con componente máxima de 3.4 kHz.

Planteo: fs mínima = 2W = 2·3.4 kHz.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = 3.4e3  # Hz, componente máxima de la voz
    return {'tasa de Nyquist [Hz]': 2 * W}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

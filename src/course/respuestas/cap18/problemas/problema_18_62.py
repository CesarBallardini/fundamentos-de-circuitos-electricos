"""Problema 18.62 (Alexander y Sadiku, 3.ª ed., sección 18.7): bandas laterales de una voz en AM.

Voz de 0.4 a 3.5 kHz modulando en AM una portadora de 10 MHz.

Planteo: Cada componente f de la voz aparece en fc ± f: superior de fc + 0.4 kHz a fc + 3.5 kHz e inferior de fc −
3.5 kHz a fc − 0.4 kHz.

Las respuestas son rangos de frecuencias; el programa los escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'lateral superior [kHz]': '10 000.4 a 10 003.5',
        'lateral inferior [kHz]': '9996.5 a 9999.6',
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

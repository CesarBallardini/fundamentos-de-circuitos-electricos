"""Ejemplo 18.11 (Alexander y Sadiku, 3.ª ed., sección 18.7, p. 838): bandas laterales de una señal de AM.

Una música con componentes de 15 Hz a 30 kHz modula en amplitud una portadora de 1.2 MHz. Cada componente f
aparece en fc − f y en fc + f: la banda lateral inferior va de fc − 30 kHz a fc − 15 Hz y la superior, de
fc + 15 Hz a fc + 30 kHz; cada una tiene el ancho de la música.

Respuesta del libro: inferior de 1 170 000 a 1 199 985 Hz; superior de 1 200 015 a 1 230 000 Hz.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    fc, f_min, f_max = 1.2e6, 15.0, 30e3  # Hz
    return {
        'banda lateral inferior [Hz]': f'{fc - f_max:.0f} a {fc - f_min:.0f}',
        'banda lateral superior [Hz]': f'{fc + f_min:.0f} a {fc + f_max:.0f}',
        'ancho de cada banda [Hz]': f_max - f_min,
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

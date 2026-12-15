"""Problema 18.63 (Alexander y Sadiku, 3.ª ed., sección 18.7): estaciones de AM en la banda.

Estaciones de AM entre 540 y 1600 kHz.

Planteo: Cada estación ocupa 10 kHz (dos laterales de 5 kHz, la separación de portadoras de la sección 18.7.1):
(1600 − 540)/10 = 106. Nota: Se supone un ancho de 10 kHz por estación, el del texto del capítulo.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    f_min, f_max = 540.0, 1600.0  # kHz
    ancho = 10.0  # kHz por estación
    return {'estaciones': round((f_max - f_min) / ancho)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

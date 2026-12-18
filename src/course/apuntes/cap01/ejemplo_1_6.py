"""Ejemplo 1.6 (Alexander y Sadiku, 3.ª ed., sección 1.5, p. 13): la energía de una lámpara.

Una lámpara de 100 W encendida 2 h consume w = p·Δt: en joules, con el tiempo en segundos; en watts-hora, con el
tiempo en horas. Las dos cifras son la misma energía (1 Wh = 3600 J).

Respuesta del libro: w = 720 kJ = 200 Wh.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    p = 100.0  # W
    horas = 2.0  # h
    return {'w [kJ]': p * horas * 3600 / 1e3, 'w (en Wh) [Wh]': p * horas}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

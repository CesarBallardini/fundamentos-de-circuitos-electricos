"""Ejemplo 13.10 (Alexander y Sadiku, 3.ª ed., sección 13.6, p. 582): transformador y autotransformador.

Figura 13.43: un transformador de 240/12 V lleva 0.2 A en el primario y 4 A en el secundario. Conectado como
autotransformador, entran 4.2 A a 240 V y salen 4 A a 252 V; cada devanado conserva su tensión y su corriente.

Respuesta del libro: 48 VA como transformador y 1008 VA como autotransformador.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'S dos devanados [VA]': 0.2 * 240, 'S autotransformador [VA]': 4.2 * 240}  # también 4 × 252


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

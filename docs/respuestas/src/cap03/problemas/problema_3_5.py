"""Problema 3.5 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres ramas en paralelo con fuentes.

Figura 3.54: el nodo superior tiene tres ramas a tierra: 30 V (+ arriba) en serie con 2 kΩ, 20 V (+ arriba) en
serie con 5 kΩ, y 4 kΩ (vo). LCK en el nodo superior: (vo − 30)/2k + (vo − 20)/5k + vo/4k = 0.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo = (30 / 2e3 + 20 / 5e3) / (1 / 2e3 + 1 / 5e3 + 1 / 4e3)  # LCK en el nodo superior
    return {
        'vo [V]': vo,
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

"""Problema 3.11 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tensión de nodo y potencias.

Figura 3.60: 36 V (+ en S); 1 Ω de S a Vo; 2 Ω de Vo a tierra; 4 Ω de Vo a T, nodo fijado en −12 V por una fuente
de 12 V con su borne − en T. LCK en Vo: (vo − 36)/1 + vo/2 + (vo + 12)/4 = 0; potencias, p = v²/R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo = (36 / 1 - 12 / 4) / (1 + 1 / 2 + 1 / 4)  # LCK en Vo
    return {
        'vo [V]': vo,
        'p 1 Ω [W]': (36 - vo) ** 2 / 1,
        'p 2 Ω [W]': vo**2 / 2,
        'p 4 Ω [W]': (vo + 12) ** 2 / 4,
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

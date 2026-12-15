"""Problema 3.85 (Alexander y Sadiku, 3.ª ed., sección 3.9): máxima potencia en un altavoz.

Un amplificador de audio con 9 Ω de resistencia interna alimenta un altavoz RL. La potencia en el altavoz es
p = V²RL/(9 + RL)²; dp/dRL = V²(9 − RL)/(9 + RL)³ se anula en RL = 9 Ω. La condición RL = Rth (máxima
transferencia de potencia) se demuestra en el capítulo 4.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Rint = 9  # Ω, resistencia interna del amplificador
    RL = Rint  # dp/dRL = V²(Rint − RL)/(Rint + RL)³ se anula en RL = Rint
    return {
        'RL [Ω]': RL,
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
